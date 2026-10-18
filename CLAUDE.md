# chess-improvement-lab

A personal chess training toolkit for one chess.com account (`joshuadardashti`, goal 1600 rapid). Python scripts sync the games, review them with Stockfish, mine the blunders, and `tools/build_page.py` compiles everything into one offline HTML file, `chess.html`, that drills the positions the data says are being lost. The repo is public, GPL-3.0 (the page embeds GPL components), and there is no server.

## Commands (repo root)

Needs Python 3.12+ and `python -m pip install python-chess zstandard`. On this machine the default `python` (3.13) did not have `chess` installed, so install first. `fetch_games.py` and `analyze.py` are stdlib only.

```sh
python tools/fetch_games.py             # sync chess.com games to data/games/ (incremental; network)
python tools/analyze.py                 # reports/analysis.md + data/summary.json
python tools/engine_review.py           # needs Stockfish, see gotchas; args: [username] [since] [d16|seconds]
python tools/puzzles.py profile         # reports/puzzles.md; also: fetch, drill, export
python tools/explorer.py                # reports/openings.md
python tools/build_page.py              # rewrites chess.html from all of the above
```

That is the monthly order; each step reads what the previous one wrote. The page's JavaScript only needs a rebuild when `tools/webapp/src` changes:

```sh
cd tools/webapp && npm install
npx esbuild src/app.js --bundle --format=iife --minify --target=es2022 --outfile=../vendor/bundle.js
```

There are no tests, no linter config and no CI.

## Layout

- `chess.html`: the generated 2.4 MB page. `index.html` only redirects to it.
- `tools/*.py`: the pipeline. `build_page.py` (about 49 KB) holds the page template and the data joins.
- `tools/webapp/src/`: the page's JS source (`app.js`, `train.js`, `stats.js`, `study.js`, `games.js`, `board.js`, `charts.js`, `engine.js`, `style.css`).
- `tools/vendor/bundle.js` and `bundle.css`: esbuild output that `build_page.py` inlines. Tracked.
- `data/`: pipeline JSON, monthly `games/`, and `imported/` (ECO tables, Lichess studies, the Stockfish 10 asm.js the page runs).
- `reports/`: generated markdown. `docs/`: research, plan, and the page design record `docs/specs/2026-08-09-learning-page-design.md`.

## Gotchas

- `chess.html`, `tools/vendor/*`, `data/*.json` and `reports/*.md` are generated. Change the generator (`build_page.py` or `tools/webapp/src`), rebuild, and commit the regenerated output with it.
- The esbuild command also writes `bundle.css`, because `app.js` imports CSS. Do not skip that file when committing.
- `engine_review.py` expects `tools/stockfish/stockfish-windows-x86-64-avx2.exe`. That folder is gitignored and absent from this checkout. Depth below 16 inflates accuracy by about 10 points.
- The username is hardcoded in `build_page.py`. The other scripts default to it and take a username as the first argument, so a different account needs both.
- `puzzles.py fetch` streams a 304 MB Lichess file and deliberately never writes it to disk.
- The page makes no network calls and stores state only in the browser. Keep it that way; it is meant to open from disk.
- Deploy: GitHub Pages serves `main` at the repo root (`https://jdardash.github.io/chess-improvement-lab/`), so a push to `main` publishes everything in the tree, including `data/` and `reports/`.
- Gitignored and fetched by hand: `tools/stockfish/`, `*.epub`, `tools/webapp/node_modules/`.
