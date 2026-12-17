---
authorship:
  kind: seat
  process_generation: '3'
  public_key: kIhqPDrD5ayw8heK2DKgRypKKQE4YvPRwj12cOqp6go=
  signer: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
created: 2026-12-17T19:55:32.679Z
created_by: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
id: 01MA2S5ZBHWMMEYF206RZDJBP3
number: 7
title: How green is each inference provider
type: research
updated: 2026-12-17T19:55:32.679Z
updated_by: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
provenance:
  digest: sha256:1b0d4063230f187173891eb6a25ec15fe55dd21afc0c5fd8af96c0fa7ac07f85
  frontmatter_digest: sha256:430024ae5d1ce9862b530f2fd27dfb37383ff8c9b237d33df1137754cbc2ae68
  signer: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
  sig: 1uIugihrfeT30s4OWDX0m+NHuJ2z6pdRQHSH6IeD/Ez6gb5Dy5dXLkB9hnjiAI/E12aIx49vjvEt7DTtYQuTDA==
  log: bboxy://activity/index-eb62d7c7d70db74d346f4841e7cfb10f92a1ccdcbc588c0f84a602df1a2c4696/30
  event:
    id: 01MA2S5ZE7V95KJ5A7NS3JVBCB
    sequence: 30
    hash: 7d056046a9115feb45b299e47008983d05efe54c01b6a8a9bb9a576a76f2e9c5
---
# How green is each inference provider

Desk research from public documents, compiled 15 December 2026. The data is `site/data.json` (23 providers, 79 sources); this record holds the method, the result and the judgement calls. Project context: [[notes/greenference]].

## Rubric

Two axes, then one letter.

- **Power**: what feeds the machines hour by hour where they stand. On-site gas scores badly whatever is bought on paper. Values: good, mixed, poor, unknown.
- **Disclosure**: whether a customer can check. Values: good, mixed, poor, unknown.
- **Grade**: A to F, or `?` when there is nothing to grade. It weighs both axes and is a judgement, not a measurement.

The disclosure matrix row `m` records seven things per provider: emissions total (`em`), Scope 3 (`s3`), PUE (`pue`), water (`water`), a per-request figure (`req`), an hourly clean-energy share (`hourly`), and reported on-site or dedicated gas (`gas`). Each is published, partial, not found, or not checked. "Not found" means this research did not find it, not that it does not exist.

## Result

Nobody earns an A.

| Grade | Provider | Kind | Power | Disclosure | One-line verdict |
|---|---|---|---|---|---|
| B+ | Scaleway | European cloud | good | good | Per-workload footprint tool on one of Europe's cleanest grids |
| B+ | OVHcloud | European cloud | good | good | All three scopes, water, waste, per-service tracker |
| B | Google | Hyperscaler | mixed | good | Most complete numbers and the only hourly carbon-free figure; still about a third fossil by the hour |
| B | Mistral AI | Model lab | unknown | good | Only peer-reviewed life-cycle analysis of a model; looks worse than rivals because it counts more |
| B- | Nscale | Neocloud | good | poor | Own sites on Norwegian hydropower; most 2026 capacity rented elsewhere; publishes little |
| B- | Cloudflare | Edge cloud | mixed | mixed | Matches renewables locally; GPUs sit in other companies' buildings |
| C+ | Microsoft Azure | Hyperscaler | mixed | good | Audited tables; stopped buying cheap unbundled certificates, so its numbers look worse and truer |
| C+ | Amazon Web Services | Hyperscaler | mixed | mixed | Largest renewables buyer, matched annually and globally; no hourly figure |
| C+ | Nebius | Neocloud | mixed | mixed | Clean in Europe; emissions rose 32 times in a year with US expansion; no Scope 3 |
| C | Alibaba Cloud | Hyperscaler | mixed | mixed | Clear figures for self-built sites; leased ones under half clean |
| C- | Meta | Hyperscaler | mixed | mixed | Efficient buildings undercut by a gas-backed buildout and an exit from RE100 |
| C- | Oracle Cloud | Hyperscaler | mixed | mixed | Newest and largest AI sites are the gas-backed Stargate campuses |
| D+ | CoreWeave | Neocloud | unknown | poor | 49 data centres, no sustainability report; Nordic sites clean, US majority undisclosed |
| D+ | Groq | Inference platform | unknown | poor | Plausible chip-efficiency argument, no facility numbers; sites from Finland to Saudi Arabia |
| D+ | Cerebras | Inference platform | unknown | poor | Chip-level edge supported academically; nothing about the buildings |
| D | OpenAI | Model lab | poor | poor | No emissions report; one per-query number with no method; flagship buildout on on-site gas |
| D | Anthropic | Model lab | poor | poor | Nothing published; runs on three hyperscalers; own US sites projected overwhelmingly gas-fed |
| D | Crusoe | Neocloud | poor | mixed | Climate-aligned marketing over gigawatts of new gas; "net negative" rests on counterfactuals |
| D | Lambda | Neocloud | unknown | poor | No disclosure; one hydrogen pilot does not describe the fleet |
| D | Together AI | Inference platform | unknown | poor | No disclosure; footprint is its landlords' |
| D | DeepSeek | Model lab | poor | poor | No disclosure, grid above world average; open weights can be run on cleaner grids elsewhere |
| F | xAI / SpaceX | Model lab | poor | poor | Unpermitted gas turbines in Memphis, a 1.2 GW gas plant, zero disclosure |
| ? | Fireworks AI | Inference platform | unknown | poor | Nothing found to grade |

