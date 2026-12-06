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

Notes:
- `physis-kernel` already exists on crates.io at 1.8.3 (pointing at
  physis-next); this bundle publishes 1.9.0 of the same name — the owner
  owns the name.
- `physis-store` and `physis-config` are unused names; first publish
  claims them.
- The kernel's crates.io dependency graph: store depends on kernel +
  config by crates.io version once published (the path deps are
  workspace-only and cargo publish resolves them to the version being
  published).
- Dry-run first: `cargo publish --dry-run --allow-dirty` per crate.
