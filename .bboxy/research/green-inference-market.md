---
authorship:
  kind: seat
  process_generation: '3'
  public_key: kIhqPDrD5ayw8heK2DKgRypKKQE4YvPRwj12cOqp6go=
  signer: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
created: 2026-12-17T19:56:42.998Z
created_by: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
id: 01MA2S8425NYBTH6DC2EXABF2X
number: 9
title: Is there a market for green inference?
type: research
updated: 2026-12-17T19:56:56.569Z
updated_by: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
provenance:
  digest: sha256:e415fed3faef4f086fb6b8906f1e2c7624de910f381e31ed29332b5a3ae1daac
  frontmatter_digest: sha256:c1d5b4e3b00f569405b76e9bf1485675862145cbe42a43bda7bc19c3e3c0ca5e
  signer: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
  sig: qRSM6KMU40sBXcj/oZLrPnWZ1f/fwijWs0Bthl40wsYIHoOx7jAmN+/jahpeV+eEtqPFCeejd6WyAAudsgQvDg==
  log: bboxy://activity/index-eb62d7c7d70db74d346f4841e7cfb10f92a1ccdcbc588c0f84a602df1a2c4696/42
  event:
    id: 01MA2S8HBSMTXCW0WGJZR03RHH
    sequence: 42
    hash: be79c8723c0e229e1178c23ab2ccdedff67c78fc6350d8803166104354632984
---
# Is there a market for green inference?

Research of 16 December 2026, answering the operator's question: is there a market for a product that gives you inference chosen by greenness, a "green inference proxy", and is anybody doing it. Project context: [[notes/greenference]]. What followed from it: [[research/distribution]] and [[decisions/d11-research-not-build]].

## The operator's hypothesis

Technical people want cheap or free inference and will not pay for green. But many non-technical people are aware of AI's footprint and concerned about it, so a proxy focused on greenness could be a product.

## Short answer

There is demand, and the space is occupied at the consumer end and empty at the router end. Nobody found sells "send your request here and it goes to the greenest provider that can serve it". But see the outcome at the bottom: the empty router slot is not by itself an opportunity.

## Who is doing what

