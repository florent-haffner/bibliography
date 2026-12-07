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

| Year | First author | Title | Links |
|---|---|---|---|
| 2017 | Christiano | Deep Reinforcement Learning from Human Preferences | [arXiv](https://arxiv.org/abs/1706.03741) |
| 2020 | Stiennon | Learning to Summarize from Human Feedback | [arXiv](https://arxiv.org/abs/2009.01325) |
| 2021 | Hu | LoRA: Low-Rank Adaptation of Large Language Models | [arXiv](https://arxiv.org/abs/2106.09685) |
| 2023 | Kaufmann | A Survey of Reinforcement Learning from Human Feedback | [arXiv](https://arxiv.org/abs/2312.14925) |
| 2024 | Hu | OpenRLHF: An Easy-to-use, Scalable and High-performance RLHF Framework | [arXiv](https://arxiv.org/abs/2405.11143) |
| 2024 | Parthasarathy | The Ultimate Guide to Fine-Tuning LLMs from Basics to Breakthroughs | [arXiv](https://arxiv.org/abs/2408.13296) |
| 2024 | Wang | M-RAG: Reinforcing Large Language Model Performance through Retrieval-Augmented Generation with Multiple Partitions | [arXiv](https://arxiv.org/abs/2405.16420) |
| 2024 | Zhang | Preference-Based Multi-Agent Reinforcement Learning: Data Coverage and Algorithmic Techniques | [arXiv](https://arxiv.org/abs/2409.00717) |
| 2025 | Hu | REINFORCE++: Stabilizing Critic-Free Policy Optimization with Global Advantage Normalization | [arXiv](https://arxiv.org/abs/2501.03262) |
| 2025 | Lai | Reinforcement Fine-Tuning Naturally Mitigates Forgetting in Continual Post-Training | [arXiv](https://arxiv.org/abs/2507.05386) |
| 2025 | Lambert | Reinforcement Learning from Human Feedback | [arXiv](https://arxiv.org/abs/2504.12501) |
| 2025 | Li | R3-RAG: Learning Step-by-Step Reasoning and Retrieval for LLMs via Reinforcement Learning | [arXiv](https://arxiv.org/abs/2505.23794) |
| 2025 | Zhang | Be Careful When Fine-tuning On Open-Source LLMs: Your Fine-tuning Data Could Be Secretly Stolen! | [arXiv](https://arxiv.org/abs/2505.15656) |
| 2026 | Wu | Efficient Post-training of LLMs for Code Generation With Offline Reinforcement Learning | [arXiv](https://arxiv.org/abs/2605.28409) |
| 2026 | Zhang | Reinforcement Fine-Tuning for History-Aware Dense Retriever in RAG | [arXiv](https://arxiv.org/abs/2602.03645) |

## Summaries

### Christiano (2017): Deep Reinforcement Learning from Human Preferences

RL from human preferences between pairs of trajectory segments: a learned reward model, with feedback on less than 1% of interactions (Atari, MuJoCo).

### Stiennon (2020): Learning to Summarize from Human Feedback

RLHF for summarization: a reward model trained on human comparisons, then PPO; outperforms the reference summaries.

### Hu (2021): LoRA: Low-Rank Adaptation of Large Language Models

LoRA: frozen pre-trained weights plus trainable low-rank matrices; up to 10,000 times fewer trainable parameters.

### Kaufmann (2023): A Survey of Reinforcement Learning from Human Feedback

Comprehensive RLHF survey: feedback types, reward modeling, policy optimization, theory and applications.

### Hu (2024): OpenRLHF: An Easy-to-use, Scalable and High-performance RLHF Framework

OpenRLHF: an open-source RLHF and RLVR framework (Ray, vLLM, DeepSpeed), simple and scalable.

### Parthasarathy (2024): The Ultimate Guide to Fine-Tuning LLMs from Basics to Breakthroughs

Technical guide to LLM fine-tuning: a seven-stage pipeline, PEFT, data, evaluation and deployment.

### Wang (2024): M-RAG: Reinforcing Large Language Model Performance through Retrieval-Augmented Generation with Multiple Partitions

M-RAG: a partitioned memory base and multi-agent RL to select the partition and refine retrieved memories.

### Zhang (2024): Preference-Based Multi-Agent Reinforcement Learning: Data Coverage and Algorithmic Techniques

Multi-agent RL from offline preferences: theoretical bounds (unilateral coverage) and algorithmic techniques.

### Hu (2025): REINFORCE++: Stabilizing Critic-Free Policy Optimization with Global Advantage Normalization

REINFORCE++: critic-free RL with global advantage normalization, more stable and less biased than GRPO and RLOO.

### Lai (2025): Reinforcement Fine-Tuning Naturally Mitigates Forgetting in Continual Post-Training

Reinforcement fine-tuning naturally mitigates forgetting in continual post-training compared with SFT; RIF-RFT sample filtering.

### Lambert (2025): Reinforcement Learning from Human Feedback

Reference book on RLHF and post-training: instruction tuning, reward models, PPO and DPO, RL with verifiable rewards.

### Li (2025): R3-RAG: Learning Step-by-Step Reasoning and Retrieval for LLMs via Reinforcement Learning

R3-RAG: RL with outcome and relevance rewards to learn step-by-step reasoning and retrieval.

### Zhang (2025): Be Careful When Fine-tuning On Open-Source LLMs: Your Fine-tuning Data Could Be Secretly Stolen!

Risk: the provider of an open-source LLM can extract private fine-tuning data through a backdoor, with black-box access only.

### Wu (2026): Efficient Post-training of LLMs for Code Generation With Offline Reinforcement Learning

Offline RL to post-train code models from existing datasets, far cheaper than online RL.

### Zhang (2026): Reinforcement Fine-Tuning for History-Aware Dense Retriever in RAG

RL fine-tuning of a history-aware dense retriever, aligned with the correctness of the final answer.

## See also

Related themes: 01 (DeepSeek-R1), 02, 03 (Kaplan 2026).
