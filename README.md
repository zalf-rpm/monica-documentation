# MONICA Documentation

This repository hosts the documentation site for MONICA.

You can view the live site here: https://zalf-rpm.github.io/monica-documentation/

MONICA (Model for Nitrogen and Carbon Dynamics in Agro-Ecosystems) is a dynamic, process-based simulation model which describes transport and biochemical turnover of carbon, nitrogen, and water in agro-ecosystems on a daily time step.
**AI agents:** start with the page [MONICA for AI agents](https://zalf-rpm.github.io/monica-documentation/latest/agents/) (source: [`docs/agents.md`](docs/agents.md)), or the index [`llms.txt`](https://zalf-rpm.github.io/monica-documentation/llms.txt) ([llmstxt.org](https://llmstxt.org)), which links a Markdown version of every page. Both are generated with the site (the `llmstxt` plugin in `mkdocs.yml`).

The documentation is built using [MkDocs](https://www.mkdocs.org/) with the [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) theme.

## Getting started (local development)

### Prerequisites
- Python 3.8+
- pip

### Clone the repository
```
git clone https://github.com/zalf-rpm/monica-documentation.git
```

### Install dependencies
```
pip install mkdocs-material mkdocs-llmstxt
```

### Serve locally
Start a local development server with live reload:
```
mkdocs serve
```
Then open the URL printed in the terminal (typically `http://127.0.0.1:8000`).

### Build static site
Generate the static documentation:
```
mkdocs build
```
The static site will be created in the `site/` directory.

### The Developers tab
The tab "Developers" shows documents of the code repository
([zalf-rpm/monica](https://github.com/zalf-rpm/monica), `docs/`): the
architecture, the components, the conventions, ... They are not copied here.
`hooks/developer_docs.py` reads them at build time from a checkout of the
code repository, given by `MONICA_CODE_DIR`, and links into the source code
lead to GitHub. Without `MONICA_CODE_DIR` the site builds without the tab.
Locally:
```
MONICA_CODE_DIR=~/GitHub/monica mkdocs serve
```
In CI the deploy of MONICA 4 checks the code repository out at the ref in
`.github/workflows/ci.yml` (`main-next` until the code repository's switch,
then `main`). Which documents the tab shows: `PAGES` in the hook.

## Versions

The site has a version selector ([mike](https://github.com/jimporter/mike)):

| Branch | Documents | Version on the site |
|---|---|---|
| `master` | MONICA 4 (the Odin version, format 2) | `4.0`, alias `latest` (the default): https://zalf-rpm.github.io/monica-documentation/ |
| `monica-3` | MONICA 3 (the C++ versions up to 3.7.x) | `3.7`: https://zalf-rpm.github.io/monica-documentation/3.7/ |

A push to either branch deploys its version (`.github/workflows/ci.yml`).
To fix something in the MONICA 3 documentation, commit to `monica-3`.

Locally: `mkdocs serve` shows one version; `mike serve` shows the deployed
versions of the local `gh-pages` branch with the selector.

### The switch to MONICA 4 (once)

1. Create `monica-3` from `master` while `master` still has the MONICA 3
   documentation, and add the `extra.version` block of `mkdocs.yml` and the
   workflow of this branch to it (so it deploys as `3.7`). Push it: the
   workflow deploys `/3.7/`.
2. Merge the MONICA 4 documentation (branch `monica-4`) into `master` and
   push: the workflow deploys `/4.0/`, makes it `latest` and the default.
3. `mike set-default` replaces the root `index.html` of `gh-pages` by a
   redirect to `latest`. The other files the old `mkdocs gh-deploy` left at the
   root stay, so old deep links (e.g. `/model_science/...`) keep working and
   show the MONICA 3 pages; remove them later with a commit to `gh-pages` if
   wanted.
