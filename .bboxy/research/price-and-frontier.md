---
authorship:
  kind: seat
  process_generation: '3'
  public_key: kIhqPDrD5ayw8heK2DKgRypKKQE4YvPRwj12cOqp6go=
  signer: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
created: 2026-12-17T19:55:32.991Z
created_by: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
id: 01MA2S5ZNH4AN9KF5J3D65W686
number: 8
title: Green against price, green against the frontier
type: research
updated: 2026-12-17T19:55:32.991Z
updated_by: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
provenance:
  digest: sha256:7a0eac4b00aed0f94f65fd9441171542f85eb8f9c4d99f899c3b128c1ff927b4
  frontmatter_digest: sha256:9407deb53c9df86157fdf8dec9e124187ac5f85b018e8386a76e88fba2a980a4
  signer: seat:01M9XJRNP1DBMP4ZEVAZQ8EVTD
  sig: 2IHKZAHmuZDmk/qktZT0esvKxiYH4Egx2SLWU+d6di2i9mxz6APWnwLdVU6LwNvkCLBA89V8rJlQ4OeXMS5zBg==
  log: bboxy://activity/index-eb62d7c7d70db74d346f4841e7cfb10f92a1ccdcbc588c0f84a602df1a2c4696/32
  event:
    id: 01MA2S5ZQZWJQTG30JZZ2ZPV8J
    sequence: 32
    hash: 6c4570ed05b47c0617419fbe58d1f66d6573157dd7106b5ccf675cbb948dbb2e
---
# Green against price, green against the frontier

Two four-quadrant charts added on 15 December 2026 at the operator's request: cost against greenness, and greenness against how cutting-edge the offered models are. Data: `charts.frontier` in `site/data.json`. Grades come from [[research/provider-greenness]].

## Method

- **One point per provider.** Horizontal axis: its grade. The point is the most capable model that provider serves.
- **Capability**: the Artificial Analysis Intelligence Index of that model.
- **Price**: the lowest listed price for that model at that provider, US dollars per million tokens, blended three parts input to one part output, on a log scale.
- **Where prices came from**: OpenRouter's public model and endpoint listing on 15 December 2026 for most providers. Scaleway and OVHcloud from their own pages, read through a real browser because those pages refuse scripts; Scaleway converted from euros at the ECB reference rate.
- **Dividers** (our choice): green starts between C+ and B-; price splits at $2.50; capability splits at index 45.

## Data

| Provider | Model plotted | Index | $ per 1M |
|---|---|---|---|
| Anthropic, Microsoft Azure, Google | Claude Fable 5.2 | 65 | 16.00 |
| OpenAI, AWS | GPT-6.3 Astra | 64 | 16.00 |
| Meta | Muse Wonder | 50 | 8.00 |
| Alibaba | Kimi K3.1 Pro | 47 | 4.60 |
| Together AI, Nebius | Kimi K3.1 Pro | 47 | 4.00 |
| Mistral, Crusoe | GLM-5.4 | 42 | 2.15 |
| DeepSeek, CoreWeave, Cloudflare | DeepSeek V4.1 Flash | 41 | 0.26 |
| xAI | Grok 4.7 | 35 | 3.00 |
| Scaleway | GLM-5.3 | 32 | 2.92 |
| OVHcloud | DeepSeek V4.1 Flash 1017 | 32 | 0.55 |
| Cerebras | Qwen3.8 27B | 20 | 1.12 |
| Groq | gpt-oss-120b | 4 | 0.43 |

Google's own Gemini 4 Neon scores 62 at $6; Mistral's own Large 4 scores 26 at $1.05.

## Findings

| Quadrant | Who |
|---|---|
| Green and cheap | Cloudflare ($0.26), OVHcloud ($0.55), Mistral ($2.15) |
| Green and expensive | Google ($16), Scaleway ($2.92) |
| Green and frontier | Only Google (Claude Fable 5.2 at 65, Gemini 4 Neon at 62) |
| Frontier, not green | Anthropic, OpenAI, Azure, AWS at 64 to 65; Meta at 50; Together, Alibaba, Nebius at 47 |
| Green, behind the frontier | Mistral (42), Cloudflare (41), Scaleway and OVHcloud (32) |

**Frontier capability and a B- grade or better overlap at exactly one provider.** This is the fact the market question in [[research/green-inference-market]] turns on: a green offer today means either Google or a model well behind the frontier.

## Limits

- **One model per provider**, so price and capability move together. Google sits at $16 because of Claude on Vertex; its own Gemini is $6.
- **Four providers are not plotted.** Fireworks has no grade. No public per-token listing was found for Oracle, Nscale or Lambda. Lambda's inference API is being wound down.
- **Prices are a one-day snapshot** and OpenRouter's listing may differ from a provider's direct price.
- **Older models at Scaleway and OVHcloud.** Their best index-scored models are marked deprecated on the index, so the score may understate a newer catalog.
- **Groq's score of 4 is thin.** It rests on gpt-oss-120b, the only model it serves that the index scores.
- **Models the index did not score or list** when checked: Llama 3.3 70B and MiniMax M2.7 (unscored), Qwen3.5 397B and Gemma 4 31B (not found). A provider whose best model is one of these is plotted on a weaker model.
- **Checked in a browser**: both charts draw 19 points with 19 labels, no overlap in the screenshots looked at, no page overflow.

## Sources

`or-models`, `aa-index`, `scw-price`, `ovh-catalog`, `ecb-fx` in `site/data.json`.
