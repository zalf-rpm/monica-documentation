"""The "Developers" tab: documents from the MONICA code repository, not copied.

At build time this hook reads a few Markdown files from a checkout of the code
repository (zalf-rpm/monica) and adds them as pages under "Developers". The
files stay in the code repository; the site shows the version of the checkout.

    MONICA_CODE_DIR   the checkout (CI: actions/checkout of zalf-rpm/monica);
                      unset or missing: no Developers tab, the rest builds as
                      before
    MONICA_CODE_REF   the branch or tag of the checkout, for the links to
                      GitHub (default: main-next)

Locally:

    MONICA_CODE_DIR=~/GitHub/monica_odin mkdocs serve

The links in the pages are rewritten: to another page of the tab - to that
page; to anything else in the code repository (source files, other docs) - to
GitHub at MONICA_CODE_REF. Anchors use GitHub's heading ids in the code
repository and MkDocs' here; they are translated.

The pages are rendered by Python-Markdown, not GitHub: a nested list needs 4
spaces of indentation there (GitHub accepts 2). The included documents have
no nested lists; a new one should indent them by 4.
"""

import logging
import os
import posixpath
import re

from markdown.extensions.toc import slugify as toc_slugify
from mkdocs.structure.files import File

log = logging.getLogger("mkdocs.hooks.developer_docs")

REPO = "https://github.com/zalf-rpm/monica"
DEST = "developers"

# (nav title, path in the code repository); the order is the nav's
PAGES = [
    ("Architecture", "docs/architecture.md"),
    ("The components", "docs/components.md"),
    ("Process slots", "docs/process-slots.md"),
    ("Mass balances", "docs/mass-balances.md"),
    ("Coding conventions", "docs/CONVENTIONS.md"),
    ("Module plugins", "docs/module-plugins.md"),
    ("Crop2ML modules", "docs/crop2ml-modules.md"),
]

OVERVIEW = """# For developers

These pages describe how MONICA 4's code is built: its packages and
components, how they exchange values, and the rules the code follows. They
are written for people who read or change the code; for running MONICA, see
the User Guide.

The pages are the documents of the code repository
([zalf-rpm/monica]({repo}/tree/{ref}/docs), `{ref}`), shown here as they are
there. Links into the source code lead to GitHub.

{pages}
"""

_state = {"dir": None, "ref": None}


def _code_dir():
    d = os.environ.get("MONICA_CODE_DIR")
    if not d:
        return None
    d = os.path.expanduser(d)
    missing = [p for _, p in PAGES if not os.path.isfile(os.path.join(d, p))]
    if missing:
        log.warning("MONICA_CODE_DIR=%s lacks %s: no Developers tab", d, ", ".join(missing))
        return None
    return d


def on_config(config):
    d = _code_dir()
    _state["dir"] = d
    if d is None:
        if not os.environ.get("MONICA_CODE_DIR"):
            log.info("MONICA_CODE_DIR not set: no Developers tab")
        return config
    _state["ref"] = os.environ.get("MONICA_CODE_REF", "main-next")
    nav = [{"Overview": f"{DEST}/index.md"}]
    nav += [{title: f"{DEST}/{posixpath.basename(p)}"} for title, p in PAGES]
    entries = [e for e in (config["nav"] or []) if not (isinstance(e, dict) and "Developers" in e)]
    config["nav"] = entries + [{"Developers": nav}]
    return config


# -- headings and their ids ----------------------------------------------------

FENCE = re.compile(r"^(\s*)(```+|~~~+)")


def _outside_fences(lines):
    """Yields (index, line, in_fence) - True for fence lines and their content."""
    fence = None
    for i, line in enumerate(lines):
        m = FENCE.match(line)
        if fence is None and m:
            fence = m.group(2)[0] * len(m.group(2))
            yield i, line, True
        elif fence is not None:
            if line.strip().startswith(fence):
                fence = None
            yield i, line, True
        else:
            yield i, line, False


