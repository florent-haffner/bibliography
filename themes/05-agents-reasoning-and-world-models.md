# 05. Agents Reasoning and World Models

> 5 papers · 2022 to 2026

## Overview

The building blocks of LLM agents (chain-of-thought, ReAct), search and self-critique, planning and world models. Agent memory, tools and learning from feedback after deployment are in theme 12.

## Key takeaways

- CoT, then ReAct (reason and act): reasoning traces interleaved with actions on tools.
- Agent Q combines MCTS, self-critique and DPO for web agents.
- Planning: the LLM as a step-wise search policy over PDDL through MCP (Göbel).
- World models: PAN simulates an interactive long-horizon world through generative latent prediction.

## Papers

Click a title to read its summary.

| Year | First author | Title | Links |
|---|---|---|---|
| 2022 | Wei | [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](#wei-2022) | [arXiv](https://arxiv.org/abs/2201.11903) |
| 2022 | Yao | [ReAct: Synergizing Reasoning and Acting in Language Models](#yao-2022) | [arXiv](https://arxiv.org/abs/2210.03629) |
| 2024 | Putta | [Agent Q: Advanced Reasoning and Learning for Autonomous AI Agents](#putta-2024) | [arXiv](https://arxiv.org/abs/2408.07199) |
| 2025 | PAN Team | [PAN: A World Model for General, Interactable, and Long-Horizon World Simulation](#pan-team-2025) | [arXiv](https://arxiv.org/abs/2511.09057) |
| 2026 | Göbel | [Agentic LLM Planning via Step-Wise PDDL Simulation: An Empirical Characterisation](#g-bel-2026) | [arXiv](https://arxiv.org/abs/2603.06064) |

## Summaries

<a id="wei-2022"></a>

### Wei (2022): Chain-of-Thought Prompting Elicits Reasoning in Large Language Models

**Links:** [arXiv](https://arxiv.org/abs/2201.11903)

Shows that giving a few exemplars with intermediate reasoning steps, a chain of thought, in the prompt makes sufficiently large models reason much better; the ability emerges with scale. With only eight exemplars, PaLM 540B reaches state-of-the-art accuracy on the GSM8K math benchmark, surpassing fine-tuned GPT-3 with a verifier, and gains also hold for commonsense and symbolic reasoning.

[↑ Back to the list](#papers)

---

<a id="yao-2022"></a>

### Yao (2022): ReAct: Synergizing Reasoning and Acting in Language Models

**Links:** [arXiv](https://arxiv.org/abs/2210.03629)

Prompts LLMs to interleave reasoning traces with task-specific actions: reasoning helps plan and handle exceptions, while actions query external sources such as a Wikipedia API or act in an environment. On HotpotQA and FEVER it reduces hallucination and error propagation compared with chain-of-thought alone, and on ALFWorld and WebShop it beats imitation and RL baselines with only one or two examples, while producing interpretable trajectories.

[↑ Back to the list](#papers)

---

<a id="putta-2024"></a>

### Putta (2024): Agent Q: Advanced Reasoning and Learning for Autonomous AI Agents

**Links:** [arXiv](https://arxiv.org/abs/2408.07199)

Supervised fine-tuning on expert demonstrations generalizes poorly to multi-step decisions in dynamic environments such as the web. Agent Q combines guided Monte Carlo Tree Search with AI self-critique and an off-policy variant of DPO to learn from both successful and failed trajectories. On real-world restaurant booking it raises Llama-3 70B's zero-shot success rate from 18.6% to 81.7% after one day of data collection, and to 95.4% with online search.

[↑ Back to the list](#papers)

---

<a id="pan-team-2025"></a>

### PAN Team (2025): PAN: A World Model for General, Interactable, and Long-Horizon World Simulation

**Links:** [arXiv](https://arxiv.org/abs/2511.09057)

Presents PAN, a general world model that predicts how the world evolves through simulated video, conditioned on its history and on natural-language actions. It follows a Generative Latent Prediction design: an LLM-based backbone evolves latent world states, and a video decoder renders them as temporally consistent observations. PAN targets long-horizon, interactive and causally grounded simulation, including simulative planning.

[↑ Back to the list](#papers)

---

<a id="g-bel-2026"></a>

### Göbel (2026): Agentic LLM Planning via Step-Wise PDDL Simulation: An Empirical Characterisation

**Links:** [arXiv](https://arxiv.org/abs/2603.06064)

Introduces PyPDDLEngine, an open-source PDDL simulation engine that exposes planning operations as LLM tool calls through the Model Context Protocol. Rather than producing a full plan upfront, the LLM acts as an interactive search policy that selects one action at a time and observes each resulting state. The paper characterizes empirically how this agentic approach compares with classical symbolic planners for robotic task planning.

[↑ Back to the list](#papers)

---

## See also

- [06. Self-Improving Systems and Prompt Optimization](06-self-improving-systems-and-prompt-optimization.md)
- [07. LLM Ensembles](07-llm-ensembles.md)
- [11. Scientific and High-Stakes Applications](11-scientific-and-high-stakes-applications.md)
- [12. Agentic Tools and Memory](12-agentic-tools-and-memory.md)
