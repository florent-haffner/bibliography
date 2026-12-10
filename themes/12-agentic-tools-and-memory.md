# 12. Agentic Tools and Memory

> 29 papers · 2021 to 2026

## Overview

What an agent or a RAG system keeps between runs and the tools it uses: memory surveys and benchmarks, tool knowledge, and above all learning after deployment without retraining, by storing user or expert corrections (or self-judged experience) in an external memory, recalling them for similar inputs and injecting them into the prompt or the retrieval. Model editing is the parametric counterpart; surveys on feedback and self-correction, and a critique of human feedback, frame the setting.

## Key takeaways

- Memory of feedback at deployment, without retraining: FBNet (a corrector applies past feedback), MemPrompt (corrections recalled by question similarity above a threshold and added to the prompt), TeachMe (users correct the model's beliefs, recalled as context): the pattern of most later work.
- Feedback adaptation in RAG (PatchRAG): measure correction lag and accuracy on related questions after feedback; matching the new question to past questions (Q-to-Q) is what makes a correction travel, content-only retrieval barely moves.
- Corrections as retrieval content: Iterate Until Retrieved rewrites each factual correction into a knowledge-base nugget until the production RAG finds and cites it; Learning on the Job distils corrections into WHEN-THEN rules (2.6x the static-RAG baseline on τ-bench banking, vs 1.6x from outcome verdicts alone).
- Scope is the hard part of editing: SERAC stores edits in an explicit memory with a scope classifier, GRACE a local codebook keyed on latent inputs, IKE edits facts in context with fewer side effects on unrelated facts.
- Reflexion: verbal self-reflection on each trial kept in an episodic memory, the agent-side version of the same idea. Tools as knowledge: a graph of tool dependencies fused with procedures (Liu).
- Experience memory for agents: ExpeL, Dynamic Cheatsheet, ReasoningBank (strategies from successes and failures), RAM (communicative feedback), benchmarked as streams of tasks by Evo-Memory; the Hu survey maps forms, functions and dynamics of memory.
- Does the agent use what it recalls? Condensed experience is often ignored (Zhao 2026): check, per run, whether a recalled correction changed the answer.
- Human feedback is noisy and biased by assertiveness (Hosking): corrections need validation before they enter the memory. Expert-in-the-loop legal drafting in practice: LegalCheck.

## Papers

Click a title to read its summary.

| Year | First author | Title | Links |
|---|---|---|---|
| 2021 | Tandon | [Learning to Repair: Repairing Model Output Errors After Deployment Using a Dynamic Memory of Feedback](#tandon-2021) | [arXiv](https://arxiv.org/abs/2112.09737) |
| 2022 | Dalvi Mishra | [Towards Teachable Reasoning Systems: Using a Dynamic Memory of User Feedback for Continual System Improvement](#dalvi-mishra-2022) | [arXiv](https://arxiv.org/abs/2204.13074) |
| 2022 | Hartvigsen | [Aging with GRACE: Lifelong Model Editing with Discrete Key-Value Adaptors](#hartvigsen-2022) | [arXiv](https://arxiv.org/abs/2211.11031) |
| 2022 | Madaan | [Memory-assisted prompt editing to improve GPT-3 after deployment](#madaan-2022) | [arXiv](https://arxiv.org/abs/2201.06009) |
| 2022 | Mitchell | [Memory-Based Model Editing at Scale](#mitchell-2022) | [arXiv](https://arxiv.org/abs/2206.06520) |
| 2023 | Fernandes | [Bridging the Gap: A Survey on Integrating (Human) Feedback for Natural Language Generation](#fernandes-2023) | [arXiv](https://arxiv.org/abs/2305.00955) |
| 2023 | Hosking | [Human Feedback is not Gold Standard](#hosking-2023) | [arXiv](https://arxiv.org/abs/2309.16349) |
| 2023 | Huang | [Large Language Models Cannot Self-Correct Reasoning Yet](#huang-2023) | [arXiv](https://arxiv.org/abs/2310.01798) |
| 2023 | Li | [SheetCopilot: Bringing Software Productivity to the Next Level through Large Language Models](#li-2023) | [arXiv](https://arxiv.org/abs/2305.19308) |
| 2023 | Madaan | [Self-Refine: Iterative Refinement with Self-Feedback](#madaan-2023) | [arXiv](https://arxiv.org/abs/2303.17651) |
| 2023 | Pan | [Automatically Correcting Large Language Models: Surveying the landscape of diverse self-correction strategies](#pan-2023) | [arXiv](https://arxiv.org/abs/2308.03188) |
| 2023 | Shinn | [Reflexion: Language Agents with Verbal Reinforcement Learning](#shinn-2023) | [arXiv](https://arxiv.org/abs/2303.11366) |
| 2023 | Yang | [InterCode: Standardizing and Benchmarking Interactive Coding with Execution Feedback](#yang-2023) | [arXiv](https://arxiv.org/abs/2306.14898) |
| 2023 | Zhao | [ExpeL: LLM Agents Are Experiential Learners](#zhao-2023) | [arXiv](https://arxiv.org/abs/2308.10144) |
| 2023 | Zheng | [Can We Edit Factual Knowledge by In-Context Learning?](#zheng-2023) | [arXiv](https://arxiv.org/abs/2305.12740) |
| 2024 | Erdogan | [TinyAgent: Function Calling at the Edge](#erdogan-2024) | [arXiv](https://arxiv.org/abs/2409.00608) |
| 2024 | Li | [RAM: Towards an Ever-Improving Memory System by Learning from Communications](#li-2024) | [arXiv](https://arxiv.org/abs/2404.12045) |
| 2025 | Bai | [DMA: Online RAG Alignment with Human Feedback](#bai-2025) | [arXiv](https://arxiv.org/abs/2511.04880) |
| 2025 | Hu | [Memory in the Age of AI Agents: A Survey](#hu-2025) | [arXiv](https://arxiv.org/abs/2512.13564) |
| 2025 | Liu | [Bridging Tool Dependencies and Domain Knowledge: A Graph-Based Framework for In-Context Planning](#liu-2025) | [arXiv](https://arxiv.org/abs/2510.24690) |
| 2025 | Ouyang | [ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory](#ouyang-2025) | [arXiv](https://arxiv.org/abs/2509.25140) |
| 2025 | Suzgun | [Dynamic Cheatsheet: Test-Time Learning with Adaptive Memory](#suzgun-2025) | [arXiv](https://arxiv.org/abs/2504.07952) |
| 2025 | Wei | [Evo-Memory: Benchmarking LLM Agent Test-time Learning with Self-Evolving Memory](#wei-2025) | [arXiv](https://arxiv.org/abs/2511.20857) |
| 2025 | Zheng | [PPTAgent: Generating and Evaluating Presentations Beyond Text-to-Slides](#zheng-2025) | [arXiv](https://arxiv.org/abs/2501.03936) |
| 2026 | Bang | [Feedback Adaptation for Retrieval-Augmented Generation](#bang-2026) | [arXiv](https://arxiv.org/abs/2604.06647) |
| 2026 | Hazoom | [Iterate Until Retrieved: Factual Nugget Optimization for Discoverable Continual Corrections in Agentic RAG](#hazoom-2026) | [arXiv](https://arxiv.org/abs/2605.25641) |
| 2026 | Tablan | [Learning on the Job: Continual Learning from Deployment Feedback for Frozen-Weights Agents](#tablan-2026) | [arXiv](https://arxiv.org/abs/2607.22157) |
| 2026 | Zhao | [Large Language Model Agents Are Not Always Faithful Self-Evolvers](#zhao-2026) | [arXiv](https://arxiv.org/abs/2601.22436) |
| 2026 | van der Meer | [LegalCheck: Retrieval- and Context-Augmented Generation for Drafting Municipal Legal Advice Letters](#van-der-meer-2026) | [arXiv](https://arxiv.org/abs/2605.12012) |

## Summaries

<a id="tandon-2021"></a>

### Tandon (2021): Learning to Repair: Repairing Model Output Errors After Deployment Using a Dynamic Memory of Feedback

**Links:** [arXiv](https://arxiv.org/abs/2112.09737)

Lets a deployed, frozen LM keep improving from user feedback without retraining. The system pairs the model with a growing memory of cases where a user flagged an output error and gave general feedback on how to fix it, and a corrector model trained to turn that general feedback into specific edits of the output. For a new input, feedback from similar past cases is retrieved and applied. On script generation (a goal such as "bake a cake" mapped to a partially ordered list of steps), FBNet repairs errors with up to 30 points of improvement and starts to avoid similar mistakes on unseen inputs (up to 7 points in a controlled setting). NAACL 2022 Findings.

[↑ Back to the list](#papers)

---

<a id="dalvi-mishra-2022"></a>

### Dalvi Mishra (2022): Towards Teachable Reasoning Systems: Using a Dynamic Memory of User Feedback for Continual System Improvement

**Links:** [arXiv](https://arxiv.org/abs/2204.13074)

TeachMe is a QA system whose answers come with faithful, inspectable chains of reasoning from its own beliefs; a user who spots a false belief corrects it, and the correction is stored in a dynamic memory. Retrievals from that memory are added as context for later questions, so the system avoids the same mistake in similar situations, without retraining the frozen model. With simulated feedback it reaches within 1% of the upper bound (feedback on every example) with feedback on only 25% of the training examples; with real users, accuracy on a hidden test set rises by over 15% after teaching. EMNLP 2022.

[↑ Back to the list](#papers)

---

<a id="hartvigsen-2022"></a>

### Hartvigsen (2022): Aging with GRACE: Lifelong Model Editing with Discrete Key-Value Adaptors

**Links:** [arXiv](https://arxiv.org/abs/2211.11031)

Deployed models decay as inputs and needs shift, and existing editors degrade quickly over many sequential edits. GRACE spot-fixes streaming errors by writing new mappings into a discrete, local codebook in the model's latent space (keys are hidden states of the failing inputs, values the corrected activations, each with a deferral radius), without changing the weights, so unrelated inputs are untouched. It is the first method to sustain thousands of sequential edits from streaming errors, with state-of-the-art edit and retention on T5, BERT and GPT models while generalizing to unseen inputs. NeurIPS 2023.

[↑ Back to the list](#papers)

---

<a id="madaan-2022"></a>

### Madaan (2022): Memory-assisted prompt editing to improve GPT-3 after deployment

**Links:** [arXiv](https://arxiv.org/abs/2201.06009)

MemPrompt pairs GPT-3 with a growing memory of cases where it misunderstood the user's intent, each with the user's clarifying feedback. For a new query, the closest past case is looked up (sentence-embedding cosine, with a similarity threshold so that feedback is added only when relevant) and its feedback is appended to the prompt; the model is never retrained. On two lexical tasks and two ethical reasoning tasks, a simulated user teaches the deployed model and accuracy rises substantially on queries with the same kinds of misunderstanding. The closest early analogue of a feedback memory recalled by question similarity and injected into the prompt. EMNLP 2022.

[↑ Back to the list](#papers)

---

<a id="mitchell-2022"></a>

### Mitchell (2022): Memory-Based Model Editing at Scale

**Links:** [arXiv](https://arxiv.org/abs/2206.06520)

Model editors make local fixes to a pre-trained model, but struggle with an edit's scope (which inputs it should affect) and fail after many edits. SERAC (Semi-Parametric Editing with a Retrieval-Augmented Counterfactual model) keeps the base model frozen and stores edits in an explicit memory; a scope classifier decides whether a new input falls under a stored edit, and if so a small counterfactual model answers in light of it, otherwise the base model answers. On new editing problems for question answering, fact-checking and dialogue, only SERAC performs well on all three, clearly ahead of earlier editors. ICML 2022.

[↑ Back to the list](#papers)

---

<a id="fernandes-2023"></a>

### Fernandes (2023): Bridging the Gap: A Survey on Integrating (Human) Feedback for Natural Language Generation

**Links:** [arXiv](https://arxiv.org/abs/2305.00955)

Survey of how human feedback is used to improve text generation. It formalizes feedback and builds a taxonomy by format (numerical, ranking, natural language) and objective, and separates two ways of using it, for training or at decoding: using the feedback directly, or training a feedback (reward) model first. It also covers datasets, the practical concerns of collecting feedback, and AI feedback that replaces human judges with LLMs following principles.

[↑ Back to the list](#papers)

---

<a id="hosking-2023"></a>

### Hosking (2023): Human Feedback is not Gold Standard

**Links:** [arXiv](https://arxiv.org/abs/2309.16349)

Questions whether a single human preference score captures what matters in an LLM output. Preference scores cover most error types fairly well but under-represent factuality. With outputs generated to vary in assertiveness and complexity, more assertive answers are perceived as having fewer factual errors, so human annotation is not a fully reliable evaluation or training signal; preliminary evidence suggests that training on human feedback makes outputs disproportionately more assertive. A caution for any system that stores reader feedback: it needs validation. ICLR 2024.

[↑ Back to the list](#papers)

---

<a id="huang-2023"></a>

### Huang (2023): Large Language Models Cannot Self-Correct Reasoning Yet

**Links:** [arXiv](https://arxiv.org/abs/2310.01798)

Examines intrinsic self-correction, where a model revises its answer from its own judgement alone, without external feedback. On reasoning benchmarks the models rarely fix their errors and performance often drops after the correction round, because they cannot reliably judge the correctness of their answer; earlier reported gains relied on oracle labels to decide when to stop. The authors recommend reserving self-correction for settings with reliable external feedback and comparing it with baselines of equal inference cost.

[↑ Back to the list](#papers)

---

<a id="li-2023"></a>

### Li (2023): SheetCopilot: Bringing Software Productivity to the Next Level through Large Language Models

**Links:** [arXiv](https://arxiv.org/abs/2305.19308)

An agent that carries out spreadsheet tasks stated in natural language. It gives the model a small set of atomic actions that abstract what spreadsheet software can do, and plans with a state machine that observes the sheet, proposes a step, checks it and revises. On a curated set of 221 spreadsheet control tasks with automatic evaluation, it completes 44.3% in a single generation, well ahead of a direct code-generation baseline.

[↑ Back to the list](#papers)

---

<a id="madaan-2023"></a>

### Madaan (2023): Self-Refine: Iterative Refinement with Self-Feedback

**Links:** [arXiv](https://arxiv.org/abs/2303.17651)

Improves an output at test time without training: the same model generates a draft, writes specific feedback on it, and refines it, in a loop. Across seven tasks from dialogue response to code optimisation and maths reasoning, with GPT-3.5, ChatGPT and GPT-4, the refined outputs are preferred by humans and automatic metrics, by about 20 points on average. Gains are small on maths reasoning, where the model's own feedback rarely detects the error.

[↑ Back to the list](#papers)

---

<a id="pan-2023"></a>

### Pan (2023): Automatically Correcting Large Language Models: Surveying the landscape of diverse self-correction strategies

**Links:** [arXiv](https://arxiv.org/abs/2308.03188)

Survey of correcting LLM outputs (hallucination, unfaithful reasoning, toxicity) with automated feedback, produced by the model itself or by external tools, metrics or knowledge, so that little human feedback is needed. It sorts methods by when the correction happens: training-time, generation-time (re-ranking, feedback-guided decoding) and post-hoc (self-correction, external tools, multi-agent debate), reviews the applications and discusses open problems.

[↑ Back to the list](#papers)

---

<a id="shinn-2023"></a>

### Shinn (2023): Reflexion: Language Agents with Verbal Reinforcement Learning

**Links:** [arXiv](https://arxiv.org/abs/2303.11366)

Reinforces language agents without updating weights: after each trial, the agent turns the feedback signal, scalar or free text, into a verbal self-reflection stored in an episodic memory that conditions the next attempt. Reflexion improves sequential decision-making (ALFWorld), reasoning (HotpotQA) and programming, reaching 91% pass@1 on HumanEval against 80% for GPT-4 at the time.

[↑ Back to the list](#papers)

---

<a id="yang-2023"></a>

### Yang (2023): InterCode: Standardizing and Benchmarking Interactive Coding with Execution Feedback

**Links:** [arXiv](https://arxiv.org/abs/2306.14898)

A framework that treats interactive coding as a reinforcement-learning environment: the action is code, the observation is what running it returned, inside self-contained Docker containers. Three environments (Bash, SQL, Python) are built from NL2Bash, Spider and MBPP. Models evaluated with strategies such as ReAct and Plan & Solve do better when they can act and read execution feedback than when they emit a single answer, and the tasks remain far from solved.

[↑ Back to the list](#papers)

---

<a id="zhao-2023"></a>

### Zhao (2023): ExpeL: LLM Agents Are Experiential Learners

**Links:** [arXiv](https://arxiv.org/abs/2308.10144)

Fine-tuning an LLM for a decision-making task is costly and often impossible for API-only models. The Experiential Learning (ExpeL) agent gathers experience on training tasks through trial and error, keeps successful trajectories, and extracts natural-language insights by comparing successes and failures. At inference it recalls similar successful trajectories as examples and adds the insights to its prompt, with no parameter update. Performance rises steadily as experience accumulates on HotpotQA, ALFWorld and WebShop, and insights transfer to related tasks. AAAI 2024.

[↑ Back to the list](#papers)

---

<a id="zheng-2023"></a>

### Zheng (2023): Can We Edit Factual Knowledge by In-Context Learning?

**Links:** [arXiv](https://arxiv.org/abs/2305.12740)

Studies in-context knowledge editing (IKE): updating a fact the model holds by putting demonstrations in the prompt (copy, update and retain examples) instead of changing weights, which also works for black-box models served through an API. On GPT-J (6B), IKE reaches a success rate competitive with gradient-based editors with fewer side effects: less over-editing of similar but unrelated facts and less forgetting of other knowledge. It scales to models of tens to hundreds of billions of parameters such as OPT-175B.

[↑ Back to the list](#papers)

---

<a id="erdogan-2024"></a>

### Erdogan (2024): TinyAgent: Function Calling at the Edge

**Links:** [arXiv](https://arxiv.org/abs/2409.00608)

An end-to-end recipe for small language models that call functions on a laptop. Open models are first made to plan tool calls with the LLMCompiler framework, then a curated function-calling dataset is used to fine-tune 1.1B and 7B models; a tool-retrieval step shortens the prompt and quantization speeds up inference. The demonstration is a local assistant for the MacBook, and the fine-tuned models match or exceed GPT-4-Turbo on that function-calling task while running entirely on the device.

[↑ Back to the list](#papers)

---

<a id="li-2024"></a>

### Li (2024): RAM: Towards an Ever-Improving Memory System by Learning from Communications

**Links:** [arXiv](https://arxiv.org/abs/2404.12045)

A RAG framework whose memory keeps improving from conversations with users. Inspired by how people learn from teaching, RAM retrieves with recursive reasoning, reflects on each exchange, and updates its memory from the user's communicative feedback (corrections and hints in natural language). With simulated and real users it clearly beats standard RAG and self-knowledge baselines, especially on false-premise and multi-hop questions, and adapts to different kinds of feedback and retrievers.

[↑ Back to the list](#papers)

---

<a id="bai-2025"></a>

### Bai (2025): DMA: Online RAG Alignment with Human Feedback

**Links:** [arXiv](https://arxiv.org/abs/2511.04880)

Dynamic Memory Alignment adapts the ranking of a RAG system online from human feedback at three granularities: document, list and response. Document and list signals train pointwise and listwise rankers, response-level preferences drive policy optimization, and the result is distilled into a light scorer for low-latency serving (here memory means the context the LLM sees). Online A/B ablations isolate each feedback source and a multi-month industrial deployment improves user engagement; offline, retrieval stays competitive with gains on conversational QA (TriviaQA, HotpotQA).

[↑ Back to the list](#papers)

---

<a id="hu-2025"></a>

### Hu (2025): Memory in the Age of AI Agents: A Survey

**Links:** [arXiv](https://arxiv.org/abs/2512.13564)

Comprehensive survey of memory in LLM-based agents. It organizes the field by forms (token-level, parametric and latent memory), functions (what memory is used for, from facts to experience and working context) and dynamics (how memories are formed, evolve and are retrieved over time). It distinguishes agent memory from RAG and context engineering, and reviews benchmarks, frameworks and research frontiers.

[↑ Back to the list](#papers)

---

<a id="liu-2025"></a>

### Liu (2025): Bridging Tool Dependencies and Domain Knowledge: A Graph-Based Framework for In-Context Planning

**Links:** [arXiv](https://arxiv.org/abs/2510.24690)

Builds a tool knowledge graph from tool schemas (descriptions, arguments, output payloads) with a DeepResearch-style analysis, and a complementary graph from internal documents and standard operating procedures. The two graphs are fused, and a deep-sparse integration strategy aligns structural tool dependencies with procedural knowledge to generate exemplar plans for in-context planning, which better captures how tools interact.

[↑ Back to the list](#papers)

---

<a id="ouyang-2025"></a>

### Ouyang (2025): ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory

**Links:** [arXiv](https://arxiv.org/abs/2509.25140)

Agents in persistent roles repeat past errors because they do not learn from their history. ReasoningBank distils generalizable reasoning strategies from the agent's own successful and failed trajectories, judged by the agent itself; at test time relevant memories are retrieved to guide the task and new lessons are written back. Memory-aware test-time scaling (MaTTS) spends more compute per task to produce diverse experiences, which give contrastive signals for better memories. On web browsing and software engineering benchmarks it beats memories of raw trajectories or of successful routines only, in effectiveness and efficiency. ICLR 2026.

[↑ Back to the list](#papers)

---

<a id="suzgun-2025"></a>

### Suzgun (2025): Dynamic Cheatsheet: Test-Time Learning with Adaptive Memory

**Links:** [arXiv](https://arxiv.org/abs/2504.07952)

Gives a black-box LM a persistent memory that it curates itself at inference time: after each query it keeps short, reusable strategies, code snippets and insights rather than whole transcripts, and reads them back on later queries, without labels or human feedback. Claude 3.5 Sonnet's accuracy on AIME more than doubles, GPT-4o on Game of 24 goes from 10% to 99% once it reuses a Python solution, equation balancing reaches near-perfect accuracy, and GPQA-Diamond and MMLU-Pro gain 9% and 8% for Claude.

[↑ Back to the list](#papers)

---

<a id="wei-2025"></a>

### Wei (2025): Evo-Memory: Benchmarking LLM Agent Test-time Learning with Self-Evolving Memory

**Links:** [arXiv](https://arxiv.org/abs/2511.20857)

Most memory evaluations recall facts from past dialogue; Evo-Memory instead tests whether an agent accumulates and reuses experience over a stream of tasks, updating its memory after each one. The benchmark turns 10 multi-turn goal-oriented and single-turn reasoning and QA datasets into sequential task streams and implements over ten memory modules in one framework. It adds ExpRAG, a baseline that retrieves past experiences, and ReMem, an action-think-memory refine loop that interleaves reasoning, actions and memory updates.

[↑ Back to the list](#papers)

---

<a id="zheng-2025"></a>

### Zheng (2025): PPTAgent: Generating and Evaluating Presentations Beyond Text-to-Slides

**Links:** [arXiv](https://arxiv.org/abs/2501.03936)

Presentation generation in two stages modelled on how people work: first analyse reference decks to extract the functional types of slides and their content schemas, then draft an outline and produce each slide as a sequence of editing actions on a chosen reference slide. It also introduces PPTEval, which scores a deck on content, design and coherence; PPTAgent outperforms earlier text-to-slides methods on all three.

[↑ Back to the list](#papers)

---

<a id="bang-2026"></a>

### Bang (2026): Feedback Adaptation for Retrieval-Augmented Generation

**Links:** [arXiv](https://arxiv.org/abs/2604.06647)

RAG systems are corrected by users and experts in deployment, but evaluated as if static. The paper defines feedback adaptation with two metrics: correction lag (how long until behaviour changes after feedback) and post-feedback performance (accuracy on semantically related queries afterwards). Training-based approaches trade lag against reliability. PatchRAG, a minimal inference-time baseline, stores each correction as (question, corrected answer, evidence), scores it against a new question by a weighted sum of question-to-question and question-to-evidence cosine, and puts the top ones in the prompt: correction is immediate and generalizes; content-only retrieval barely benefits from feedback, while question-to-question matching adds 21 F1 points on HotpotQA. ACL 2026 Findings.

[↑ Back to the list](#papers)

---

<a id="hazoom-2026"></a>

### Hazoom (2026): Iterate Until Retrieved: Factual Nugget Optimization for Discoverable Continual Corrections in Agentic RAG

**Links:** [arXiv](https://arxiv.org/abs/2605.25641)

In B2B agentic RAG, users send free-form feedback; the paper keeps the actionable factual corrections and turns each into a factual nugget, a short standalone knowledge-base entry. Iterative Nugget Optimization (INO) uses the production RAG as a test harness: it probes the nugget with the triggering query and paraphrases, reflects on failed retrieval and answer traces, and rewrites the nugget until it is retrieved and cited. On two production agents (product support, support tickets) across several companies, INO improves discoverability and use of corrections in automated and human evaluations, and a controlled production experiment shows higher user satisfaction.

[↑ Back to the list](#papers)

---

<a id="tablan-2026"></a>

### Tablan (2026): Learning on the Job: Continual Learning from Deployment Feedback for Frozen-Weights Agents

**Links:** [arXiv](https://arxiv.org/abs/2607.22157)

Agents with frozen models discard what each episode teaches. Pairing the model with an external memory that distils each episode into one retrievable natural-language rule (WHEN-THEN, checked by a write-time validator, searched by the agent itself) turns ordinary feedback into continual learning. On the banking domain of τ-bench, against a static RAG over the whole policy corpus, learning from the one-bit outcome verdict lifts single-trial success to 1.6x the baseline and learning from after-the-fact corrections to 2.6x, solving 22 of the 84 tasks the baseline never solves; results hold on Mistral Large (self-hostable) and Claude Sonnet 5, and each model gains from the store built by the other.

[↑ Back to the list](#papers)

---

<a id="zhao-2026"></a>

### Zhao (2026): Large Language Model Agents Are Not Always Faithful Self-Evolvers

**Links:** [arXiv](https://arxiv.org/abs/2601.22436)

Self-evolving agents accumulate experience, but do their decisions actually depend on it? With causal interventions on raw and condensed experience across four frameworks, 13 LLM backbones and 9 environments, the paper finds an asymmetry: agents rely on raw experience but often ignore or misread condensed experience (insights, rules), even when it is all they are given, in single- and multi-agent settings and at every scale. Causes: the semantic limits of condensed content, processing biases that suppress it, and tasks where pretrained priors are enough. A reason to measure whether recalled lessons change the output. ICML 2026.

[↑ Back to the list](#papers)

---

<a id="van-der-meer-2026"></a>

### van der Meer (2026): LegalCheck: Retrieval- and Context-Augmented Generation for Drafting Municipal Legal Advice Letters

**Links:** [arXiv](https://arxiv.org/abs/2605.12012)

A system deployed at the Municipality of Amsterdam that drafts responses to objections with an LLM, retrieval of laws and precedents from curated legal knowledge bases (RAG) and case-specific context (CAG), under controlled prompting; an expert reviews each letter before it goes out. Drafts take minutes instead of hours and capture most of the required legal reasoning (often 80% to 100% of the essential content); legal staff report less workload and more consistent application of the law, without replacing their judgment. ICAIL 2026 short paper.

[↑ Back to the list](#papers)

---

## See also

- [02. RAG Retrieval and Embeddings](02-rag-retrieval-and-embeddings.md)
- [04. Post-training - RL RLHF and Fine-tuning](04-post-training-rl-rlhf-and-fine-tuning.md): feedback through training
- [05. Agents Reasoning and World Models](05-agents-reasoning-and-world-models.md)
- [06. Self-Improving Systems and Prompt Optimization](06-self-improving-systems-and-prompt-optimization.md): optimization of prompts and harnesses from traces
- [09. Legal AI - LLM RAG and Benchmarks](09-legal-ai-llm-rag-and-benchmarks.md)
