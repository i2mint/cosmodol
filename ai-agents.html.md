# For AI agents

`cosmodol` ships artifacts for coding agents alongside its code. This page lists
them, says where each lives in the repository, and points at the
machine-readable copies of this documentation.

## Skills

Skills are folders holding a `SKILL.md` (the [Agent Skills](https://agentskills.io) format): a description that tells an agent when to use it and a body with the procedure. Install one into your agent with `gh skill` (any host: `--agent claude-code`, `copilot`, `cursor`, `codex`, `gemini`), or use the copy bundled in the wheel.

### `cosmodol`

Use when developing, reviewing, or extending the cosmodol package (Azure Cosmos DB NoSQL/Core API as dol Mapping interfaces). Triggers on edits under i/cosmodol/, on imports of `cosmodol`, when adding new Cosmos store variants, codecs, or credential paths, when reasoning about partition keys / RU costs / consistency levels, when writing tests against the Cosmos DB emulator, and when answering “how do I use Cosmos DB from Python the dol way”.

Source: [`.claude/skills/cosmodol`](https://github.com/i2mint/cosmodol/tree/HEAD/.claude/skills/cosmodol).

## Machine-readable documentation

This site publishes the same documentation in forms that fit an agent’s context window:

- [`llms.txt`](https://i2mint.github.io/cosmodol/llms.txt): an index of every page with a one-line description ([llms.txt](https://llmstxt.org) format)
- [`cosmodol.md`](https://i2mint.github.io/cosmodol/cosmodol.md): the whole documentation as one Markdown file
- `<page>.html.md`: a rendered Markdown twin of every page, advertised from each page’s `<head>` with `<link rel="alternate" type="text/markdown">`
- [`objects.inv`](https://i2mint.github.io/cosmodol/objects.inv): the Sphinx inventory: a symbol-to-URL index (`sphobjinv convert plain objects.inv -`)
