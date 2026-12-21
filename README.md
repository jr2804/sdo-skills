# SDO Skills

<p align="center">
  <img src="https://raw.githubusercontent.com/jr2804/sdo-skills/main/assets/readme/banner.png" alt="sdo-skills — portable agent skills for standards contributions and deliverables" width="100%">
</p>

> Portable agent skills for writing standards contributions and deliverables (ETSI, 3GPP, ITU-T)

<p align="center">
  <a href="#"><img alt="Python 3.13+" src="https://img.shields.io/badge/python-3.13%2B-3776ab?logo=python"></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-green.svg"></a>
</p>

---

## Quick start

Install the skills into a project, or serve a checkout live over MCP:

```bash
# Install into the current project; pick the layers and skills when prompted.
npx skills add jr2804/sdo-skills

# Or serve the ready-made 3GPP skillset over MCP from a checkout.
git clone https://github.com/jr2804/sdo-skills && cd sdo-skills
uvx --from "git+https://github.com/jr2804/skillsets-mcp" skillsets-mcp sync --config skillsets
uvx --from "git+https://github.com/jr2804/skillsets-mcp" skillsets-mcp serve --config skillsets --skillset 3gpp
```

Both paths read the same tree; the sections below explain what it holds and how
to select the layers a project needs.

## Contents

