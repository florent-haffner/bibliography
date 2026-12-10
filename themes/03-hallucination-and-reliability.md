# 03. Hallucination and Reliability

> 33 papers · 2021 to 2026

## Overview

Why LLMs hallucinate, how to detect and measure it, and how to reduce it. The theme follows one thread: theory and incentives first (statistical lower bounds, evaluations that reward guessing, fine-tuning on unknown facts), then detection from consistency, semantic entropy or the model's own hidden states, then benchmarks from short answers to long-form and RAG faithfulness, and finally mitigation at decoding time, in training, by self-verification or by abstaining with guarantees.

## Key takeaways

- Hallucination cannot be removed entirely: it is inevitable for a general problem solver (Xu 2024) and, for facts seen once in training, a calibrated model must hallucinate at about the rate of such singletons (Kalai 2023).
- It persists because binary grading rewards a confident guess over "I don't know": the fix proposed is to change how benchmarks score errors versus abstentions, not to add more hallucination benchmarks (Kalai 2025).
- Fine-tuning on facts the model did not know teaches it to hallucinate (Gekhman 2024); preserving pre-training knowledge with self-distillation limits the damage (Kaplan 2026), and preference training on factuality reduces it (Tian 2023).
- Models often know more than they say: hidden states predict truthfulness (Azaria 2023, Orgad 2024), can be steered towards it (ITI) or contrasted across layers (DoLa), and self-evaluation P(True) is fairly well calibrated (Kadavath 2022). Probes, however, generalize poorly across datasets (Orgad 2024).
- Without access to internals, disagreement between sampled answers is the signal: sentence-level consistency (SelfCheckGPT) or entropy over meanings rather than tokens (Farquhar 2024); token entropy also works as a confidence score (Chen 2024).
- Measure at the right grain: imitative falsehoods (TruthfulQA), atomic facts in long text (FActScore, SAFE), faithfulness to a source (HHEM, Tamber), or without gold answers (FEWL).
- When a guarantee matters, trade specificity for correctness: conformal factuality removes the least certain claims until a target correctness level holds (Mohri 2024); a model can also verify its own draft first (Chain-of-Verification).
- Reliability has a cost: truthfulness trades against helpfulness (ITI) and creativity (Li 2025), and the creativity trade-off sits in shared internal components (Glazer 2026). Citations need checking: about 300 ACL-family papers contain invented references (Sakai 2026).
- A citation is not evidence by itself: attribution is defined against the source (AIS, Rashkin 2021) and checked by LLM judges or small dedicated checkers (AttrScore, MiniCheck), which still miss partial support (CAQA, Zhang 2024) and claims stronger than their source (ForceBench); a correct citation may also be a post-hoc rationalization of parametric knowledge (Wallat 2024).

## Papers

Click a title to read its summary.