def _heading_text(raw):
    t = re.sub(r"\s+#+\s*$", "", raw.strip())
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t)  # links -> their text
    t = t.replace("`", "")
    t = re.sub(r"<[^>]+>", "", t)
    return t


def _github_slug(text):
    s = text.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def _anchor_map(text):
    """GitHub's heading id -> MkDocs' (toc) id, for one document."""
    gh_seen, mk_seen, out = {}, set(), {}
    for _, line, in_fence in _outside_fences(text.splitlines()):
        if in_fence:
            continue
        m = re.match(r"^#{1,6}\s+(.*)", line)
        if not m:
            continue
        t = _heading_text(m.group(1))
        gh = _github_slug(t)
        n = gh_seen.get(gh, 0)
        gh_seen[gh] = n + 1
        gh_id = gh if n == 0 else f"{gh}-{n}"
        mk = toc_slugify(t, "-")
        mk_id, k = mk, 0
        while mk_id in mk_seen or not mk_id:
            k += 1
            mk_id = f"{mk}_{k}"
        mk_seen.add(mk_id)
        out[gh_id] = mk_id
    return out


# -- the links ---------------------------------------------------------------

LINK = re.compile(r"(!?\[(?:[^\[\]]|\[[^\]]*\])*\]\()([^)\s]+)((?:\s+\"[^\"]*\")?\))")
REFDEF = re.compile(r"^(\s*\[[^\]]+\]:\s*)(\S+)(.*)$")


def _rewrite_url(url, src, included, anchors):
    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", url) or url.startswith("//"):
        return url
    path, _, anchor = url.partition("#")
    if not path:  # an anchor on the same page
        return "#" + anchors[src].get(anchor, anchor) if anchor else url
    target = posixpath.normpath(posixpath.join(posixpath.dirname(src), path))
    if target in included:
        new = posixpath.basename(target)
        if anchor:
            new += "#" + anchors[target].get(anchor, anchor)
        return new
    if target.startswith(".."):
        log.warning("%s: link %s leaves the repository", src, url)
        return url
    kind = "tree" if os.path.isdir(os.path.join(_state["dir"], target)) else "blob"
    new = f"{REPO}/{kind}/{_state['ref']}/{target}"
    return new + ("#" + anchor if anchor else "")


def _rewrite(text, src, included, anchors):
    lines = text.splitlines()
    for i, line, in_fence in _outside_fences(lines):
        if in_fence:
            continue
        m = REFDEF.match(line)
        if m:
            lines[i] = m.group(1) + _rewrite_url(m.group(2), src, included, anchors) + m.group(3)
            continue
        # links, but not those that start inside inline code (`[x](y)`)
        code = [m.span() for m in re.finditer(r"`+[^`]*`+", line)]

        def sub(m):
            if any(a <= m.start() < b for a, b in code):
                return m.group(0)
            return m.group(1) + _rewrite_url(m.group(2), src, included, anchors) + m.group(3)

        lines[i] = LINK.sub(sub, line)
    return "\n".join(lines) + "\n"


def on_files(files, config):
    d = _state["dir"]
    if d is None:
        return files
    texts = {}
    for _, p in PAGES:
        with open(os.path.join(d, p), encoding="utf-8") as f:
            texts[p] = f.read()
    included = set(texts)
    anchors = {p: _anchor_map(t) for p, t in texts.items()}
    ref = _state["ref"]
    pages = "\n".join(f"- [{title}]({posixpath.basename(p)})" for title, p in PAGES)
    files.append(File.generated(config, f"{DEST}/index.md",
                                content=OVERVIEW.format(repo=REPO, ref=ref, pages=pages)))
    for _, p in PAGES:
        content = _rewrite(texts[p], p, included, anchors)
        files.append(File.generated(config, f"{DEST}/{posixpath.basename(p)}", content=content))
    return files

