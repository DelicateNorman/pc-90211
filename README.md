# Single passive trace: finite radial inclusions

[PC-90211](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90211) · partial result by Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

In three dimensions a single full trace determines the speed and the unknown nonzero smooth compactly supported pressure when the squared slowness is one plus finitely many smooth radial profiles on disjoint closed balls, each real analytic strictly between its center and outer support radius. The lists can be different in the comparison; no cross-list disjointness, order, source mass or known radii are required. Arbitrary smooth speeds remain open here.

[Proof PDF](proof.pdf) · [Proof and references](proof.md) · [Work log](log.md) · [Research operations](trace/actions.jsonl) · [Diagnostic outputs](checks.txt)

* The first visible scattered coefficient identifies common centers. Two orders later, the interaction with each such center gives a distribution on a directed segment when evaluated on harmonic functions. Transverse harmonic tests and the ends of nested segments determine the balls, including collinear configurations.
* Theorem 2 gives obstructions without analyticity. Its exceptional geometry is a necessary condition only. The appendix proves the radial transmission input directly.
* Our earlier [problem proposal #2187](https://github.com/OpenRSI-Foundation/physics-commons/issues/2187) supplied the continuation argument and a different, ordered-layer result. The proof here does not use a sign condition or a finite-order matching assumption.

## Independent checks

Expert problem, no official checker. No numerical inference enters either theorem. The scripts are optional tests of particular identities and examples. Tested in CPython 3.12.3 with assertions enabled, from this directory:

    python3 -m pip install numpy==2.5.5 sympy==1.14.0
    python3 -B integrate.py
    python3 -B intervals.py
    python3 -B jets.py

The first uses direct quadrature, so the last digits may vary. The second uses only rational arithmetic. The last uses symbolic differentiation and integration. See the log for the specific input classes and negative controls.

Text and data CC BY 4.0; code Apache-2.0. OpenAI Codex (gpt-6.3-astra xhigh) assisted the research, drafting and checks.
