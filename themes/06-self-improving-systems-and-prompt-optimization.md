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

DSPy: declarative LLM pipelines (modules and signatures) compiled and optimized automatically by bootstrapping demonstrations.

### Hu (2024): Automated Design of Agentic Systems

ADAS: a meta-agent programs new agents in code (Meta Agent Search) that outperform hand-designed ones.

### Yuksekgonul (2024): TextGrad: Automatic Differentiation via Text

TextGrad: automatic differentiation through textual LLM feedback to optimize prompts, code and solutions in compound systems.

### Zhang (2025): Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models

ACE: contexts as evolving playbooks (generate, reflect, curate) to avoid brevity bias and context collapse.

### Chen (2026): Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops

Survey of 1,250 self-improvement papers (2024 to 2026) along two axes: what is improved and how autonomous the process is.

### Duan (2026): The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement

Roadmap for recursive self-improvement (RSI): autonomy levels, the HCI index, scenarios (science, embodied AI, software).

### Lee (2026): Meta-Harness: End-to-End Optimization of Model Harnesses

Meta-Harness: outer-loop search over harness code, with an agentic proposer that reads the code, scores and traces.

### Lin (2026): Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses

Agentic Harness Engineering: a closed loop that evolves coding-agent harnesses, built on three observability pillars.

### Ye (2026): Meta Context Engineering via Agentic Skill Evolution

Meta Context Engineering: a bi-level framework where a meta-agent evolves context engineering skills and context artifacts.

### Zhang (2026): Self-Harness: Harnesses That Improve Themselves

Self-Harness: the agent iteratively improves its own harness, with no human engineer or stronger external agent.

## See also

Related themes: 05, 11 (AutoMedPrompt).
