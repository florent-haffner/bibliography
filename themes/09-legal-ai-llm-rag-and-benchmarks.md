# 09. Legal AI - LLM RAG and Benchmarks

> 18 papers · 2020 to 2026

## Overview

Language models specialized in law, legal RAG systems, legal benchmarks and the responsibility of LLM legal advice.

## Key takeaways

- Domain adaptation: LEGAL-BERT, LexGLUE, then legal LLMs (LawGPT, Lawyer LLaMA) and legal prompt engineering.
- Legal RAG: complexity-adaptive parameters (HyPA-RAG), reference and content embeddings (Poly-Vector), access-to-justice chatbots (LawPal).
- Benchmarks: LegalBench-RAG (retrieval), LexRAG (multi-turn), Legal RAG Bench (end-to-end), claim-level (Das), Eval-RAG.
- Even commercial hallucination-free tools hallucinate (Magesh): fine-grained evaluation remains necessary.
- Legal reasoning frameworks: an IRAC prompt alone is unstable (Yu); IRAC analyses reach plausible conclusions by wrong paths, and hand decomposition helps (Kang).
- Legal reward models can learn to prefer grounded answers and abstention under noisy retrieval, if preference pairs are balanced in length (Franzone 2026).
- Legal experts call for responsible answering policies (Cheong).

## Papers

Click a title to read its summary.

