# 09. Legal AI - LLM RAG and Benchmarks

> 15 papers · 2020 to 2026

## Overview

Language models specialized in law, legal RAG systems, legal benchmarks and the responsibility of LLM legal advice.

## Key takeaways

- Domain adaptation: LEGAL-BERT, LexGLUE, then legal LLMs (LawGPT, Lawyer LLaMA) and legal prompt engineering.
- Legal RAG: complexity-adaptive parameters (HyPA-RAG), reference and content embeddings (Poly-Vector), access-to-justice chatbots (LawPal).
- Benchmarks: LegalBench-RAG (retrieval), LexRAG (multi-turn), Legal RAG Bench (end-to-end), claim-level (Das), Eval-RAG.
- Even commercial hallucination-free tools hallucinate (Magesh): fine-grained evaluation remains necessary.
- Legal experts call for responsible answering policies (Cheong).

## Papers

| Year | First author | Title | Links |
|---|---|---|---|
| 2020 | Chalkidis | LEGAL-BERT: The Muppets straight out of Law School | [arXiv](https://arxiv.org/abs/2010.02559) |
| 2021 | Chalkidis | LexGLUE: A Benchmark Dataset for Legal Language Understanding in English | [arXiv](https://arxiv.org/abs/2110.00976) |
| 2022 | Trautmann | Legal Prompt Engineering for Multilingual Legal Judgement Prediction | [arXiv](https://arxiv.org/abs/2212.02199) |
| 2023 | Huang | Lawyer LLaMA: Enhancing LLMs with Legal Knowledge | [arXiv](https://arxiv.org/abs/2305.15062) |
| 2023 | Ryu | Retrieval-based Evaluation for LLMs: A Case Study in Korean Legal QA | [Link](https://aclanthology.org/2023.nllp-1.13) |
| 2024 | Cheong | (A)I Am Not a Lawyer, But...: Engaging Legal Experts towards Responsible LLM Policies for Legal Advice | [arXiv](https://arxiv.org/abs/2402.01864) |
| 2024 | Kalra | HyPA-RAG: A Hybrid Parameter Adaptive Retrieval-Augmented Generation System for AI Legal and Policy Applications | [arXiv](https://arxiv.org/abs/2409.09046) |
| 2024 | Magesh | Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools | [arXiv](https://arxiv.org/abs/2405.20362) · [DOI](https://doi.org/10.1111/jels.12413) |
| 2024 | Pipitone | LegalBench-RAG: A Benchmark for Retrieval-Augmented Generation in the Legal Domain | [arXiv](https://arxiv.org/abs/2408.10343) |
| 2024 | Zhou | LawGPT: A Chinese Legal Knowledge-Enhanced Large Language Model | [arXiv](https://arxiv.org/abs/2406.04614) |
| 2025 | Li | LexRAG: Benchmarking Retrieval-Augmented Generation in Multi-Turn Legal Consultation Conversation | [arXiv](https://arxiv.org/abs/2502.20640) |
| 2025 | Lima | Poly-Vector Retrieval: Reference and Content Embeddings for Legal Documents | [arXiv](https://arxiv.org/abs/2504.10508) |
| 2025 | Panchal | LawPal: A Retrieval Augmented Generation Based System for Enhanced Legal Accessibility in India | [arXiv](https://arxiv.org/abs/2502.16573) |
| 2026 | Butler | Legal RAG Bench: an end-to-end benchmark for legal RAG | [arXiv](https://arxiv.org/abs/2603.01710) |
| 2026 | Das | Fine-grained Claim-level RAG Benchmark for Law | [arXiv](https://arxiv.org/abs/2605.21071) |

## Summaries

### Chalkidis (2020): LEGAL-BERT: The Muppets straight out of Law School

LEGAL-BERT: strategies to adapt BERT to law (as is, continued pre-training, from scratch); released models.

### Chalkidis (2021): LexGLUE: A Benchmark Dataset for Legal Language Understanding in English

LexGLUE: a legal language understanding benchmark in English (7 tasks).

### Trautmann (2022): Legal Prompt Engineering for Multilingual Legal Judgement Prediction

Zero-shot legal prompt engineering for multilingual legal judgement prediction (ECHR, Swiss Federal Supreme Court).

### Huang (2023): Lawyer LLaMA: Enhancing LLMs with Legal Knowledge

Lawyer LLaMA: legal knowledge injection during continual training, expert-written instruction tuning and retrieval to limit hallucinations.

### Ryu (2023): Retrieval-based Evaluation for LLMs: A Case Study in Korean Legal QA

Eval-RAG: judges the validity of generated text against retrieved documents; Korean legal QA case study.

### Cheong (2024): (A)I Am Not a Lawyer, But...: Engaging Legal Experts towards Responsible LLM Policies for Legal Advice

Workshops with 20 legal experts to define when and how an LLM should give legal advice.

### Kalra (2024): HyPA-RAG: A Hybrid Parameter Adaptive Retrieval-Augmented Generation System for AI Legal and Policy Applications

HyPA-RAG: hybrid RAG (dense, sparse, graph) with parameters adapted to query complexity; NYC Local Law 144 use case.

### Magesh (2024): Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools

Evaluation of commercial legal research tools (Lexis+, Westlaw): despite RAG, they hallucinate in 17% to 33% of cases.

### Pipitone (2024): LegalBench-RAG: A Benchmark for Retrieval-Augmented Generation in the Legal Domain

LegalBench-RAG: the first benchmark focused on the retrieval step of legal RAG (minimal, precise snippets).

### Zhou (2024): LawGPT: A Chinese Legal Knowledge-Enhanced Large Language Model

LawGPT: an open-source Chinese legal LLM (legal-oriented pre-training and supervised fine-tuning on legal tasks).

### Li (2025): LexRAG: Benchmarking Retrieval-Augmented Generation in Multi-Turn Legal Consultation Conversation

LexRAG: a RAG benchmark for multi-turn legal consultation (1,013 dialogues, 17,228 legal articles).

### Lima (2025): Poly-Vector Retrieval: Reference and Content Embeddings for Legal Documents

Poly-Vector Retrieval: separate embeddings for references (norm labels) and content of legal texts.

### Panchal (2025): LawPal: A Retrieval Augmented Generation Based System for Enhanced Legal Accessibility in India

LawPal: a RAG legal chatbot (FAISS) for access to law in India.

### Butler (2026): Legal RAG Bench: an end-to-end benchmark for legal RAG

Legal RAG Bench: an end-to-end benchmark (Victorian criminal law) with a full factorial design and hierarchical error decomposition.

### Das (2026): Fine-grained Claim-level RAG Benchmark for Law

A claim-level legal RAG benchmark for fine-grained analysis of retrieval and generation.

## See also

Related themes: 02, 08, 10.