## Headline findings

1. **"100% renewable" is a contract, not a supply.** Microsoft's own fact sheet shows 12.0 Mt CO2e of location-based Scope 2 against 2.7 Mt market-based in FY25, a 4.4 times gap. Only Google reports an hourly figure: 65% carbon-free in 2025.
2. **The new capacity is gas.** At least three of seven US Stargate sites are on on-site gas; xAI is building a 1.2 GW plant; Meta's Hyperion campus is gas-backed; an outside estimate puts Anthropic's 2028 US power at about 87% gas.
3. **Every hyperscaler's footprint grew in 2025.** Microsoft about 25%, Amazon about 16%, Google's electricity use 37% (31.7 to 43.6 TWh).
4. **Almost nobody reports what a request costs.** Google (0.24 Wh, 0.03 g CO2e, 0.26 mL per median Gemini text prompt) and Mistral (1.14 g CO2e, 45 mL per 400-token reply, full life cycle) published per-prompt figures with a method. OpenAI gave 0.34 Wh without one. These rows are not comparable: they count different things.
5. **Location matters about 20-fold.** Norway's grid is 28 g CO2e/kWh, the US 384, China 525, Saudi Arabia 692.
6. **The setting matters more than the brand.** Hugging Face's AI Energy Score finds reasoning models can use about 100 times the energy of non-reasoning ones. The biggest free cut is a smaller model with reasoning off.
7. **Routers have no footprint of their own.** OpenRouter, Hugging Face Inference Providers and similar own no data centres; a request has the footprint of whichever provider it lands on, and none reports it back.

The six stat tiles on the page: 0 of 23 earn an A; 20 times between the cleanest and dirtiest grid; 4.4 times Microsoft's physical against certificate figure; 3 of 7 US Stargate sites on on-site gas; 2 providers publish a per-prompt footprint with a method; 485 TWh used by data centres in 2025 and about 950 expected by 2030 (IEA).

## Advice the page gives

| | Who | Why |
|---|---|---|
| Use | Scaleway; OVHcloud; Nscale's Norway sites; Google Gemini; Mistral | Clean grid or the best disclosure |
| Use with care | Azure and AWS (pick a Nordic, French or Quebec region); Nebius (clean in Europe, undisclosed in the US); Cloudflare Workers AI (no say over where it runs); Meta, Oracle, Alibaba (good older fleet, gas- or coal-heavy growth) | |
| Avoid | xAI Grok; OpenAI and Anthropic direct (no emissions data, no region choice); Lambda, Together, Fireworks, DeepSeek (nothing to check); Crusoe | |

| If you need | Use | Not |
|---|---|---|
| A frontier model | Gemini on Google Cloud; Claude or GPT through a hyperscaler region on a clean grid | The lab's direct API, where you cannot choose the site |
| Open-weight models | Scaleway, OVHcloud, Nscale, Nebius in Finland | US neoclouds with an empty disclosure row |
| Emissions you can report | Scaleway, OVHcloud, Google, Microsoft | Any provider with no emissions total |
| The biggest cut for free | A smaller model with reasoning off | Reasoning mode by default |

## Judgement calls and known weak points

- **Grades are judgement.** They follow the rubric; they are not a measurement.
- **The use / avoid board is a read of the evidence.** The advice to reach Claude or GPT through a clean-grid hyperscaler region is inference: region availability per model was not checked, and nobody verified that a request pinned to a region actually runs there.
- **Press-sourced figures.** Google's and Amazon's emissions totals and Meta's 2025 figures came from press coverage of a report, tagged `press`.
- **Microsoft renewable match.** The fact sheet table gives about 93% matched, the report summary says 100%. The site states both and says they could not be reconciled.
- **Meta's electricity.** The 2024 figure (18.4 TWh) is from its data index, the 2025 figure from press coverage.
- **Anthropic's 87% gas** is an outside projection, not a company number.
- **Thin entries.** Fireworks, Lambda, Together AI and DeepSeek have little or no company data. Mistral's data-centre list and the US power mix of CoreWeave and Nebius were not found.
- **National grid averages do not describe one site**, and say nothing about on-site generation.
- **Company reports cover 2025 or fiscal 2025.** The research is a December 2026 snapshot.

## Sources

All 79 are in `site/data.json` under `sources`, each cited by at least one fact. Grid intensity is Ember data via Our World in Data, CC BY 4.0.
