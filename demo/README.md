# This repository, observed by its own engine

`world.cypher` is the physis world model of THIS repository — observed,
folded, and exported by the engine that this repo carries the core of.
Load it and query the repo's own provenance:

```sh
relate query --database world.rl < world.cypher
relate query --database world.rl -c "MATCH (p:FILE) WHERE p.label STARTS WITH 'crates/physis-store' RETURN p.label, p.evidence_seqs, p.seq_first, p.seq_last"
```

Every file is a node carrying the observation seqs that established it —
the engine's claims about its own source are citable, byte for byte.
(Applies at export revision; `stale_by_seqs` labels answers taken after
the world moved.)

Note: the export predates the `why.rs` example and the benchmark — the
world moved, as the manifest says it would.
