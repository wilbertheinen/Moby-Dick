# Email Component Library source

`components.yml` is the metadata source for the public generic email catalog.
It points to the canonical HTML files in the repository; do not copy component
markup into this manifest or maintain a second copy in the website repository.

## Scope

- Catalogued items are the 18 numbered generic object families and the
  `start.html` template. A/B implementations are variants of one item.
- `start.html` is both a catalog item and the preview shell. The generator
  replaces `EMAIL_COMPONENT_PREVIEW_SLOT` only in generated preview output.
- Deployteq, `Interactive/`, and `Other/` are intentionally outside this
  catalog.
- Client support remains `not_tested` until a named client/version has actual
  rendering evidence. Browser previews are not email-client test results.
- Accessibility metadata remains `not_audited` until a component has been
  reviewed.

## Metadata

Each entry has a stable `id`, `type`, display name, description, category,
tags, source variants, and fallback notes. `review_defaults` are deliberately
conservative; add dated evidence to an entry when a real review or client test
is completed.

The MIT license in this directory applies only to source paths listed in this
manifest. Third-party hosted assets remain subject to their own terms.
