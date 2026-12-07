# 06. Self-Improving Systems and Prompt Optimization

> 10 papers · 2023 to 2026

## Overview

Automatic optimization of prompts, context and agent harnesses, up to recursive self-improvement.

## Key takeaways

- Optimizable LLM programs: DSPy (pipeline compilation) and TextGrad (textual gradients).
- Context engineering: contexts as evolving playbooks (ACE), co-evolution of skills and context (MCE).
- Automated harness engineering: Meta-Harness (search over harness code), Self-Harness, AHE (observability).
- Automated agent design (ADAS) through a meta-agent.
- Conceptual frameworks for recursive self-improvement (Chen, Duan): what is improved, and with how much autonomy.

## Papers

| Year | First author | Title | Links |
|---|---|---|---|
| 2023 | Khattab | DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines | [arXiv](https://arxiv.org/abs/2310.03714) |
| 2024 | Hu | Automated Design of Agentic Systems | [arXiv](https://arxiv.org/abs/2408.08435) |
| 2024 | Yuksekgonul | TextGrad: Automatic Differentiation via Text | [arXiv](https://arxiv.org/abs/2406.07496) |
| 2025 | Zhang | Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models | [arXiv](https://arxiv.org/abs/2510.04618) |
| 2026 | Chen | Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops | [arXiv](https://arxiv.org/abs/2607.07663) |
| 2026 | Duan | The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement | [arXiv](https://arxiv.org/abs/2609.11873) |
| 2026 | Lee | Meta-Harness: End-to-End Optimization of Model Harnesses | [arXiv](https://arxiv.org/abs/2603.28052) |
| 2026 | Lin | Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses | [arXiv](https://arxiv.org/abs/2604.25850) |
| 2026 | Ye | Meta Context Engineering via Agentic Skill Evolution | [arXiv](https://arxiv.org/abs/2601.21557) |
| 2026 | Zhang | Self-Harness: Harnesses That Improve Themselves | [arXiv](https://arxiv.org/abs/2606.09498) |

## Summaries

### Khattab (2023): DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines

Replaces hand-written prompt templates with a programming model: LM pipelines are written as graphs of declarative modules, each with a signature such as question -> answer, inside normal Python control flow. A compiler then optimizes the whole program, bootstrapping demonstrations and selecting prompts or fine-tuning to maximize a metric. Compiled in minutes, small DSPy programs outperform expert-written few-shot prompts on math word problems and multi-hop QA.

### Hu (2024): Automated Design of Agentic Systems

Defines Automated Design of Agentic Systems (ADAS), a research area that aims to invent agent designs automatically instead of by hand. In its Meta Agent Search algorithm, a meta agent iteratively programs new agents in code, building on an archive of earlier discoveries and their evaluations. The discovered agents outperform state-of-the-art hand-designed agents on reading comprehension, math and science tasks, and transfer across domains and models.

### Yuksekgonul (2024): TextGrad: Automatic Differentiation via Text

Brings backpropagation to compound AI systems: LLMs provide natural-language feedback, or textual gradients, on each component's output, and this feedback is propagated backward to improve variables such as prompts, code, solutions or molecules. With a PyTorch-like API, TextGrad improves results on graduate-level science QA, LeetCode-Hard coding, prompt optimization for reasoning, molecule design and radiotherapy treatment planning.

### Zhang (2025): Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models

Context adaptation, changing instructions, strategies or evidence rather than weights, suffers from brevity bias and context collapse, where repeated rewriting erodes details. ACE treats contexts as evolving playbooks that accumulate and organize strategies through generation, reflection and curation, applied as incremental updates. It improves agents and domain-specific reasoning such as finance without labeled supervision, at lower adaptation latency and cost.

### Chen (2026): Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops

AI systems increasingly take part in their own improvement: refining outputs, evolving their harnesses, training on self-generated data and even doing AI research. This survey of 1,250 arXiv papers (2024 to 2026) untangles a vocabulary (self-refine, self-reward, self-play, self-evolve) that mixes very different ambitions, organizing the work by what is improved, from deployed behavior and trained policy to the evaluator and the research process itself.

### Duan (2026): The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement

Defines recursive self-improvement (RSI) as turning experience and feedback into persistent changes that improve both an AI system's capabilities and its future improvement process. After using a Headroom-Closed Index to expose the limits of current LLMs, it lays out a roadmap from autonomy in executing improvements, choosing strategies, acquiring experience and adapting to environments up to recursive meta-improvement, and examines RSI in science, embodied AI and software engineering.

### Lee (2026): Meta-Harness: End-to-End Optimization of Model Harnesses

An LLM system's performance depends on its harness, the code that decides what to store, retrieve and show the model, yet existing text optimizers compress feedback too much for this task. Meta-Harness runs an outer-loop search over harness code with an agentic proposer that reads the source code, scores and execution traces of earlier candidates, and finds harnesses that beat hand-designed ones on tasks such as text classification, math reasoning and agentic coding.

### Lin (2026): Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses

Automates coding-agent harness engineering with a closed loop built on three observability pillars: each editable component is a file, so edits are explicit and revertible; millions of trajectory tokens are distilled into a layered evidence corpus; and each edit comes with a prediction checked in the next round. Ten iterations lift Terminal-Bench 2 pass@1 from 69.7% to 77.0%, above Codex's human-designed harness (71.9%), and the evolved harness transfers to SWE-bench Verified and other model families; gains come from tools, middleware and memory rather than the prompt.

### Ye (2026): Meta Context Engineering via Agentic Skill Evolution

Current context engineering relies on manually crafted harnesses, such as fixed generation-reflection loops and predefined context schemas, which limit what can be optimized. Meta Context Engineering is a bi-level framework: a meta-level agent evolves context-engineering skills, while a base-level agent applies them to learn context artifacts such as files and code. It outperforms state-of-the-art context engineering methods across several domains.

### Zhang (2026): Self-Harness: Harnesses That Improve Themselves

Lets an LLM agent improve its own harness, without human engineers or a stronger external agent. The loop has three stages: weakness mining finds model-specific failure patterns in execution traces, harness proposal suggests small targeted edits, and proposal validation keeps an edit only after regression tests. Starting from a minimal harness, on Terminal-Bench 2.0, SWE-bench Verified and AppWorld with MiniMax M2.5, Qwen3.5-35B-A3B and GLM-5, all nine combinations improve on held-in and held-out tasks, by up to 132% relative.

## See also

Related themes: 05, 11 (AutoMedPrompt).
