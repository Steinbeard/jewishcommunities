"""Build the player wiki with Python's standard library; no game files are modified.

Usage: python scripts/kehillah_build_wiki.py --output C:/workspace/kehillah-wiki
The output directory must be empty or contain only an earlier wiki build.

Sources (docs/wiki):
  nav.json            the sections and the order of pages in each
  pages/<slug>.html   one page each: a JSON comment (title, summary, sources), then the body
  wiki.css, wiki.js   the shared look and the search
The Book catalog and the Building reference are generated from the mod's own data.
"""
from __future__ import annotations

import argparse
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs/wiki"
REPO = "https://github.com/Steinbeard/jewishcommunities"
REVIEWED = "2026-12-25"
BOOKMARKS = (867, 1066, 1178)
# Static pages published beside the wiki. They are not articles: not in the nav or the search.
# Articles may use their pictures (src="gatherings/img/...").
SIBLINGS = {"playtest": "docs/playtest-report", "study-walkthrough": "docs/study-walkthrough",
            "case-review": "docs/case-review", "ruling-test": "docs/ruling-test",
            "gatherings": "docs/gatherings", "argument-flow": "docs/argument-flow"}
GENERATED = {"books", "buildings"}


def escape(value):
    return html.escape(str(value), quote=True)


class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.text, self.tags = [], [], [], set()

    def handle_starttag(self, tag, attrs):
        self.tags.add(tag)
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        for attr in ("href", "src"):
            if attr in attrs:
                self.links.append(attrs[attr])

    def handle_data(self, data):
        self.text.append(data)


def plain(value):
    doc = Document()
    doc.feed(value)
    return " ".join(" ".join(doc.text).split())


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def source_is_dirty():
    return bool(git("status", "--porcelain", "--", "docs/wiki", "scripts/kehillah_build_wiki.py",
                    "scripts/kehillah_library_catalog.json", "localization/english",
                    "common/domiciles/buildings").strip())


def localization():
    result = {}
    for path in sorted((ROOT / "localization/english").rglob("*.yml")):
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            match = re.match(r'^\s*([\w.]+):\d*\s+"(.*)"\s*(?:#.*)?$', line)
            if match:
                result[match[1]] = match[2]
    return result


def place_name(key):
    """A vanilla title key (c_carcassonne) as a readable name; vanilla text is not in this repository."""
    return re.sub(r"^[cbdke]_", "", key).replace("_", " ").title()


def clean_loc(value, loc, depth=0):
    if depth < 8:
        value = re.sub(r"\$([\w.]+)\$", lambda m: clean_loc(loc[m[1]], loc, depth + 1) if m[1] in loc
                       else place_name(m[1]), value)
    value = re.sub(r"\[[^\]]*\]", "(varies by campaign)", value)
    value = re.sub(r"#[\w;,=:.+-]+\s?|#!|@[\w]+!", "", value)
    return value.replace(r"\n", " ").replace(r'\"', '"').strip()


def load_pages():
    nav = json.loads((SOURCE / "nav.json").read_text(encoding="utf-8-sig"))
    order = [(group["section"], slug) for group in nav for slug in group["pages"]]
    slugs = [slug for _, slug in order]
    if len(slugs) != len(set(slugs)) or any(not re.fullmatch(r"[a-z0-9-]+", s) for s in slugs):
        raise ValueError("Invalid or duplicate page slug in nav.json")
    on_disk = {p.stem for p in (SOURCE / "pages").glob("*.html")}
    if on_disk != set(slugs) - GENERATED:
        raise ValueError(f"nav.json and docs/wiki/pages differ: {sorted(on_disk ^ (set(slugs) - GENERATED))}")
    pages = {}
    for section, slug in order:
        if slug in GENERATED:
            pages[slug] = {"slug": slug, "section": section}
            continue
        text = (SOURCE / "pages" / f"{slug}.html").read_text(encoding="utf-8-sig")
        match = re.match(r"\s*<!--\s*(\{.*?\})\s*-->\s*(.*)\Z", text, re.S)
        if not match:
            raise ValueError(f"{slug}.html must start with a JSON comment: title, summary, sources")
        meta = json.loads(match[1])
        body = match[2].strip()
        doc = Document()
        doc.feed(body)
        if doc.ids or doc.tags & {"h1", "script", "style", "iframe"} or re.search(r"\sstyle=", body):
            raise ValueError(f"{slug}.html: no h1, id, style or script in a page body")
        pages[slug] = {"slug": slug, "section": section, "title": meta["title"], "summary": meta["summary"],
                       "sources": meta["sources"], "body": body, "edit": f"docs/wiki/pages/{slug}.html"}
    return pages


