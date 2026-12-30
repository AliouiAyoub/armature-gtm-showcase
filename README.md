# From Data to Pipeline

Which developer tools deserve a discovery call first? This independent portfolio example shows how to turn a manually reviewed table into an auditable shortlist. All four records are fictional. No outreach was sent and no commercial outcomes were measured. This project is unaffiliated with Armature.

## Run offline

Use Python 3.11 or later with the standard library. From the repository root run

```sh
python score.py
python -m unittest -v
```

The first result should be Fictional Delta with 9/10. Its 46 percentage point gap earns four points. Pricing and hiring contribute two, recent activity adds two and buyer verification adds one.

## Input contract

Use `python score.py example.csv` with the exact header in synthetic.csv. The collector only reads local CSV files. It normalizes whitespace, rejects duplicate names ignoring case and validates whole numbers. Resolve aliases and check that products are independent commercial vendors before import.

| Field | Meaning |
|---|---|
| product | Unique product label |
| named_pct, weighted_share_pct | Displayed percentages from the same study and period, 0–100, optional percent sign. Blank means unknown. |
| pricing, funded_24m, hiring | One if public pricing, funding within 24 months or current hiring is verified, respectively. Otherwise zero. |
| news_months | Completed months since relevant news. Leave blank if unknown. |
| buyer_verified | One for a verified decision-maker, otherwise zero. No contact details needed. |

## Prioritization hypothesis

Subtract weighted first-choice share from the mention rate. Gaps of 1, 10, 25 and 40 percentage points earn 1, 2, 3 and 4 points respectively. Missing and negative gaps earn zero and require review. Each binary signal adds one. News under six months adds two, six through twelve adds one. Sort by score, then gap descending with unknowns last, then name.

The rates use different weighting. Their difference is a research prompt, never a conversion rate or proof of buying intent. Check flagged rows before acting. Validate the rubric against qualified conversations before relying on it.

## Design choices

I challenged missing mention data and approved the scoring thresholds. I used Codex for implementation and testing. This simplified version replaces live collection with local input so anyone can reproduce the logic without third-party data or credentials.

Public methodological references include [Armature leaderboards](https://armature.tech/leaderboards), [site access rules](https://armature.tech/robots.txt) and [terms](https://armature.tech/terms). No ranking data is distributed here.
