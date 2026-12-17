---
authorship:
  kind: seat
  process_generation: '3'
  public_key: kIhqPDrD5ayw8heK2DKgRypKKQE4YvPRwj12cOqp6go=
  signer: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
created: 2026-12-17T19:56:43.679Z
created_by: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
id: 01MA2S8496HHPT4YCBHEBTCD97
number: 10
title: 'Distribution: how green inference reaches anyone'
type: research
updated: 2026-12-17T19:56:57.111Z
updated_by: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
provenance:
  digest: sha256:e40edd5d036fa36ec2d137fed9f6036fe5e342bdf7c37decf45db81f1b99f9a6
  frontmatter_digest: sha256:cd4f5534fb65ff7611a676f4ac41d8932e1717d6563f4a1435d1f10912030bc6
  signer: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
  sig: CrqOmCcpJgUQz6orED8k0iD/uj+rQMbzK7QW0F+R9D6xepYH798GkEuTgsx1S9RAxcD+1TLDSPjHExXJQWzzBw==
  log: bboxy://activity/index-eb62d7c7d70db74d346f4841e7cfb10f92a1ccdcbc588c0f84a602df1a2c4696/44
  event:
    id: 01MA2S8HWQZKVRG0V57XP32727
    sequence: 44
    hash: 6824f32d1daa1cb7df63839db88a3f50bca00b66ecaa869c799941a2351604f1
---
# Distribution: how green inference reaches anyone

Research of 16 December 2026, after the operator redirected the work from "what to build" to "what is the distribution, how do we integrate" ([[decisions/d11-research-not-build]]). Builds on [[research/green-inference-market]]. Project context: [[notes/greenference]].

## The question

Code is free and proxies are everywhere. A green proxy with no route to users is one more pointless project. So: how did the things in this space that have users get them, and where would greenference attach to an audience that already exists?

## What distribution actually worked

| Player | Reach | Where the reach came from |
|---|---|---|
| Ecosia AI | 20 million search users (a May 2025 figure, before the AI launch; no AI-specific count found) | An existing audience. AI Overviews are on by default and some queries route to chat automatically |
| EcoGPT | Conflicting Android figures: the Play listing shows 1M+, AppBrain about 300 thousand, one review site 100,000+. App Store 4.8 from 8,000 reviews | A consumer app with an emotional hook: a tree per 200 prompts. The growth channel was not found; TikTok and Instagram appear only as places where users talk about it |
| GreenPT | "10,000+ professionals across Europe" (its own figure), naming the Natural History Museum and the University of Manchester | Selling to institutions that have sustainability policies |
| Footprint-tracker browser extensions | 283 (AI Impact Tracker, Chrome), 74 (AI Wattch, Chrome), 1 (a Firefox ChatGPT carbon tracker) | Nothing. A dozen such extensions exist and none has reach |

Three readings:

- **Borrowed audiences win.** The largest reach belongs to the player that already had users before it had AI.
- **Trees beat evidence with consumers.** The emotional, visible act outsells the accurate one, even though press calls it greenwashing.
- **Measurement on its own does not spread.** "Know your footprint" tools go nowhere.

A consumer app from us would lose to EcoGPT on emotion and to Ecosia on reach.

## What greenference has

One asset: an independent, sourced grading of providers ([[research/provider-greenness]]), where every fact links to its source and "not found" is said out loud. That is a referee, not a product. So the candidates are places that need a referee.

## Where it could plug in

