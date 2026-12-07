# 03. Hallucination and Reliability

> 7 papers · 2023 to 2026

## Overview

Taxonomies, measurement and mitigation of LLM hallucinations, plus uncertainty quantification.

## Key takeaways

- Distinguish factuality hallucinations from faithfulness to the context (Huang).
- Measure without gold answers (FEWL) or with a detector model (HHEM, Tamber).
- Mitigate at inference (Chain-of-Verification), through RAG and reasoning (Li 2025), or during training (self-distillation, Kaplan 2026).
- Token entropy provides a usable confidence signal (Chen 2024).

## Papers

| Year | First author | Title | Links |
|---|---|---|---|
| 2023 | Dhuliawala | Chain-of-Verification Reduces Hallucination in Large Language Models | [arXiv](https://arxiv.org/abs/2309.11495) |
| 2023 | Huang | A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions | [arXiv](https://arxiv.org/abs/2311.05232) · [DOI](https://doi.org/10.1145/3703155) |
| 2024 | Chen | Out of the Black Box: Uncertainty Quantification for LLMs via Conditional Probabilities | [DOI](https://doi.org/10.3386/w34965) |
| 2024 | Wei | Measuring and Reducing LLM Hallucination without Gold-Standard Answers | [arXiv](https://arxiv.org/abs/2402.10412) |
| 2025 | Li | Mitigating Hallucination in Large Language Models: An Application-Oriented Survey on RAG, Reasoning, and Agentic Systems | [arXiv](https://arxiv.org/abs/2510.24476) |
| 2025 | Tamber | Benchmarking LLM Faithfulness in RAG with Evolving Leaderboards | [arXiv](https://arxiv.org/abs/2505.04847) |
| 2026 | Kaplan | Why Fine-Tuning Encourages Hallucinations and How to Fix It | [arXiv](https://arxiv.org/abs/2604.15574) |

## Summaries

### Dhuliawala (2023): Chain-of-Verification Reduces Hallucination in Large Language Models

Chain-of-Verification: draft, plan verification questions, answer them independently, then write the final answer; fewer hallucinations.

### Huang (2023): A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions

Reference survey: taxonomy (factuality vs. faithfulness), causes (data, training, inference), detection, benchmarks and mitigation.

### Chen (2024): Out of the Black Box: Uncertainty Quantification for LLMs via Conditional Probabilities

Inner confidence based on the entropy of token probabilities: more confident predictions are more accurate (finance case study).

### Wei (2024): Measuring and Reducing LLM Hallucination without Gold-Standard Answers

FEWL: measures hallucinations without gold answers by weighting several reference LLMs; ways to reduce them.

### Li (2025): Mitigating Hallucination in Large Language Models: An Application-Oriented Survey on RAG, Reasoning, and Agentic Systems

Application-oriented survey: how RAG and reasoning, alone or combined in agentic systems, mitigate hallucinations.

### Tamber (2025): Benchmarking LLM Faithfulness in RAG with Evolving Leaderboards

Vectara's hallucination leaderboard (HHEM) for faithfulness in summarization and RAG; its limits and a new evolving leaderboard.

### Kaplan (2026): Why Fine-Tuning Encourages Hallucinations and How to Fix It

SFT on new facts increases hallucinations; self-distillation-regularized SFT limits knowledge degradation.

## See also

Related themes: 02, 08, 09 (Magesh: hallucinations of legal tools).