def make_books(loc):
    catalog = json.loads((ROOT / "scripts/kehillah_library_catalog.json").read_text(encoding="utf-8-sig"))
    genres = {"parshanut": "Parshanut", "talmudics": "Talmudics", "hashkafa": "Machshavah", "machshava": "Machshavah"}
    rows, entries = [], []
    for key in catalog["order"]:
        work = catalog["works"][key]
        if key.startswith("work_authored_"):
            continue  # Empty slots for books written during a campaign are not historical books.
        prose = work.get("prose", {})
        title = loc.get("kehillah_lib_name_" + key, "")
        if not title or "[" in title:  # A name the game fills in during play: use the catalog's own.
            title = prose.get("name") or key.removeprefix("work_").replace("_", " ").title()
        title = clean_loc(title, loc)
        about = clean_loc(prose.get("desc", ""), loc)
        genre = genres.get(work.get("genre"), "Unspecified")
        form = str(work.get("form") or "").replace("_", " ").capitalize()
        author = (work.get("credit", "") + " " + work.get("composer", "")).strip() or "Unspecified"
        year = work.get("year")
        year_text = work.get("year_text") or (str(year) if year is not None else "Unspecified")
        starts = ", ".join(str(date) for date in BOOKMARKS if isinstance(year, (int, float)) and year <= date)
        place = clean_loc(work.get("place") or "", loc) or "Unspecified"
        tradition = str(work.get("tradition") or "Unspecified").capitalize()
        cells = [genre, form, author, year_text, work.get("language") or "Unspecified", place, tradition,
                 starts or "Written later"]
        first = f"<td><strong>{escape(title)}</strong>" + (f"<br>{escape(about)}" if about else "") + "</td>"
        rows.append(f'<tr id="{escape(key)}">{first}' + "".join(f"<td>{escape(c)}</td>" for c in cells) + "</tr>")
        entries.append({"title": title, "url": "books.html#" + key,
                        "summary": f"{genre} · {author} · {year_text}",
                        "text": " ".join(map(str, [title, about, *cells]))})
    headers = ["Work", "Discipline", "Kind", "Attribution", "Year", "Language", "Place", "Tradition", "On the shelf by"]
    body = ('<p class="lead">Every historical work in the mod: <strong>' + str(len(rows)) + '</strong> in this build. '
            'The table is generated from the mod’s own catalog each time the wiki is built.</p>'
            '<p>The years are the ones the mod uses, including traditional dates for the oldest works. '
            '“On the shelf by” lists the start dates by which a work has been written. '
            'It does not say that your community owns a copy: see <a href="library.html">the library</a> '
            'for how books are found. Books written during a campaign are not listed here.</p>'
            '<label class="filter-label" for="reference-filter">Filter works</label>'
            '<input id="reference-filter" type="search" placeholder="e.g. Saadia, Aramaic, code, Karaite" aria-controls="reference-table">'
            '<p id="filter-count" role="status"></p><div class="table-scroll"><table id="reference-table"><thead><tr>'
            + ''.join(f'<th scope="col">{h}</th>' for h in headers) + '</tr></thead><tbody>'
            + ''.join(rows) + '</tbody></table></div>')
    page = {"title": "Book catalog", "summary": "Every historical work in the mod, with its kind, author, year, language and tradition.",
            "body": body, "sources": ["scripts/kehillah_library_catalog.json", "localization/english/kehillah_library_panel_l_english.yml"]}
    return page, entries


def make_buildings(loc):
    folder = ROOT / "common/domiciles/buildings"
    paths = sorted(folder.glob("kehillah_*.txt"))
    blocks = []
    for path in paths:
        text = path.read_text(encoding="utf-8-sig")
        starts = [(m[1], m.start()) for m in re.finditer(r"^(kehillah_\w+)\s*=\s*\{", text, re.M)]
        blocks += [(key, text[start:(starts[i + 1][1] if i + 1 < len(starts) else len(text))])
                   for i, (key, start) in enumerate(starts)]
    rows = []
    for key, block in blocks:
        name_key = key + "_domicile_building"
        if name_key not in loc:
            continue  # No name in the game: not something a player sees.
        if re.search(r"kehillah_employment_enabled_trigger\s*=\s*yes\s*\}\s*always\s*=\s*no", block):
            continue  # Kept for old saves only; it can no longer be built.
        name = clean_loc(loc[name_key], loc)
        desc = clean_loc(loc.get(name_key + "_desc", ""), loc)
        rows.append(f'<tr id="{escape(key)}"><td><strong>{escape(name)}</strong></td><td>{escape(desc)}</td></tr>')
    body = ('<p class="lead">The buildings of the Jewish Quarter and their tiers: <strong>' + str(len(rows)) + '</strong> named entries, '
            'with the descriptions the game shows. The table is generated from the mod’s files each time the wiki is built.</p>'
            '<p>The list has every tier of every building and annex. What a building costs and what it asks for are shown in '
            'the game’s own construction tooltips. <a href="quarter.html">The Jewish Quarter</a> explains how the buildings fit together.</p>'
            '<label class="filter-label" for="reference-filter">Filter buildings</label><input id="reference-filter" type="search" '
            'placeholder="e.g. Synagogue, scribe, wall" aria-controls="reference-table"><p id="filter-count" role="status"></p>'
            '<div class="table-scroll"><table id="reference-table"><thead><tr><th scope="col">Building or tier</th>'
            '<th scope="col">Description in the game</th></tr></thead><tbody>' + ''.join(rows) + '</tbody></table></div>')
    return {"title": "Building reference", "summary": "Every building and tier of the Jewish Quarter, with its description in the game.",
            "body": body, "sources": [str(path.relative_to(ROOT)).replace("\\", "/") for path in paths]}


