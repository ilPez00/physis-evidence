# Publishing to crates.io — exact steps

The three crates are publish-ready (metadata, versions, README linkage).
Publishing needs the owner's crates.io API token (not stored on this
machine). From the repo root:

```sh
export CARGO_REGISTRY_TOKEN=<token>
cd crates/physis-kernel && cargo publish --allow-dirty
cd ../physis-config && cargo publish --allow-dirty   # kernel must be live first? no: config depends on kernel by path only for the repo; on crates.io it depends on the published kernel
cd ../physis-store && cargo publish --allow-dirty
```

Verified on 2026-12-06 (dry runs, no token):

- ORDER MATTERS: kernel → config → store. `physis-store`'s dry run fails
  with "no matching package named physis-config" until config v1.9.0 is
  LIVE on crates.io — the registry check runs against the real index.
- kernel + config dry-run clean right now.
- `physis-kernel` already exists on crates.io at 1.8.3 (pointing at
  physis-next); this bundle publishes 1.9.0 of the same name — the owner
  owns the name.
- `physis-store` and `physis-config` are unused names; first publish
  claims them.
- After all three are live, the crates.io pages render this repo's README
  (via the `readme` field) — the Gortex comparison ships on the package
  page automatically.
