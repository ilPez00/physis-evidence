# MCP directory listings — draft text (2026-12-07)

For mcp.so / glama.ai / Smithery / PulseMCP. The artifact is the
GitHub release binary (not a crates/npm package yet):

Install (Linux x86_64):
  curl -L https://github.com/ilPez00/physis-evidence/releases/download/v1.10.0-mcp/physis-context-mcp-1.10.0-linux-x86_64.tar.gz | tar xz
  ./physis-context --help

Name: Physis Context MCP
One-liner: Local Rust codebase context for coding agents — focused
source, observed callers and dependencies, and inspectable
change-impact evidence. Abstains when the evidence cannot answer.

What makes it different (directory "why" field):
- Deterministic ingest: the context comes from an observed world model,
  not from an LLM's reading of your code — every fact carries the
  observation seqs that established it.
- Measured abstention: five questions about subsystems that do not
  exist all get "nothing in this world's evidence names these terms"
  (negative controls, published).
- Pre-registered evaluation: the scoreboard
  (ilpez00.github.io/physis-evidence) was scored mechanically against
  ground truth committed before any run — failures included.

License note for directories: binary is commercial-licensed (see
LICENSING.md in the archive); the engine is Apache-2.0.
