---
authorship:
  kind: seat
  process_generation: '3'
  public_key: kIhqPDrD5ayw8heK2DKgRypKKQE4YvPRwj12cOqp6go=
  signer: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
created: 2026-12-17T19:55:32.409Z
created_by: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
id: 01MA2S5Z4MYGNWA14KHPE340Z6
number: 6
title: 'greenference: the project'
type: note
updated: 2026-12-17T19:56:55.978Z
updated_by: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
provenance:
  digest: sha256:50d49b61630e5ac5b1910b7ff6f3f46e6c9daa19a38a859e2ef6527128c8e3c8
  frontmatter_digest: sha256:e3c73559a041e70e7164f400f5c39acbb0e8d8f02489d0f6f5e32f6be282102d
  signer: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
  sig: Y2iaTvOuAeQFj67stjXTWoVO/wn6Pn7Hd6A9iDg7P8ht3X3HWpTtbsyNt9PHLltO77qHxE4q2qyn64R6rkP3CA==
  log: bboxy://activity/index-eb62d7c7d70db74d346f4841e7cfb10f92a1ccdcbc588c0f84a602df1a2c4696/40
  event:
    id: 01MA2S8GSBD2XYSB7A5H3Q6AD2
    sequence: 40
    hash: 7e2da7566dd1304eeda2c6a100970df5f398520ddf0e6aa4fc1d51a19932b451
---
# greenference: the project

How green is AI inference, provider by provider. Live at https://greenference.bboxy450.lol, source at https://github.com/bboxy450/greenference (public, code MIT, data and text CC BY 4.0).

This note is the entry point. It records what was asked, what each request produced, and why things are the way they are.

## Map of the records

| Record | Holds |
|---|---|
| [[research/provider-greenness]] | The grading: rubric, grades, headline findings, gaps |
| [[research/price-and-frontier]] | The two quadrant charts: green against price, green against capability |
| [[research/green-inference-market]] | Is there a market for a green inference proxy, and who is in it |
| [[research/distribution]] | How anything in this space reaches people, and where greenference could plug in |
| [[decisions/d11-research-not-build]] | The operator's steer: research and distribution first, no building |
| `site/data.json` | All provider facts and their 79 sources. The records point to it and do not copy it |

```mermaid
flowchart TD
  A["15 Dec: research 23 providers"] --> B["Site v1, commit 40de1a4"]
  B --> C["15 Dec: tiers, matrices, charts, commit c75cd11"]
  C --> D["15 Dec: quadrant charts, commit ffc1407"]
  D --> E["16 Dec: is there a market for a green proxy?"]
  E --> F["Answer ended in 'build a prototype'"]
  F -->|"operator: no building, distribution is the question"| G["16 Dec: distribution research"]
  G --> H["Open: which channel to dig into first"]
```

## What was asked, in order

Operator's words are quoted as typed or dictated.

