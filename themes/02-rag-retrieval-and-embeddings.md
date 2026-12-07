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

Combines a pre-trained seq2seq generator (BART) with a non-parametric memory, a dense vector index of Wikipedia queried by a neural retriever (DPR), trained end to end. Two variants condition on the same passages for the whole output (RAG-Sequence) or on different passages per token (RAG-Token). RAG sets the state of the art on three open-domain QA tasks and generates more specific and factual text than a parametric-only model.

### Gao (2022): Precise Zero-Shot Dense Retrieval without Relevance Labels

Zero-shot dense retrieval is hard without relevance labels. HyDE first asks an instruction-following LLM to write a hypothetical document answering the query, then encodes it with an unsupervised contrastive encoder and retrieves real documents close to that embedding. The fake document captures relevance patterns while the encoder filters out its false details. HyDE beats unsupervised baselines and rivals fine-tuned retrievers across tasks and languages.

### Asai (2023): Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection

Trains a single language model to retrieve on demand and to critique its own output with special reflection tokens: whether retrieval is needed, whether a passage is relevant, whether the answer is supported and how useful it is. At inference these tokens make the model controllable. Self-RAG outperforms ChatGPT and retrieval-augmented Llama 2 on open-domain QA, reasoning and fact verification, with better citation accuracy.

### Gao (2023): Retrieval-Augmented Generation for Large Language Models: A Survey

Widely cited survey that organizes RAG into three paradigms: naive, advanced and modular. It reviews the retrieval, generation and augmentation components and the techniques used in each (query rewriting, chunking, reranking, iterative and adaptive retrieval), then evaluation frameworks and benchmarks. It ends with open challenges such as robustness, long context and multimodal RAG.

### Auer (2024): Docling Technical Report

Technical report of Docling, an MIT-licensed open-source package that converts PDF documents into structured, machine-readable formats such as Markdown and JSON. It relies on specialized AI models for layout analysis (trained on DocLayNet) and table structure recognition (TableFormer), and runs efficiently on commodity hardware. Its modular code makes it easy to extend, and it is widely used for RAG ingestion.

### Cao (2024): Recent Advances in Text Embedding: A Comprehensive Review of Top-Performing Methods on the MTEB Benchmark

Reviews the top-performing universal text embedding models on the MTEB benchmark. It attributes recent progress to more, better and more diverse training data, LLM-generated synthetic data and LLMs used as backbones, and compares the training strategies and architectures of leading models. It also discusses the limits of current embeddings and of MTEB itself.

### Chen (2024): M3-Embedding: Multi-Linguality, Multi-Functionality, Multi-Granularity Text Embeddings Through Self-Knowledge Distillation

BGE-M3 is a single embedding model that supports over 100 languages, inputs from sentences up to 8,192 tokens, and three retrieval functions at once: dense, sparse (lexical) and multi-vector. It is trained with self-knowledge distillation, where the relevance scores of the three functions are combined into a teacher signal, plus efficient batching for long inputs. It sets new results on multilingual, cross-lingual and long-document retrieval.

### Gao (2024): Modular RAG: Transforming RAG Systems into LEGO-like Reconfigurable Frameworks

Argues that the retrieve-then-generate pipeline no longer describes recent RAG systems and proposes Modular RAG: a three-level structure of modules, sub-modules and operators that can be reconfigured like LEGO bricks. It identifies the main flow patterns (linear, conditional, branching, looping) and maps existing methods onto them, giving a shared vocabulary to design and compare RAG systems.

### Yan (2024): Corrective Retrieval Augmented Generation

Addresses what happens when retrieval goes wrong. A lightweight retrieval evaluator scores the documents returned for a query and triggers one of three actions: keep them after refinement, discard them and fall back on web search, or combine both. A decompose-then-recompose step filters out irrelevant content. CRAG is plug-and-play and improves several RAG approaches on short- and long-form generation tasks.

### Zhao (2024): Towards Multi-Source Retrieval-Augmented Generation via Synergizing Reasoning and Preference-Driven Retrieval

Adaptive RAG systems struggle to choose among several retrieval sources. MSPR combines a reasoning agent that decides when and what to retrieve with preference-driven retrieval that picks the right source (for example a local corpus before the web), plus a corrective step that checks answer quality before stopping. It outperforms adaptive RAG baselines on multi-source QA benchmarks.

