# Evidence Search

[Piyush Upadhyay](https://github.com/piyushu69) · Python 3.11

I built this experiment around one awkward search result. Ask about travel insurance and the tool confidently finds a rule about travel receipts. A shared word is enough to retrieve a plausible but irrelevant source.

Try `python search.py "Does travel insurance cover illness?"` after installing the dependencies below. Compare it with `python search.py "Where can I leave my car?"`, which misses a relevant parking rule.

Search eight fictional handbook entries and return the matching source text with its ID. If no passage reaches a cosine similarity of 0.25, the tool abstains.

## Try it with Python 3.11

```sh
python -m pip install -r requirements.txt
python search.py "When do temporary badges expire?"
python search.py "What is the WiFi password?"
python -m unittest -v
python bench.py
```

## What the evaluation found

| Method | Correct source or abstention |
| --- | ---: |
| Raw word overlap | 8/13 |
| TF-IDF with English stop words removed and a cutoff | 11/13 |

[Inspect the questions](bench.py) · [See every miss](benchmark.txt)

A question about leaving a car fails to match the parking policy. A question about travel insurance incorrectly retrieves a travel receipts rule. The score measures shared vocabulary and cannot establish whether a passage answers a question.

This is a small hand-written diagnostic set. The methods differ in token filtering and threshold as well as weighting, so the comparison cannot isolate which change helped most.

Built with Codex assistance.