| # | Channel | Why it fits | What is known | What is not |
|---|---|---|---|---|
| 1 | **Routers that already filter providers** | The audience (every developer on the router) exists; we would own no proxy | [OpenRouter](https://openrouter.ai/docs/provider-routing) filters by data policy, zero data retention and [region](https://openrouter.ai/docs/guides/features/in-region-routing) (EU and US in-region routing on Business and Enterprise plans, failing closed). No sustainability, carbon or renewable filter was found | Whether they want one. LiteLLM and Eden AI were not checked |
| 2 | **Carbon accounting platforms** | Their customers have a duty to report. AI spend lands in Scope 3 Category 1 (purchased goods and services) and providers disclose almost nothing | [Verdantix](https://www.verdantix.com/expertise/blog/the-next-scope-3-blind-spot-could-be-ai): no major hyperscaler discloses a consolidated AI-specific emissions figure; 32% of firms already use AI in sustainability reporting. [Watershed](https://watershed.com/de/blog/sustainability-ai-in-2026-what-works-what-doesnt-and-why-the-difference-matters) argues for moving from spend-based estimates to token volumes and provider-specific emission factors | Whether these platforms take outside emission factors, and from whom |
| 3 | **The green players themselves** | EcoGPT and Ecosia are being called greenwash. An outside grade is something to cite, or to be measured against | The criticism is on record (ForkLog, VRT, Ketan Joshi) | Whether any of them would want a referee that might grade them badly |
| 4 | **Press** | AI's footprint is a recurring story and "0 of 23 providers earn an A" is a citable ranking. Providers that score well link to it; those that score badly dispute it; both spread it | Coverage of the topic is steady through 2026 | Nothing was pitched; no evidence a ranking of this kind gets picked up |
| 5 | **Institutional procurement** | Universities, museums and public bodies, the GreenPT buyer. A grade they can put in a tender | [Trellis](https://trellis.net/session/the-carbon-cost-of-corporate-ai/) and Verdantix urge buyers to ask AI vendors for emissions data before signing; BSR reports rising demand for product-level emissions transparency; in June 2026 the UN Secretary-General called on AI firms to disclose carbon, water and land-use impacts | No evidence of actual contract clauses. No source confirming that CSRD itself requires AI-specific Scope 3 disclosure |

```mermaid
flowchart LR
  G["greenference grades\n(sourced, independent)"]
  G --> R["Routers\nOpenRouter, LiteLLM, Eden AI"]
  G --> C["Carbon accounting\nWatershed, Greenly"]
  G --> P["Green chat players\nEcoGPT, Ecosia, GreenPT"]
  G --> N["Press"]
  G --> I["Institutional buyers"]
  R --> D["Developers"]
  C --> E["Companies with reporting duties"]
  P --> U["Concerned consumers"]
  N --> U
  I --> E
```

## The read

Inferred, not established: **the distribution play is to be the rating everyone else embeds, not another router.** The closest known precedent is the Green Web Foundation's green-hosting dataset, which spread by being built into other people's tools, not by having users of its own.

This also answers the operator's original hypothesis differently from how it was posed. The concerned non-technical people are real, but they are reached through products they already use (a search engine, a chat app, their employer's tooling), not through a proxy they would have to find and configure.

**The weak point is money.** A rating earns through licensing, certification or paid data, or not at all. There is no evidence yet on which of those someone would pay for.

## Open questions

- How did EcoGPT get its installs? Next: founder interviews and ad-library data.
- Do accounting platforms take outside emission factors, and from whom? Next: read Watershed's and Greenly's methodology pages.
- Do LiteLLM or Eden AI have a green routing mode? Next: read their routing docs.
- Does OpenRouter want a sustainability filter? Nobody was asked.
- Does CSRD (ESRS E1) reach AI services specifically? Next: read the Scope 3 requirements and named companies' supplier codes.
- What does the Green Web Foundation earn from, if anything? It is the precedent the read rests on and was cited from memory, not researched.
- Which channel first. The suggestion on the table is the accounting platforms, as the only group with an obligation behind the interest. **The operator has not chosen.**

## Sources

[Verdantix: the next Scope 3 blind spot could be AI](https://www.verdantix.com/expertise/blog/the-next-scope-3-blind-spot-could-be-ai) · [Watershed: sustainability AI in 2026](https://watershed.com/de/blog/sustainability-ai-in-2026-what-works-what-doesnt-and-why-the-difference-matters) · [Trellis: the carbon cost of corporate AI](https://trellis.net/session/the-carbon-cost-of-corporate-ai/) · [BSR: Scope 3 use-phase emissions for software companies](https://www.bsr.org/reports/BSR-Accounting-for-Scope-3-Use-Phase-Emissions-for-Software-Companies.pdf) · [OpenRouter provider routing](https://openrouter.ai/docs/provider-routing), [in-region routing](https://openrouter.ai/docs/guides/features/in-region-routing) · [GreenPT for business](https://greenpt.com/business) · [EcoGPT on Google Play](https://play.google.com/store/apps/details?id=com.ecogpt.app), [AppBrain](https://www.appbrain.com/dev/EcoGPT/) · [Ecosia: 20 million users](https://tech.eu/2025/05/15/ecosia-levels-up-new-features-let-users-track-their-climate-impact-in-real-time), [Ecosia AI](https://blog.ecosia.org/ecosia-ai/), [Ecosia AI search help](https://support.ecosia.org/article/1006-ai-search) · [AI Wattch on Chrome](https://chromewebstore.google.com/detail/ai-wattch/meacendfnhnjbkmfbfogbmekkhnamffn), [AI Impact Tracker](https://chromewebstore.google.com/detail/lbeceglchgnhaaidddcdgapnacdjofpf)

Figures here come from single web searches and their summaries, not from reading each page in full. Treat exact numbers as leads to confirm.
