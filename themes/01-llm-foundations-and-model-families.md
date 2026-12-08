# 01. LLM Foundations and Model Families

> 17 papers · 2013 to 2026

## Overview

Foundational papers (word2vec, Transformer, BERT, GPT), scaling laws and technical reports of the major model families (Llama, Qwen, Mixtral, DeepSeek, Apertus), plus Mixture-of-Experts architectures, the Nested Learning paradigm and the energy cost of training.

## Key takeaways

- From word embeddings (2013) to the Transformer (2017), then large-scale pre-training: encoder (BERT) vs. decoder (GPT).
- Scaling laws (Kaplan, Gopher): loss follows a power law in model size, data and compute, which guides budget allocation.
- Mixture-of-Experts (Mixtral, surveys) increases capacity at near-constant inference cost; Qwen3 and Llama 4 adopt it.
- Reasoning can emerge from pure RL (DeepSeek-R1); Qwen3 unifies thinking and non-thinking modes in one model.
- Apertus: an open and compliant Swiss LLM (opt-out respect, massive multilinguality), relevant for European projects.
- Sparse models and datacenter choice sharply reduce the carbon footprint of training (Patterson).

## Papers

Click a title to read its summary.

| Year | First author | Title | Links |
|---|---|---|---|
| 2013 | Mikolov | [Efficient Estimation of Word Representations in Vector Space](#mikolov-2013) | [arXiv](https://arxiv.org/abs/1301.3781) |
| 2017 | Vaswani | [Attention Is All You Need](#vaswani-2017) | [arXiv](https://arxiv.org/abs/1706.03762) |
| 2018 | Devlin | [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](#devlin-2018) | [arXiv](https://arxiv.org/abs/1810.04805) |
| 2018 | Radford | [Improving Language Understanding by Generative Pre-Training](#radford-2018) | [Link](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) |
| 2020 | Kaplan | [Scaling Laws for Neural Language Models](#kaplan-2020) | [arXiv](https://arxiv.org/abs/2001.08361) |
| 2021 | Patterson | [Carbon Emissions and Large Neural Network Training](#patterson-2021) | [arXiv](https://arxiv.org/abs/2104.10350) |
| 2021 | Rae | [Scaling Language Models: Methods, Analysis & Insights from Training Gopher](#rae-2021) | [arXiv](https://arxiv.org/abs/2112.11446) |
| 2023 | Touvron | [Llama 2: Open Foundation and Fine-Tuned Chat Models](#touvron-2023) | [arXiv](https://arxiv.org/abs/2307.09288) |
| 2024 | Cai | [A Survey on Mixture of Experts in Large Language Models](#cai-2024) | [arXiv](https://arxiv.org/abs/2407.06204) |
| 2024 | Jiang | [Mixtral of Experts](#jiang-2024) | [arXiv](https://arxiv.org/abs/2401.04088) |
| 2025 | Abdulla | [Evolution of Meta's LLaMA Models and Parameter-Efficient Fine-Tuning of Large Language Models: A Survey](#abdulla-2025) | [arXiv](https://arxiv.org/abs/2510.12178) |
| 2025 | Behrouz | [Nested Learning: The Illusion of Deep Learning Architectures](#behrouz-2025) | [arXiv](https://arxiv.org/abs/2512.24695) |
| 2025 | DeepSeek-AI | [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](#deepseek-ai-2025) | [arXiv](https://arxiv.org/abs/2501.12948) |
| 2025 | Project Apertus | [Apertus: Democratizing Open and Compliant LLMs for Global Language Environments](#project-apertus-2025) | [arXiv](https://arxiv.org/abs/2509.14233) |
| 2025 | Qwen Team | [Qwen3 Technical Report](#qwen-team-2025) | [arXiv](https://arxiv.org/abs/2505.09388) |
| 2025 | Zhang | [Mixture of Experts in Large Language Models](#zhang-2025) | [arXiv](https://arxiv.org/abs/2507.11181) |
| 2026 | Panferov | [LLM Family Expansion via Distillation and Quantization](#panferov-2026) | [arXiv](https://arxiv.org/abs/2605.29128) |

## Summaries

<a id="mikolov-2013"></a>

### Mikolov (2013): Efficient Estimation of Word Representations in Vector Space

**Links:** [arXiv](https://arxiv.org/abs/1301.3781)

Introduces two log-linear architectures, CBOW and Skip-gram, that learn continuous word vectors from very large corpora at a fraction of the cost of earlier neural language models. Vectors trained on 1.6 billion words in under a day capture syntactic and semantic regularities, measured with a new word-analogy test set. The ancestor of the dense embeddings used in retrieval.

[↑ Back to the list](#papers)

---

<a id="vaswani-2017"></a>

### Vaswani (2017): Attention Is All You Need

**Links:** [arXiv](https://arxiv.org/abs/1706.03762)

Proposes the Transformer, a sequence-to-sequence architecture that drops recurrence and convolutions and relies only on multi-head self-attention with positional encodings. On WMT 2014 English-German and English-French translation it sets new BLEU records while training much faster, because attention is fully parallelizable. This architecture underlies virtually every modern LLM.

[↑ Back to the list](#papers)

---

<a id="devlin-2018"></a>

### Devlin (2018): BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding

**Links:** [arXiv](https://arxiv.org/abs/1810.04805)

Pre-trains a deep bidirectional Transformer encoder on unlabeled text with two objectives: masked language modeling and next-sentence prediction. The pre-trained model is then fine-tuned with a single extra output layer for each downstream task. BERT set new state-of-the-art results on eleven NLP benchmarks, including GLUE and SQuAD, and made pre-train-then-fine-tune the default recipe.

[↑ Back to the list](#papers)

---

<a id="radford-2018"></a>

### Radford (2018): Improving Language Understanding by Generative Pre-Training

**Links:** [Link](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf)

Shows that generative pre-training of a Transformer decoder on a large unlabeled corpus, followed by discriminative fine-tuning with task-aware input transformations, transfers well to language understanding. With minimal architecture changes it improves the state of the art on 9 of 12 tasks (entailment, QA, semantic similarity, classification). The first model of the GPT line.

[↑ Back to the list](#papers)

---

<a id="kaplan-2020"></a>

### Kaplan (2020): Scaling Laws for Neural Language Models

**Links:** [arXiv](https://arxiv.org/abs/2001.08361)

Measures how the cross-entropy loss of Transformer language models depends on parameters, dataset size and training compute: each follows a power law over more than seven orders of magnitude, while width or depth matter little. Simple equations predict overfitting and training speed and give the compute-optimal allocation, which favors very large models trained on comparatively modest data and stopped before convergence.

[↑ Back to the list](#papers)

---

<a id="patterson-2021"></a>

### Patterson (2021): Carbon Emissions and Large Neural Network Training

**Links:** [arXiv](https://arxiv.org/abs/2104.10350)

Estimates the energy use and carbon footprint of training T5, Meena, GShard, Switch Transformer and GPT-3, and corrects earlier estimates for neural architecture search. Large but sparsely activated models, efficient datacenters, ML accelerators and low-carbon grid locations can together cut emissions by roughly 100 to 1,000 times. The authors call for reporting energy and CO2e as a standard metric.

[↑ Back to the list](#papers)

---

<a id="rae-2021"></a>

### Rae (2021): Scaling Language Models: Methods, Analysis & Insights from Training Gopher

**Links:** [arXiv](https://arxiv.org/abs/2112.11446)

DeepMind trains a family of Transformer models up to 280B parameters (Gopher) and evaluates them on 152 tasks. Scale brings large gains in reading comprehension, fact-checking and toxic-language identification, but much smaller ones in logical and mathematical reasoning. The report also analyzes the training data, toxicity and bias, and discusses the safety of language models.

[↑ Back to the list](#papers)

---

<a id="touvron-2023"></a>

### Touvron (2023): Llama 2: Open Foundation and Fine-Tuned Chat Models

**Links:** [arXiv](https://arxiv.org/abs/2307.09288)

Meta releases pre-trained and chat-tuned models from 7B to 70B parameters. Llama 2-Chat is aligned through supervised fine-tuning and RLHF with separate helpfulness and safety reward models. It outperforms open chat models on most benchmarks and, in human evaluations of helpfulness and safety, comes close to closed models; the paper documents its safety work in detail.

[↑ Back to the list](#papers)

---

<a id="cai-2024"></a>

### Cai (2024): A Survey on Mixture of Experts in Large Language Models

**Links:** [arXiv](https://arxiv.org/abs/2407.06204)

Systematic survey of Mixture-of-Experts in LLMs. Its taxonomy covers algorithm design (gating functions, expert networks, routing and training strategies), system design (computation, communication and storage for distributed training and inference) and applications. A useful map of the design choices behind sparse models such as Mixtral, DeepSeek-MoE or Qwen3-MoE.

[↑ Back to the list](#papers)

---

<a id="jiang-2024"></a>

### Jiang (2024): Mixtral of Experts

**Links:** [arXiv](https://arxiv.org/abs/2401.04088)

Mixtral 8x7B keeps Mistral 7B's architecture but replaces each feed-forward block with 8 experts; a router selects 2 experts per token at every layer. Each token thus has access to 47B parameters while only 13B are active at inference. Trained with a 32k context, it matches or beats Llama 2 70B and GPT-3.5 on most benchmarks, especially math, code and multilingual tasks.

[↑ Back to the list](#papers)

---

<a id="abdulla-2025"></a>

### Abdulla (2025): Evolution of Meta's LLaMA Models and Parameter-Efficient Fine-Tuning of Large Language Models: A Survey

**Links:** [arXiv](https://arxiv.org/abs/2510.12178)

Survey of Meta's LLaMA family from LLaMA 1 to LLaMA 4, from 7B up to 288B parameters, including Mixture-of-Experts and natively multimodal variants, with their architectures and performance. It then reviews parameter-efficient fine-tuning methods applied to LLaMA, such as LoRA and QLoRA, comparing their mechanisms, costs and use cases, and closes with open challenges.

[↑ Back to the list](#papers)

---

<a id="behrouz-2025"></a>

### Behrouz (2025): Nested Learning: The Illusion of Deep Learning Architectures

**Links:** [arXiv](https://arxiv.org/abs/2512.24695)

Proposes Nested Learning, a paradigm that views a model as a set of nested, multi-level optimization problems, each with its own context flow and update frequency. Under this lens, optimizers such as Adam act as associative memories that compress gradients, and in-context learning emerges from compressing context. The authors derive deep optimizers, a continuum memory system and a self-modifying architecture (HOPE) with promising results on language modeling, continual learning and long-context reasoning.

[↑ Back to the list](#papers)

---

<a id="deepseek-ai-2025"></a>

### DeepSeek-AI (2025): DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning

**Links:** [arXiv](https://arxiv.org/abs/2501.12948)

Shows that reasoning can be incentivized by large-scale reinforcement learning without human-annotated reasoning traces: DeepSeek-R1-Zero, trained with GRPO on verifiable rewards, develops self-verification and long chains of thought. DeepSeek-R1 adds a small cold-start dataset and multi-stage training to improve readability, reaching performance comparable to OpenAI o1 on math and code; its reasoning is then distilled into smaller dense models.

[↑ Back to the list](#papers)

---

<a id="project-apertus-2025"></a>

### Project Apertus (2025): Apertus: Democratizing Open and Compliant LLMs for Global Language Environments

**Links:** [arXiv](https://arxiv.org/abs/2509.14233)

Technical report of Apertus, fully open LLMs (8B and 70B) from the Swiss AI initiative, designed around data compliance and multilinguality. Pre-training uses only openly available data, retroactively respects robots.txt opt-outs and filters personal and toxic content, with a Goldfish objective to limit verbatim memorization. Trained on 15T tokens covering over 1,800 languages, the models ship with weights, data recipes and code.

[↑ Back to the list](#papers)

---

<a id="qwen-team-2025"></a>

### Qwen Team (2025): Qwen3 Technical Report

**Links:** [arXiv](https://arxiv.org/abs/2505.09388)

Technical report of Qwen3, dense and MoE models from 0.6B to 235B parameters. A single model integrates a thinking mode for multi-step reasoning and a non-thinking mode for fast answers, with a thinking budget to trade latency for quality. Knowledge from the flagship models is distilled into the small ones, and language coverage grows from 29 to 119 languages and dialects.

[↑ Back to the list](#papers)

---

<a id="zhang-2025"></a>

### Zhang (2025): Mixture of Experts in Large Language Models

**Links:** [arXiv](https://arxiv.org/abs/2507.11181)

Review of the MoE architecture in large language models: theoretical foundations, expert gating and routing, hierarchical and sparse configurations, meta-learning, multimodal and multitask settings, and real-world deployments. It summarizes the benefits (more capacity at little extra compute, specialization) and the open problems: expert diversity, load balancing, calibration and inference efficiency.

[↑ Back to the list](#papers)

---

<a id="panferov-2026"></a>

### Panferov (2026): LLM Family Expansion via Distillation and Quantization

**Links:** [arXiv](https://arxiv.org/abs/2605.29128)

Validates pre-training distillation and quantization as a cheap way to extend an open model family to new sizes and hardware formats. Starting from the open-recipe Apertus 8B, the authors distill Apertus-v1.1 models of 0.5B, 1.5B and 4B parameters on 1.7T permissively licensed tokens, using the teacher's logits for faster convergence and better accuracy with far less compute. Quantization along the Pareto frontier of compression methods then fills the gaps between sizes at even lower cost.

[↑ Back to the list](#papers)

---

## See also

- [02. RAG Retrieval and Embeddings](02-rag-retrieval-and-embeddings.md)
- [04. Post-training - RL RLHF and Fine-tuning](04-post-training-rl-rlhf-and-fine-tuning.md)