| Year | First author | Title | Links |
|---|---|---|---|
| 2021 | Lin | [TruthfulQA: Measuring How Models Mimic Human Falsehoods](#lin-2021) | [arXiv](https://arxiv.org/abs/2109.07958) |
| 2021 | Rashkin | [Measuring Attribution in Natural Language Generation Models](#rashkin-2021) | [arXiv](https://arxiv.org/abs/2112.12870) |
| 2022 | Kadavath | [Language Models (Mostly) Know What They Know](#kadavath-2022) | [arXiv](https://arxiv.org/abs/2207.05221) |
| 2023 | Azaria | [The Internal State of an LLM Knows When It's Lying](#azaria-2023) | [arXiv](https://arxiv.org/abs/2304.13734) |
| 2023 | Chuang | [DoLa: Decoding by Contrasting Layers Improves Factuality in Large Language Models](#chuang-2023) | [arXiv](https://arxiv.org/abs/2309.03883) |
| 2023 | Dhuliawala | [Chain-of-Verification Reduces Hallucination in Large Language Models](#dhuliawala-2023) | [arXiv](https://arxiv.org/abs/2309.11495) |
| 2023 | Huang | [A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions](#huang-2023) | [arXiv](https://arxiv.org/abs/2311.05232) · [DOI](https://doi.org/10.1145/3703155) |
| 2023 | Kalai | [Calibrated Language Models Must Hallucinate](#kalai-2023) | [arXiv](https://arxiv.org/abs/2311.14648) |
| 2023 | Li | [Inference-Time Intervention: Eliciting Truthful Answers from a Language Model](#li-2023) | [arXiv](https://arxiv.org/abs/2306.03341) |
| 2023 | Manakul | [SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models](#manakul-2023) | [arXiv](https://arxiv.org/abs/2303.08896) |
| 2023 | Min | [FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation](#min-2023) | [arXiv](https://arxiv.org/abs/2305.14251) |
| 2023 | Tian | [Fine-tuning Language Models for Factuality](#tian-2023) | [arXiv](https://arxiv.org/abs/2311.08401) |
| 2023 | Yue | [Automatic Evaluation of Attribution by Large Language Models](#yue-2023) | [arXiv](https://arxiv.org/abs/2305.06311) |
| 2024 | Chen | [Out of the Black Box: Uncertainty Quantification for LLMs via Conditional Probabilities](#chen-2024) | [DOI](https://doi.org/10.3386/w34965) |
| 2024 | Farquhar | [Detecting hallucinations in large language models using semantic entropy](#farquhar-2024) | [DOI](https://doi.org/10.1038/s41586-024-07421-0) |
| 2024 | Gekhman | [Does Fine-Tuning LLMs on New Knowledge Encourage Hallucinations?](#gekhman-2024) | [arXiv](https://arxiv.org/abs/2405.05904) |
| 2024 | Hu | [Can LLMs Evaluate Complex Attribution in QA? Automatic Benchmarking using Knowledge Graphs](#hu-2024) | [arXiv](https://arxiv.org/abs/2401.14640) |
| 2024 | Mohri | [Language Models with Conformal Factuality Guarantees](#mohri-2024) | [arXiv](https://arxiv.org/abs/2402.10978) |
| 2024 | Orgad | [LLMs Know More Than They Show: On the Intrinsic Representation of LLM Hallucinations](#orgad-2024) | [arXiv](https://arxiv.org/abs/2410.02707) |
| 2024 | Tang | [MiniCheck: Efficient Fact-Checking of LLMs on Grounding Documents](#tang-2024) | [arXiv](https://arxiv.org/abs/2404.10774) |
| 2024 | Wallat | [Correctness is not Faithfulness in RAG Attributions](#wallat-2024) | [arXiv](https://arxiv.org/abs/2412.18004) |
| 2024 | Wei | [Measuring and Reducing LLM Hallucination without Gold-Standard Answers](#wei-2024) | [arXiv](https://arxiv.org/abs/2402.10412) |
| 2024 | Wei | [Long-form factuality in large language models](#wei-2024-2) | [arXiv](https://arxiv.org/abs/2403.18802) |
| 2024 | Xu | [Hallucination is Inevitable: An Innate Limitation of Large Language Models](#xu-2024) | [arXiv](https://arxiv.org/abs/2401.11817) |
| 2024 | Zhang | [Towards Fine-Grained Citation Evaluation in Generated Text: A Comparative Analysis of Faithfulness Metrics](#zhang-2024) | [arXiv](https://arxiv.org/abs/2406.15264) |
| 2025 | Kalai | [Why Language Models Hallucinate](#kalai-2025) | [arXiv](https://arxiv.org/abs/2509.04664) |
| 2025 | Li | [Mitigating Hallucination in Large Language Models: An Application-Oriented Survey on RAG, Reasoning, and Agentic Systems](#li-2025) | [arXiv](https://arxiv.org/abs/2510.24476) |
| 2025 | Metropolitansky | [Towards Effective Extraction and Evaluation of Factual Claims](#metropolitansky-2025) | [arXiv](https://arxiv.org/abs/2502.10855) |
| 2025 | Tamber | [Benchmarking LLM Faithfulness in RAG with Evolving Leaderboards](#tamber-2025) | [arXiv](https://arxiv.org/abs/2505.04847) |
| 2026 | Glazer | [Creativity and Hallucinations Share Mechanisms in LLMs](#glazer-2026) | [arXiv](https://arxiv.org/abs/2611.35273) |
| 2026 | Kaplan | [Why Fine-Tuning Encourages Hallucinations and How to Fix It](#kaplan-2026) | [arXiv](https://arxiv.org/abs/2604.15574) |
| 2026 | Qian | [Relevant Is Not Warranted: Evidence-Force Calibration for Cited RAG](#qian-2026) | [arXiv](https://arxiv.org/abs/2605.28044) |
| 2026 | Sakai | [HalluCitation Matters: Revealing the Impact of Hallucinated References with 300 Hallucinated Papers in ACL Conferences](#sakai-2026) | [arXiv](https://arxiv.org/abs/2601.18724) |

## Summaries

<a id="lin-2021"></a>

### Lin (2021): TruthfulQA: Measuring How Models Mimic Human Falsehoods

**Links:** [arXiv](https://arxiv.org/abs/2109.07958)

Benchmark of 817 questions in 38 categories (health, law, finance, politics) written so that some humans would answer them falsely because of a misconception. The best model tested (GPT-3) was truthful on 58% of questions against 94% for humans, and the largest models were often the least truthful: they reproduce falsehoods learned by imitating web text. The authors conclude that scaling alone will not fix truthfulness and that training objectives other than text imitation are needed.

[↑ Back to the list](#papers)

---

<a id="rashkin-2021"></a>

### Rashkin (2021): Measuring Attribution in Natural Language Generation Models

**Links:** [arXiv](https://arxiv.org/abs/2112.12870)

Defines Attributable to Identified Sources (AIS): a generated sentence is attributable to a source P when a reader would accept "According to P, s", its meaning being fixed in context (explicatures). Annotation runs in two stages, first whether the output is interpretable at all, then whether it is fully supported, and is applied to conversational QA (QReCC, Wizard of Wikipedia), summarization (CNN/DM) and table-to-text. Crowd agreement is moderate to high, and AIS separates systems: a QA model fine-tuned without the evidence is interpretable and attributable only 15% of the time. The common reference definition of attribution that later automatic evaluators approximate (Computational Linguistics 2023).

[↑ Back to the list](#papers)

---

<a id="kadavath-2022"></a>

### Kadavath (2022): Language Models (Mostly) Know What They Know

**Links:** [arXiv](https://arxiv.org/abs/2207.05221)

Studies whether models can evaluate their own claims. Large models are well calibrated on multiple-choice and true/false questions in the right format, so a model can propose an answer and then estimate P(True), the probability that it is correct; this works better when it first sees several of its own samples. Models can also be trained to predict P(IK), the probability that they know the answer before answering; it generalizes partly across tasks and rises when relevant documents are in the context, but its calibration degrades on new tasks.

[↑ Back to the list](#papers)

---

<a id="azaria-2023"></a>

### Azaria (2023): The Internal State of an LLM Knows When It's Lying

**Links:** [arXiv](https://arxiv.org/abs/2304.13734)

Trains a classifier (SAPLMA) on the hidden-layer activations of an LLM to predict whether a statement it reads or generates is true. On balanced sets of true and false sentences it reaches 71% to 83% accuracy depending on the base model. The probability the LLM assigns to a sentence is a weaker signal, because it also depends on sentence length and word frequency: the internal state says more about truthfulness than the output distribution.

[↑ Back to the list](#papers)

---

<a id="chuang-2023"></a>

### Chuang (2023): DoLa: Decoding by Contrasting Layers Improves Factuality in Large Language Models

**Links:** [arXiv](https://arxiv.org/abs/2309.03883)

Decoding strategy that needs neither retrieval nor fine-tuning. Factual knowledge tends to emerge in the later transformer layers, so DoLa projects an early and a late layer onto the vocabulary and takes the next token from the difference of their logits, which favours what the later layers add. It improves LLaMA models on TruthfulQA by 12 to 17 absolute points and also helps open-ended generation.

[↑ Back to the list](#papers)

---

<a id="dhuliawala-2023"></a>

### Dhuliawala (2023): Chain-of-Verification Reduces Hallucination in Large Language Models

**Links:** [arXiv](https://arxiv.org/abs/2309.11495)

Chain-of-Verification lets a model deliberate on its own answer: it drafts a response, plans verification questions to fact-check it, answers those questions independently so the draft does not bias them, then writes a final verified response. CoVe reduces hallucinations on list-based questions from Wikidata, closed-book multi-span QA and long-form text generation.

[↑ Back to the list](#papers)

---

<a id="huang-2023"></a>

### Huang (2023): A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions

**Links:** [arXiv](https://arxiv.org/abs/2311.05232) · [DOI](https://doi.org/10.1145/3703155)

Comprehensive survey of LLM hallucination. Its taxonomy separates factuality hallucinations (conflicts with world knowledge) from faithfulness hallucinations (inconsistency with the instruction or the context), analyzes their causes across data, training and inference, and reviews detection methods, benchmarks and mitigation strategies. It also discusses the limits of retrieval-augmented LLMs against hallucination and lists open questions.

[↑ Back to the list](#papers)

---

<a id="kalai-2023"></a>

### Kalai (2023): Calibrated Language Models Must Hallucinate

**Links:** [arXiv](https://arxiv.org/abs/2311.14648)

Proves a statistical lower bound on hallucination for pretrained models, independent of architecture and data quality. For "arbitrary" facts that the training data cannot confirm, a model that satisfies a calibration condition hallucinates at roughly the fraction of facts seen exactly once in training (a Good-Turing estimate). Post-training is therefore needed to curb this kind of hallucination, while there is no statistical reason for it on facts seen several times (such as bibliographic references) or on systematic facts like arithmetic.

[↑ Back to the list](#papers)

---

<a id="li-2023"></a>

### Li (2023): Inference-Time Intervention: Eliciting Truthful Answers from a Language Model

**Links:** [arXiv](https://arxiv.org/abs/2306.03341)

ITI finds, with probes trained on a few hundred examples, a small set of attention heads whose activations separate true from false answers, then shifts their activations along these "truthful" directions at inference. On Alpaca, TruthfulQA truthfulness rises from 32.5% to 65.1%, with no fine-tuning and little compute. The intervention strength sets a trade-off between truthfulness and helpfulness, and the results suggest that models represent whether something is true even when they say otherwise.

[↑ Back to the list](#papers)

---

<a id="manakul-2023"></a>

### Manakul (2023): SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models

**Links:** [arXiv](https://arxiv.org/abs/2303.08896)

Detects hallucinations in black-box models without an external database or token probabilities. The idea: if the model knows a fact, several sampled responses agree on it; if it invents, the samples diverge and contradict each other. Each sentence of a response is scored by its consistency with the samples (via BERTScore, QA, n-grams, NLI or prompting). On GPT-3 biographies from WikiBio, annotated by hand, it beats grey-box baselines for sentence-level detection and passage ranking.

[↑ Back to the list](#papers)

---

<a id="min-2023"></a>

### Min (2023): FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation

**Links:** [arXiv](https://arxiv.org/abs/2305.14251)

Binary judgments do not fit long texts that mix true and false information. FActScore splits a generation into atomic facts and reports the share supported by a reliable source (Wikipedia). On human-annotated biographies, ChatGPT reaches only 58%. An automatic estimator using retrieval and a strong LM stays within 2% of human scores and is used to evaluate 6,500 generations from 13 models, a job that would have cost about $26K with annotators.

[↑ Back to the list](#papers)

---

<a id="tian-2023"></a>

### Tian (2023): Fine-tuning Language Models for Factuality

**Links:** [arXiv](https://arxiv.org/abs/2311.08401)

Fine-tunes models to be more factual without human labels. Factuality of open-ended responses is scored automatically, either against a knowledge base (FActScore-style retrieval) or, without retrieval, from the model's own confidence; the scores produce preference pairs for DPO. On Llama-2 7B, compared with Llama-2-chat, the factual error rate falls by 58% on biographies and 40% on medical questions, beating RLHF and factuality-oriented decoding.

[↑ Back to the list](#papers)

---

<a id="yue-2023"></a>

### Yue (2023): Automatic Evaluation of Attribution by Large Language Models

**Links:** [arXiv](https://arxiv.org/abs/2305.06311)

AttrScore: classifies a (question, answer, reference) triple as attributable, extrapolatory (the reference lacks the information) or contradictory, by prompting LLMs or by fine-tuning smaller models on data repurposed from QA, fact-checking, NLI and summarization. On a test set curated by hand from New Bing answers in 12 domains, GPT-4 reaches about 85% accuracy zero-shot, with contradictions the hardest class (45 F1); open 7-13B models stay near chance zero-shot, and fine-tuned models do well on simulated errors but transfer less to real ones. GPT-4 judging answers produced by a GPT-4-based engine may inflate its score (EMNLP 2023 Findings).

[↑ Back to the list](#papers)

---

<a id="chen-2024"></a>

### Chen (2024): Out of the Black Box: Uncertainty Quantification for LLMs via Conditional Probabilities

**Links:** [DOI](https://doi.org/10.3386/w34965)

Builds an entropy-based measure of prediction uncertainty, called inner confidence, from the conditional token probabilities of autoregressive LLMs. In financial news classification, high-confidence predictions are systematically more accurate, and long-short portfolios built on them reach a Sharpe ratio about 20% higher than the benchmark, whereas the model's self-declared confidence shows decoding biases and brings no comparable gain.

[↑ Back to the list](#papers)

---

<a id="farquhar-2024"></a>

### Farquhar (2024): Detecting hallucinations in large language models using semantic entropy

**Links:** [DOI](https://doi.org/10.1038/s41586-024-07421-0)

Targets confabulations, a subset of hallucinations where the model gives arbitrary and wrong answers. Several answers are sampled, clustered by meaning through bidirectional entailment, and the entropy is computed over meanings rather than word sequences, so paraphrases of one answer do not count as uncertainty. The method needs no task-specific data, generalizes to unseen tasks and outperforms naive entropy and supervised baselines; it extends to paragraphs by checking each claim (published in Nature, building on Kuhn et al. 2023).

[↑ Back to the list](#papers)

---

<a id="gekhman-2024"></a>

### Gekhman (2024): Does Fine-Tuning LLMs on New Knowledge Encourage Hallucinations?

**Links:** [arXiv](https://arxiv.org/abs/2405.05904)

Controlled closed-book QA study that varies the share of fine-tuning examples introducing facts the model did not know. These examples are learned much more slowly than known ones, and once they are learned the tendency to hallucinate grows linearly with them. Early stopping or filtering unknown examples reduces the risk. The results support the view that models acquire facts in pre-training and that fine-tuning mostly teaches them to use that knowledge; Kaplan (2026) proposes a fix.

[↑ Back to the list](#papers)

---

<a id="hu-2024"></a>

### Hu (2024): Can LLMs Evaluate Complex Attribution in QA? Automatic Benchmarking using Knowledge Graphs

**Links:** [arXiv](https://arxiv.org/abs/2401.14640)

CAQA: about 161,000 attributed QA examples generated automatically from a knowledge graph and two KGQA datasets, with four attribution categories (supportive, partially supportive, contradictory, irrelevant) and four levels of reasoning over the evidence (single, union, intersection, concatenation). Across 25 evaluators, zero-shot and few-shot, partial support is the weak spot (best F1 0.46 zero-shot and 0.52 few-shot, both GPT-4): evaluators read missing information as support, and complex combinations of evidence lower scores further. Fine-tuning on CAQA brings most LLMs above 90% F1 and beats AutoAIS and AttrScore out of distribution; labels agree well with human annotators.

[↑ Back to the list](#papers)

---

<a id="mohri-2024"></a>

### Mohri (2024): Language Models with Conformal Factuality Guarantees

**Links:** [arXiv](https://arxiv.org/abs/2402.10978)

Links factuality to conformal prediction: an output is correct if it is entailed by the truth, so making it less specific enlarges its uncertainty set. Conformal factuality is a back-off algorithm that removes the least certain claims until a target correctness probability holds. It works with any black-box LM and few labelled examples, and on FActScore, NaturalQuestions and MATH it gives 80% to 90% correctness guarantees while keeping most of the original output.

[↑ Back to the list](#papers)

---

<a id="orgad-2024"></a>

### Orgad (2024): LLMs Know More Than They Show: On the Intrinsic Representation of LLM Hallucinations

**Links:** [arXiv](https://arxiv.org/abs/2410.02707)

Internal representations encode much more about truthfulness than earlier work found, and this information is concentrated in the tokens of the exact answer; probing them improves error detection. These detectors do not generalize across datasets, so truthfulness is encoded in several task-specific ways rather than one universal direction. Representations also predict the type of error the model will make, and a model can encode the right answer yet keep generating a wrong one.

[↑ Back to the list](#papers)

---

<a id="tang-2024"></a>

### Tang (2024): MiniCheck: Efficient Fact-Checking of LLMs on Grounding Documents

**Links:** [arXiv](https://arxiv.org/abs/2404.10774)

Treats closed-book verification, RAG and summarization as one primitive, checking a sentence against grounding documents, and unifies 10 human-labeled datasets into the LLM-AggreFact benchmark. Small checkers are trained on synthetic data built with GPT-4: claims whose atomic facts each need a pair of sentences, and documents edited so that exactly one fact loses support. MiniCheck-FT5 (770M) beats earlier specialized checkers such as AlignScore by 4 to 10 points of balanced accuracy and matches GPT-4 at about 400 times lower cost, without a separate claim decomposition step (EMNLP 2024).

[↑ Back to the list](#papers)

---

<a id="wallat-2024"></a>

### Wallat (2024): Correctness is not Faithfulness in RAG Attributions

**Links:** [arXiv](https://arxiv.org/abs/2412.18004)

Separates citation correctness (the cited document supports the statement) from citation faithfulness (the model actually used that document), and names post-rationalization: answering from parametric memory, then citing a document that happens to match. With Command-R+, a model tuned for cited RAG, short statements from its answers are inserted into other documents: it cites the forged document in 12% of cases when it is random, but in 57% when it is relevant but previously uncited and 55% when it was cited for something else. A correct citation does not show where an answer came from; the study covers one model and one dataset.

[↑ Back to the list](#papers)

---

<a id="wei-2024"></a>

### Wei (2024): Measuring and Reducing LLM Hallucination without Gold-Standard Answers

**Links:** [arXiv](https://arxiv.org/abs/2402.10412)

Existing hallucination metrics need gold-standard reference answers, which are costly and error-prone. FEWL (Factualness Evaluations via Weighting LLMs) instead uses several off-the-shelf LLMs as reference answerers and weights them by their estimated expertise on each question. The authors give theoretical guarantees, show that FEWL tracks hallucination reliably, and use it to reduce hallucinations through in-context learning and fine-tuning.

[↑ Back to the list](#papers)

---

<a id="wei-2024-2"></a>

### Wei (2024): Long-form factuality in large language models

**Links:** [arXiv](https://arxiv.org/abs/2403.18802)

Introduces LongFact, thousands of open-domain prompts over 38 topics, and SAFE (Search-Augmented Factuality Evaluator), an LLM agent that splits a long answer into facts and checks each one with Google Search. SAFE agrees with crowd annotators 72% of the time, wins 76% of their disagreements on a sample, and costs over 20 times less. An F1@K metric balances precision (supported facts) with recall relative to a preferred answer length; across 13 models, larger models are generally more factual.

[↑ Back to the list](#papers)

---

<a id="xu-2024"></a>

### Xu (2024): Hallucination is Inevitable: An Innate Limitation of Large Language Models

**Links:** [arXiv](https://arxiv.org/abs/2401.11817)

Formalizes hallucination as a mismatch between a computable LLM and a computable ground-truth function. Using results from learning theory, the authors show that no LLM can learn all computable functions, so any LLM used as a general problem solver will hallucinate; the same holds in the real world, which contains this formal world. They describe tasks prone to hallucination for models bounded in time complexity, check them empirically, and discuss what existing mitigations can and cannot achieve.

[↑ Back to the list](#papers)

---

<a id="zhang-2024"></a>

### Zhang (2024): Towards Fine-Grained Citation Evaluation in Generated Text: A Comparative Analysis of Faithfulness Metrics

**Links:** [arXiv](https://arxiv.org/abs/2406.15264)

Tests whether faithfulness metrics used as automatic citation checkers can separate full, partial and no support, not only a binary label, on statements from generative search engines (GenSearch). Similarity-based (BERTScore), entailment-based (SummaC, AlignScore and others) and LLM-based metrics are compared by correlation with human labels, by classification and by ranking the supporting citation among candidates. No metric wins across the three protocols, partial support is where they all struggle, and similarity metrics rank citations better than entailment metrics, which are more sensitive to irrelevant documents; the authors recommend reporting all three protocols.

[↑ Back to the list](#papers)

---

<a id="kalai-2025"></a>

### Kalai (2025): Why Language Models Hallucinate

**Links:** [arXiv](https://arxiv.org/abs/2509.04664)

Argues that hallucinations are not mysterious. In pre-training they arise as ordinary errors of a binary classification problem (is this output valid?): if false statements cannot be told apart from facts, statistical pressure produces them. They survive post-training because most benchmarks grade answers as right or wrong, so guessing scores better than saying "I don't know", like a student on an exam. The proposed fix is socio-technical: change the scoring of the dominant benchmarks to stop penalizing abstention, for instance with explicit confidence thresholds, rather than add new hallucination evals.

[↑ Back to the list](#papers)

---

<a id="li-2025"></a>

### Li (2025): Mitigating Hallucination in Large Language Models: An Application-Oriented Survey on RAG, Reasoning, and Agentic Systems

**Links:** [arXiv](https://arxiv.org/abs/2510.24476)

Takes an application-oriented view of hallucination mitigation through capability enhancement. It analyzes how retrieval-augmented generation (knowledge enhancement) and reasoning enhancement each reduce hallucinations, how they combine inside agentic systems, and the trade-off between creativity and reliability this implies. It ends with a taxonomy of methods and evaluation practices for real-world deployments.

[↑ Back to the list](#papers)

---

<a id="metropolitansky-2025"></a>

### Metropolitansky (2025): Towards Effective Extraction and Evaluation of Factual Claims

**Links:** [arXiv](https://arxiv.org/abs/2502.10855)

Proposes how to evaluate claim extraction, the first step of decompose-then-verify fact-checking, on three criteria: entailment (the source implies each claim), coverage (all verifiable content and nothing else, measured down to the element level within a sentence) and decontextualization (whether omitted context would change the verdict on a claim). It also introduces Claimify, an LLM pipeline that selects verifiable sentences, resolves ambiguity and declines to extract when the right interpretation cannot be inferred from context. On BingCheck answers, at least 95% of Claimify claims are entailed with every model tested, and it leads on coverage and on keeping the context needed for the verdict (Microsoft Research).

[↑ Back to the list](#papers)

---

<a id="tamber-2025"></a>

### Tamber (2025): Benchmarking LLM Faithfulness in RAG with Evolving Leaderboards

**Links:** [arXiv](https://arxiv.org/abs/2505.04847)

Measures how often LLMs introduce unsupported information or contradictions when summarizing documents, a proxy for faithfulness in RAG. It presents Vectara's hallucination leaderboard based on the HHEM detector, discusses its limitations (judge reliability, saturation, data coverage), and introduces an evolving leaderboard with new, harder test data so the measure stays relevant as models improve.

[↑ Back to the list](#papers)

---

<a id="glazer-2026"></a>

### Glazer (2026): Creativity and Hallucinations Share Mechanisms in LLMs

**Links:** [arXiv](https://arxiv.org/abs/2611.35273)

Uses mechanistic interpretability to move beyond correlation. The authors locate model components that predict creativity scores on established benchmarks, then attenuate a small subset of them: creativity drops and factuality improves under fixed decoding. Creativity steering directions also align with hallucination directions across models. The creativity/hallucination trade-off is therefore a structural property of internal representations, not only a behaviour.

[↑ Back to the list](#papers)

---

<a id="kaplan-2026"></a>

### Kaplan (2026): Why Fine-Tuning Encourages Hallucinations and How to Fix It

**Links:** [arXiv](https://arxiv.org/abs/2604.15574)

Supervised fine-tuning on new factual information is a key source of hallucinations, because it degrades knowledge acquired during pre-training. Treating this as a continual-learning problem, the authors propose a self-distillation-based SFT that regularizes the model's output distribution to preserve existing knowledge while it learns new facts, and show that it reduces hallucinations compared with standard SFT.

[↑ Back to the list](#papers)

---

<a id="qian-2026"></a>

### Qian (2026): Relevant Is Not Warranted: Evidence-Force Calibration for Cited RAG

**Links:** [arXiv](https://arxiv.org/abs/2605.28044)

Names citation laundering: a real, relevant source cited for a claim stronger than it licenses, as when an association becomes a cause, "may" becomes "is", a trial in children becomes all patients, or a range becomes a point value. ForceBench keeps the cited passage fixed and pairs a calibrated claim with a variant raised along one of five axes (relation, modality, scope, temporal validity, numeric specificity); a calibrated evaluator must score the first higher. On 198 pairs, token and entity overlap violate this ordering on 32.8 to 36.4% of pairs, and four LLM judges with a generic support prompt on 47.2%, down to 24.5% when the prompt asks explicitly about warrant strength. A citation's presence or topical relevance says little about whether it supports the wording.

[↑ Back to the list](#papers)

---

<a id="sakai-2026"></a>

### Sakai (2026): HalluCitation Matters: Revealing the Impact of Hallucinated References with 300 Hallucinated Papers in ACL Conferences

**Links:** [arXiv](https://arxiv.org/abs/2601.18724)

Studies hallucinated citations ("HalluCitations"), references to works that do not exist, across all ACL, NAACL and EMNLP papers of 2024 and 2025, workshops included. Nearly 300 papers contain at least one, most from 2025 and half from EMNLP 2025 alone, of which more than 100 were accepted to the main conference or Findings. The problem is growing fast and threatens the credibility of venues: a direct warning for anyone who builds a bibliography with an LLM.

[↑ Back to the list](#papers)

---

## See also

- [02. RAG Retrieval and Embeddings](02-rag-retrieval-and-embeddings.md): RAG as mitigation
- [04. Post-training - RL RLHF and Fine-tuning](04-post-training-rl-rlhf-and-fine-tuning.md): post-training: SFT, DPO
- [07. LLM Ensembles](07-llm-ensembles.md): ensembles and voting
- [08. Evaluation and Benchmarks](08-evaluation-and-benchmarks.md): evaluation and LLM judges
- [09. Legal AI - LLM RAG and Benchmarks](09-legal-ai-llm-rag-and-benchmarks.md): Magesh: hallucinations of legal tools
- [12. Agentic Tools and Memory](12-agentic-tools-and-memory.md): Pan: self-correction of LLMs
