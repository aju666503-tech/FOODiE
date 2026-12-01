# FOODiE v10.1 — Terms consent and embedded policy fix

- Updated registration consent rows to a compact checkbox-and-linked-document layout inspired by the supplied reference.
- The Create Account / Continue button stays disabled until both policy documents have been reviewed and both acknowledgement checkboxes are selected.
- Fixed the embedded policy reader refusing to connect: same-origin policy pages are now permitted by `X-Frame-Options: SAMEORIGIN` and CSP `frame-ancestors 'self'`. Other origins remain blocked.
- Kept the existing server-side requirement that both policies must be reviewed and acknowledged.

Validation: Python compilation passed; all 30 existing automated tests passed. Browser testing was not performed in this environment.
