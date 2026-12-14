# Coordination with incomplete conflict information

This is an authored five-request pairwise-conflict model motivated by Bustamante etal.(2023). It does not reproduce their qualitative case study as a numerical experiment or estimate how often real spectrum coordination fails.

All59049maps over ten clear/conflicting/unknown pairs were evaluated. Optimistic admission ignores unknown pairs; robust admission treats every unknown pair as a possible conflict. Both maximize simultaneous admitted requests with a fixed smallest-mask tie rule.

Optimistic-minus-robust admitted counts: gap0in14514maps, gap1in34252, gap2in9830, gap3in452, gap4in1. The optimistic selected schedule uses an unknown pair in51160maps. This is a constructed scenario-space count, not a probability of harmful interference. In some zero-gap maps, a safer equally large schedule exists even though the fixed optimistic tie choice is uncertain.

Robust schedules violate zero possible pair constraints, by construction. The substantive check is that independently enumerating all1048576admissible completions recovers the same minimum/maximum achievable-cardinality bounds, and every claimed counterexample makes the optimistic schedule infeasible. This validates the finite planning artifact; it is not evidence of improved real radio capacity, governance efficacy or policy compliance.

The distinction has a useful application: a reviewer can see exactly which unresolved pair would need measurement or an agreement before accepting a proposed simultaneous schedule. A robust schedule can be conservative, and a binary pair graph omits cumulative interference, asymmetric receivers, traffic, repeated slots and incentives. Resolving uncertainty does not automatically improve a schedule. Licensing status is intentionally not a conflict-map input. The source paper’s institutional analysis and the authored engineering model are separate layers.

First and fresh result bytes match. Independent checker uses explicit node-pair sets, all1024completegraphs and all32node subsets, separate from the study’s bitmask algorithm. No new human participants, RF measurements or hardware control. Historical case descriptions are not present-day operating permission or legal advice.
