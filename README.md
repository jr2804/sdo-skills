# SDO Skills

> Portable agent skills for writing standards contributions and deliverables (ETSI, 3GPP, ITU-T)

<p align="center">
  <a href="#"><img alt="Python 3.13+" src="https://img.shields.io/badge/python-3.13%2B-3776ab?logo=python"></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-green.svg"></a>
</p>

---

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
MCP ([`sdo-skills-mcp`](https://github.com/jr2804/sdo-skills-mcp)) lives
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

Nineteen skills today, down from twenty-three before the consolidation pass.
The target shape and the order of work are in
[the consolidation backlog](docs/skills/backlog.md).

## Tools pull on demand

The skills never assume a tool is installed. Every external tool is fetched
through [mise](https://mise.jdx.dev) on first use, so a fresh checkout needs
nothing but mise (or a package manager) on PATH:

```bash
mise x github:iOfficeAI/OfficeCLI -- officecli view report.docx text
mise x uv -- uv run scripts/add_bookmarks.py --doc report.docx --spec spec.json
```

Helper scripts carry their dependencies as PEP 723 inline metadata, so
`mise x uv -- uv run <script>` installs what it needs. The linter enforces
the convention.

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

[`sdo-skills-mcp`](https://github.com/jr2804/sdo-skills-mcp) serves the same
checkout live over MCP instead - one server per writer profile, nothing copied,
so an update is a `git pull`. Register it in the host's MCP configuration and
point it at this tree:

```bash
uvx --from "git+https://github.com/jr2804/sdo-skills-mcp" sdo-skills-mcp serve --profile 3gpp --root path/to/sdo-skills/skills
```

The `3gpp` and `itut` profiles need this tree alone; `etsi` also needs a root
that provides `etsi-portal-tool` (see the sdo-skills-mcp README).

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

## Routing evals

`evals/routing.json` holds 42 requests with the skill that should answer them.
After a merge, when a description has become broader than the skill behind it,
the evals are what shows it. The linter fails when a case names a skill that
does not exist and warns when a skill of the tree is expected by no case.

## Repository layout

```text
sdo-skills/
  skills/                 # the product: layered skill tree
    common/  etsi/  3gpp/  itut/
  evals/                  # routing cases (prompt -> expected skill)
  src/sdo_skills/         # package metadata; the linter lives in scripts/
  scripts/                # lint_skills.py and friends
  docs/                   # Zensical site, design notes, backlog
  tests/                  # test suite
  .config/mise/           # task definitions
```

## Development

```bash
mise dev              # install dependencies (uv sync)
mise lint:skills      # validate skill structure, frontmatter, references, budget
mise test             # pytest with the 100% coverage gate
mise lint             # ruff
mise sort             # check the structural order of the modules (pyreorder)
mise format           # ruff format, import order, pyreorder
mise format-md        # rumdl
mise all              # everything above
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
