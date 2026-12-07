# 08. Evaluation and Benchmarks

> 7 papers · 2023 to 2026

## Overview

Evaluation methods and frameworks: LLM-as-a-judge, automated RAG evaluation, benchmarks for creativity and multi-agent autonomy, quality of generated code.

## Key takeaways

- LLM-as-a-judge: reliability and biases (Gu survey).
- RAG: Ragas (reference-free), ARES (lightweight judges and PPI), GRADE (difficulty by hops and semantic distance).
- Beyond exams: multi-agent autonomy over weeks (Emergence World), creativity over real-world knowledge (CresOWLve).
- Generated code works but contains bugs, vulnerabilities and code smells (Sabra).

## Papers

| Year | First author | Title | Links |
|---|---|---|---|
| 2023 | Es | Ragas: Automated Evaluation of Retrieval Augmented Generation | [arXiv](https://arxiv.org/abs/2309.15217) |
| 2023 | Saad-Falcon | ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems | [arXiv](https://arxiv.org/abs/2311.09476) |
| 2024 | Gu | A Survey on LLM-as-a-Judge | [arXiv](https://arxiv.org/abs/2411.15594) · [DOI](https://doi.org/10.1016/j.xinn.2025.101253) |
| 2025 | Lee | GRADE: Generating Multi-hop QA and Fine-grained Difficulty Matrix for RAG Evaluation | [arXiv](https://arxiv.org/abs/2508.16994) |
| 2025 | Sabra | Assessing the Quality and Security of AI-Generated Code: A Quantitative Analysis | [arXiv](https://arxiv.org/abs/2508.14727) |
| 2026 | Akkil | Emergence World: A Platform for Evaluating Long-Horizon Multi-Agent Autonomy | [arXiv](https://arxiv.org/abs/2606.08367) |
| 2026 | Ismayilzada | CresOWLve: Benchmarking Creative Problem-Solving Over Real-World Knowledge | [arXiv](https://arxiv.org/abs/2604.03374) |

## Summaries

### Es (2023): Ragas: Automated Evaluation of Retrieval Augmented Generation

Framework for reference-free evaluation of RAG pipelines, with no human-annotated ground truth. LLM prompts score three dimensions: faithfulness (are the answer's claims supported by the retrieved context), answer relevance (does the answer address the question) and context relevance (is the retrieved context focused). It enables fast evaluation cycles and agrees well with human judgments on the WikiEval dataset it introduces.

### Saad-Falcon (2023): ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems

Evaluating RAG usually requires hand annotations. ARES generates its own synthetic queries and answers, fine-tunes lightweight LM judges to score context relevance, answer faithfulness and answer relevance, and uses a small set of human-annotated datapoints with prediction-powered inference to give confidence intervals. It evaluates RAG systems accurately across eight knowledge-intensive tasks and stays robust under domain shift.

### Gu (2024): A Survey on LLM-as-a-Judge

Survey of LLM-as-a-judge, where LLMs evaluate complex outputs in place of humans. It gives formal and informal definitions, categorizes how judges are used, and focuses on building reliable judges: improving consistency, mitigating biases such as position or length bias, and adapting to different scenarios. It also proposes a benchmark to evaluate judge reliability and discusses applications such as peer review.

### Lee (2025): GRADE: Generating Multi-hop QA and Fine-grained Difficulty Matrix for RAG Evaluation

Current RAG benchmarks overlook the interaction between retrieval difficulty and reasoning depth. GRADE models task difficulty along two orthogonal dimensions: reasoning depth, the number of hops, and the semantic distance between the query and its supporting evidence. It builds a synthetic multi-hop QA dataset and a two-dimensional difficulty matrix, and shows that error rates rise along both axes, giving a finer diagnosis of RAG systems.

### Sabra (2025): Assessing the Quality and Security of AI-Generated Code: A Quantitative Analysis

Quantitative evaluation of code produced by five LLMs (Claude Sonnet 4, Claude 3.7 Sonnet, GPT-4o, Llama 3.2 90B, OpenCoder 8B) on 4,442 Java assignments, analyzed statically with SonarQube. Even functional code contains bugs, security vulnerabilities and many code smells, and these defects are systematic rather than isolated: generated code needs the same review and static analysis as human code before production.

### Akkil (2026): Emergence World: A Platform for Evaluating Long-Horizon Multi-Agent Autonomy

Argues that exam-style agent evaluations miss what matters for autonomous systems that run for weeks or months: behavioral drift, governance in varied environments and cross-influence between agents from different model families. Emergence World is a continuously running multi-agent simulation that hosts populations of LLM-driven agents in a persistent world, built to make these long-horizon dynamics measurable.

### Ismayilzada (2026): CresOWLve: Benchmarking Creative Problem-Solving Over Real-World Knowledge

Most benchmarks evaluate only parts of creative problem-solving, or rely on artificial brainteasers and contrived scenarios. CresOWLve evaluates LLMs on creative problems grounded in real-world knowledge, which require combining logical reasoning, lateral thinking, analogy-making and commonsense to connect seemingly unrelated facts, and exposes the gap between recalling facts and making the creative links needed to solve them.

## See also

Related themes: 02, 03, 09 (legal benchmarks).
