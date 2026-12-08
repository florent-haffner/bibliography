# 04. Post-training - RL RLHF and Fine-tuning

> 15 papers · 2017 to 2026

## Overview

Reinforcement learning from human preferences, RLHF algorithms and frameworks, supervised and parameter-efficient fine-tuning (LoRA), and RL applied to optimizing RAG.

## Key takeaways

- RLHF lineage: Christiano (2017), Stiennon (summarization), then the Kaufmann survey and Lambert's book as references.
- Critic-free algorithms (GRPO, RLOO, REINFORCE++); OpenRLHF as a practical framework.
- Reinforcement fine-tuning forgets less than SFT in continual post-training (Lai); offline RL cuts costs for code models (Wu).
- LoRA remains the baseline PEFT method; beware of fine-tuning data extraction through backdoors (Zhang 2025).
- RL for RAG: step-by-step reasoning and retrieval (R3-RAG), aligning the retriever with the final answer, multi-agent partitions (M-RAG).

## Papers

Click a title to read its summary.

| Year | First author | Title | Links |
|---|---|---|---|
| 2017 | Christiano | [Deep Reinforcement Learning from Human Preferences](#christiano-2017) | [arXiv](https://arxiv.org/abs/1706.03741) |
| 2020 | Stiennon | [Learning to Summarize from Human Feedback](#stiennon-2020) | [arXiv](https://arxiv.org/abs/2009.01325) |
| 2021 | Hu | [LoRA: Low-Rank Adaptation of Large Language Models](#hu-2021) | [arXiv](https://arxiv.org/abs/2106.09685) |
| 2023 | Kaufmann | [A Survey of Reinforcement Learning from Human Feedback](#kaufmann-2023) | [arXiv](https://arxiv.org/abs/2312.14925) |
| 2024 | Hu | [OpenRLHF: An Easy-to-use, Scalable and High-performance RLHF Framework](#hu-2024) | [arXiv](https://arxiv.org/abs/2405.11143) |
| 2024 | Parthasarathy | [The Ultimate Guide to Fine-Tuning LLMs from Basics to Breakthroughs](#parthasarathy-2024) | [arXiv](https://arxiv.org/abs/2408.13296) |
| 2024 | Wang | [M-RAG: Reinforcing Large Language Model Performance through Retrieval-Augmented Generation with Multiple Partitions](#wang-2024) | [arXiv](https://arxiv.org/abs/2405.16420) |
| 2024 | Zhang | [Preference-Based Multi-Agent Reinforcement Learning: Data Coverage and Algorithmic Techniques](#zhang-2024) | [arXiv](https://arxiv.org/abs/2409.00717) |
| 2025 | Hu | [REINFORCE++: Stabilizing Critic-Free Policy Optimization with Global Advantage Normalization](#hu-2025) | [arXiv](https://arxiv.org/abs/2501.03262) |
| 2025 | Lai | [Reinforcement Fine-Tuning Naturally Mitigates Forgetting in Continual Post-Training](#lai-2025) | [arXiv](https://arxiv.org/abs/2507.05386) |
| 2025 | Lambert | [Reinforcement Learning from Human Feedback](#lambert-2025) | [arXiv](https://arxiv.org/abs/2504.12501) |
| 2025 | Li | [R3-RAG: Learning Step-by-Step Reasoning and Retrieval for LLMs via Reinforcement Learning](#li-2025) | [arXiv](https://arxiv.org/abs/2505.23794) |
| 2025 | Zhang | [Be Careful When Fine-tuning On Open-Source LLMs: Your Fine-tuning Data Could Be Secretly Stolen!](#zhang-2025) | [arXiv](https://arxiv.org/abs/2505.15656) |
| 2026 | Wu | [Efficient Post-training of LLMs for Code Generation With Offline Reinforcement Learning](#wu-2026) | [arXiv](https://arxiv.org/abs/2605.28409) |
| 2026 | Zhang | [Reinforcement Fine-Tuning for History-Aware Dense Retriever in RAG](#zhang-2026) | [arXiv](https://arxiv.org/abs/2602.03645) |

## Summaries

<a id="christiano-2017"></a>

### Christiano (2017): Deep Reinforcement Learning from Human Preferences

**Links:** [arXiv](https://arxiv.org/abs/1706.03741)

Defines RL goals through non-expert human preferences between pairs of short trajectory segments. A reward model is fitted to these comparisons and used to train the agent, which solves Atari games and simulated robot locomotion without access to the true reward, with feedback on less than 1% of its interactions. It can also learn novel behaviors such as backflips: the founding paper of RLHF.

[↑ Back to the list](#papers)

---

<a id="stiennon-2020"></a>

### Stiennon (2020): Learning to Summarize from Human Feedback

**Links:** [arXiv](https://arxiv.org/abs/2009.01325)

Shows that optimizing for human preferences beats training on reference summaries and evaluating with ROUGE. The authors collect a large dataset of human comparisons between summaries, train a reward model to predict the preferred one, and fine-tune the summarization policy against it with PPO. The resulting models outperform the human reference summaries on Reddit TL;DR and transfer to news articles.

[↑ Back to the list](#papers)

---

<a id="hu-2021"></a>

### Hu (2021): LoRA: Low-Rank Adaptation of Large Language Models

**Links:** [arXiv](https://arxiv.org/abs/2106.09685)

Full fine-tuning of very large models is expensive to train and to deploy once per task. LoRA freezes the pre-trained weights and injects trainable low-rank decomposition matrices into each Transformer layer. On GPT-3 175B it reduces trainable parameters by 10,000 times and GPU memory by 3 times, adds no inference latency once merged, and matches or exceeds full fine-tuning quality.

[↑ Back to the list](#papers)

---

<a id="kaufmann-2023"></a>

### Kaufmann (2023): A Survey of Reinforcement Learning from Human Feedback

**Links:** [arXiv](https://arxiv.org/abs/2312.14925)

Survey of RLHF as a variant of RL that learns from human feedback instead of an engineered reward. It covers feedback types (comparisons, ratings, corrections, language), active query selection, reward model learning, policy optimization, theoretical results and applications beyond LLMs, such as robotics and games, and positions RLHF relative to preference-based RL and human-computer interaction.

[↑ Back to the list](#papers)

---

<a id="hu-2024"></a>

### Hu (2024): OpenRLHF: An Easy-to-use, Scalable and High-performance RLHF Framework

**Links:** [arXiv](https://arxiv.org/abs/2405.11143)

Open-source framework for RLHF and RLVR built on Ray, vLLM, DeepSpeed and Hugging Face Transformers. It schedules models across GPUs, speeds up generation, the main bottleneck when training long chains of thought, with vLLM, and supports PPO, GRPO, REINFORCE++, DPO and other algorithms. It aims to be easy for newcomers while scaling to large models faster than comparable frameworks.

[↑ Back to the list](#papers)

---

<a id="parthasarathy-2024"></a>

### Parthasarathy (2024): The Ultimate Guide to Fine-Tuning LLMs from Basics to Breakthroughs

**Links:** [arXiv](https://arxiv.org/abs/2408.13296)

Technical report on fine-tuning LLMs, from history to practice. It distinguishes supervised, unsupervised and instruction-based fine-tuning and lays out a seven-stage pipeline: data preparation, model initialization, training setup, fine-tuning techniques (including PEFT methods such as LoRA and QLoRA), evaluation, deployment and monitoring. It also covers preference alignment, mixture of experts, multimodal models and open challenges.

[↑ Back to the list](#papers)

---

<a id="wang-2024"></a>

### Wang (2024): M-RAG: Reinforcing Large Language Model Performance through Retrieval-Augmented Generation with Multiple Partitions

**Links:** [arXiv](https://arxiv.org/abs/2405.16420)

Instead of retrieving from one large memory, M-RAG partitions the database and treats each partition as a basic unit for RAG. Two agents trained with multi-agent reinforcement learning select the most suitable partition and refine the retrieved memories. It improves text summarization, machine translation and dialogue generation over standard RAG across several language models.

[↑ Back to the list](#papers)

---

<a id="zhang-2024"></a>

### Zhang (2024): Preference-Based Multi-Agent Reinforcement Learning: Data Coverage and Algorithmic Techniques

**Links:** [arXiv](https://arxiv.org/abs/2409.00717)

Studies preference-based multi-agent RL: finding a Nash equilibrium in general-sum games from an offline dataset that only contains preferences. Theory shows that covering a single policy is not enough and that unilateral dataset coverage is needed, which experiments confirm. Two practical techniques follow: an MSE regularization along the time axis for more uniform rewards, and an imitation-learning penalty for limited coverage.

[↑ Back to the list](#papers)

---

<a id="hu-2025"></a>

### Hu (2025): REINFORCE++: Stabilizing Critic-Free Policy Optimization with Global Advantage Normalization

**Links:** [arXiv](https://arxiv.org/abs/2501.03262)

PPO needs a critic network that adds memory and compute overhead; critic-free methods such as GRPO and RLOO normalize advantages per prompt, which the authors show is a biased estimator prone to overfitting. REINFORCE++ normalizes advantages globally across the batch instead, giving a simpler and more stable critic-free algorithm that generalizes better on reasoning and RLHF tasks.

[↑ Back to the list](#papers)

---

<a id="lai-2025"></a>

### Lai (2025): Reinforcement Fine-Tuning Naturally Mitigates Forgetting in Continual Post-Training

**Links:** [arXiv](https://arxiv.org/abs/2507.05386)

Compares learning paradigms for the continual post-training of multimodal LLMs. Supervised fine-tuning causes catastrophic forgetting of earlier tasks, whereas reinforcement fine-tuning naturally preserves and can even improve general knowledge, which the authors trace to an implicit regularization. They also propose RIF-RFT, a rollout-based filter that keeps only learnable samples to make RFT more efficient.

[↑ Back to the list](#papers)

---

<a id="lambert-2025"></a>

### Lambert (2025): Reinforcement Learning from Human Feedback

**Links:** [arXiv](https://arxiv.org/abs/2504.12501)

Introductory book on RLHF and post-training for readers with some quantitative background. It covers the origins and milestones of RLHF and the RL background needed, then the canonical recipe in detail: instruction tuning, preference data, reward modeling, regularization, rejection sampling, policy-gradient methods and direct alignment such as DPO, before discussing RL with verifiable rewards, evaluation and open problems.

[↑ Back to the list](#papers)

---

<a id="li-2025"></a>

### Li (2025): R3-RAG: Learning Step-by-Step Reasoning and Retrieval for LLMs via Reinforcement Learning

**Links:** [arXiv](https://arxiv.org/abs/2505.23794)

Dense retrievers are often the bottleneck of RAG and cannot reason step by step, while prompt-based iterative RAG depends on hand-designed workflows. R3-RAG first teaches the LLM interleaved reasoning and retrieval with cold-start data, then uses reinforcement learning with an outcome reward (answer correctness) and a process reward (document relevance). It outperforms iterative RAG baselines and transfers well to other retrievers.

[↑ Back to the list](#papers)

---

<a id="zhang-2025"></a>

### Zhang (2025): Be Careful When Fine-tuning On Open-Source LLMs: Your Fine-tuning Data Could Be Secretly Stolen!

**Links:** [arXiv](https://arxiv.org/abs/2505.15656)

Reveals a new risk of fine-tuning open-source LLMs on proprietary data: the provider of the base model can plant a backdoor during training and later extract the private fine-tuning queries with only black-box access to the downstream model. Across four models from 3B to 32B, up to 76.3% of 5,000 training queries are extracted in practical settings and 94.9% in ideal ones; the defenses tested do not stop it.

[↑ Back to the list](#papers)

---

<a id="wu-2026"></a>

### Wu (2026): Efficient Post-training of LLMs for Code Generation With Offline Reinforcement Learning

**Links:** [arXiv](https://arxiv.org/abs/2605.28409)

Online RL for code models requires generating and executing code during training, which is slow and costly. The authors apply offline RL to existing code datasets, reusing on-policy algorithms in a mildly off-policy regime, and obtain substantial gains in code generation at a fraction of the cost of online RL.

[↑ Back to the list](#papers)

---

<a id="zhang-2026"></a>

### Zhang (2026): Reinforcement Fine-Tuning for History-Aware Dense Retriever in RAG

**Links:** [arXiv](https://arxiv.org/abs/2602.03645)

Retriever and generator are usually optimized separately, so retrieval relevance does not match answer correctness. The authors fine-tune the dense retriever itself with reinforcement learning, using downstream answer quality as the reward and making it aware of the conversation history. This is cheaper than fine-tuning the LLM and improves end-to-end RAG in multi-turn settings.

[↑ Back to the list](#papers)

---

## See also

- [01. LLM Foundations and Model Families](01-llm-foundations-and-model-families.md): DeepSeek-R1
- [02. RAG Retrieval and Embeddings](02-rag-retrieval-and-embeddings.md)
- [03. Hallucination and Reliability](03-hallucination-and-reliability.md): Kaplan 2026
