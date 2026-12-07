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

| Year | First author | Title | Links |
|---|---|---|---|
| 2013 | Mikolov | Efficient Estimation of Word Representations in Vector Space | [arXiv](https://arxiv.org/abs/1301.3781) |
| 2017 | Vaswani | Attention Is All You Need | [arXiv](https://arxiv.org/abs/1706.03762) |
| 2018 | Devlin | BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding | [arXiv](https://arxiv.org/abs/1810.04805) |
| 2018 | Radford | Improving Language Understanding by Generative Pre-Training | [Link](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) |
| 2020 | Kaplan | Scaling Laws for Neural Language Models | [arXiv](https://arxiv.org/abs/2001.08361) |
| 2021 | Patterson | Carbon Emissions and Large Neural Network Training | [arXiv](https://arxiv.org/abs/2104.10350) |
| 2021 | Rae | Scaling Language Models: Methods, Analysis & Insights from Training Gopher | [arXiv](https://arxiv.org/abs/2112.11446) |
| 2023 | Touvron | Llama 2: Open Foundation and Fine-Tuned Chat Models | [arXiv](https://arxiv.org/abs/2307.09288) |
| 2024 | Cai | A Survey on Mixture of Experts in Large Language Models | [arXiv](https://arxiv.org/abs/2407.06204) |
| 2024 | Jiang | Mixtral of Experts | [arXiv](https://arxiv.org/abs/2401.04088) |
| 2025 | Abdulla | Evolution of Meta's LLaMA Models and Parameter-Efficient Fine-Tuning of Large Language Models: A Survey | [arXiv](https://arxiv.org/abs/2510.12178) |
| 2025 | Behrouz | Nested Learning: The Illusion of Deep Learning Architectures | [arXiv](https://arxiv.org/abs/2512.24695) |
| 2025 | DeepSeek-AI | DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning | [arXiv](https://arxiv.org/abs/2501.12948) |
| 2025 | Project Apertus | Apertus: Democratizing Open and Compliant LLMs for Global Language Environments | [arXiv](https://arxiv.org/abs/2509.14233) |
| 2025 | Qwen Team | Qwen3 Technical Report | [arXiv](https://arxiv.org/abs/2505.09388) |
| 2025 | Zhang | Mixture of Experts in Large Language Models | [arXiv](https://arxiv.org/abs/2507.11181) |
| 2026 | Panferov | LLM Family Expansion via Distillation and Quantization | [arXiv](https://arxiv.org/abs/2605.29128) |

## Summaries

### Mikolov (2013): Efficient Estimation of Word Representations in Vector Space

Word2vec: the CBOW and Skip-gram architectures learn high-quality word vectors at low compute cost.

### Vaswani (2017): Attention Is All You Need

Introduces the Transformer, built entirely on attention with no recurrence or convolution; better translation quality and far more parallelizable.

### Devlin (2018): BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding

BERT: deep bidirectional pre-training (masked LM and next-sentence prediction), then fine-tuning with a single output layer; state of the art on GLUE and SQuAD.

### Radford (2018): Improving Language Understanding by Generative Pre-Training

GPT-1: unsupervised generative pre-training of a Transformer decoder, followed by task-specific discriminative fine-tuning.

### Kaplan (2020): Scaling Laws for Neural Language Models

Loss follows a power law in model size, data and compute; larger models are more sample-efficient.

### Patterson (2021): Carbon Emissions and Large Neural Network Training

Energy and carbon footprint of T5, Meena, GShard, Switch and GPT-3; sparse models, datacenter and hardware choices cut CO2e by 100 to 1,000 times.

### Rae (2021): Scaling Language Models: Methods, Analysis & Insights from Training Gopher

Gopher (280B, DeepMind): effect of scale across 152 tasks, large gains in knowledge and smaller ones in reasoning; analysis of toxicity and bias.

### Touvron (2023): Llama 2: Open Foundation and Fine-Tuned Chat Models

Llama 2 (7B to 70B) and Llama 2-Chat: pre-training, SFT and RLHF with a focus on safety; competitive open models.

### Cai (2024): A Survey on Mixture of Experts in Large Language Models

Survey of Mixture-of-Experts: algorithm design (gating, experts), systems and applications, with a full taxonomy.

### Jiang (2024): Mixtral of Experts

Mixtral 8x7B: sparse MoE routing each token to 2 of 8 experts (47B parameters, 13B active); matches or beats Llama 2 70B.

### Abdulla (2025): Evolution of Meta's LLaMA Models and Parameter-Efficient Fine-Tuning of Large Language Models: A Survey

Review of LLaMA 1 to 4 (MoE, multimodal) and of the PEFT methods applied to them (LoRA, QLoRA, adapters, etc.).

### Behrouz (2025): Nested Learning: The Illusion of Deep Learning Architectures

Nested Learning: a model seen as a set of nested, multi-level optimization problems; directions for continual learning and memory (HOPE architecture).

### DeepSeek-AI (2025): DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning

Reasoning emerges from pure RL (GRPO) without annotated traces (R1-Zero), followed by a multi-stage pipeline and distillation into small models.

### Project Apertus (2025): Apertus: Democratizing Open and Compliant LLMs for Global Language Environments

Apertus: fully open Swiss LLMs (8B and 70B) built for compliance (retroactive opt-out respect, personal data filtering), covering over 1,800 languages.

### Qwen Team (2025): Qwen3 Technical Report

Qwen3 (0.6B to 235B, dense and MoE): unified thinking and non-thinking modes with a thinking budget; 119 languages.

### Zhang (2025): Mixture of Experts in Large Language Models

Review of MoE in LLMs: gating and routing, hierarchical and sparse configurations, multimodal use, deployments and open challenges.

### Panferov (2026): LLM Family Expansion via Distillation and Quantization

Expands a model family through pre-training distillation (teacher logits) and quantization, cutting the cost of new model sizes.

## See also

Related themes: 02, 04.