| Year | First author | Title | Links |
|---|---|---|---|
| 2020 | Chalkidis | [LEGAL-BERT: The Muppets straight out of Law School](#chalkidis-2020) | [arXiv](https://arxiv.org/abs/2010.02559) |
| 2021 | Chalkidis | [LexGLUE: A Benchmark Dataset for Legal Language Understanding in English](#chalkidis-2021) | [arXiv](https://arxiv.org/abs/2110.00976) |
| 2022 | Trautmann | [Legal Prompt Engineering for Multilingual Legal Judgement Prediction](#trautmann-2022) | [arXiv](https://arxiv.org/abs/2212.02199) |
| 2022 | Yu | [Legal Prompting: Teaching a Language Model to Think Like a Lawyer](#yu-2022) | [arXiv](https://arxiv.org/abs/2212.01326) |
| 2023 | Huang | [Lawyer LLaMA: Enhancing LLMs with Legal Knowledge](#huang-2023) | [arXiv](https://arxiv.org/abs/2305.15062) |
| 2023 | Kang | [Can ChatGPT Perform Reasoning Using the IRAC Method in Analyzing Legal Scenarios Like a Lawyer?](#kang-2023) | [arXiv](https://arxiv.org/abs/2310.14880) · [DOI](https://doi.org/10.18653/v1/2023.findings-emnlp.929) |
| 2023 | Ryu | [Retrieval-based Evaluation for LLMs: A Case Study in Korean Legal QA](#ryu-2023) | [Link](https://aclanthology.org/2023.nllp-1.13) |
| 2024 | Cheong | [(A)I Am Not a Lawyer, But...: Engaging Legal Experts towards Responsible LLM Policies for Legal Advice](#cheong-2024) | [arXiv](https://arxiv.org/abs/2402.01864) |
| 2024 | Kalra | [HyPA-RAG: A Hybrid Parameter Adaptive Retrieval-Augmented Generation System for AI Legal and Policy Applications](#kalra-2024) | [arXiv](https://arxiv.org/abs/2409.09046) |
| 2024 | Magesh | [Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools](#magesh-2024) | [arXiv](https://arxiv.org/abs/2405.20362) · [DOI](https://doi.org/10.1111/jels.12413) |
| 2024 | Pipitone | [LegalBench-RAG: A Benchmark for Retrieval-Augmented Generation in the Legal Domain](#pipitone-2024) | [arXiv](https://arxiv.org/abs/2408.10343) |
| 2024 | Zhou | [LawGPT: A Chinese Legal Knowledge-Enhanced Large Language Model](#zhou-2024) | [arXiv](https://arxiv.org/abs/2406.04614) |
| 2025 | Li | [LexRAG: Benchmarking Retrieval-Augmented Generation in Multi-Turn Legal Consultation Conversation](#li-2025) | [arXiv](https://arxiv.org/abs/2502.20640) |
| 2025 | Lima | [Poly-Vector Retrieval: Reference and Content Embeddings for Legal Documents](#lima-2025) | [arXiv](https://arxiv.org/abs/2504.10508) |
| 2025 | Panchal | [LawPal: A Retrieval Augmented Generation Based System for Enhanced Legal Accessibility in India](#panchal-2025) | [arXiv](https://arxiv.org/abs/2502.16573) |
| 2026 | Butler | [Legal RAG Bench: an end-to-end benchmark for legal RAG](#butler-2026) | [arXiv](https://arxiv.org/abs/2603.01710) |
| 2026 | Das | [Fine-grained Claim-level RAG Benchmark for Law](#das-2026) | [arXiv](https://arxiv.org/abs/2605.21071) |
| 2026 | Franzone | [Building Legal Reward Models for Grounding and Abstention](#franzone-2026) | [arXiv](https://arxiv.org/abs/2609.14739) |

## Summaries

<a id="chalkidis-2020"></a>

### Chalkidis (2020): LEGAL-BERT: The Muppets straight out of Law School

**Links:** [arXiv](https://arxiv.org/abs/2010.02559)

Studies how to adapt BERT to the legal domain, where common pre-training and fine-tuning guidelines do not always hold. It compares using BERT out of the box, further pre-training it on legal corpora, and pre-training from scratch on legal text, with a broader hyper-parameter search for fine-tuning, across several legal datasets. The authors release LEGAL-BERT, a family of models for legal NLP.

[↑ Back to the list](#papers)

---

<a id="chalkidis-2021"></a>

### Chalkidis (2021): LexGLUE: A Benchmark Dataset for Legal Language Understanding in English

**Links:** [arXiv](https://arxiv.org/abs/2110.00976)

Benchmark of seven English legal language understanding tasks, built on case law and legislation from the ECHR, the US and the EU and on contracts, with a common format and evaluation. It tests whether general and legal-domain models generalize across legal tasks: legal-oriented models such as LEGAL-BERT perform best, but much room for improvement remains.

[↑ Back to the list](#papers)

---

<a id="trautmann-2022"></a>

### Trautmann (2022): Legal Prompt Engineering for Multilingual Legal Judgement Prediction

**Links:** [arXiv](https://arxiv.org/abs/2212.02199)

Applies zero-shot prompting to legal judgment prediction on long, multilingual case documents from the European Court of Human Rights (English) and the Swiss Federal Supreme Court (German, French, Italian). Prompted GPT-3 beats simple baselines but stays below supervised state-of-the-art models, and the paper explores how prompts should be designed for legal NLP tasks.

[↑ Back to the list](#papers)

---

<a id="yu-2022"></a>

### Yu (2022): Legal Prompting: Teaching a Language Model to Think Like a Lawyer

**Links:** [arXiv](https://arxiv.org/abs/2212.01326)

Compares zero-shot, few-shot, chain-of-thought and fine-tuning on the COLIEE entailment task built from the Japanese bar exam (GPT-3), and adds prompts modeled on legal reasoning frameworks such as IRAC (Issue, Rule, Application, Conclusion). The best 2021 score, 0.8148 against a previous best of 0.7037, comes from one such framework (TRRAC), while the plain IRAC prompt (0.728) stays below plain zero-shot, and the best framework changes from one test year to the next. Few-shot is the most consistent; a legal-method prompt alone is weak evidence for structured legal reasoning (NLLP 2022).

[↑ Back to the list](#papers)

---

<a id="huang-2023"></a>

### Huang (2023): Lawyer LLaMA: Enhancing LLMs with Legal Knowledge

**Links:** [arXiv](https://arxiv.org/abs/2305.15062)

Proposes a framework to adapt LLMs to a specific domain, applied to Chinese law. Legal knowledge is injected during continual training, the model learns to apply it through instruction tuning on data written with legal experts, and a retrieval module adds relevant articles of law at inference to limit hallucinations. A small amount of expert-written data proves more valuable than large amounts of model-generated data.

[↑ Back to the list](#papers)

---

<a id="kang-2023"></a>

### Kang (2023): Can ChatGPT Perform Reasoning Using the IRAC Method in Analyzing Legal Scenarios Like a Lawyer?

**Links:** [arXiv](https://arxiv.org/abs/2310.14880) · [DOI](https://doi.org/10.18653/v1/2023.findings-emnlp.929)

Builds SIRAC, a corpus of 50 legal scenarios on Malaysian contract law and Australian social security law, each annotated with a full IRAC analysis, and asks ChatGPT to analyze them step by step, the issues being given. ChatGPT often reaches a plausible conclusion by a wrong path: of 40 reasoning paths, one had correct references; the analysis scores an F1 of 0.34, 0.52 with questions decomposed by hand and 0.66 with a similar worked example. Decomposition helps, but it was written by people, an upper bound for an automatic one (EMNLP 2023 Findings).

[↑ Back to the list](#papers)

---

<a id="ryu-2023"></a>

### Ryu (2023): Retrieval-based Evaluation for LLMs: A Case Study in Korean Legal QA

**Links:** [Link](https://aclanthology.org/2023.nllp-1.13)

Proposes Eval-RAG, a method to evaluate LLM-generated answers in specialized domains: a retriever collects documents related to the question, and the evaluator judges the validity of the answer against them, applying the RAG idea to evaluation. On Korean legal QA, combining Eval-RAG with existing LLM-based evaluators aligns better with lawyers' assessments and helps catch factual errors.

[↑ Back to the list](#papers)

---

<a id="cheong-2024"></a>

### Cheong (2024): (A)I Am Not a Lawyer, But...: Engaging Legal Experts towards Responsible LLM Policies for Legal Advice

**Links:** [arXiv](https://arxiv.org/abs/2402.01864)

Through workshops with 20 legal experts working on realistic queries, or cases, the authors study when and why LLMs should or should not answer legal questions. Experts point to factors such as who the user is, the nature of the query and its possible impact, and favor LLMs that help users frame their issue and point to resources over definitive advice, a case-based basis for responsible LLM policies.

[↑ Back to the list](#papers)

---

<a id="kalra-2024"></a>

### Kalra (2024): HyPA-RAG: A Hybrid Parameter Adaptive Retrieval-Augmented Generation System for AI Legal and Policy Applications

**Links:** [arXiv](https://arxiv.org/abs/2409.09046)

RAG for legal and policy texts suffers from retrieval errors, poor context integration and high operational costs. HyPA-RAG uses a query complexity classifier to adapt retrieval parameters, hybrid retrieval combining dense, sparse and knowledge-graph methods, and an evaluation framework with tailored question types and metrics. Tested on NYC Local Law 144 on automated employment decision tools, it improves accuracy and fidelity.

[↑ Back to the list](#papers)

---

<a id="magesh-2024"></a>

### Magesh (2024): Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools

**Links:** [arXiv](https://arxiv.org/abs/2405.20362) · [DOI](https://doi.org/10.1111/jels.12413)

First preregistered empirical evaluation of AI legal research tools whose providers claim that RAG makes them hallucination-free. Lexis+ AI and Thomson Reuters' Westlaw AI-Assisted Research and Ask Practical Law AI each hallucinate between 17% and 33% of the time: less than GPT-4, but far from zero. The paper proposes a typology of legal hallucinations and discusses lawyers' duty to supervise and verify AI outputs.

[↑ Back to the list](#papers)

---

<a id="pipitone-2024"></a>

### Pipitone (2024): LegalBench-RAG: A Benchmark for Retrieval-Augmented Generation in the Legal Domain

**Links:** [arXiv](https://arxiv.org/abs/2408.10343)

Existing legal benchmarks such as LegalBench test generation but not the retrieval step of RAG. LegalBench-RAG targets retrieval: systems must extract minimal, highly relevant text segments from legal documents such as contracts and NDAs, rather than whole documents or long chunks. It contains 6,858 query-answer pairs over a corpus of more than 79 million characters, annotated by legal experts.

[↑ Back to the list](#papers)

---

<a id="zhou-2024"></a>

### Zhou (2024): LawGPT: A Chinese Legal Knowledge-Enhanced Large Language Model

**Links:** [arXiv](https://arxiv.org/abs/2406.04614)

Proprietary models raise privacy issues for sensitive legal cases, while open models lack legal knowledge. LawGPT, an open-source model for Chinese legal applications, combines legal-oriented continued pre-training on large-scale Chinese legal documents with knowledge-driven instruction fine-tuning on legal tasks, and outperforms its open-source base model on legal benchmarks.

[↑ Back to the list](#papers)

---

<a id="li-2025"></a>

### Li (2025): LexRAG: Benchmarking Retrieval-Augmented Generation in Multi-Turn Legal Consultation Conversation

**Links:** [arXiv](https://arxiv.org/abs/2502.20640)

First benchmark for RAG in multi-turn legal consultations: 1,013 dialogues annotated by legal experts, each with five rounds of progressive questioning, and 17,228 candidate legal articles. It evaluates conversational knowledge retrieval and response generation, and comes with LexiT, a toolkit for building legal RAG systems, plus an LLM-as-judge evaluation pipeline.

[↑ Back to the list](#papers)

---

<a id="lima-2025"></a>

### Lima (2025): Poly-Vector Retrieval: Reference and Content Embeddings for Legal Documents

**Links:** [arXiv](https://arxiv.org/abs/2504.10508)

Users often cite norms by label or nickname, such as 'Article 5 of the Constitution', rather than by content, and legal texts are full of cross-references that act as pointers; content-only embeddings handle both poorly. Poly-Vector Retrieval gives each legal provision separate embeddings for its content and for its references (labels, names), improving retrieval over single-embedding RAG on Brazilian legislation.

[↑ Back to the list](#papers)

---

<a id="panchal-2025"></a>

### Panchal (2025): LawPal: A Retrieval Augmented Generation Based System for Enhanced Legal Accessibility in India

**Links:** [arXiv](https://arxiv.org/abs/2502.16573)

Access to legal knowledge in India is hindered by low awareness, misinformation and limited access to judicial resources. LawPal is a RAG-based legal chatbot that uses a FAISS vector store for fast retrieval over legal books, official documentation and the Indian Constitution, so that ordinary citizens get accurate, context-aware answers to legal questions.

[↑ Back to the list](#papers)

---

<a id="butler-2026"></a>

### Butler (2026): Legal RAG Bench: an end-to-end benchmark for legal RAG

**Links:** [arXiv](https://arxiv.org/abs/2603.01710)

End-to-end benchmark and evaluation method for legal RAG: 4,876 passages from the Victorian Criminal Charge Book and 100 complex, expert-written questions on criminal law and procedure, with long-form answers and supporting passages. A full factorial design and a hierarchical error decomposition attribute errors to retrieval, reasoning or hallucination: retrieval quality turns out to drive end-to-end performance, and most hallucinations stem from retrieval failures.

[↑ Back to the list](#papers)

---

<a id="das-2026"></a>

### Das (2026): Fine-grained Claim-level RAG Benchmark for Law

**Links:** [arXiv](https://arxiv.org/abs/2605.21071)

Introduces ClaimRAG-LAW, a legal RAG benchmark in French and English that, unlike earlier English-only, expert-centered benchmarks, covers questions from both legal experts and non-experts with diverse, realistic question types. Answers are evaluated at the claim level, a claim being a minimal self-contained factual statement, which separates retrieval failures from generation failures. Applied to state-of-the-art legal RAG systems, it exposes limitations in retrieval, generation and claim-level grounding.

[↑ Back to the list](#papers)

---

<a id="franzone-2026"></a>

### Franzone (2026): Building Legal Reward Models for Grounding and Abstention

**Links:** [arXiv](https://arxiv.org/abs/2609.14739)

Turns legal QA datasets into contextual preference pairs: the gold passage is mixed with distractors or removed, answers from several open models are labeled by LLM judges on answering, faithfulness, completeness and correctness, and the preferred response is the grounded one, or an abstention when the evidence is insufficient. This yields LegalRewardBench, mostly on Victorian (Australian) criminal law. Contextual DPO improves reward models' grounded judgments, but longer responses bias the scores: length-balanced pairs, legal and general together, give up to +25.6 points over the baseline, and gains transfer to US benchmarks (+16.2 on Housing Statute QA). The labels come from LLM judges, not legal experts.

[↑ Back to the list](#papers)

---

## See also

- [02. RAG Retrieval and Embeddings](02-rag-retrieval-and-embeddings.md)
- [08. Evaluation and Benchmarks](08-evaluation-and-benchmarks.md)
- [10. Legal AI - Formal Logic and Data Protection](10-legal-ai-formal-logic-and-data-protection.md)
