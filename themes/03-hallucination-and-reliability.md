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

Chain-of-Verification lets a model deliberate on its own answer: it drafts a response, plans verification questions to fact-check it, answers those questions independently so the draft does not bias them, then writes a final verified response. CoVe reduces hallucinations on list-based questions from Wikidata, closed-book multi-span QA and long-form text generation.

### Huang (2023): A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions

Comprehensive survey of LLM hallucination. Its taxonomy separates factuality hallucinations (conflicts with world knowledge) from faithfulness hallucinations (inconsistency with the instruction or the context), analyzes their causes across data, training and inference, and reviews detection methods, benchmarks and mitigation strategies. It also discusses the limits of retrieval-augmented LLMs against hallucination and lists open questions.

### Chen (2024): Out of the Black Box: Uncertainty Quantification for LLMs via Conditional Probabilities

Builds an entropy-based measure of prediction uncertainty, called inner confidence, from the conditional token probabilities of autoregressive LLMs. In financial news classification, high-confidence predictions are systematically more accurate, and long-short portfolios built on them reach a Sharpe ratio about 20% higher than the benchmark, whereas the model's self-declared confidence shows decoding biases and brings no comparable gain.

### Wei (2024): Measuring and Reducing LLM Hallucination without Gold-Standard Answers

Existing hallucination metrics need gold-standard reference answers, which are costly and error-prone. FEWL (Factualness Evaluations via Weighting LLMs) instead uses several off-the-shelf LLMs as reference answerers and weights them by their estimated expertise on each question. The authors give theoretical guarantees, show that FEWL tracks hallucination reliably, and use it to reduce hallucinations through in-context learning and fine-tuning.

### Li (2025): Mitigating Hallucination in Large Language Models: An Application-Oriented Survey on RAG, Reasoning, and Agentic Systems

Takes an application-oriented view of hallucination mitigation through capability enhancement. It analyzes how retrieval-augmented generation (knowledge enhancement) and reasoning enhancement each reduce hallucinations, how they combine inside agentic systems, and the trade-off between creativity and reliability this implies. It ends with a taxonomy of methods and evaluation practices for real-world deployments.

### Tamber (2025): Benchmarking LLM Faithfulness in RAG with Evolving Leaderboards

Measures how often LLMs introduce unsupported information or contradictions when summarizing documents, a proxy for faithfulness in RAG. It presents Vectara's hallucination leaderboard based on the HHEM detector, discusses its limitations (judge reliability, saturation, data coverage), and introduces an evolving leaderboard with new, harder test data so the measure stays relevant as models improve.

### Kaplan (2026): Why Fine-Tuning Encourages Hallucinations and How to Fix It

Supervised fine-tuning on new factual information is a key source of hallucinations, because it degrades knowledge acquired during pre-training. Treating this as a continual-learning problem, the authors propose a self-distillation-based SFT that regularizes the model's output distribution to preserve existing knowledge while it learns new facts, and show that it reduces hallucinations compared with standard SFT.

## See also

Related themes: 02, 08, 09 (Magesh: hallucinations of legal tools).
