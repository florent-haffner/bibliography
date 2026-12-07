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

Chain-of-thought prompting: a few exemplars with intermediate steps are enough for reasoning to emerge in large models.

### Yao (2022): ReAct: Synergizing Reasoning and Acting in Language Models

ReAct: interleaved reasoning traces and actions (tools, environment); better interpretability and fewer hallucinations.

### Shinn (2023): Reflexion: Language Agents with Verbal Reinforcement Learning

Reflexion: agents verbally reflect on feedback and store the reflections in an episodic memory, without weight updates.

### Putta (2024): Agent Q: Advanced Reasoning and Learning for Autonomous AI Agents

Agent Q: MCTS, self-critique and iterative DPO for autonomous web agents; large success gains on real-world booking.

### Hu (2025): Memory in the Age of AI Agents: A Survey

Survey of memory in AI agents: forms, functions and dynamics (formation, evolution, retrieval); benchmarks and outlook.

### Liu (2025): Bridging Tool Dependencies and Domain Knowledge: A Graph-Based Framework for In-Context Planning

A tool knowledge graph (from schemas) fused with a graph built from documents and SOPs, to generate exemplar plans in context.

### PAN Team (2025): PAN: A World Model for General, Interactable, and Long-Horizon World Simulation

PAN: an interactive long-horizon world model (generative latent prediction), conditioned on language actions and grounded in video.

### Göbel (2026): Agentic LLM Planning via Step-Wise PDDL Simulation: An Empirical Characterisation

PyPDDLEngine: a PDDL simulator exposed through MCP, with the LLM acting as a step-by-step search policy; compared with classical planners.

## See also

Related themes: 06, 07, 11.