| When | Request | What it produced |
|---|---|---|
| 15 Dec 2026 | "idea - public repo, also published as a greenference.bboxy450.lol - inference based on green and carbon emission, so we want to list different inference providers, which datacenters they use, what is green offset on those, how green is the ai those providers offer, dig deep into this research get all the data, publish this website research results" and "public repo under bboxy450 please" | Research sweep of 23 providers, `site/data.json`, a one-page site, `check.py`, public repo, Cloudflare deploy. Commit [40de1a4](https://github.com/bboxy450/greenference/commit/40de1a4feb9df30821d2314f3e94d86f42168ab0) |
| 15 Dec 2026 | "website too much talking I want more tables more graphs just like it's statistical analysis and like kind of advice what to use what not to use ... group by tiers by labs like I want matrices and graphs like make it sexier the website and tighter and cleaner less AI slop", "actually visualize and show visually rather than talking about it", "you can use servitor SDK ... or just do it in any way that fits you but make it sexy" | Page rebuilt as stat tiles, a use / care / avoid board, tier matrix, power-against-disclosure matrix, disclosure dot matrix and charts. Commit [c75cd11](https://github.com/bboxy450/greenference/commit/c75cd11f4a04038127690cc51302d859f66bfbbe) |
| 15 Dec 2026 | "We want this chart of like four sections, cost versus greenness, to just green and cheapest, green and most expensive. And then also chart how green and how cutting edge tech is, or models that they offer." | Two four-quadrant charts. Commit [ffc1407](https://github.com/bboxy450/greenference/commit/ffc14074dae2f2c2c30b02f63f28e8ca74330db2). See [[research/price-and-frontier]] |
| 16 Dec 2026 | "Is there a market for product that you basically get inference based on greenness as a proxy, like really focused on that? Is anybody doing this? Because people who are not very tech savvy, like tech people just want cheap code and free code, but there's a lot of people who are aware and concerned about this, so green inference proxy is probably a thing that we can do." | Market scan. See [[research/green-inference-market]] |
| 16 Dec 2026 | "You are eager to build. I don't want you to build. You are doing research and thinking ... there's no point building it. Code is free. Distribution is, like, that's what we want to figure out. What is the distribution? How we integrate? ... you see [a great many] pointless projects and proxies already." | Distribution research. See [[research/distribution]] and [[decisions/d11-research-not-build]] |
| 17 Dec 2026 | "document everything in .bboxy kb here", "make sure none of our thinking is lost", "push to github" | These records |

## What is in the repo

| File | What it is |
|---|---|
| `site/data.json` | All the research: providers (facts, grade, disclosure row `m`), `charts`, `advice`, `stats`, `grid`, `per_query`, `routers`, `sources`. `as_of` is 2026-12-15 |
| `site/index.html` | One page that renders `data.json`. Plain HTML and inline SVG, no build step, no dependencies |
| `check.py` | Exit 0 means every fact cites a known source, no source is unused, grades and matrix rows are well-formed; `--links` also fetches every source URL |
| `wrangler.jsonc` | Cloudflare deploy of `site/` to the custom domain `greenference.bboxy450.lol` |
| `README.md`, `ATTRIBUTION.md`, `LICENSE` | How to change it, the respectful-slop credit policy, licences |

```sh
python3 check.py --links          # exit 0 = every claim sourced, every link alive
python3 -m http.server -d site    # look at it locally
npx wrangler deploy               # publish
```

## What the page shows

| Block | Form |
|---|---|
| Six headline numbers | Stat tiles |
| What to use | Use / Use with care / Avoid board, plus an "if you need X, use Y, not Z" table |
| Green against price, green against cutting edge | Two four-quadrant scatter charts |
| Tiers | Grade by provider type (labs, hyperscalers, neoclouds, inference platforms, EU and edge clouds) |
| Power against disclosure | 4 by 3 matrix: clean-and-open top right, fossil-and-silent bottom left |
| Who publishes what | Provider by metric dot matrix (emissions, Scope 3, PUE, water, per-request, hourly share) with a GAS flag; a row opens the sourced evidence |
| Certificates against the grid | Line chart of Microsoft Scope 2, location-based against market-based, FY20 to FY25 |
| Clean-energy share | Bars coloured by hourly against annual matching |
| Electricity use | Paired bars, 2024 against 2025, Google, Microsoft, Meta |
| Stargate power | Split bar by power source (55% on-site gas) and per-site bars |
| Overhead | Bars from reported PUE against the industry average |
| The grid underneath | 25 countries with the providers that run in each |
| What one request costs | Table of per-query figures |

## Choices made, and why

- **Data in one JSON file, page as a renderer.** A correction is an edit to `data.json`; nobody touches markup to fix a fact.
- **A checker is the gate.** `check.py` fails on an unsourced fact, an orphan source, a bad grade or a dead link. 401, 403 and 429 count as alive: those are sites refusing scripts.
- **Evidence tags on every fact.** `company` (the provider's own statement), `press` (reporting), `estimate` (an outside model or dataset). Several numbers reached us through press coverage of a report, not the report itself; the tag says so.
- **"Not found" is said out loud.** Each provider has a `gaps` line. Fireworks AI is ungraded (`?`) because there was nothing to grade.
- **Plain HTML and SVG, not the servitor SDK.** The operator offered the servitor SDK for the redesign. A static public page needs no runtime, and one file with no dependencies stays inspectable. Charts have hover tooltips and follow light or dark mode; colours passed a colour-blind check in both.
- **Prose removed in the redesign.** The five-paragraph findings essay became stat tiles and charts; the 23 prose cards and their filter buttons became matrices with evidence behind a click; the three-box rubric essay became one paragraph.
- **Anthropic is graded by the same rubric.** The site says it was written with Claude and grades Anthropic D.
- **No formal model.** The site is a static page with no state or concurrency, so there is no TLA+ model; `check.py` is the only gate.

## Things that went wrong or stayed unverified

- One source link was dead at first check (Groq's white paper) and was replaced before the first commit.
- After the first deploy this machine's resolver held a stale "no such host" entry, so the first live check ran through public DNS and hash comparison instead of a local browser.
- Mobile layout: a 390 px run reported no overflow but the page measured 420 px wide, and nobody looked at a phone screenshot.
- The last two fixes of the redesign (grid bar scaling, taller line chart) were confirmed by measurement, not by eye.

## Open

The live question is distribution, not product: [[research/distribution]] ends with the channels still to dig into and the operator has not yet picked one.
