# 07. LLM Ensembles

> 5 papers · 2023 to 2026

## Overview

Combining several LLMs: selection, fusion, mixtures of reasoning experts, and cache reuse between models of the same family.

## Key takeaways

- Taxonomy: ensembling before, during or after inference (Chen survey).
- Response selection or fusion: LLM-Blender (pairwise ranking then fusion), LLM-PeerReview (unsupervised cross-evaluation).
- MoRE: prompt-specialized reasoning experts with selection by question type.
- Deployment side: cascades and routing, made cheaper by KV-cache transfer (Heo).

## Papers

| Year | First author | Title | Links |
|---|---|---|---|
| 2023 | Jiang | LLM-Blender: Ensembling Large Language Models with Pairwise Ranking and Generative Fusion | [arXiv](https://arxiv.org/abs/2306.02561) |
| 2023 | Si | Getting MoRE out of Mixture of Language Model Reasoning Experts | [arXiv](https://arxiv.org/abs/2305.14628) · [DOI](https://doi.org/10.18653/v1/2023.findings-emnlp.552) |
| 2025 | Chen | Harnessing Multiple Large Language Models: A Survey on LLM Ensemble | [arXiv](https://arxiv.org/abs/2502.18036) |
| 2025 | Chen | Scoring, Reasoning, and Selecting the Best! Ensembling Large Language Models via a Peer-Review Process | [arXiv](https://arxiv.org/abs/2512.23213) |
| 2026 | Heo | Cross-Model KV Cache Transfer in LLM Families: A Closed-Form Linear Mapping for Prefill Reuse | [arXiv](https://arxiv.org/abs/2608.03893) |

## Summaries

### Jiang (2023): LLM-Blender: Ensembling Large Language Models with Pairwise Ranking and Generative Fusion

LLM-Blender: PairRanker (pairwise comparison) then GenFuser (generative fusion) of outputs from several open-source LLMs.

### Si (2023): Getting MoRE out of Mixture of Language Model Reasoning Experts

MoRE: experts specialized by reasoning type (factual, multi-hop, math, commonsense) with answer selection; can abstain.

### Chen (2025): Harnessing Multiple Large Language Models: A Survey on LLM Ensemble

First systematic survey of LLM ensembling: taxonomy (before, during, after inference), methods, benchmarks.

### Chen (2025): Scoring, Reasoning, and Selecting the Best! Ensembling Large Language Models via a Peer-Review Process

LLM-PeerReview: unsupervised ensembling where LLMs evaluate each other (scoring, reasoning, selection), like peer review.

### Heo (2026): Cross-Model KV Cache Transfer in LLM Families: A Closed-Form Linear Mapping for Prefill Reuse

KV-cache transfer between models of the same family through a closed-form linear mapping, to skip prefill during cascades and routing.

## See also

Related themes: 01 (MoE), 05, 08.
