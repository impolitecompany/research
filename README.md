# Who Pays to Warm an Inference Provider?

**Amlandeep Bhadra** · Impolite Working Paper 02 · 30 December 2026 · Not peer reviewed

[Read the main paper](https://impolitecompany.github.io/research/) · [Four-page PDF](Who-Pays-to-Warm-an-Inference-Provider-short.pdf) · [Markdown](short.md) · [Sources](https://impolitecompany.github.io/research/#sources-1)

Your chat app asks two AI providers to answer each message. A rival offers a lower price but charges extra to read the chat history. With five messages left, should you switch?

The first two pages work through that decision and show how a buyer can save money at a provider’s expense. The last two pages credit the research behind each example. All bids are hypothetical.

## Cite the main paper

Bhadra, Amlandeep. “Who Pays to Warm an Inference Provider?” Impolite Working Paper 02, short edition, 30 December 2026.

[BibTeX](short.bib) · [CSL JSON](short.csl.json) · [Discuss the paper](https://github.com/impolitecompany/research/issues)

## Technical supplement

The [original paper](https://impolitecompany.github.io/research/paper.html) gives the assumptions, proofs and sensitivity checks. See [the payment comparison](https://impolitecompany.github.io/research/paper.html#S6), [thresholds](https://impolitecompany.github.io/research/paper.html#S6.T3) and [the proposed test](https://impolitecompany.github.io/research/paper.html#S7).

[Supplement PDF · 16 pages](Who-Pays-to-Warm-an-Inference-Provider.pdf) · [LaTeX](main.tex) · [Original release](https://github.com/impolitecompany/research/tree/paper-02-v1) · [Supplement citation](citation.bib)

## Reproduce the results

The [simulation instructions](simulation/README.md) cover all six CSVs and 14 checks. Table and section numbers in the scripts refer to the supplement. The short paper reports the same expected costs per million chats and rounds the results for display.

The main paper is written in [HTML](index.html). Print with CSS page sizes, background graphics on and browser headers and footers off. The supplement uses pdfLaTeX. Run `pdflatex -no-shell-escape -halt-on-error main.tex` three times to build it.
