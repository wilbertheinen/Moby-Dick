#!/usr/bin/env python3
"""Check tracked source files and the HTML allowed in the public email catalog."""

import argparse
from html.parser import HTMLParser
import os
from pathlib import Path
import re
import subprocess
from urllib.parse import urlsplit


PREVIEW_HOSTS = {
    "fonts.googleapis.com", "fonts.gstatic.com", "picsum.photos", "fastly.picsum.photos",
}
SECRET_PATTERNS = {
    "private key": rb"-----BEGIN (?:RSA |EC |DSA |OPENSSH |ENCRYPTED )?PRIVATE KEY-----",
    "GitHub token": rb"(?:github_pat_|gh[pousr]_)[A-Za-z0-9_]{20,}",
    "AWS access key ID": rb"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
    "Slack token": rb"xox[baprs]-[A-Za-z0-9-]{15,}",
    "Google API key": rb"AIza[A-Za-z0-9_-]{35}",
    "OpenAI key": rb"\bsk-(?:proj-|svcacct-)[A-Za-z0-9_-]{20,}",
    "live payment key": rb"\b(?:sk|rk)_live_[A-Za-z0-9]{16,}",
    "service webhook": rb"https://(?:hooks\.slack\.com/services/|discord(?:app)?\.com/api/webhooks/)[^\s\"<>]+",
    "credentials in URL": rb"https?://[^/\s\"<>:@]+:[^/\s\"<>@]+@[A-Za-z0-9.-]+",
}
SECRET_PATTERNS = {name: re.compile(pattern) for name, pattern in SECRET_PATTERNS.items()}
CSS_RESOURCES = re.compile(
    r"url\(\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s)]*))\s*\)|@import\s+[\"']([^\"']+)", re.I
)
ACTIVE_TAGS = {"script", "iframe", "frame", "form", "object", "embed", "portal"}
RESOURCE_ATTRIBUTES = {"src", "background", "poster", "data-src", "srcset", "data-srcset"}


def secrets(data):
    return [label for label, pattern in SECRET_PATTERNS.items() if pattern.search(data)]


def sensitive_path(relative):
    name = relative.name.lower()
    return (
        (name == ".env" or name.startswith(".env."))
        and name not in {".env.example", ".env.sample", ".env.template"}
    ) or name in {".netrc", ".npmrc", ".pypirc", "credentials", "credentials.json",
                   "id_rsa", "id_ed25519", "id_dsa"} or relative.suffix.lower() in {
        ".key", ".pem", ".pfx", ".p12", ".kdbx"
    }


def scan_repository(root):
    paths = subprocess.check_output(
        ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"]
    ).split(b"\0")
    issues = []
    for name in sorted(set(filter(None, paths))):
        relative = Path(os.fsdecode(name))
        file = root / relative
        if file.is_symlink() or sensitive_path(relative):
            issues.append(f"{relative}: symlink or sensitive filename")
        elif file.is_file():
            issues.extend(f"{relative}: {label}" for label in secrets(file.read_bytes()))
    return issues


class HTMLReview(HTMLParser):
    def __init__(self, *, preview=False, hosts=PREVIEW_HOSTS):
        super().__init__()
        self.preview = preview
        self.hosts = hosts
        self.tags = []
        self.head_policies = []
        self.issues = []
        self.in_style = False
        self.in_head = False

    def resource(self, value):
        value = value.strip()
        if not value or value.startswith("#") or value.lower().startswith("data:image/"):
            return
        if "\\" in value or any(ord(char) < 32 for char in value):
            self.issues.append("ambiguous resource URL")
            return
        try:
            url = urlsplit(value)
        except ValueError:
            self.issues.append("malformed resource URL")
            return
        if not url.scheme and not url.netloc:
            if not self.preview or value == "favicon.ico":
                return
        if url.scheme != "https" or not url.netloc or url.netloc.lower() not in self.hosts:
            self.issues.append("resource outside the HTTPS allowlist")

    def css(self, css):
        for match in CSS_RESOURCES.finditer(re.sub(r"/\*.*?\*/", "", css, flags=re.S)):
            self.resource(next(value for value in match.groups() if value is not None))

    def handle_starttag(self, tag, attributes):
        attrs = {key: value or "" for key, value in attributes}
        self.tags.append((tag, attrs))
        if tag == "head":
            self.in_head = True
        if tag == "body":
            self.in_head = False
        if self.in_head and tag == "meta" and attrs.get("http-equiv", "").lower() == "content-security-policy":
            self.head_policies.append(attrs)
        if self.preview:
            if tag in ACTIVE_TAGS or any(
                key.startswith("on") or key in {"srcdoc", "ping", "formaction", "action"}
                for key in attrs
            ):
                self.issues.append("active content in a preview")
            if tag == "base" and "href" in attrs:
                self.issues.append("preview overrides the base URL")
            if tag == "meta" and attrs.get("http-equiv", "").lower() == "refresh":
                self.issues.append("automatic navigation in a preview")
        for key in RESOURCE_ATTRIBUTES.intersection(attrs):
            if key.endswith("srcset"):
                candidates = attrs[key].split(",")
                for candidate in candidates:
                    parts = candidate.split()
                    if parts:
                        self.resource(parts[0])
            else:
                self.resource(attrs[key])
        if tag == "link" and set(attrs.get("rel", "").lower().split()).intersection(
            {"stylesheet", "preload", "modulepreload", "preconnect", "dns-prefetch", "icon"}
        ):
            self.resource(attrs.get("href", ""))
        if "style" in attrs:
            self.css(attrs["style"])
        self.in_style |= tag == "style"

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = False
        if tag == "head":
            self.in_head = False

    def handle_data(self, data):
        if self.in_style:
            self.css(data)

    def handle_comment(self, data):
        if data.lstrip().lower().startswith("[if") and "]>" in data:
            # Also check URLs in Outlook conditional markup and VML.
            nested = HTMLReview(preview=self.preview, hosts=self.hosts)
            nested.feed(data.split("]>", 1)[1].split("<![endif]", 1)[0])
            nested.close()
            self.issues.extend(nested.issues)


def scan_catalog(root):
    files = [root / "start.html", *sorted(root.glob("object*.html"))]
    issues = []
    if not all(p.is_file() for p in files) or len(files) < 2:
        return ["catalog source is missing"]
    for file in files:
        review = HTMLReview(preview=True)
        review.feed(file.read_text())
        issues.extend(f"{file.name}: {issue}" for issue in set(review.issues))
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--catalog", action="store_true", help="also review public catalog HTML")
    options = parser.parse_args()
    issues = scan_repository(options.source)
    if options.catalog:
        issues.extend(scan_catalog(options.source))
    if issues:
        raise SystemExit("\n".join(sorted(set(issues))))
    print(f"Source security checks passed for {options.source.absolute().name}")


if __name__ == "__main__":
    main()
