# 08. Evaluation and Benchmarks

> 11 papers · 2023 to 2026

## Overview

Evaluation methods and frameworks: LLM-as-a-judge, automated RAG evaluation, benchmarks for creativity and multi-agent autonomy, quality of generated code.

## Key takeaways

- LLM-as-a-judge: reliability and biases (Gu survey).
- RAG: Ragas (reference-free), ARES (lightweight judges and PPI), GRADE (difficulty by hops and semantic distance).
- Beyond exams: multi-agent autonomy over weeks (Emergence World), creativity over real-world knowledge (CresOWLve).
- Generated code works but contains bugs, vulnerabilities and code smells (Sabra).

## Papers

Click a title to read its summary.

| Year | First author | Title | Links |
|---|---|---|---|
| 2023 | Es | [Ragas: Automated Evaluation of Retrieval Augmented Generation](#es-2023) | [arXiv](https://arxiv.org/abs/2309.15217) |
| 2023 | Jimenez | [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](#jimenez-2023) | [arXiv](https://arxiv.org/abs/2310.06770) |
| 2023 | Saad-Falcon | [ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems](#saad-falcon-2023) | [arXiv](https://arxiv.org/abs/2311.09476) |
| 2024 | Gu | [A Survey on LLM-as-a-Judge](#gu-2024) | [arXiv](https://arxiv.org/abs/2411.15594) · [DOI](https://doi.org/10.1016/j.xinn.2025.101253) |
| 2024 | Ma | [SpreadsheetBench: Towards Challenging Real World Spreadsheet Manipulation](#ma-2024) | [arXiv](https://arxiv.org/abs/2406.14991) |
| 2024 | Yao | [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](#yao-2024) | [arXiv](https://arxiv.org/abs/2406.12045) |
| 2025 | Chen | [AIOpsLab: A Holistic Framework to Evaluate AI Agents for Enabling Autonomous Clouds](#chen-2025) | [arXiv](https://arxiv.org/abs/2501.06706) |
| 2025 | Lee | [GRADE: Generating Multi-hop QA and Fine-grained Difficulty Matrix for RAG Evaluation](#lee-2025) | [arXiv](https://arxiv.org/abs/2508.16994) |
| 2025 | Sabra | [Assessing the Quality and Security of AI-Generated Code: A Quantitative Analysis](#sabra-2025) | [arXiv](https://arxiv.org/abs/2508.14727) |
| 2026 | Akkil | [Emergence World: A Platform for Evaluating Long-Horizon Multi-Agent Autonomy](#akkil-2026) | [arXiv](https://arxiv.org/abs/2606.08367) |
| 2026 | Ismayilzada | [CresOWLve: Benchmarking Creative Problem-Solving Over Real-World Knowledge](#ismayilzada-2026) | [arXiv](https://arxiv.org/abs/2604.03374) |

## Summaries

<a id="es-2023"></a>

### Es (2023): Ragas: Automated Evaluation of Retrieval Augmented Generation

**Links:** [arXiv](https://arxiv.org/abs/2309.15217)

Framework for reference-free evaluation of RAG pipelines, with no human-annotated ground truth. LLM prompts score three dimensions: faithfulness (are the answer's claims supported by the retrieved context), answer relevance (does the answer address the question) and context relevance (is the retrieved context focused). It enables fast evaluation cycles and agrees well with human judgments on the WikiEval dataset it introduces.

[↑ Back to the list](#papers)

---

<a id="jimenez-2023"></a>

### Jimenez (2023): SWE-bench: Can Language Models Resolve Real-World GitHub Issues?

**Links:** [arXiv](https://arxiv.org/abs/2310.06770)

Introduces SWE-bench: 2,294 problems taken from real GitHub issues and their pull requests across 12 popular Python repositories. Given the codebase and the issue text, a model must produce a patch that makes the hidden fail-to-pass tests succeed without breaking the others, which often means coordinated edits across several files. At release, retrieval-augmented models solved almost nothing: Claude 2, the best, resolved 1.96% of the issues.

[↑ Back to the list](#papers)

---

<a id="saad-falcon-2023"></a>

### Saad-Falcon (2023): ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems

**Links:** [arXiv](https://arxiv.org/abs/2311.09476)

Evaluating RAG usually requires hand annotations. ARES generates its own synthetic queries and answers, fine-tunes lightweight LM judges to score context relevance, answer faithfulness and answer relevance, and uses a small set of human-annotated datapoints with prediction-powered inference to give confidence intervals. It evaluates RAG systems accurately across eight knowledge-intensive tasks and stays robust under domain shift.

[↑ Back to the list](#papers)

---

<a id="gu-2024"></a>

### Gu (2024): A Survey on LLM-as-a-Judge

**Links:** [arXiv](https://arxiv.org/abs/2411.15594) · [DOI](https://doi.org/10.1016/j.xinn.2025.101253)

Survey of LLM-as-a-judge, where LLMs evaluate complex outputs in place of humans. It gives formal and informal definitions, categorizes how judges are used, and focuses on building reliable judges: improving consistency, mitigating biases such as position or length bias, and adapting to different scenarios. It also proposes a benchmark to evaluate judge reliability and discusses applications such as peer review.

[↑ Back to the list](#papers)

---

<a id="ma-2024"></a>

### Ma (2024): SpreadsheetBench: Towards Challenging Real World Spreadsheet Manipulation

**Links:** [arXiv](https://arxiv.org/abs/2406.14991)

A spreadsheet manipulation benchmark built from 912 real questions collected on Excel forums, with their original workbooks: several tables per sheet, non-standard layouts, non-textual elements. Each instruction is checked like an online judge, on several workbook variants with different values, so a solution must be general and not fitted to one file. In single-round and multi-round settings the best models stay far below human performance.

[↑ Back to the list](#papers)

---

<a id="yao-2024"></a>

### Yao (2024): τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains

**Links:** [arXiv](https://arxiv.org/abs/2406.12045)

A benchmark of conversations between a simulated user and an agent equipped with domain API tools and a written policy (retail and airline). Success is judged by comparing the final database state with an annotated goal state, and a new metric, pass^k, measures whether the agent succeeds on all of k repeated trials. Function-calling agents such as GPT-4o solved fewer than half of the tasks and were inconsistent (pass^8 under 25% in retail).

[↑ Back to the list](#papers)

---

<a id="chen-2025"></a>

### Chen (2025): AIOpsLab: A Holistic Framework to Evaluate AI Agents for Enabling Autonomous Clouds

**Links:** [arXiv](https://arxiv.org/abs/2501.06706)

A framework to evaluate agents on operations tasks across the life of an incident (detection, localization, root-cause analysis, mitigation). It deploys microservice environments, injects faults, generates workload, exports telemetry and exposes an interface through which an agent observes and acts, with the orchestration needed to score it. Evaluations of current LLM agents on the resulting benchmark show what they handle and where they fail on complex operational tasks.

[↑ Back to the list](#papers)

---

<a id="lee-2025"></a>

### Lee (2025): GRADE: Generating Multi-hop QA and Fine-grained Difficulty Matrix for RAG Evaluation

**Links:** [arXiv](https://arxiv.org/abs/2508.16994)

Current RAG benchmarks overlook the interaction between retrieval difficulty and reasoning depth. GRADE models task difficulty along two orthogonal dimensions: reasoning depth, the number of hops, and the semantic distance between the query and its supporting evidence. It builds a synthetic multi-hop QA dataset and a two-dimensional difficulty matrix, and shows that error rates rise along both axes, giving a finer diagnosis of RAG systems.

[↑ Back to the list](#papers)

---

<a id="sabra-2025"></a>

### Sabra (2025): Assessing the Quality and Security of AI-Generated Code: A Quantitative Analysis

**Links:** [arXiv](https://arxiv.org/abs/2508.14727)

Quantitative evaluation of code produced by five LLMs (Claude Sonnet 4, Claude 3.7 Sonnet, GPT-4o, Llama 3.2 90B, OpenCoder 8B) on 4,442 Java assignments, analyzed statically with SonarQube. Even functional code contains bugs, security vulnerabilities and many code smells, and these defects are systematic rather than isolated: generated code needs the same review and static analysis as human code before production.

[↑ Back to the list](#papers)

---

<a id="akkil-2026"></a>

### Akkil (2026): Emergence World: A Platform for Evaluating Long-Horizon Multi-Agent Autonomy

**Links:** [arXiv](https://arxiv.org/abs/2606.08367)

Argues that exam-style agent evaluations miss what matters for autonomous systems that run for weeks or months: behavioral drift, governance in varied environments and cross-influence between agents from different model families. Emergence World is a continuously running multi-agent simulation that hosts populations of LLM-driven agents in a persistent world, built to make these long-horizon dynamics measurable.

[↑ Back to the list](#papers)

---

<a id="ismayilzada-2026"></a>

### Ismayilzada (2026): CresOWLve: Benchmarking Creative Problem-Solving Over Real-World Knowledge

**Links:** [arXiv](https://arxiv.org/abs/2604.03374)

Most benchmarks evaluate only parts of creative problem-solving, or rely on artificial brainteasers and contrived scenarios. CresOWLve evaluates LLMs on creative problems grounded in real-world knowledge, which require combining logical reasoning, lateral thinking, analogy-making and commonsense to connect seemingly unrelated facts, and exposes the gap between recalling facts and making the creative links needed to solve them.

[↑ Back to the list](#papers)

---

## See also

- [02. RAG Retrieval and Embeddings](02-rag-retrieval-and-embeddings.md)
- [03. Hallucination and Reliability](03-hallucination-and-reliability.md)
- [09. Legal AI - LLM RAG and Benchmarks](09-legal-ai-llm-rag-and-benchmarks.md): legal benchmarks
