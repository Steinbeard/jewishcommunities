# Player wiki

**Status:** REWRITTEN 2026-12-25 from the state of the game on that day (Daniel's request: "create a new wiki based on the latest state of the game"). It replaces the 0.2.0 wiki of 2026-11-26, whose 24 guide pages lived in one `articles.json`. Published at https://steinbeard.github.io/jewishcommunities/ by GitHub Actions: every push to `master` that touches the paths in `.github/workflows/kehillah-wiki.yml` rebuilds and redeploys it.

This is the player-facing wiki. Design specifications, implementation notes and test logs stay where they are; each wiki page lists the ones it rests on.

## Layout

| File | What it is |
|---|---|
| `nav.json` | The sections, the order of the pages in each, and short names for the sidebar. |
| `pages/<slug>.html` | One page each. A JSON comment at the top gives `title`, `summary` and `sources`; the rest is the body as an HTML fragment. |
| `wiki.css`, `wiki.js` | The shared look, the search and the table filter. |
| `scripts/kehillah_build_wiki.py` | The builder. It also generates the **Book catalog** from `scripts/kehillah_library_catalog.json` and the **Building reference** from the Quarter's two building files and English text. |

The home page's list of pages is generated from `nav.json` and each page's summary (the `<!--PAGES-->` marker in `pages/index.html`).

## Build and review

```powershell
python scripts/kehillah_build_wiki.py --output C:/Users/Daniel/AppData/Local/Temp/kehillah-wiki
```

Open the generated `index.html`. Python 3.12 and the standard library are enough; no package and no game launch is needed. The builder stops on: a page missing from `nav.json` or the other way round; an `h1`, `id`, `style` or script in a page body; a source that is not a committed file; a missing picture; a broken local link or anchor; a duplicate id. Do not commit the generated output.

## Writing a page

- A page is a guide for a player: what the thing is, where to find it, what to do, what happens. Write to "you", in plain words, with the names the game shows.
- State a rule or leave it out. Give a number only when it helps a player decide and you have read it in the current files.
- No file names, variable names, spec numbers or console commands outside the troubleshooting page.
- End each guide page with **How well tested**: what has been played in the game and what is only built. Take it from ROADMAP.
- `<h2>` makes a section and an entry in the page's contents. Use `<p class="lead">` for the opening and `<p class="note">` for one short aside. Pictures go in `<figure>` with a real `alt` and a caption.
- Pictures: `src="images/<file>"` is copied from `docs/images/`. A page may also use the pictures already published beside the wiki, as `src="gatherings/img/<file>"`, `ruling-test/img/…` or `playtest/img/…`. Only use a picture that shows the game as it is now.
- Keep slugs stable so outside links keep working. A page that is out of date but worth keeping goes under **Archive** with a note at its top, as the Rashi playthrough did.

## Keeping it current

- Change the page in the same commit as a change a player can see.
- When a whole page is reviewed again, set `REVIEWED` in the builder.
- The book and building tables rebuild themselves from the mod's files.
- **What's new** (`pages/whats-new.html`) lists changes since 0.2.0. Start a new list at the next release.

## What the builder does not check

That a page is true. That outside links work. That the site looks right in every browser. A look at the deployed site after a push is a separate step.
