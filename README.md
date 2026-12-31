# Shared Air

[Interactive conflict coordination desk](https://harsh23kashyap.github.io/shared-air/)

Authored finite planning model motivated by Pedro Bustamante and coauthors, *Unassigned Spectrum: An Institutional Analysis of Radio Spectrum Management*, TPRC 2023. [NSF-hosted source](https://par.nsf.gov/servlets/purl/10525348). The source is a qualitative institutional analysis. It does not provide this graph model or measured radio outcomes.

## Reproduce

Python 3.12+ and Node 24, standard libraries only:

```sh
python verify_release.py
node check_browser_math.mjs
node --check site/app.mjs
python -m http.server 8000 --directory site
```

The verifier recomputes the census of 59049 scenarios, compares first/fresh bytes, checks all 1048576 admissible completions with a separate set-based reference and checks frozen hashes. The browser solver matches every saved scenario. No RF hardware, credentials or telemetry are used. Notes remain in browser storage and receipts download locally.

## What the model says

Five requests, one slot, ten undirected pair constraints each clear/conflicting/unknown. Optimistic admission ignores unknowns; robust admission excludes every possible conflict. Both maximize cardinality with a deterministic smallest-mask tie rule. Some equally large choices rely on different unresolved pairs. Every risky optimistic choice has a concrete conflict completion as a counterexample.

These are complete finite authored scenario counts, not frequencies of real interference, causal governance results or a novel scheduling theorem. Robust zero-conflict behavior follows from construction, and can be conservative. The model omits cumulative interference, receiver asymmetry, power, traffic, incentives and multi-slot fairness. Historical licensing cases are not present-day legal advice or permission to transmit. Full assumptions in PROTOCOL.md and FINDINGS.md.

## Interface verification limits

Checks on desktop and a 390 px phone covered pair edits, presets, schedule selection, saving, reloading and clearing notes, the finite reveal, disclosures and receipt downloads. Spoken screen reader, OS-level reduced-motion behavior, 200% zoom, exhaustive contrast and user study remain incomplete. No performance score is claimed without a successful report. The original paper is cited but not redistributed or relicensed.
