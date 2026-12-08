# 10. Legal AI - Formal Logic and Data Protection

> 6 papers · 2015 to 2025

## Overview

Formalization of norms (defeasible deontic logic), logical reasoning of LLMs, and data protection compliance (GDPR, EUDPR).

## Key takeaways

- LLM pipeline: legal text, then atomic snippets, then DDL rules, then consistency checks (Horner).
- Executing DDL rules with Answer Set Programming (Governatori).
- Strengthening the logical reasoning of LLMs for legal applications (Nguyen).
- Data protection: a GDPR ontology (Bartolini), compliance of privacy policies (Rahat), EDPS orientations on generative AI.

## Papers

Click a title to read its summary.

| Year | First author | Title | Links |
|---|---|---|---|
| 2015 | Bartolini | [Using Ontologies to Model Data Protection Requirements in Workflows](#bartolini-2015) | [DOI](https://doi.org/10.1007/978-3-319-50953-2_17) |
| 2022 | Rahat | [Is Your Policy Compliant? A Deep Learning-based Empirical Study of Privacy Policies' Compliance with GDPR](#rahat-2022) | [DOI](https://doi.org/10.1145/3559613.3563195) |
| 2023 | Nguyen | [Enhancing Logical Reasoning in Large Language Models to Facilitate Legal Applications](#nguyen-2023) | [arXiv](https://arxiv.org/abs/2311.13095) |
| 2024 | Governatori | [An ASP Implementation of Defeasible Deontic Logic](#governatori-2024) | [DOI](https://doi.org/10.1007/s13218-024-00854-9) |
| 2025 | EDPS | [Generative AI and the EUDPR: Orientations for Ensuring Data Protection Compliance when Using Generative AI Systems (Version 2)](#edps-2025) | [Link](https://www.edps.europa.eu/system/files/2025-10/25-10_28_revised_genai_orientations_en.pdf) |
| 2025 | Horner | [Toward Robust Legal Text Formalization into Defeasible Deontic Logic using LLMs](#horner-2025) | [arXiv](https://arxiv.org/abs/2506.08899) |

## Summaries

<a id="bartolini-2015"></a>

### Bartolini (2015): Using Ontologies to Model Data Protection Requirements in Workflows

**Links:** [DOI](https://doi.org/10.1007/978-3-319-50953-2_17)

Written during the GDPR reform, this paper proposes a bottom-up ontology of the data protection domain: its constituents and their relationships, with emphasis on the new duties of data controllers. As a proof of concept, the ontology annotates business process models (BPMN) with data protection requirements, so that controllers see their duties, auditors get a first compliance model and supervisory authorities can detect violations.

[↑ Back to the list](#papers)

---

<a id="rahat-2022"></a>

### Rahat (2022): Is Your Policy Compliant? A Deep Learning-based Empirical Study of Privacy Policies' Compliance with GDPR

**Links:** [DOI](https://doi.org/10.1145/3559613.3563195)

Since the GDPR came into force, companies have rewritten their privacy policies, but these remain long, vague and full of jargon, and over 32% of surveyed users find them hard to understand. The authors build a deep learning system that checks whether privacy policies disclose what the GDPR requires and use it in an empirical study, which finds widespread non-compliance.

[↑ Back to the list](#papers)

---

<a id="nguyen-2023"></a>

### Nguyen (2023): Enhancing Logical Reasoning in Large Language Models to Facilitate Legal Applications

**Links:** [arXiv](https://arxiv.org/abs/2311.13095)

Asks how to teach logical reasoning to LLMs while keeping the link between language and logic, since legal concepts and judgments rest on such reasoning. Focusing on law and related fields, it proposes Reinforcement Learning from Logical Feedback, where feedback from logical reasoning guides the training of the model, and discusses its potential for legal applications.

[↑ Back to the list](#papers)

---

<a id="governatori-2024"></a>

### Governatori (2024): An ASP Implementation of Defeasible Deontic Logic

**Links:** [DOI](https://doi.org/10.1007/s13218-024-00854-9)

Implements Defeasible Deontic Logic, an efficient rule-based non-monotonic formalism suited to legal reasoning about obligations, permissions, prohibitions and exceptions, as a meta-program in Answer Set Programming. The implementation is evaluated against a recent set of benchmarks, showing that declarative ASP solvers can run DDL reasoning efficiently.

[↑ Back to the list](#papers)

---

<a id="edps-2025"></a>

### EDPS (2025): Generative AI and the EUDPR: Orientations for Ensuring Data Protection Compliance when Using Generative AI Systems (Version 2)

**Links:** [Link](https://www.edps.europa.eu/system/files/2025-10/25-10_28_revised_genai_orientations_en.pdf)

Second version (October 2025) of the European Data Protection Supervisor's orientations for EU institutions, bodies and agencies that use generative AI under Regulation (EU) 2018/1725. It refines the definition of generative AI, adds an action-oriented compliance checklist and reviews key principles such as lawfulness, data minimization, accuracy, transparency, data subject rights and security across the system's lifecycle.

[↑ Back to the list](#papers)

---

<a id="horner-2025"></a>

### Horner (2025): Toward Robust Legal Text Formalization into Defeasible Deontic Logic using LLMs

**Links:** [arXiv](https://arxiv.org/abs/2506.08899)

LLM pipeline that formalizes legal texts into Defeasible Deontic Logic: complex normative language is segmented into atomic snippets, deontic rules are extracted, then checked for syntactic and semantic coherence. This extended version adds a refined completeness metric, a two-stage pipeline with a dedicated refinement step and stricter error evaluation. On the Australian Telecommunications Consumer Protections Code, well-guided LLMs produce formalizations close to expert ones.

[↑ Back to the list](#papers)

---

## See also

- [09. Legal AI - LLM RAG and Benchmarks](09-legal-ai-llm-rag-and-benchmarks.md)
