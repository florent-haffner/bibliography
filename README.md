# Bibliography

An annotated reading list on large language models, retrieval-augmented generation, agents, evaluation and legal AI: 183 papers in 12 themes. Each theme has an overview, key takeaways, a table of papers and a short summary of each paper.

| # | Theme | Papers |
|---|---|---|
| 01 | [LLM Foundations and Model Families](themes/01-llm-foundations-and-model-families.md) | 17 |
| 02 | [RAG Retrieval and Embeddings](themes/02-rag-retrieval-and-embeddings.md) | 20 |
| 03 | [Hallucination and Reliability](themes/03-hallucination-and-reliability.md) | 33 |
| 04 | [Post-training - RL RLHF and Fine-tuning](themes/04-post-training-rl-rlhf-and-fine-tuning.md) | 15 |
| 05 | [Agents Reasoning and World Models](themes/05-agents-reasoning-and-world-models.md) | 10 |
| 06 | [Self-Improving Systems and Prompt Optimization](themes/06-self-improving-systems-and-prompt-optimization.md) | 13 |
| 07 | [LLM Ensembles](themes/07-llm-ensembles.md) | 5 |
| 08 | [Evaluation and Benchmarks](themes/08-evaluation-and-benchmarks.md) | 11 |
| 09 | [Legal AI - LLM RAG and Benchmarks](themes/09-legal-ai-llm-rag-and-benchmarks.md) | 18 |
| 10 | [Legal AI - Formal Logic and Data Protection](themes/10-legal-ai-formal-logic-and-data-protection.md) | 6 |
| 11 | [Scientific and High-Stakes Applications](themes/11-scientific-and-high-stakes-applications.md) | 6 |
| 12 | [Agentic Tools and Memory](themes/12-agentic-tools-and-memory.md) | 29 |

## How it works

All metadata (authors, years, links, summaries) lives in `data/bibliography.json`. `python3 scripts/build.py` regenerates this README and the `themes/` pages. Run locally next to the PDFs, it also writes a local view whose tables link to the PDF when it is present and to arXiv or the DOI otherwise. PDFs are not part of this repository.

`python3 scripts/add_papers.py --theme NN file.pdf ...` files PDFs dropped at the root: it reads the arXiv ID on page 1, takes the title, first author and year from arXiv, renames and moves the PDF into the theme folder, adds an entry whose summary is left to write and runs `build.py`. Without `--theme` it only lists what it would add. `--download` takes arXiv IDs or URLs instead of local files, and `--fetch-missing` downloads the PDF of every paper that has an arXiv ID but no local copy.

`python3 scripts/check_metadata.py` reads the PDFs (it needs `pdftotext` from poppler) and lists papers with no online link, a year that differs from the first arXiv submission, or a first author that does not appear on page 1.

Years are the year of first publication (first arXiv submission when there is one).

## License

The notes, summaries, metadata and scripts in this repository are dedicated to the public domain under [CC0 1.0](LICENSE). The papers themselves belong to their authors and publishers: this repository contains no PDF, only links to the original sources (arXiv, DOI or official page).