def page_list(pages):
    """The home page's list of every page, grouped by section."""
    parts = []
    for section in dict.fromkeys(p["section"] for p in pages):
        items = [p for p in pages if p["section"] == section and p["slug"] != "index"]
        if not items:
            continue
        parts.append(f'<h2>{escape(section)}</h2><div class="cards">')
        parts.extend(f'<a class="card" href="{p["slug"]}.html"><strong>{escape(p["title"])}</strong>'
                     f'<span>{escape(p["summary"])}</span></a>' for p in items)
        parts.append('</div>')
    return ''.join(parts)


def render(page, pages, sha, dirty):
    nav = []
    for section in dict.fromkeys(p["section"] for p in pages):
        nav.append(f'<h2>{escape(section)}</h2><ul>')
        for item in pages:
            if item["section"] == section:
                current = ' aria-current="page"' if item["slug"] == page["slug"] else ''
                nav.append(f'<li><a href="{item["slug"]}.html"{current}>{escape(item["nav"])}</a></li>')
        nav.append('</ul>')
    body = page["body"].replace("<!--PAGES-->", page_list(pages))
    headings = []

    def heading(match):
        text = plain(match[1])
        anchor = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "section"
        if anchor in [h[0] for h in headings]:
            anchor += "-" + str(len(headings))
        headings.append((anchor, text))
        return f'<h2 id="{anchor}">{match[1]}</h2>'

    body = re.sub(r'<h2>(.*?)</h2>', heading, body)
    toc = ''
    if len(headings) > 1 and page["slug"] != "index":
        toc = ('<nav class="toc" aria-label="On this page"><strong>On this page</strong><ul>'
               + ''.join(f'<li><a href="#{key}">{escape(text)}</a></li>' for key, text in headings) + '</ul></nav>')
    position = pages.index(page)
    pager = []
    if position > 0:
        prev = pages[position - 1]
        pager.append(f'<a rel="prev" href="{prev["slug"]}.html"><small>Previous</small>{escape(prev["nav"])}</a>')
    if position + 1 < len(pages):
        nxt = pages[position + 1]
        pager.append(f'<a rel="next" href="{nxt["slug"]}.html"><small>Next</small>{escape(nxt["nav"])}</a>')
    sources = ''.join(f'<li><a href="{REPO}/blob/{sha}/{escape(path)}">{escape(path)}</a></li>' for path in page["sources"])
    working_note = ' This preview includes uncommitted changes, so the linked files can differ.' if dirty else ''
    edit = (f'<a href="{REPO}/blob/master/{page["edit"]}">Edit this page on GitHub</a>' if page.get("edit")
            else '<span>This page is generated from the mod’s files.</span>')
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(page['title'])} · Jewish Communities</title><meta name="description" content="{escape(page['summary'])}">
<link rel="stylesheet" href="assets/wiki.css"><script src="assets/wiki.js" defer></script></head><body>
<a class="skip" href="#main">Skip to content</a><header class="masthead"><a class="brand" href="index.html">KEHILLAH <span>Jewish Communities Wiki</span></a>
<nav aria-label="External links"><a href="{REPO}">Repository</a><a href="{REPO}/issues">Report a bug</a></nav></header>
<div class="layout"><aside class="sidebar"><details open><summary>Wiki navigation</summary><label for="wiki-search">Search the wiki</label>
<input id="wiki-search" type="search" placeholder="Pages, books…" autocomplete="off" aria-controls="search-results">
<p id="search-status" role="status"></p><div id="search-results"></div><nav aria-label="Wiki pages">{''.join(nav)}</nav></details></aside>
<main id="main"><p class="eyebrow">{escape(page['section'])} · Pre-alpha development wiki</p><h1>{escape(page['title'])}</h1>
<p class="summary">{escape(page['summary'])}</p>{toc}<article>{body}</article>
<nav class="pager" aria-label="Previous and next page">{''.join(pager)}</nav>
<details class="sources"><summary>Sources and verification</summary><p>Reviewed against the game on {REVIEWED}. Built from <a href="{REPO}/commit/{sha}">{sha[:8]}</a>.{working_note} Built does not always mean played: each guide page ends with how well its subject has been tested. <a href="status.html">About this wiki</a>.</p><ul>{sources}</ul></details>
<footer>{edit}<span>Jewish Communities · A Crusader Kings III mod</span></footer></main></div>
<script id="wiki-index" type="application/json">__SEARCH_INDEX__</script></body></html>'''


def validate(output):
    docs = {}
    for path in output.glob("*.html"):
        doc = Document()
        doc.feed(path.read_text(encoding="utf-8"))
        if len(doc.ids) != len(set(doc.ids)):
            raise ValueError(f"Duplicate HTML IDs: {path.name}")
        docs[path.resolve()] = doc
    for path, doc in docs.items():
        for link in doc.links:
            parts = urlsplit(link)
            if parts.scheme or parts.netloc:
                continue
            target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
            if not target.is_relative_to(output.resolve()) or not target.is_file():
                raise ValueError(f"Broken or escaping local link in {path.name}: {link}")
            if parts.fragment and target in docs and unquote(parts.fragment) not in docs[target].ids:
                raise ValueError(f"Broken anchor in {path.name}: {link}")
    return len(docs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    if output == ROOT or ROOT.is_relative_to(output) or output == SOURCE or output.is_relative_to(SOURCE):
        raise ValueError("Choose a separate build directory, not the repository or wiki source.")
    by_slug = load_pages()
    sha = git("rev-parse", "HEAD").strip()
    dirty = source_is_dirty()
    loc = localization()
    book_page, book_entries = make_books(loc)
    by_slug["books"].update(book_page)
    by_slug["buildings"].update(make_buildings(loc))
    pages = list(by_slug.values())
    nav_titles = json.loads((SOURCE / "nav.json").read_text(encoding="utf-8-sig"))
    short = {slug: name for group in nav_titles for slug, name in group.get("short", {}).items()}
    for page in pages:
        page["nav"] = short.get(page["slug"], page["title"])
    # A page's sources are linked on GitHub, so each must be a committed file.
    tracked = set(git("ls-files").splitlines())
    for page in pages:
        for source in page["sources"]:
            if source not in tracked:
                raise ValueError(f"Source of {page['slug']} is not a tracked file: {source}")
    # Never clear arbitrary output paths; refuse unexpected pre-existing contents.
    allowed = {p["slug"] + ".html" for p in pages} | {"assets", "images", ".nojekyll", "build-info.json"} | set(SIBLINGS)
    if output.exists() and any(p.name not in allowed for p in output.iterdir()):
        raise ValueError("Output contains non-wiki files; choose an empty directory")
    output.mkdir(parents=True, exist_ok=True)
    (output / "assets").mkdir(exist_ok=True)
    (output / "images").mkdir(exist_ok=True)
    for name in ("wiki.css", "wiki.js"):
        shutil.copyfile(SOURCE / name, output / "assets" / name)
    # Publish exactly the screenshots the pages use, not the whole docs/images folder.
    images = sorted({m for p in pages for m in re.findall(r'src="images/([A-Za-z0-9._-]+)"', p["body"])})
    for name in images:
        if not (ROOT / "docs/images" / name).is_file():
            raise ValueError(f"Missing wiki image: docs/images/{name}")
        shutil.copyfile(ROOT / "docs/images" / name, output / "images" / name)
    for name, folder in SIBLINGS.items():
        if (ROOT / folder).is_dir():
            shutil.copytree(ROOT / folder, output / name, dirs_exist_ok=True)
    search = [{"title": p["title"], "url": p["slug"] + ".html", "summary": p["summary"], "text": plain(p["body"])}
              for p in pages] + book_entries
    # Inline index keeps search usable from a local file as well as Pages.
    index = json.dumps(search, ensure_ascii=False).replace("<", r"\u003c")
    for page in pages:
        (output / (page["slug"] + ".html")).write_text(
            render(page, pages, sha, dirty).replace("__SEARCH_INDEX__", index), encoding="utf-8")
    (output / ".nojekyll").write_text("", encoding="utf-8")
    info = {"revision": sha, "uncommitted_source": dirty, "editorial_review": REVIEWED, "pages": len(pages),
            "named_works": len(book_entries)}
    (output / "build-info.json").write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8")
    count = validate(output)
    print(json.dumps({**info, "validated_pages": count, "output": str(output)}, indent=2))


if __name__ == "__main__":
    main()
