# 06. Self-Improving Systems and Prompt Optimization

> 13 papers · 2023 to 2026

## Overview

Automatic optimization of prompts, context and agent harnesses, up to recursive self-improvement.

## Key takeaways

- Optimizable LLM programs: DSPy (pipeline compilation), TextGrad (textual gradients) and GEPA (reflective prompt evolution on a Pareto front, more sample-efficient than GRPO).
- Context engineering: contexts as evolving playbooks (ACE), co-evolution of skills and context (MCE).
- Automated harness engineering: Meta-Harness (search over harness code), Self-Harness, AHE (observability), HarnessFix (trace-grounded diagnosis and scoped repair), RHO (no labels: past trajectories and self-preference).
- Automated agent design (ADAS) through a meta-agent.
- Conceptual frameworks for recursive self-improvement (Chen, Duan): what is improved, and with how much autonomy.

## Papers

Click a title to read its summary.

| Year | First author | Title | Links |
|---|---|---|---|
| 2023 | Khattab | [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](#khattab-2023) | [arXiv](https://arxiv.org/abs/2310.03714) |
| 2024 | Hu | [Automated Design of Agentic Systems](#hu-2024) | [arXiv](https://arxiv.org/abs/2408.08435) |
| 2024 | Yuksekgonul | [TextGrad: Automatic Differentiation via Text](#yuksekgonul-2024) | [arXiv](https://arxiv.org/abs/2406.07496) |
| 2025 | Agrawal | [GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](#agrawal-2025) | [arXiv](https://arxiv.org/abs/2507.19457) |
| 2025 | Zhang | [Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models](#zhang-2025) | [arXiv](https://arxiv.org/abs/2510.04618) |
| 2026 | Chen | [Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops](#chen-2026) | [arXiv](https://arxiv.org/abs/2607.07663) |
| 2026 | Chen | [From Failed Trajectories to Reliable LLM Agents: Diagnosing and Repairing Harness Flaws](#chen-2026-2) | [arXiv](https://arxiv.org/abs/2606.06324) |
| 2026 | Duan | [The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement](#duan-2026) | [arXiv](https://arxiv.org/abs/2609.11873) |
| 2026 | Lee | [Meta-Harness: End-to-End Optimization of Model Harnesses](#lee-2026) | [arXiv](https://arxiv.org/abs/2603.28052) |
| 2026 | Lin | [Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses](#lin-2026) | [arXiv](https://arxiv.org/abs/2604.25850) |
| 2026 | Pan | [Evolving Agents in the Dark: Retrospective Harness Optimization via Self-Preference](#pan-2026) | [arXiv](https://arxiv.org/abs/2606.05922) |
| 2026 | Ye | [Meta Context Engineering via Agentic Skill Evolution](#ye-2026) | [arXiv](https://arxiv.org/abs/2601.21557) |
| 2026 | Zhang | [Self-Harness: Harnesses That Improve Themselves](#zhang-2026) | [arXiv](https://arxiv.org/abs/2606.09498) |

## Summaries

<a id="khattab-2023"></a>

### Khattab (2023): DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines

**Links:** [arXiv](https://arxiv.org/abs/2310.03714)

Replaces hand-written prompt templates with a programming model: LM pipelines are written as graphs of declarative modules, each with a signature such as question -> answer, inside normal Python control flow. A compiler then optimizes the whole program, bootstrapping demonstrations and selecting prompts or fine-tuning to maximize a metric. Compiled in minutes, small DSPy programs outperform expert-written few-shot prompts on math word problems and multi-hop QA.

[↑ Back to the list](#papers)

---

<a id="hu-2024"></a>

### Hu (2024): Automated Design of Agentic Systems

**Links:** [arXiv](https://arxiv.org/abs/2408.08435)

Defines Automated Design of Agentic Systems (ADAS), a research area that aims to invent agent designs automatically instead of by hand. In its Meta Agent Search algorithm, a meta agent iteratively programs new agents in code, building on an archive of earlier discoveries and their evaluations. The discovered agents outperform state-of-the-art hand-designed agents on reading comprehension, math and science tasks, and transfer across domains and models.

[↑ Back to the list](#papers)

---

<a id="yuksekgonul-2024"></a>

### Yuksekgonul (2024): TextGrad: Automatic Differentiation via Text

**Links:** [arXiv](https://arxiv.org/abs/2406.07496)

Brings backpropagation to compound AI systems: LLMs provide natural-language feedback, or textual gradients, on each component's output, and this feedback is propagated backward to improve variables such as prompts, code, solutions or molecules. With a PyTorch-like API, TextGrad improves results on graduate-level science QA, LeetCode-Hard coding, prompt optimization for reasoning, molecule design and radiotherapy treatment planning.

[↑ Back to the list](#papers)

---

<a id="agrawal-2025"></a>

### Agrawal (2025): GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning

**Links:** [arXiv](https://arxiv.org/abs/2507.19457)

RL methods such as GRPO learn from sparse scalar rewards and need thousands of rollouts, whereas an LLM system's traces (reasoning, tool calls, evaluator messages) can be read in natural language. GEPA (Genetic-Pareto) optimizes the prompts of a compound AI system by reflecting on sampled trajectories to diagnose failures and propose prompt updates, and keeps a Pareto front of candidates that are best on at least one instance instead of a single global best. Across six tasks (HotpotQA, IFBench, HoVer, PUPA, AIME, LiveBench-Math) with Qwen3 8B and GPT-4.1 Mini, it beats GRPO by 6% on average and up to 20% with up to 35x fewer rollouts, and beats MIPROv2 by over 10%; it also works as an inference-time search for code optimization. ICLR 2026 oral.

[↑ Back to the list](#papers)

---

<a id="zhang-2025"></a>

### Zhang (2025): Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models

**Links:** [arXiv](https://arxiv.org/abs/2510.04618)

Context adaptation, changing instructions, strategies or evidence rather than weights, suffers from brevity bias and context collapse, where repeated rewriting erodes details. ACE treats contexts as evolving playbooks that accumulate and organize strategies through generation, reflection and curation, applied as incremental updates. It improves agents and domain-specific reasoning such as finance without labeled supervision, at lower adaptation latency and cost.

[↑ Back to the list](#papers)

---

<a id="chen-2026"></a>

### Chen (2026): Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops

**Links:** [arXiv](https://arxiv.org/abs/2607.07663)

AI systems increasingly take part in their own improvement: refining outputs, evolving their harnesses, training on self-generated data and even doing AI research. This survey of 1,250 arXiv papers (2024 to 2026) untangles a vocabulary (self-refine, self-reward, self-play, self-evolve) that mixes very different ambitions, organizing the work by what is improved, from deployed behavior and trained policy to the evaluator and the research process itself.

[↑ Back to the list](#papers)

---

<a id="chen-2026-2"></a>

### Chen (2026): From Failed Trajectories to Reliable LLM Agents: Diagnosing and Repairing Harness Flaws

**Links:** [arXiv](https://arxiv.org/abs/2606.06324)

Automatic harness evolution usually edits prompts, workflows or code from final scores, without locating which step and which harness mechanism caused a failure, so changes end up broad or poorly scoped. HarnessFix compiles execution traces and harness artifacts into a Harness-aware Trace Intermediate Representation that links runtime steps to the artifacts shaping them, attributes failures to responsible steps and harness layers, merges recurring diagnoses into flaw records, and repairs them with scoped operators accepted only after regression-aware validation. On GAIA, SWE-Bench Verified, AppWorld and Terminal-Bench 2.0 Verified with five LLMs, it improves the initial harness by 6.3% to 18.4% (11.1% on average) and beats human-designed harnesses and self-evolution baselines such as GEPA.

[↑ Back to the list](#papers)

---

<a id="duan-2026"></a>

### Duan (2026): The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement

**Links:** [arXiv](https://arxiv.org/abs/2609.11873)

Defines recursive self-improvement (RSI) as turning experience and feedback into persistent changes that improve both an AI system's capabilities and its future improvement process. After using a Headroom-Closed Index to expose the limits of current LLMs, it lays out a roadmap from autonomy in executing improvements, choosing strategies, acquiring experience and adapting to environments up to recursive meta-improvement, and examines RSI in science, embodied AI and software engineering.

[↑ Back to the list](#papers)

---

<a id="lee-2026"></a>

### Lee (2026): Meta-Harness: End-to-End Optimization of Model Harnesses

**Links:** [arXiv](https://arxiv.org/abs/2603.28052)

An LLM system's performance depends on its harness, the code that decides what to store, retrieve and show the model, yet existing text optimizers compress feedback too much for this task. Meta-Harness runs an outer-loop search over harness code with an agentic proposer that reads the source code, scores and execution traces of earlier candidates, and finds harnesses that beat hand-designed ones on tasks such as text classification, math reasoning and agentic coding.

[↑ Back to the list](#papers)

---

<a id="lin-2026"></a>

### Lin (2026): Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses

**Links:** [arXiv](https://arxiv.org/abs/2604.25850)

Automates coding-agent harness engineering with a closed loop built on three observability pillars: each editable component is a file, so edits are explicit and revertible; millions of trajectory tokens are distilled into a layered evidence corpus; and each edit comes with a prediction checked in the next round. Ten iterations lift Terminal-Bench 2 pass@1 from 69.7% to 77.0%, above Codex's human-designed harness (71.9%), and the evolved harness transfers to SWE-bench Verified and other model families; gains come from tools, middleware and memory rather than the prompt.

[↑ Back to the list](#papers)

---

<a id="pan-2026"></a>

### Pan (2026): Evolving Agents in the Dark: Retrospective Harness Optimization via Self-Preference

**Links:** [arXiv](https://arxiv.org/abs/2606.05922)

Harness optimizers usually score candidates on a labeled validation set, which is rarely available once an agent is deployed. Retrospective Harness Optimization (RHO) improves the harness (skills, tools, memory, workflows) from past trajectories alone: it selects a diverse coreset of hard past tasks, re-solves each several times in parallel, diagnoses failures through self-validation within a trajectory and self-consistency across trajectories, then picks among proposed harness updates by the agent's own pairwise preference. One round lifts a Codex-style CLI agent on SWE-Bench Pro from 59% to 78% with no external grading, gains hold in technical and knowledge work, and quality matches validation-driven evolution at about a third of its compute.

[↑ Back to the list](#papers)

---

<a id="ye-2026"></a>

### Ye (2026): Meta Context Engineering via Agentic Skill Evolution

**Links:** [arXiv](https://arxiv.org/abs/2601.21557)

Current context engineering relies on manually crafted harnesses, such as fixed generation-reflection loops and predefined context schemas, which limit what can be optimized. Meta Context Engineering is a bi-level framework: a meta-level agent evolves context-engineering skills, while a base-level agent applies them to learn context artifacts such as files and code. It outperforms state-of-the-art context engineering methods across several domains.

[↑ Back to the list](#papers)

---

<a id="zhang-2026"></a>

### Zhang (2026): Self-Harness: Harnesses That Improve Themselves

**Links:** [arXiv](https://arxiv.org/abs/2606.09498)

Lets an LLM agent improve its own harness, without human engineers or a stronger external agent. The loop has three stages: weakness mining finds model-specific failure patterns in execution traces, harness proposal suggests small targeted edits, and proposal validation keeps an edit only after regression tests. Starting from a minimal harness, on Terminal-Bench 2.0, SWE-bench Verified and AppWorld with MiniMax M2.5, Qwen3.5-35B-A3B and GLM-5, all nine combinations improve on held-in and held-out tasks, by up to 132% relative.

[↑ Back to the list](#papers)

---

## See also

- [05. Agents Reasoning and World Models](05-agents-reasoning-and-world-models.md)
- [11. Scientific and High-Stakes Applications](11-scientific-and-high-stakes-applications.md): AutoMedPrompt
- [12. Agentic Tools and Memory](12-agentic-tools-and-memory.md)
