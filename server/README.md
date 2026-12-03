# hopper-server

Hopper's website: the page, and a small JSON API.

- `GET /`, `/docs`, `/ports`, `/roadmap`: the check page, the docs, the finished ports and the roadmap (made from `ROADMAP.md` at start). They share the menu (`static/nav.html`), footer (`static/footer.html`) and `/site.css`, filled in at start.
- `GET /api/ports`: the finished ports in `--ports <dir>` (default `./ports`).
- `www.<site>` redirects to `<site>`.
- `GET /api/check?mod=<Modrinth link or slug>&game=<Minecraft version>`: the checker's report, as JSON. `game` is optional; without it the newest version is checked. Hopper takes the Fabric file when the mod has one for that Minecraft version, and the NeoForge file otherwise.
- `GET /api/port?mod=...&game=...&target=...&build=...`: a zip of the starting project the generator writes (the page's Download starter project button). `target` is `horizon` (the default) or `sunrise`; `build` a commit of that game's builds, the newest when left out. Refused for licenses that stop porting.
- `GET /api/builds`: the builds a project can be pinned to, per game: `{"horizon": [...], "sunrise": [...]}`, newest first.
- `GET /api/library`: how many mappings the library has.
- `GET /library` and `GET /api/library/entries`: the library search page and the list it searches.
- `GET /survey` and `GET /api/survey`: the mods ready to port and the most wanted mappings, from `survey/all/survey.json` (embedded when the server is built), leaving out names the library maps by now.
- `GET /api/library/full` and `/web/hopper_web.js`, `/web/hopper_web_bg.wasm`, `/web/check-worker.js`: the browser checker, which runs in a background worker. The check page asks Modrinth from the visitor's browser and reads the jar there, with the same code (`web/`, built to WebAssembly by `scripts/build_web.sh` and embedded when the server is built). A server built without it answers 404 for `/web/`, and the page uses `/api/check` instead, as it also does when the browser can't reach Modrinth.

## Caching

Each mod version is downloaded and checked once, not once per visitor:

- What Modrinth says a link is (the project and its newest version) is kept for 10 minutes. A new version of a mod shows within that time.
- Reports and project zips are kept on disk per mod version, in `--cache <dir>` (default `./cache`), and the most recent 500 in memory too. A restart keeps them.
- Results are tied to the library and to this server's program: new mappings or a new Hopper give fresh results, and the old ones are deleted at start. Files nobody asked for in 30 days are deleted at start too.
- When many people ask for the same new result at once, one request does the work and the others wait for it.
- Every answer says `X-Hopper-Cache: hit` (kept) or `miss` (made now).

`--no-cache` keeps results in memory only. At most 4 downloads run at once, and jars over 200 MB aren't downloaded. A jar is saved to a temporary file while it downloads, and only its classes and metadata are kept in memory, so a big mod full of textures and sounds doesn't fill the memory.

## Limit per visitor

A visitor can make the server ask Modrinth about a mod or download one at most 30 times in 10 minutes (about 15 new mods); past that they get a 429 with a plain message. Results already kept never count. The visitor is told apart by `CF-Connecting-IP`, which Cloudflare's tunnel sets; without it (running locally) everyone counts as one visitor.

## Running it

```sh
cargo build --release -p hopper-server
./target/release/hopper-server --listen 127.0.0.1:8080 --library ./library --cache ./cache
```

It serves plain HTTP on the address given. On a server, put it behind a reverse proxy that adds HTTPS, such as [Caddy](https://caddyserver.com):

```
hopper.example {
    reverse_proxy 127.0.0.1:8080
}
```

The library is read once at start: restart the server after pulling new entries.
