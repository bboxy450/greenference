# greenference

How green is AI inference, provider by provider. Live at
**https://greenference.bboxy450.lol**

For each inference provider: where its models run, what powers those data
centres, what it claims, what it publishes, and a grade. Every figure links to
its source. Where nothing was found, the entry says so.

## What is here

| File | What it is |
|---|---|
| `site/data.json` | All the research: findings, providers, per-query figures, grid intensities, sources. |
| `site/index.html` | One page that renders `data.json` as tiers, matrices and charts. No build step, no dependencies. |
| `check.py` | Fails if any fact lacks a source, any source is unused, or (with `--links`) any source URL is dead. |
| `wrangler.jsonc` | Cloudflare deploy of `site/` to the custom domain. |

## Change it

Edit `site/data.json`. It holds the providers (facts, grade, the `m` disclosure
row), `charts`, `advice`, `stats`, `grid` and `sources`. A fact looks like:

```json
{ "t": "Fleet average PUE 1.09 in 2025.", "src": ["g-report"], "ev": "company" }
```

`src` names entries in `sources`. `ev` is `company` (the provider's own
statement), `press` (reporting) or `estimate` (an outside model or dataset).

```sh
python3 check.py --links          # exit 0 = every claim sourced, every link alive
python3 -m http.server -d site    # look at it on http://localhost:8000
npx wrangler deploy               # publish
```

## Grades

Two axes. **Power**: what feeds the machines hour by hour where they stand;
on-site gas scores badly whatever is bought on paper. **Disclosure**: whether a
customer can check. The letter weighs both and is a judgement, not a
measurement. Disagree with one? Open an issue with a source.

## Limits

Desk research from public documents, compiled December 2026. Some figures
reached us through press coverage of a report, not the report itself; those are
tagged `press`. National grid averages do not describe a specific site.

## Credit

Code MIT, data and text CC BY 4.0. See [ATTRIBUTION.md](ATTRIBUTION.md).
Written with Claude, an Anthropic model; Anthropic is graded by the same rubric
as everyone else.
