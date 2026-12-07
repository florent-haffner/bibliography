# 02. RAG Retrieval and Embeddings

> 19 papers · 2020 to 2026

## Overview

Retrieval-augmented generation: the founding paper, surveys, advanced variants (corrective, self-reflective, multi-source, graph-based, multimodal, agentic), embedding and reranking models, and document ingestion (Docling).

## Key takeaways

- Evolution: naive RAG, then advanced, then modular (Gao 2024), then agentic (Singh, Li 2025).
- Robustness: grade retrieved passages before generating (CRAG), or decide when to retrieve and critique outputs (Self-RAG).
- Multi-source: pick the right source at the right time (MSPR) and resolve conflicts between sources (MultiRAG).
- Embeddings: HyDE for zero-shot retrieval; BGE-M3 (dense, sparse, multi-vector) and Qwen3 Embedding for multilingual use.
- Ingestion: PDF parsing quality (Docling, Granite Docling V2) conditions the whole pipeline.
- Small local models (3B to 7B) with RAG/CAG are viable when privacy matters (Reza).

## Papers

| Year | First author | Title | Links |
|---|---|---|---|
| 2020 | Lewis | Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks | [arXiv](https://arxiv.org/abs/2005.11401) |
| 2022 | Gao | Precise Zero-Shot Dense Retrieval without Relevance Labels | [arXiv](https://arxiv.org/abs/2212.10496) |
| 2023 | Asai | Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection | [arXiv](https://arxiv.org/abs/2310.11511) |
| 2023 | Gao | Retrieval-Augmented Generation for Large Language Models: A Survey | [arXiv](https://arxiv.org/abs/2312.10997) |
| 2024 | Auer | Docling Technical Report | [arXiv](https://arxiv.org/abs/2408.09869) |
| 2024 | Cao | Recent Advances in Text Embedding: A Comprehensive Review of Top-Performing Methods on the MTEB Benchmark | [arXiv](https://arxiv.org/abs/2406.01607) |
| 2024 | Chen | M3-Embedding: Multi-Linguality, Multi-Functionality, Multi-Granularity Text Embeddings Through Self-Knowledge Distillation | [arXiv](https://arxiv.org/abs/2402.03216) |
| 2024 | Gao | Modular RAG: Transforming RAG Systems into LEGO-like Reconfigurable Frameworks | [arXiv](https://arxiv.org/abs/2407.21059) |
| 2024 | Yan | Corrective Retrieval Augmented Generation | [arXiv](https://arxiv.org/abs/2401.15884) |
| 2024 | Zhao | Towards Multi-Source Retrieval-Augmented Generation via Synergizing Reasoning and Preference-Driven Retrieval | [arXiv](https://arxiv.org/abs/2411.00689) |
| 2025 | Guo | RAG-Anything: All-in-One RAG Framework | [arXiv](https://arxiv.org/abs/2510.12323) |
| 2025 | Li | Towards Agentic RAG with Deep Reasoning: A Survey of RAG-Reasoning Systems in LLMs | [arXiv](https://arxiv.org/abs/2507.09477) |
| 2025 | Reza | Small Models, Big Support: A Local LLM Framework for Educator-Centric Content Creation and Assessment with RAG and CAG | [arXiv](https://arxiv.org/abs/2506.05925) |
| 2025 | Singh | Agentic Retrieval-Augmented Generation: A Survey on Agentic RAG | [arXiv](https://arxiv.org/abs/2501.09136) |
| 2025 | Wu | MultiRAG: A Knowledge-guided Framework for Mitigating Hallucination in Multi-source Retrieval Augmented Generation | [arXiv](https://arxiv.org/abs/2508.03553) |
| 2025 | Zhang | Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models | [arXiv](https://arxiv.org/abs/2506.05176) |
| 2026 | Nassar | Granite Docling V2: Technical Report | [arXiv](https://arxiv.org/abs/2611.37727) |
| 2026 | Wampler | Engineering the RAG Stack: A Comprehensive Review of the Architecture and Trust Frameworks for RAG Systems | [arXiv](https://arxiv.org/abs/2601.05264) |
| 2026 | Wedge | Reducing Hallucinations in Complex Question Answering using Simple Graph-based Retrieval-Augmented Generation | [arXiv](https://arxiv.org/abs/2606.05901) |

## Summaries

### Lewis (2020): Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks

The founding RAG paper: a seq2seq generator with non-parametric memory (Wikipedia index, DPR), in RAG-Sequence and RAG-Token variants.

### Gao (2022): Precise Zero-Shot Dense Retrieval without Relevance Labels

HyDE: generate a hypothetical document with an LLM and encode it for zero-shot dense retrieval without relevance labels.

### Asai (2023): Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection

Self-RAG: the model decides when to retrieve and critiques its own generations through reflection tokens.

### Gao (2023): Retrieval-Augmented Generation for Large Language Models: A Survey

Reference survey: naive, advanced and modular paradigms; retrieval, generation and augmentation; evaluation.

### Auer (2024): Docling Technical Report

Docling: an open-source (MIT) PDF conversion package with layout analysis (DocLayNet) and table structure recognition (TableFormer).

### Cao (2024): Recent Advances in Text Embedding: A Comprehensive Review of Top-Performing Methods on the MTEB Benchmark

Review of the top-ranked universal text embeddings on MTEB: data, LLM backbones, training methods.

### Chen (2024): M3-Embedding: Multi-Linguality, Multi-Functionality, Multi-Granularity Text Embeddings Through Self-Knowledge Distillation

BGE-M3: a single model for dense, sparse and multi-vector retrieval, over 100 languages, up to 8,192 tokens; self-distillation.

### Gao (2024): Modular RAG: Transforming RAG Systems into LEGO-like Reconfigurable Frameworks

Modular RAG: breaks RAG into reconfigurable modules and operators and describes flow patterns (linear, conditional, branching, looping).

### Yan (2024): Corrective Retrieval Augmented Generation

CRAG: a lightweight evaluator grades retrieved documents and triggers correction, web search or decompose-then-recompose.

### Zhao (2024): Towards Multi-Source Retrieval-Augmented Generation via Synergizing Reasoning and Preference-Driven Retrieval

MSPR: multi-source adaptive RAG that reasons about when and what to retrieve and which source to use.

### Guo (2025): RAG-Anything: All-in-One RAG Framework

A unified multimodal RAG framework (text, images, tables, equations) with a dual knowledge graph.

### Li (2025): Towards Agentic RAG with Deep Reasoning: A Survey of RAG-Reasoning Systems in LLMs

Survey linking RAG and reasoning: reasoning-enhanced RAG, RAG-enhanced reasoning, and synergized agentic systems.

### Reza (2025): Small Models, Big Support: A Local LLM Framework for Educator-Centric Content Creation and Assessment with RAG and CAG

Open-source framework for teachers using small local LLMs (3B to 7B) that combines RAG and CAG to create and assess content.

### Singh (2025): Agentic Retrieval-Augmented Generation: A Survey on Agentic RAG

Survey of agentic RAG: autonomous agents (planning, reflection, tools, multi-agent) built into the RAG pipeline; taxonomy.

### Wu (2025): MultiRAG: A Knowledge-guided Framework for Mitigating Hallucination in Multi-source Retrieval Augmented Generation

MultiRAG: multi-source knowledge graphs and source reliability estimation to limit hallucinations caused by conflicts.

### Zhang (2025): Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models

Qwen3 Embedding and Reranker series: multi-stage training, LLM-generated synthetic data, model merging; top of multilingual MTEB.

### Nassar (2026): Granite Docling V2: Technical Report

Granite Docling V2 (500M and 2B): compact VLMs that turn a page into DocLang, a structured representation (type, position, reading order).

### Wampler (2026): Engineering the RAG Stack: A Comprehensive Review of the Architecture and Trust Frameworks for RAG Systems

Engineering-oriented systematic review (2018 to 2025): RAG architectures, retrieval strategies, fusion and orchestration; a practical guide.

### Wedge (2026): Reducing Hallucinations in Complex Question Answering using Simple Graph-based Retrieval-Augmented Generation

A simple, lightweight graph-based RAG to reduce hallucinations in complex QA.

## See also

Related themes: 03, 04 (RL applied to RAG), 08, 09.
