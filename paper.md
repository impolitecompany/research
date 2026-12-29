# Who Pays to Warm an Inference Provider?

Provider switching under payment on agreement

Amlandeep Bhadra · Impolite · working paper, preprint, not peer reviewed · 2026-12-29

Page: https://impolitecompany.github.io/research/ · PDF: https://impolitecompany.github.io/research/Who-Pays-to-Warm-an-Inference-Provider.pdf

## Abstract

In multi-turn LLM inference, prompt caching can preserve reusable context even when a provider earns nothing. Under payment on agreement, only answers that match the final decision earn payment. We show when a buyer can reduce its expected bill by introducing a supplier through a lower-agreement partner and then switching partners. If the next turn is certain, the switch pays exactly when the drop in expected entry charges exceeds the intermediate pair's extra repeat cost. With uncertain continuation, postponing the other entrant also matters. In one simulated market the effect begins at a cold bid 14.492 times the repeat bid. At the baseline ratio of 4.6, the optimal policy saves nothing over the best fixed pair. At a ratio of 20, the buyer saves 104.395 microdollars over 48 turns while the entrant loses 371.25 in expected receipts. Published token rates permit large discounts on some input mixes. We have no observed provider bids showing this behavior. We adapt classical rent-or-buy arguments to compare fixed and repeated selection. Of 240 synthetic cases, 154 favor allowing partial replacement over restricting the choice to two disjoint pairs, including 60 with no repeat discount. The best fixed pair ties the dynamic optimum throughout. Every duration law in the grid satisfies the residual demand condition by construction. We did not test the payment effect in production. Separate system checks provide no estimate of customer savings or answer quality.

## What kind of evidence this is

- Observed in production: No. No provider has been observed behaving this way.
- Source of the numbers: a model with constructed bids and assumed agreement rates. No provider supplied them.
- Customer savings: not measured.

## Proposition 3: when a change of partner pays

With a certain next turn, using pair AD for one turn before pair CD lowers the buyer's expected bill exactly when
(w_CD - w_AD) * d_D > m_AD - m_CD. Here w is the probability that D is paid beside each partner, d_D the gap between
D's cold and repeat charges, and m a pair's expected repeat charge per turn.

## Table 3 · How large the cold bid must be

Units: millionths of a US dollar. D's repeat bid is 250. Comparator: moving to CD directly.

| Agreement of A and D | A's repeat bid | Payment probability gap | Repeat charge gap | Minimum cold bid of D | Multiple of D's repeat bid |
|---:|---:|---:|---:|---:|---:|
| 0.71 | 430 | 0.100 | 298.905 | 3,210 | 12.840 |
| 0.76 | 430 | 0.075 | 255.455 | 3,623 | 14.492 |
| 0.81 | 430 | 0.050 | 212.005 | 4,449 | 17.796 |
| 0.76 | 330 | 0.075 | 166.575 | 2,450 | 9.800 |
| 0.76 | 530 | 0.075 | 344.335 | 4,797 | 19.188 |

- Baseline cold bid 1,150: gain over the best single pair is 0.
- The effect begins at 3,623, 14.492 times the repeat bid.
- At 5,000 the buyer saves 104.395 microdollars over 48 turns and provider D's expected receipts fall by 371.25.

## Data

- https://impolitecompany.github.io/research/simulation/thresholds.csv
- https://impolitecompany.github.io/research/simulation/detours.csv