| Player | What it is | How it is "green" | Weak spot |
|---|---|---|---|
| [GreenPT](https://www.greenpt.com/) (Netherlands; founders Robert Keus and Cas Burggraaf) | Chat app from €4.50 a month, Teams €17.50 per seat, 14-day trial; plus an OpenAI-compatible API ([api](https://greenpt.com/api)) covering chat, embeddings, reranking, OCR, speech-to-text and web search, billed per token in euros from prepaid credits, with a free API-only plan | Own EU hosting on 100% renewable power, stated PUE 1.25, "by design, not by offset". Every API response carries the calculated energy and CO2e of that request | Open-weight models only, so no frontier model. Its own FAQ says the models were not trained on green servers |
| [EcoGPT](https://forklog.com/en/ecogpt-says-it-plants-trees-for-prompts-green-ai-or-greenwashing/) (EcoGPT, Inc., a New York public benefit company; App Store developer listed as Spill The Tea LLC) | Consumer chat app with a premium subscription. App Store 4.8 from 8,000 reviews; Google Play 3.7 | One tree per 200 requests through Trees for the Future, which confirmed the partnership and certified 100,000 trees on 7 September 2026 | Offsets, not clean power: carbon uptake lags the energy use by years. Press calls it greenwashing; Google would not confirm it runs through a "green" Google data centre |
| [Ecosia AI](https://blog.ecosia.org/ecosia-ai/) (Berlin non-profit search engine) | AI Overviews and AI Chat inside Ecosia search, launched December 2025 | Says it produces more clean energy than its AI uses, plus trees | Publishes no figure for its energy production or its AI's consumption. Sources disagree on the model underneath (OpenAI in older articles, Mistral in a newer review). Journalist Ketan Joshi called it "false hope for corrosive tech" |
| [ChatGPTree](https://www.geekwire.com/2025/rooted-in-founders-belief-that-tech-can-do-good-chatgptree-is-an-ai-tool-with-a-regenerative-focus/) | $11 a month chat | One tree per subscriber per month | Same offset model |
| Carbon-aware routing research | Papers and one library, no product | Route by live grid carbon intensity | Not commercial |

### The research side, in detail

No commercial carbon-aware gateway was found. What exists:

- [GAR](https://arxiv.org/pdf/2605.11603) (2026): routing as constrained optimisation over carbon, accuracy and latency. Authors note their grid data can lag real time by hours.
- [XWind](https://arxiv.org/html/2605.23348) (2026): routes inference across wind farms by fluctuating power budget; the authors call co-locating compute at renewable sites "AI Greenferencing".
- [CAIR](https://zenodo.org/records/19934621) (May 2026 preprint, independent researcher): picks the smallest model that meets an accuracy floor, using prompt complexity, live grid intensity and a carbon budget; works with vLLM and Ollama. Its reduction figures (62% and 92.5% in different passages) are the author's own and preliminary.
- [CarbonRouter](https://arxiv.org/pdf/2610.35230): multi-turn chat across geo-distributed data centres, lowest-carbon deployment via a carbon intensity API.
- [Routing LLM Inference to the Cleanest Grid in Real Time](https://arxiv.org/pdf/2608.06188): a live test on WattTime marginal emissions signals.
- [llm-eco-tracker](https://pypi.org/project/llm-eco-tracker/): a Python decorator, not a proxy. Delays flexible work to cleaner grid windows, downgrades the model when the grid is dirty, enforces carbon budgets; uses Electricity Maps and UK Carbon Intensity data.
- Earlier work: [EcoServe](https://arxiv.org/html/2502.05043v2), [SPROUT](https://aclanthology.org/2024.emnlp-main.1215.pdf) (EMNLP 2024), [Green-LLM](https://arxiv.org/pdf/2507.09942).

The idea is well covered academically and unbuilt commercially. That is weak evidence of an opening and equally consistent with nobody having found a buyer.

## Demand

- **Concern is high and rising.** [53% of US adults](https://www.aljazeera.com/news/2026/9/16/poll-shows-americans-are-increasingly-alarmed-by-ais-ecological-footprint) were "very" or "extremely" concerned about AI's environmental impact in August 2026 (n = 3,424), up 12 points in a year. The 2025 baseline from the University of Chicago was 41%, plus 30% somewhat concerned, and ranked AI above cryptocurrency, meat and air travel.
- **Willingness to pay is thin.** A 2024 UK survey (CloudNine PR) found about 10% of regular users would pay more for greener AI. [YouGov](https://yougov.com/en-gb/articles/51628-brits-care-about-sustainability-but-will-they-pay-more-for-green-tech), on tech products generally, found 32% would pay nothing extra and nearly 40% were open to 10% or more. No 2026 survey measuring a premium for sustainable AI was found.
- **The stated barrier is information, not price.** [Kantar](https://www.kantar.com/Inspiration/Sustainability/Social-fears-climate-hopes-The-consumer-view-on-AI): 63% of users are open to sustainability-positive AI tools, the issue currently has little effect on their choices, and 27% say they lack the information to choose.

Read: the operator's picture of the buyer holds. Concerned non-technical people exist in large numbers, and so do organisations with carbon reporting duties. The second group is the one more likely to pay, but there is no data here that proves it.

## Where the gap looked to be

1. **Verified routing instead of offsets.** Every consumer player except GreenPT sells trees. Routing to providers graded on published evidence is a different and more defensible claim.
2. **Frontier models, green.** GreenPT cannot serve Claude or GPT. [[research/price-and-frontier]] shows Google is the only provider that is both green and frontier, so "the best model reachable on a clean grid" is something nobody offers.
3. **A per-request receipt.** Grade, grid region and estimated grams of CO2 on each response, exportable for company carbon reports.

## Risks

- **Margin.** A proxy resells someone else's tokens, so the business is a markup of a few percent unless the receipt or the reporting is what people pay for.
- **The grades become a liability.** Selling on them means every "not found" and every judgement call in the disclosure matrix must hold up when a provider disputes it.
- **Region claims are hard to prove.** Routing Claude through a clean-grid cloud region is only green if the request actually runs there. Per-model region pinning was not verified.
- **Greenwashing backlash** already hits EcoGPT and Ecosia. That helps an evidence-based product and raises the bar for its own claims.

## Outcome

The first answer ended by recommending a prototype: an OpenAI-compatible endpoint routing only to B-or-better providers with a green receipt header and a chat page on top, and asked whether to start with a consumer app or a company API. **The operator rejected this.** Building is not the question; there are already many pointless proxies; the question is distribution. That recommendation is kept here only as a record of a wrong turn. See [[decisions/d11-research-not-build]] and [[research/distribution]].

## Not verified

- Whether a gateway (LiteLLM, Eden AI) already has a green routing mode. OpenRouter was checked later and has none; see [[research/distribution]].
- GreenPT's funding, investors and real user count. An Eden AI listing of GreenPT exists ([link](https://www.edenai.co/post/greenpt-green-alternative-ai-models-eden-ai)) but was not read. A user blog describes GreenPT's hosting partner Leafcloud reusing data-centre heat for pools and buildings; the relationship was not confirmed from a primary source.
- Whether organisations with reporting duties actually pay for this.

## Sources

[GreenPT](https://www.greenpt.com/), [pricing](https://www.greenpt.com/pricing), [API](https://greenpt.com/api), [business](https://greenpt.com/business) · [ForkLog on EcoGPT](https://forklog.com/en/ecogpt-says-it-plants-trees-for-prompts-green-ai-or-greenwashing/) · [VRT on EcoGPT](https://www.vrt.be/vrtnws/nl/2026/08/25/ecogpt/) · [Ecosia AI](https://blog.ecosia.org/ecosia-ai/) · [GeekWire on ChatGPTree](https://www.geekwire.com/2025/rooted-in-founders-belief-that-tech-can-do-good-chatgptree-is-an-ai-tool-with-a-regenerative-focus/) · [Tom's Guide: green ChatGPT alternatives](https://www.tomsguide.com/ai/this-chatbot-helps-fight-climate-change-and-its-not-the-only-one) · [TechRound: can AI go green](https://techround.co.uk/news/can-ai-go-green) · [Al Jazeera poll](https://www.aljazeera.com/news/2026/9/16/poll-shows-americans-are-increasingly-alarmed-by-ais-ecological-footprint) · [Kantar](https://www.kantar.com/Inspiration/Sustainability/Social-fears-climate-hopes-The-consumer-view-on-AI) · [YouGov](https://yougov.com/en-gb/articles/51628-brits-care-about-sustainability-but-will-they-pay-more-for-green-tech) · the papers linked above.

Figures here come from single web searches and their summaries, not from reading each page in full. Treat exact numbers as leads to confirm.
