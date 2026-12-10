# frozen_string_literal: true

require "yaml"

WORKFLOW = "publish-email-component-library.yml"
SHA = /\A[0-9a-f]{40}\z/
DEPLOY_CONDITION = "github.event_name == 'workflow_dispatch' && github.ref == 'refs/heads/main'"
BUILD_CHECKS = %w[reviewed-revision source-security workflow-security dependency-security build catalog artifact-security].freeze

def load_workflow(path)
  YAML.safe_load_file(path, aliases: false)
end

def events(workflow)
  triggers = workflow.fetch("on") { workflow.fetch(true) }
  triggers.is_a?(Hash) ? triggers.keys : Array(triggers)
end

def read_only?(permissions)
  permissions.is_a?(Hash) && permissions.values.all? { |value| %w[read none].include?(value) }
end

def problems(path)
  workflow = load_workflow(path)
  release = File.basename(path) == WORKFLOW
  issues = []
  issues << "unsafe workflow trigger" unless (events(workflow) & %w[pull_request_target workflow_run]).empty?
  issues << "workflow permissions must be explicitly read-only" unless read_only?(workflow["permissions"])
  workflow.fetch("jobs").each do |name, job|
    permissions = job.fetch("permissions", {})
    deploy = release && name == "deploy"
    if deploy
      issues << "deploy permissions must be limited to Pages and OIDC" unless permissions == { "pages" => "write", "id-token" => "write" }
    elsif !read_only?(permissions)
      issues << "#{name}: job has write permissions"
    end
    issues << "#{name}: job can ignore failures" if job.key?("continue-on-error")
    ([job] + job.fetch("steps", [])).each do |step|
      action = step["uses"]
      if action && !action.match?(/\A[\w.-]+\/[\w.\/-]+@[0-9a-f]{40}\z/)
        issues << "#{name}: action or reusable workflow is not pinned to a full commit SHA"
      end
      if action&.start_with?("actions/checkout@") && step.dig("with", "persist-credentials") != false
        issues << "#{name}: checkout persists credentials"
      end
      issues << "#{name}: expression interpolated directly into shell code" if step.fetch("run", "").include?("${{")
      issues << "#{name}: step can ignore failures" if step.key?("continue-on-error")
      if action&.match?(%r{\Aactions/deploy-pages@}) && !deploy
        issues << "#{name}: deploy action outside the isolated deploy job"
      end
    end
  end
  return issues unless release

  build = workflow.dig("jobs", "build") || {}
  deploy = workflow.dig("jobs", "deploy") || {}
  unless events(workflow).include?("pull_request") && events(workflow).include?("workflow_dispatch")
    issues << "publication workflow must run its checks on pull requests and manual dispatch"
  end
  unless deploy["needs"] == "build" && deploy["if"] == DEPLOY_CONDITION &&
         deploy.dig("environment", "name") == "github-pages" && deploy.fetch("steps", []).length == 1 &&
         deploy.dig("steps", 0, "uses").to_s.start_with?("actions/deploy-pages@")
    issues << "deployment must depend on the gated build and be limited to a main-branch dispatch"
  end
  steps = build.fetch("steps", [])
  checks = steps.filter_map { |step| step["id"] if BUILD_CHECKS.include?(step["id"]) }
  upload = steps.last || {}
  unless checks == BUILD_CHECKS && steps.none? { |step| BUILD_CHECKS.include?(step["id"]) && step.key?("if") } &&
         upload["uses"].to_s.start_with?("actions/upload-pages-artifact@") && upload["if"] == DEPLOY_CONDITION &&
         upload.dig("with", "path") == "_site"
    issues << "Pages upload must follow all required build and security checks"
  end
  issues
end

if ARGV.first == "--revision"
  workflow = load_workflow(ARGV.fetch(1))
  inputs = workflow.fetch("on") { workflow.fetch(true) }.dig("workflow_dispatch", "inputs")
  reviewed = inputs.dig("moby_revision", "default")
  requested = ENV.fetch("REQUESTED_MOBY_REVISION", "")
  abort "Moby-Dick needs a reviewed, lowercase, 40-character commit SHA" unless reviewed.is_a?(String) && reviewed.match?(SHA)
  abort "Requested Moby-Dick revision differs from the reviewed workflow pin" unless requested.empty? || requested == reviewed

  puts reviewed
else
  paths = Dir.glob(File.join(ARGV.fetch(0), "*.{yml,yaml}"))
  abort "No workflow files to review" if paths.empty?
  failures = paths.flat_map do |path|
    problems(path).map { |issue| "#{File.basename(path)}: #{issue}" }
  end
  abort failures.join("\n") unless failures.empty?

  puts "Workflow security checks passed for #{paths.length} workflow(s)"
end
