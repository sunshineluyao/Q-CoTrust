# Lean proofs for Q-CoTrust

[Research map](../docs/RESEARCH_MAP.md#verification) · [Mathematical argument](../docs/tutorials/adoption-theory.md#region) · [Working paper](../docs/working-paper/README.md)

**What does one extra option buy?** The finite-menu theorem requires one feasible pair-using policy that beats **every** conventional alternative. Beating a different conventional policy with a different pair strategy each time would be a weaker test.

| Statement | Lean declaration | What is checked |
| --- | --- | --- |
| Theorem 1, Eq. 1 | [Menu.theorem1](QCoTrust/Menus.lean#L89) | Strict gain between two attained maxima is equivalent to the simultaneous policy inequalities. |
| Theorem 1, Eq. 2 | [Menu.price_region](QCoTrust/Menus.lean#L134) · [feasible_price](QCoTrust/Menus.lean#L148) | The price must be below the maximum break-even value. A nonnegative winning price exists exactly when that maximum is positive. |
| Boundary cases | [no_pair](QCoTrust/Menus.lean#L120) · [boundary](QCoTrust/Menus.lean#L157) · [price_antitone](QCoTrust/Menus.lean#L175) | Empty consuming menu, exact tie at the ceiling and weakly decreasing optimized gain as the price rises. |
| Theorems 1a–1c | [Pair price](QCoTrust/Cutoffs.lean#L23) · [Review fee](QCoTrust/Cutoffs.lean#L42) · [Expert accuracy](QCoTrust/Cutoffs.lean#L49) | Three equivalent ways to compare a ready pair with both conventional choices in one eligible case. |
| Counterexample | [tie_counterexample](QCoTrust/Cutoffs.lean#L70) · [Z3 witness](../scripts/counterexample_tie.smt2) | At a price of 1/4, two routes tie at 9/4. Replacing the strict inequality with a weak one would wrongly declare a gain. |
| Section 3, execution lemma | [execution_lemma](QCoTrust/Execution.lean#L13) · [execution_margin](QCoTrust/Execution.lean#L19) | Given independent bit errors, the intended advantage is multiplied by $(2r_A-1)(2r_B-1)$. A chance-level executor erases it. |

## Assumptions and scope

- Both menus are finite. The conventional menu is nonempty. The expanded menu retains every conventional choice, and its zero-pair policies are exactly the conventional choices. These are explicit [model assumptions](QCoTrust/Menus.lean#L10-L23).
- For each policy the base score and nonnegative expected pair and review counts stay fixed when prices change. The proofs use real arithmetic. Intersect the results with nonnegative prices and probabilities in $[0,1]$ for the application.
- The one-case theorem assumes a usable pair, eligible review, no timely message and equal other costs. Dividing by the success premium $B=V+L$ requires $B>0$.
- The execution proof starts from four product weights for independent implementation errors. It checks the resulting algebra. Whether those assumptions fit an organization requires separate evidence.

This formalization was added after the paper. Its scope is the statements above. The simulation software, empirical estimates, physical devices and field applicability remain outside the proof.

## Reproduce

Install [Lean and Lake via elan](https://leanprover-community.github.io/get_started.html) and Python 3. From the repository root run

~~~sh
cd formal
lake exe cache get Mathlib.Data.Real.Basic Mathlib.Data.Finset.Max Mathlib.Tactic.Linarith Mathlib.Tactic.Ring Mathlib.Tactic.NormNum
python3 check.py
~~~

[Lean 4.19.0](lean-toolchain) and [Mathlib v4.19.0](lakefile.toml) are pinned. The [manifest](lake-manifest.json) locks the dependencies. The cache command downloads compiled dependencies. The local project proofs are built from source.

[check.py](check.py) runs `lake build` and [Audit.lean](Audit.lean). It checks all 22 theorem declarations, including supporting lemmas, against the allowlist `propext`, `Classical.choice` and `Quot.sound`. A placeholder proof, extra axiom or omitted theorem fails the audit. To inspect Lean's output directly, run `lake env lean Audit.lean` after building.
