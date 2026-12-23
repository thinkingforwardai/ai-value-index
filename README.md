[![Thinking Forward](https://raw.githubusercontent.com/thinkingforwardai/.github/master/profile/assets/thinking-forward-banner.png)](https://thinkingforward.ai/)

# Thinking Forward AI Value Index

A Python reference implementation by [Jakub Polec](https://jakubpolec.com/) and [Thinking Forward](https://thinkingforward.ai/). Compare which supervised AI pilots deserve investigation first. The score reflects editorial assumptions about a proposed workflow. It cannot predict profit or authorize deployment.

[Interactive scoring](https://thinkingforward.ai/value-2027/#explore) · [90 workflows](https://github.com/thinkingforwardai/ai-industry-use-cases/tree/main/2027) · [Full rating guide](method.json)

## Run in a checkout

Python 3.10 or later. No dependencies, network requests or credentials.

```sh
python3 ai_value_index.py --ratings 3 2 3 2 1 2
python3 example.py
python3 -m unittest test_index
```

The example scores [manufacturing energy optimization](https://thinkingforward.ai/manufacturing/energy/) at **80/100**. If the site needs to reconcile meter logs, lowering readiness from 3 to 2 gives **72.5/100**. Compare the contribution of each assumption before choosing a pilot.

## Implement the calculation

Use the following order for the command line. In Python, pass the exact field names as keys to `score`. It returns a total and the contribution of each rating.

| Rating | Weight | 1 | 2 | 3 |
|---|---:|---|---|---|
| Financial impact | 30% | Capacity only | Indirect benefit | Direct unit cost, loss or margin |
| Implementation complexity | 15% | Read only | Joined systems or queues | Critical integration |
| Data readiness | 15% | Fragmented | Needs reconciliation | Structured history |
| Time to value | 15% | Long cycle | One operating cycle | Transaction or batch feedback |
| Regulatory risk | 15% | Internal support | Sensitive or contractual | Regulated or safety critical |
| Scalability | 10% | Local | One business unit | Reusable across sites |

Reverse complexity and risk using `4 - raw`. For each adjusted rating, calculate `weight * (adjusted - 1) / 2` using weights in percentage points. Add the six contributions. All six ratings at 2 yield 50. The result ranges from 0 to 100. Stop if data access or safety requirements fail, regardless of score.

## Check the dataset

Download [the versioned CSV](https://github.com/thinkingforwardai/ai-industry-use-cases/releases/download/value-2027.1/index.csv) and run `python3 ai_value_index.py --check index.csv`. The command checks each ID and recomputes every published score. The 2027.1 dataset uses the original v1.0 scoring formula.

## Cite and reuse

Polec, J. & Thinking Forward (2026). *Thinking Forward AI Value Index*, edition 2027.1. [Methodology](https://thinkingforward.ai/value-2027/#method) · [CITATION.cff](CITATION.cff) · [BibTeX](CITATION.bib).

Please state any changes to weights, assumptions, or rating scales when sharing an adaptation.

© 2026 Thinking Forward. This 2027.1 edition licenses original data and publications under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may reuse and adapt them commercially with attribution, a license link and an indication of changes. Retain the source URL for each workflow. Code uses the [MIT license](LICENSE). Earlier releases retain their original terms. No rights to unpublished internal materials are granted.
