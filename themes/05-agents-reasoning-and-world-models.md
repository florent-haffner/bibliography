# 05. Agents Reasoning and World Models

> 8 papers · 2022 to 2026

## Overview

The building blocks of LLM agents (chain-of-thought, ReAct, Reflexion), planning, agent memory and world models.

## Key takeaways

- CoT, then ReAct (reason and act), then Reflexion (learn from verbal feedback without updating weights).
- Agent Q combines MCTS, self-critique and DPO for web agents.
- Planning: the LLM as a step-wise search policy over PDDL through MCP (Göbel); dependency graphs between tools and procedures (Liu).
- Memory is becoming a core component of agents (Hu survey).
- World models: PAN simulates an interactive long-horizon world through generative latent prediction.

## Papers

| Year | First author | Title | Links |
|---|---|---|---|
| 2022 | Wei | Chain-of-Thought Prompting Elicits Reasoning in Large Language Models | [arXiv](https://arxiv.org/abs/2201.11903) |
| 2022 | Yao | ReAct: Synergizing Reasoning and Acting in Language Models | [arXiv](https://arxiv.org/abs/2210.03629) |
| 2023 | Shinn | Reflexion: Language Agents with Verbal Reinforcement Learning | [arXiv](https://arxiv.org/abs/2303.11366) |
| 2024 | Putta | Agent Q: Advanced Reasoning and Learning for Autonomous AI Agents | [arXiv](https://arxiv.org/abs/2408.07199) |
| 2025 | Hu | Memory in the Age of AI Agents: A Survey | [arXiv](https://arxiv.org/abs/2512.13564) |
| 2025 | Liu | Bridging Tool Dependencies and Domain Knowledge: A Graph-Based Framework for In-Context Planning | [arXiv](https://arxiv.org/abs/2510.24690) |
| 2025 | PAN Team | PAN: A World Model for General, Interactable, and Long-Horizon World Simulation | [arXiv](https://arxiv.org/abs/2511.09057) |
| 2026 | Göbel | Agentic LLM Planning via Step-Wise PDDL Simulation: An Empirical Characterisation | [arXiv](https://arxiv.org/abs/2603.06064) |

## Summaries

### Wei (2022): Chain-of-Thought Prompting Elicits Reasoning in Large Language Models

Shows that giving a few exemplars with intermediate reasoning steps, a chain of thought, in the prompt makes sufficiently large models reason much better; the ability emerges with scale. With only eight exemplars, PaLM 540B reaches state-of-the-art accuracy on the GSM8K math benchmark, surpassing fine-tuned GPT-3 with a verifier, and gains also hold for commonsense and symbolic reasoning.

### Yao (2022): ReAct: Synergizing Reasoning and Acting in Language Models

Prompts LLMs to interleave reasoning traces with task-specific actions: reasoning helps plan and handle exceptions, while actions query external sources such as a Wikipedia API or act in an environment. On HotpotQA and FEVER it reduces hallucination and error propagation compared with chain-of-thought alone, and on ALFWorld and WebShop it beats imitation and RL baselines with only one or two examples, while producing interpretable trajectories.

### Shinn (2023): Reflexion: Language Agents with Verbal Reinforcement Learning

Reinforces language agents without updating weights: after each trial, the agent turns the feedback signal, scalar or free text, into a verbal self-reflection stored in an episodic memory that conditions the next attempt. Reflexion improves sequential decision-making (ALFWorld), reasoning (HotpotQA) and programming, reaching 91% pass@1 on HumanEval against 80% for GPT-4 at the time.

### Putta (2024): Agent Q: Advanced Reasoning and Learning for Autonomous AI Agents

Supervised fine-tuning on expert demonstrations generalizes poorly to multi-step decisions in dynamic environments such as the web. Agent Q combines guided Monte Carlo Tree Search with AI self-critique and an off-policy variant of DPO to learn from both successful and failed trajectories. On real-world restaurant booking it raises Llama-3 70B's zero-shot success rate from 18.6% to 81.7% after one day of data collection, and to 95.4% with online search.

### Hu (2025): Memory in the Age of AI Agents: A Survey

Comprehensive survey of memory in LLM-based agents. It organizes the field by forms (token-level, parametric and latent memory), functions (what memory is used for, from facts to experience and working context) and dynamics (how memories are formed, evolve and are retrieved over time). It distinguishes agent memory from RAG and context engineering, and reviews benchmarks, frameworks and research frontiers.

### Liu (2025): Bridging Tool Dependencies and Domain Knowledge: A Graph-Based Framework for In-Context Planning

Builds a tool knowledge graph from tool schemas (descriptions, arguments, output payloads) with a DeepResearch-style analysis, and a complementary graph from internal documents and standard operating procedures. The two graphs are fused, and a deep-sparse integration strategy aligns structural tool dependencies with procedural knowledge to generate exemplar plans for in-context planning, which better captures how tools interact.

### PAN Team (2025): PAN: A World Model for General, Interactable, and Long-Horizon World Simulation

Presents PAN, a general world model that predicts how the world evolves through simulated video, conditioned on its history and on natural-language actions. It follows a Generative Latent Prediction design: an LLM-based backbone evolves latent world states, and a video decoder renders them as temporally consistent observations. PAN targets long-horizon, interactive and causally grounded simulation, including simulative planning.

### Göbel (2026): Agentic LLM Planning via Step-Wise PDDL Simulation: An Empirical Characterisation

Introduces PyPDDLEngine, an open-source PDDL simulation engine that exposes planning operations as LLM tool calls through the Model Context Protocol. Rather than producing a full plan upfront, the LLM acts as an interactive search policy that selects one action at a time and observes each resulting state. The paper characterizes empirically how this agentic approach compares with classical symbolic planners for robotic task planning.

## See also

Related themes: 06, 07, 11.
