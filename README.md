# Who Pays to Warm an Inference Provider?

*Provider switching under payment on agreement*

**Amlandeep Bhadra** · impolite.io

**Working paper 02 · Version 1 · 29 December 2026 · Not peer reviewed**

[Read online](https://impolitecompany.github.io/research/paper.html) · [PDF](Who-Pays-to-Warm-an-Inference-Provider.pdf) · [LaTeX](main.tex) · [Simulations](simulation/) · [Cite](citation.bib)

## Abstract

In multi-turn LLM inference, prompt caching can preserve reusable context even when a provider earns nothing. Under payment on agreement, only answers that match the final decision earn payment. We show when a buyer can reduce its expected bill by introducing a supplier through a lower-agreement partner and then switching partners. If the next turn is certain, the switch pays exactly when the drop in expected entry charges exceeds the intermediate pair's extra repeat cost. With uncertain continuation, postponing the other entrant also matters.

In one simulated market the effect begins at a cold bid 14.492 times the repeat bid. At the baseline ratio of 4.6, the optimal policy saves nothing over the best fixed pair. At a ratio of 20, the buyer saves 104.395 microdollars over 48 turns while the entrant loses 371.25 in expected receipts. Published token rates permit large discounts on some input mixes. We have no observed provider bids showing this behavior.

We adapt classical rent-or-buy arguments to compare fixed and repeated selection. Of 240 synthetic cases, 154 favor allowing partial replacement over restricting the choice to two disjoint pairs, including 60 with no repeat discount. The best fixed pair ties the dynamic optimum throughout. Every duration law in the grid satisfies the residual demand condition by construction. We did not test the payment effect in production. Separate system checks provide no estimate of customer savings or answer quality.

## Review and reproduction

Independent technical feedback is welcome through [GitHub Issues](https://github.com/impolitecompany/research/issues). Please point to a page or equation and explain which conclusion changes. In particular, we welcome evidence about reuse after a lost payment and any counterexample to Proposition 3.

See [Section 6](https://impolitecompany.github.io/research/paper.html#S6), [Table 3](https://impolitecompany.github.io/research/paper.html#S6.T3) and [the proposed test](https://impolitecompany.github.io/research/paper.html#S7). The [simulation instructions](simulation/README.md) describe the assumptions, input bids and commands. The paper describes local timings and an internal billing check separately from these simulations.

Build the PDF by running pdflatex -no-shell-escape -halt-on-error main.tex three times with a current TeX Live installation. The HTML edition was generated using LaTeXML 0.8.8 and formatted for reading on the web.

## Citation

Bhadra, Amlandeep. “Who Pays to Warm an Inference Provider?” Impolite Working Paper 02, version 1. Manuscript dated 28 December 2026. Released 29 December 2026.

[BibTeX](citation.bib) · [CSL JSON](citation.csl.json) · [Original abstract](https://github.com/impolitecompany/research/tree/abstract-v1)
