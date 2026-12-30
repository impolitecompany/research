# Who Pays to Warm an Inference Provider?

Amlandeep Bhadra  ·  30 December 2026  ·  Not peer reviewed

Your chat app asks two AI providers to answer each message. A rival offers a lower price but charges extra to read the chat history. With five messages left, should you switch?

Both providers are *warm*, meaning they can reuse the work of reading earlier messages. [Anikesh Parashar and colleagues](https://arxiv.org/abs/2610.19292v1) calculate how many turns it takes to cover the cost of switching models. We apply that idea to a pair of providers.

### Which provider should you keep?

You use A and B. You can swap A for C, B for D, or both. Assume all pairs meet the same quality and speed requirements. Add the first bill to four turns at each pair’s repeat price.

Expected cost per million simulated chats, in US dollars

| Choice | First turn | Each later turn | Five turns |
| --- | ---: | ---: | ---: |
| Keep A and B | $995 | $995 | $4,976 |
| Replace A with C | $1,302 | $860 | $4,741 |
| Replace B with D | $1,794 | $995 | $5,773 |
| Replace both | $2,041 | $739 | $4,997 |

Prices include fees and the cost of judging disagreements. We round each column separately.

**Keep B and bring in C.** You pay about $307 extra on the first turn and save $136 on each later turn. Three more turns cover the switch. By the fifth, you’ve saved $235 per million chats. With eight turns left, C and D become the cheapest pair.

### Does it pay to choose again every turn?

[STAR (Jiayuan Liu and colleagues)](https://arxiv.org/abs/2610.19316v1) and [IEMAS (Hongze Liu and colleagues)](https://arxiv.org/abs/2603.17302v1) both account for reusable work. We asked how often to choose a pair when bids stay fixed.

We varied chat length, discounts and how often C and B agreed. Letting the buyer swap one provider instead of both cut the bill in 154 of 240 simulations, including all 60 with no discount.

With all four pairs available, **choosing once was as cheap as choosing every turn** in all 240 cases. We assumed the choice of provider didn’t affect chat length.

[Simulation code and results](https://github.com/impolitecompany/research/tree/paper-02-v1/simulation) · [Sources for this page](#sources-1)

## Who pays for the first read?

[Waggoner and Chen](https://cdn.aaai.org/ojs/13151/13151-64-16668-1-2-20201228.pdf) study what happens when people get paid for agreeing. [Liu and Chen](https://ijcai.org/proceedings/2016/532) ask how that reward affects effort. Our question is what a buyer gets to keep when a provider earns nothing.

In our example, the app pays both providers when they agree. Otherwise, it pays a judge to pick a winner. The loser earns nothing but still offers the discount next time.

Raise D’s bid from $1,150 to $5,000 per million paid first answers. Its repeat bid stays at $250. You want C and D for the next 48 turns. What if you bring in D now, but wait one turn to bring in C?

### D answers 48 times either way

D agrees with C 91% of the time. Assume the judge picks D in half of all disagreements. That gives D a 95.5% chance of getting paid. Pair D with A instead and they agree only 76% of the time. D’s chance of getting paid falls to 88%.

On turn two, D offers the same discount either way. Waiting one turn to hire C delays the cost of C’s first read. From turn three on, the two plans cost the same.

| Plan | Buyer pays | D receives |
| --- | ---: | ---: |
| C and D for all 48 turns | $40,492.70 | $15,858.73 |
| A and D once, then C and D | $40,388.31 | $15,487.48 |
| Change | −0.26% | −2.34% |

Expected totals per million simulated 48-turn chats. D’s receipts are after fees and before computing costs.

### When does the extra switch pay?

Across a million chats, D can expect payment for 75,000 fewer first answers. Each one would have cost the buyer $0.004798 above the repeat price, including fees. That saves $359.85. Using A instead of C for one turn costs an extra $255.46 at repeat prices.

**The buyer saves about $104. D earns $371 less.** Both plans ask D to read the same million chat histories.

In this example the switch starts to pay when D’s first bid reaches about 14.5 times its repeat bid. At the original bid of $1,150, it *adds* $187 to the buyer’s bill.

Would a provider still offer the discount after losing the first vote and earning nothing? We have no real bids that answer that question.

[Technical supplement and proofs](https://impolitecompany.github.io/research/Who-Pays-to-Warm-an-Inference-Provider.pdf) · [48-turn results](https://github.com/impolitecompany/research/blob/paper-02-v1/simulation/detours.csv) · [Sources for this page](#sources-2)

<a id="sources-1"></a>

**Sources for page 1**

## When to switch providers

### How many turns repay a switch?

Parashar and colleagues calculate the break-even point. TurnCost and Relay-Router follow the cost of changing models during a task. Miao’s team studies how long to keep saved context. Jia’s team asks when to edit it.

- **A. Parashar, A. Dutta, V. Chauhan, S. Gulwani, P. Gupta, H. Hasanbeig, V. Le, A. Tiwari and J. Williams** (2026). [Whose turn is it? Context-guided model routing for stateful agents](https://arxiv.org/abs/2610.19292v1).
- **P. Kumar and R. K. Pandey** (2026). [TurnCost: Turns, Not Observations: Cache-Aware Loop Engineering for Coding Agents](https://arxiv.org/abs/2610.15093v1).
- **P. Yao, J. Yu, C. Hu, Y. Han and Y. Deng** (2026). [Relay-Router: A Model Routing System for Real-World Agents](https://arxiv.org/abs/2612.10269v1).
- **S. Miao, T. Nie, Y. Zhou, S. Yuan, Y. Lu and Y. Zhu** (2026). [Routing and Cache Retention for Multi-Turn LLM Inference: Theory and Implementation](https://arxiv.org/abs/2611.34584v2).
- **H. Jia, Y. Yang, Y. Liu, S. Luo, C. Wu, Y. Li, Y. Chen, K. Xu, C. Ran, H. Peng, P. S. Yu and B. Chong** (2026). [Mark Now, Sweep Later: Scheduling Context Edits under Prefix Caching in LLM Agents](https://arxiv.org/abs/2612.28038v1).

### How much longer will a chat last?

Our proof uses a timing argument from Karlin and colleagues that Augustine, Irani and Swamy adapted to power management. Marshall and Proschan explain when surviving longer tells us something about the wait ahead.

- **A. R. Karlin, M. S. Manasse, L. A. McGeoch and S. Owicki** (SODA 1990, pp. 301–309). [Competitive Randomized Algorithms for Non-Uniform Problems](https://www.academia.edu/123026667/Competitive_randomized_algorithms_for_non_uniform_problems).
- **J. Augustine, S. Irani and C. Swamy** (SIAM Journal on Computing, 2008). [Optimal Power-Down Strategies](https://www.math.uwaterloo.ca/~cswamy/papers/dpm-journ.pdf). · [DOI](https://doi.org/10.1137/05063787X)
- **A. W. Marshall and F. Proschan** (Sixth Berkeley Symposium, vol. 1, pp. 395–415, 1972). [Classes of Distributions Applicable in Replacement with Renewal Theory Implications](https://digicoll.lib.berkeley.edu/record/113193/files/math_s6_v1_article-21.pdf).
- **M. Z. Anis and K. Basu** (2012). [Tests for exponentiality against NBUE alternatives: a Monte Carlo comparison](https://arxiv.org/abs/1207.7311v1).

### Can an intermediate step cost less?

Work on renting, switching and factory scheduling explains why going through a third option can be cheaper. In our example that option has to answer a real message.

- **Z. Lotker, B. Patt-Shamir and D. Rawitz** (2008). [Rent, Lease or Buy: Randomized Algorithms for Multislope Ski Rental](https://arxiv.org/abs/0802.2832v1).
- **L. Ai, X. Wu, L. Huang, L. Huang, P. Tang and J. Li** (2014). [The Multi-shop Ski Rental Problem](https://arxiv.org/abs/1404.2671v1).
- **D. Simchi-Levi and Y. Xu** (2019, revised 2021). [Phase Transitions in Bandits with Switching Constraints](https://arxiv.org/abs/1905.10825v4).
- **D. M. Carvalho and M. C. V. Nascimento** (2021). [Hybrid matheuristics to solve the integrated lot sizing and scheduling problem on parallel machines with sequence-dependent and non-triangular setup](https://arxiv.org/abs/2101.04677v1).

### Where do the prices come from?

OpenRouter explains how it keeps a chat with one provider. Anthropic and DeepSeek list prices for reading cached input. The bids on pages 1 and 2 are hypothetical.

- **OpenRouter** (Accessed 28 December 2026). [Prompt Caching, Provider Sticky Routing](https://openrouter.ai/docs/guides/best-practices/prompt-caching).
- **Anthropic** (Accessed 28 December 2026). [Claude pricing, base input and prompt caching](https://platform.claude.com/docs/en/about-claude/pricing).
- **DeepSeek** (Accessed 28 December 2026). [Models & Pricing, off-peak API rates](https://api-docs.deepseek.com/quick_start/pricing/).

**Disclosure.** Impolite has a commercial interest in the system. OpenAI Codex assisted with research, analysis, code and drafting. Anthropic Claude assisted with code and the timing study in the supplement.

[Related work in the technical supplement](https://impolitecompany.github.io/research/paper.html#S8)

<a id="sources-2"></a>

**Sources for page 2**

## Who gets paid and why

### How does another answer affect payment?

Waggoner and Chen study rewards for agreement. Liu and Chen examine effort. Gao’s team and, separately, Witt and Klinger study incentives to report honestly. Kim and colleagues show why two models can make the same mistake.

- **B. Waggoner and Y. Chen** (HCOMP, 2014). [Output Agreement Mechanisms and Common Knowledge](https://cdn.aaai.org/ojs/13151/13151-64-16668-1-2-20201228.pdf).
- **Y. Liu and Y. Chen** (IJCAI, 2016). [Learning to Incentivize: Eliciting Effort via Output Agreement](https://ijcai.org/proceedings/2016/532).
- **A. Gao, J. R. Wright and K. Leyton-Brown** (2016). [Incentivizing Evaluation via Limited Access to Ground Truth: Peer-Prediction Makes Things Worse](https://arxiv.org/abs/1606.07042v1).
- **L. Witt and L. Klinger** (2026). [Governing AI Agent Swarms via Cost-Aware Multi-Task Peer Prediction](https://arxiv.org/abs/2612.14735v1).
- **E. Kim, A. Garg, K. Peng and N. Garg** (2025). [Correlated Errors in Large Language Models](https://arxiv.org/abs/2506.07962v1).

### What does the auction sell?

STAR and IEMAS account for work that carries over between requests. Harris and colleagues auction priority. Rontogiannis and colleagues study reliability. Chen and colleagues model errors by both suppliers and buyers.

- **J. Liu, M. Guo, J. Gan and V. Conitzer** (2026). [Truthful and Expected-Payment-Optimal Model Routing in Graph-Based Agentic Workflows](https://arxiv.org/abs/2610.19316v1).
- **H. Liu, C. Guo, Y. Li, M. Wang, J. Lou, S. Yuan, H. Zhou, C. Wu and J. Li** (2026). [IEMAS: An Incentive-Efficiency Routing Framework for Open Agentic Web Ecosystems](https://arxiv.org/abs/2603.17302v1).
- **K. Harris, S. Prasad, A. Trockman, N. Haghtalab and M. I. Jordan** (2026). [Inference Auctions](https://arxiv.org/abs/2609.40070v2).
- **D. Rontogiannis, A. Artola Velasco and M. Gomez Rodriguez** (2026). [Learning the Cost of Reliable Inference](https://arxiv.org/abs/2609.28322v3).
- **H. Chen, Z. Xin, L. Zhang, L. Xue and G. Zhu** (2026). [Error-Aware Reverse Auction Mechanism for Large Language Model Routing](https://arxiv.org/abs/2608.12719v2).

### What happens when suppliers change their bids?

Lewis and Yildirim study competition, and Wei and colleagues examine what a new supplier learns. Hou’s team studies pricing. Gemp’s team studies successive auctions. Farhadi and colleagues ask when to hire another provider. Our examples hold bids fixed within each chat.

- **T. R. Lewis and H. Yildirim** (International Economic Review, 2005). [Managing Switching Costs in Multiperiod Procurements with Strategic Buyers](https://doi.org/10.1111/j.1468-2354.2005.00366.x).
- **Q. Wei, J. Zhang and X. Sun** (Journal of Industrial and Management Optimization 17(6), 3559–3580, 2021). [Incentive contract design for supplier switching with considering learning effect](https://doi.org/10.3934/jimo.2020133).
- **X. Hou, Y. Lu, R. Karanjai, P. Pan, S. Lin, L. Xu and W. Shi** (2026). [Specialists Hold, Generalists Discount: Asymmetric Equilibrium in LLM Routing Auctions](https://arxiv.org/abs/2612.08681v1).
- **I. Gemp, S. Trivedi, A. Fisch, F. Huot, M. Kaisers, M. Lapata, W. W. Cohen, A. Agarwal, K. Larson and J. Eisenstein** (2026). [Decentralized LLM Workflows via Sequential Auctions](https://arxiv.org/abs/2610.22201v1).
- **F. Farhadi, M. Chli and N. R. Jennings** (2021). [Optimal Auction Design for the Gradual Procurement of Strategic Service Provider Agents](https://arxiv.org/abs/2110.12846v1).

### Who settles a dispute?

GenLayer describes voting on a proposed result. Draft ERC-8183 gives an evaluator the power to release funds. Our example uses a judge who chooses between two answers.

- **GenLayer** (Accessed 28 December 2026). [How GenLayer works](https://docs.genlayer.com/understand-genlayer-protocol/optimistic-democracy-how-genlayer-works).
- **Davide Crapis, Bryan Lim, Tay Weixiong and Chooi Zuhwa** (Draft, 2026). [ERC-8183: Agentic Commerce](https://eips.ethereum.org/EIPS/eip-8183).

[Related work in the technical supplement](https://impolitecompany.github.io/research/paper.html#S8)