- [Quick start](#quick-start)
- [What this is](#what-this-is)
- [Layers](#layers)
- [Skills](#skills)
- [Tools pull on demand](#tools-pull-on-demand)
- [Using the skills](#using-the-skills)
- [Scope and limitations](#scope-and-limitations)
- [Routing evals](#routing-evals)
- [Repository layout](#repository-layout)
- [Development](#development)
- [Contributing](#contributing)
- [License](#license)

## What this is

Agent skills that carry the domain knowledge for standards work: which committee
decides what, how a contribution is numbered and submitted, what a deliverable
clause must look like, and how a Word file is edited without destroying its
numbering. The skills follow the Agent Skills convention (`SKILL.md` plus
`references/`, `assets/`, `scripts/`), so they work in OpenCode and in any other
host that reads that layout.

This repository is the **source of truth for skill text**: a regular skills
repository with no installer of its own. Tooling that talks to portals
(`etsi-portal-tool`), generates documents (`officecli`) or serves this tree over
MCP ([`skillsets-mcp`](https://github.com/jr2804/skillsets-mcp)) lives
elsewhere and is consumed as a dependency.

## Layers

| Layer    | Directory | Holds                                                                     |
| -------- | --------- | ------------------------------------------------------------------------- |
| Common   | `skills/common/` | rules valid for every SDO: writing, DOCX editing, drafting, IPR, setup |
| ETSI     | `skills/etsi/`   | ETSI governance, directives, procedures, portal and spec tooling |
| 3GPP     | `skills/3gpp/`   | working groups, releases, TDocs, change requests, portal authentication |
| ITU-T    | `skills/itut/`   | working methods, recommendations, contributions |

Dependencies point up: an `etsi-*` skill may name `sdo-*`, never the other way
round. A consumer selects layers by listing directories, so an ETSI-only project
never loads 3GPP or ITU-T skills.

## Skills

| Layer    | Skills |
| -------- | ------ |
| Common   | `sdo-writing`, `sdo-docx`, `sdo-drafting`, `sdo-ipr`, `sdo-project-setup` |
| ETSI     | `etsi-governance`, `etsi-directives`, `etsi-procedures`, `etsi-tools` |
| 3GPP     | `3gpp-basics`, `3gpp-meetings`, `3gpp-working-groups`, `3gpp-releases`, `3gpp-specifications`, `3gpp-tdocs`, `3gpp-change-request`, `3gpp-portal-authentication` |
| ITU-T    | `itut-reference`, `itut-contributions` |

Nineteen skills today. Open work is tracked as beads issues (`bd list`).

## Tools pull on demand

The skills never assume a tool is installed. Every external tool is fetched
through [mise](https://mise.jdx.dev) on first use, so a fresh checkout needs
nothing but mise (or a package manager) on PATH:

```bash
mise x github:iOfficeAI/OfficeCLI -- officecli view report.docx text
mise x uv -- uv run skills/common/sdo-docx/scripts/add_bookmarks.py \
  --doc report.docx --spec spec.json
```

Helper scripts carry their dependencies as PEP 723 inline metadata, so
`mise x uv -- uv run <script>` installs what it needs.

## Using the skills

The tree is a plain skills catalog, `skills/<layer>/<skill>/SKILL.md`, so any
installer that follows the Agent Skills convention can read it. For example
[`npx skills`](https://github.com/vercel-labs/skills) discovers the layout
without extra flags:

```bash
npx skills add jr2804/sdo-skills
```

That links (or, with `--copy`, copies) the selected skills into the agent's
skills directory; choose the skills of the layers a project needs.

[`skillsets-mcp`](https://github.com/jr2804/skillsets-mcp) serves the same
checkout live over MCP instead — one server per skillset, nothing copied, so an
update is a `git pull`. It reads configuration files that declare named
skillsets with their own `sources` and the other skillsets they `include`
(discovered like mise, or passed with `--config`):

```toml
[skillsets.common]
sources = ["gh:jr2804/sdo-skills/skills/common"]

[skillsets.3gpp]
title = "3GPP Writer"
description = "The 3GPP standards-writing skills."
include = ["common"]
sources = ["gh:jr2804/sdo-skills/skills/3gpp"]
```

Ready-made configurations for the writer skillsets live in
[`skillsets/`](skillsets): `common.toml` defines the shared base,
`etsi-tools.toml` the optional portal tool, and `etsi.toml`, `3gpp.toml` and
`itut.toml` each declare a writer skillset that includes them. Pass the whole
directory so the merge sees all of them, and name the skillset — `serve` refuses
to guess when more than one is declared. The files use the `gh:` backend prefix
to reference `jr2804/sdo-skills`, so they work from any directory after one
`sync`.

```bash
uvx --from "git+https://github.com/jr2804/skillsets-mcp" skillsets-mcp sync --config skillsets
uvx --from "git+https://github.com/jr2804/skillsets-mcp" skillsets-mcp serve --config skillsets --skillset 3gpp
```

`--skillset` is optional only when the configuration declares one skillset;
with several, name one on every command. Being explicit costs nothing and keeps
working when the directory later gains another skillset.

`sync` fetches the git sources into a cache and records the resolved commit;
`serve` reads that cache and never fetches. The `3gpp` and `itut` skillsets need
this tree alone; `etsi` also includes `etsi-tools`, whose ETSI-internal source is
marked `optional = true` and skipped when unavailable.

Point an OpenCode project at the layers it needs instead, when the checkout is
already there:

```jsonc
{
  "skills": {
    "sources": [
      "path/to/sdo-skills/skills/common",
      "path/to/sdo-skills/skills/etsi"
    ]
  }
}
```

Paths are listed, not submoduled, so the same checkout serves an ETSI, a 3GPP and
an ITU-T project without duplication.

## Scope and limitations

- **Skill text only.** Nothing here executes: hosts load `SKILL.md` and follow
  it, so the repository ships instructions, not a runtime.
- **No document engine.** DOCX work relies on `officecli` and the bundled helper
  scripts, pulled on demand; the skills describe the operations, they do not
  perform them.
- **Routing evals check descriptions, not answers.** `evals/routing.json` says
  which skill should answer a request; it does not grade the output.
- **Processes change.** Each skill cites the directive, guide or Recommendation
  it was written against; re-check the current edition before relying on a
  clause.

## Routing evals

`evals/routing.json` holds 49 requests with the skill that should answer them.
After a merge, when a description has become broader than the skill behind it,
the evals are what shows it. The linter fails when a case names a skill that
does not exist and warns when a skill of the tree is expected by no case.

## Repository layout

```text
sdo-skills/
  skills/                 # the product: layered skill tree
    common/  etsi/  3gpp/  itut/
  skillsets/             # one file per skillset: common, etsi, etsi-tools, 3gpp, itut
  evals/                  # routing cases (prompt -> expected skill)
  src/sdo_skills/         # package metadata; the linter lives in scripts/
  scripts/                # lint_skills.py and friends
  docs/                   # Zensical site, design notes
  tests/                  # test suite
  .config/mise/           # task definitions
```

## Development

```bash
mise install          # install the pinned tool versions (ruff, ty, rumdl, pyreorder, ...)
mise dev              # sync dev dependencies into .venv
mise lint:skills      # validate skill structure, frontmatter, references, budget
mise test             # pytest with the 100% coverage gate
mise lint             # ruff
mise typecheck        # ty
mise sort             # check the structural order of the modules (pyreorder)
mise format           # ruff format, import order, pyreorder
mise format-md        # rumdl
mise all              # full gate: test, lint, skills, format, docs
mise docs             # build the documentation site
```

`mise lint:skills` is the gate for content changes: missing `SKILL.md`, missing
`name`/`description`, invalid directory names, broken `references/` paths,
unknown skill IDs and bare tool invocations fail; oversized bodies and
`@skill` mentions warn.

## Contributing

Read `skills/AGENTS.md` before editing the tree - it holds the skill anatomy, the
layer contract and the size budget. Changes to the package follow the usual
`mise all` cycle; see [CONTRIBUTING](docs/contributing.md).

## License

MIT - see [LICENSE](LICENSE) for details.

---

Generated from [copier-uv-plus](https://codeberg.org/jr2804/copier-uv-plus).
