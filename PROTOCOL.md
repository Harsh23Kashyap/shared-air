# Coordination under uncertain conflicts

Frozen before numerical outputs. Full816layoutlines of Bustamante etal., *Unassigned Spectrum: An Institutional Analysis of Radio Spectrum Management*, TPRC51(2023), read through references. Source https://par.nsf.gov/servlets/purl/10525348 . The paper is an institutional case analysis, not a scheduling algorithm or radio-measurement dataset. Its central allocation/assignment/governance distinctions motivate this separate authored engineering model. No claim of a new governance theorem, legal advice, causal institutional evaluation or reproduced empirical spectrum performance.

## Authored model

Five simultaneous-use requests, one indivisible slot. An undirected pair conflict means the pair cannot be active in the same slot. Ten pairs each have one of three statuses: known clear, known conflict, unknown. This binary pair model omits cumulative interference, SINR, directionality, receiver power, duty cycles, priority classes, incentives and human enforcement. Neither a license label nor its absence determines any edge. Unknown is a set of possibilities, not a probability or measured uncertainty distribution.

Exhaustively enumerate all3^10=59049partialgraphs before choosing examples. Feasible schedules are32node subsets. Optimistic schedule maximizes cardinality using only known-conflict edges. Robust schedule maximizes cardinality excluding both known and possible conflicts. Equal-cardinality ties choose smallest integer node mask. Primary descriptive outputs: distribution of optimistic-minus-robust admitted counts; count of optimistic choices using an unknown pair; number of robust invariant violations. No beneficial-result target, no tuning, no population inference. Always retain zero-gap cases.

For every optimistic choice using an unknown pair, give a concrete completion where that chosen pair conflicts. For every partial graph, validate robust schedule against every admissible edge completion. Independently enumerate every completion's maximum feasible cardinality; verify minimum/maximum over completions match robust/optimistic cardinality bounds. This does not prove all intermediate cardinalities attainable, probability of interference or optimal dynamic multi-slot fairness. Counts concern the complete finite authored scenario space, not prevalence in radio systems.

## Validation and application

Separate bitmask algorithm from an independent set-of-node-pairs reference. Check all1024completegraphs and all32schedules for feasibility/cardinality. For partialgraphs enumerate completions and inspect reference completegraph optima, not only the algorithm's own summaries. First outputs saved before fresh run; source/protocol/code hashes frozen.

Application: five-request interactive conflict map, editable pair statuses, clearly distinct optimistic and robust schedules, unknown-edge counterexample, staged finite animation and downloadable assumption receipt with review note. Source-based five-case institutional guide remains qualitative and separate from model outcomes. No requests are sent to radio hardware or a spectrum authority. No present-day legal characterization of a band is inferred from the historical paper. No outreach.