### Guo (2025): RAG-Anything: All-in-One RAG Framework

Real knowledge bases mix text, images, tables and equations, yet most RAG frameworks only handle text. RAG-Anything treats each element as an interconnected knowledge entity and builds a dual graph that captures both cross-modal relations and textual semantics, then retrieves with hybrid structural and semantic matching. It performs especially well on long, complex multimodal documents.

### Li (2025): Towards Agentic RAG with Deep Reasoning: A Survey of RAG-Reasoning Systems in LLMs

Survey that unifies retrieval and reasoning. It first shows how advanced reasoning improves each stage of RAG (reasoning-enhanced RAG), then how retrieved knowledge supplies missing premises for complex inference (RAG-enhanced reasoning), and finally highlights synergized frameworks in which agentic LLMs iteratively interleave search and reasoning, as in deep research systems. Includes datasets, open-source implementations and future directions.

### Reza (2025): Small Models, Big Support: A Local LLM Framework for Educator-Centric Content Creation and Assessment with RAG and CAG

Presents an open-source framework that lets educators use small (3B to 7B parameter), locally deployed LLMs to create teaching material and assess students, avoiding the cost, privacy and control issues of cloud systems. It combines retrieval-augmented generation with cache-augmented generation over course documents, and its evaluation suggests that well-grounded small local models can give useful support to teachers.

### Singh (2025): Agentic Retrieval-Augmented Generation: A Survey on Agentic RAG

Survey of agentic RAG, where autonomous agents are embedded in the RAG pipeline and use planning, reflection, tool use and multi-agent collaboration to adapt retrieval to the task. It proposes a taxonomy of architectures (single-agent, multi-agent, hierarchical, corrective, adaptive, graph-based) and reviews applications in healthcare, finance and education, together with open challenges.

### Wu (2025): MultiRAG: A Knowledge-guided Framework for Mitigating Hallucination in Multi-source Retrieval Augmented Generation

Shows that adding retrieval sources can increase hallucinations, because multi-source data is sparse and sources contradict each other. MultiRAG builds multi-source line graphs to aggregate logical relations across knowledge sources, and a multi-level confidence computation to filter out unreliable sources and inconsistent information. It reduces hallucinations on multi-domain and multi-hop QA benchmarks.

### Zhang (2025): Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models

Embedding and reranking models built on Qwen3 foundation models, in 0.6B, 4B and 8B sizes. Training combines large-scale weakly supervised pre-training on synthetic pairs generated by Qwen3 itself, supervised fine-tuning on high-quality data, and model merging for robustness. The series ranks at the top of the multilingual MTEB leaderboard and is released under Apache 2.0.

### Nassar (2026): Granite Docling V2: Technical Report

Presents Granite Docling V2, two compact vision-language models (500M and 2B) built on the principle that a document representation should preserve its structure as well as its text. Each model converts a page image directly into DocLang, a markup in which every element carries its type, its position on the page and its place in the reading order, from headings to tables and formulas. Designed for document conversion pipelines such as Docling.

### Wampler (2026): Engineering the RAG Stack: A Comprehensive Review of the Architecture and Trust Frameworks for RAG Systems

Systematic literature review of RAG from 2018 to 2025, covering academic studies, industrial applications and real deployments. It compares fusion mechanisms, retrieval strategies and orchestration approaches with quantitative assessments, and adds a trust perspective (security, privacy, governance, evaluation). Written as a practical guide for engineers building production RAG stacks.

### Wedge (2026): Reducing Hallucinations in Complex Question Answering using Simple Graph-based Retrieval-Augmented Generation

Complex questions that are multi-hop, multi-entity and cross-document are where RAG still hallucinates. The authors build an agentic system that combines vector search with graph query tools over a lightweight graph with a simple schema, built from a curated subset of English Wikipedia. On MoNaCo, a hard Wikipedia QA benchmark, the graph tools raise the precision and recall of factual correctness, halve the number of hallucinated answers and give the best fine-grained truthfulness score, for a modest increase in tokens.

## See also

Related themes: 03, 04 (RL applied to RAG), 08, 09.
