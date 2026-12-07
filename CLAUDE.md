# CLAUDE.md — asrp.research-hub

Thin, runtime-specific bootstrap file. It contains no rules of its own — all of them live once, in
the runtime-neutral file:

- **Rules for maintaining the registry**: [`AGENTS.md`](AGENTS.md) — identical rules apply whether
  this repository is opened by Claude Code, Codex, OpenCode, or a human. Do not fork or duplicate
  them here.
- **Machine-readable project identity and ASRP ecosystem links**: [`.asrp/project.yaml`](.asrp/project.yaml).
- **Machine-readable registry**: [`metadata.yaml`](metadata.yaml).

If a future rule genuinely only makes sense for Claude Code, add it here narrowly — never duplicate
a rule that already exists in `AGENTS.md`.
