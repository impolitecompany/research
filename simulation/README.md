# Reproduce the payment and switching examples

These are constructed scenarios. **We did not observe the payment effect in production.** No network access, paid model calls or third-party Python packages are needed. Run with Python 3.10 or newer in this directory.

    python3 -B reproduce.py
    python3 -B controls.py
    python3 -B detour.py
    python3 -B checks.py

The scripts regenerate six CSVs. The suite has 14 numerical checks, including exhaustive small cases and a separate enumeration of shortest paths. The [data dictionary](schema.json) describes every column, unit, scenario parameter, comparator and expected file checksum.

## What to check

- **detours.csv** compares CD throughout against AD once followed by CD. The dynamic optimizer can also choose other paths. At the baseline cold bid of 1,150, forcing the detour would increase expected charges by 187.28 microdollars. The optimizer avoids it, so the gain relative to the best fixed pair is zero. At 5,000 the gain is 104.395, while D loses 371.25 in expected receipts. Both examples assume 48 certain turns.
- **thresholds.csv** reproduces Table 3. With D’s repeat bid at 250, its minimum profitable opening bid in the baseline market is 3,623. The code checks the integer immediately below each threshold.
- **grid.csv** reports 240 cases. The comparator for partial replacement allows only AB and CD. Allowing partial replacement improves 154 cases, including 60 with no discount. An unrestricted fixed choice ties the dynamic optimum in all 240.
- **certificates.csv** reproduces Appendix B. The shortest-path test certifies 223 ties and leaves 17 undecided.
- **controls.csv** compares two rules for ranking pairs in Appendix C.2. A lower preparation score can raise the expected settlement charge.
- **delivery.csv** contains the assumed quality and expense inputs in Appendix C.3. The usable fractions are illustrative.

The buyer starts from AB. The model assumes stationary bids, equivalent accepted service, symmetric split judgments, continued eligibility for reuse after nonpayment, sufficient funds and survival independent of supplier choice. One microdollar is one millionth of a US dollar. Net provider receipts exclude execution expenses from the calculation. Scenario comparisons use exact fractions before export. The separate timing study, hosted billing check and local chain replay are outside this simulation package.
