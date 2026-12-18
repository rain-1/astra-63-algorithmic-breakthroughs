# The price of a gate

Research collection · 17–18 December 2026

[Read the complete volume](the-price-of-a-gate.pdf), browse the [theorem index](THEOREMS.md) or open [the position essay](essay.html) in a browser. The volume preserves each paper’s original page numbers. Use the PDF bookmarks to navigate.

| Volume pages | Paper | Subject |
|---|---|---|
| 1–10 | [Part I](I/finite-costs.pdf) | Artificial separations, program generation, gate costs and reusable blocks |
| 11–19 | [Part II](II/finite-II.pdf) | Nonconvex frontiers, finite witnesses, joint tensor products and the Fourier question |
| 20–27 | [Part III](III/finite-III.pdf) | Gate overhead, border complexity, cancellation and the fifth multiplication |
| 28–52 | [Part IV](IV/finite-IV.pdf) | Weighted XOR, exponent laws, reversible computation, online convolution and 3SUM |

## Proof supplements

* [Explicit Fourier and gate constants](III/w-unrestricted/proof.md)
* [Minimum-product cancellation and approximation degree](III/w-geometry/proof.md)
* [One extra product and the exceptional eigenvector argument](III/w-geometry/surplus.md)
* [Tensor certificates and nonconvexity](II/evidence/README.md)

The essay and earlier papers preserve the order of discovery. Use the latest paper for the current bounds. Exact gate counts, product counts, code length and mass are distinct resources. The five-product construction improves the exponent for two factors. The optimum in that case remains between 1/3 and 4/5. For three or more factors a strict improvement with one surplus product remains unresolved here.

## Verification and editing

[Saved test output](checks.txt) records a complete run. From a fresh copy of this folder run `sh check.sh` with Python 3.10 or newer, assertions enabled, a C++17 compiler and a POSIX shell. The tests regenerate some certificates. They check finite formulas, arithmetic and enumerations. The asymptotic proofs still need independent review.

Each paper has a matching LaTeX source in its own directory. Run pdflatex twice there with TeX Live including newpx, sourcesanspro and TikZ. Run `python3 assemble.py` from the collection root with pypdf installed to rebuild the combined volume.

Part IV includes all seven Markdown manuscripts. Its standalone LaTeX source builds directly. To regenerate it after editing the notes, run `python3 build.py` in IV with Pandoc 3 on PATH, then run pdflatex twice. [Part IV checks](IV/checks.txt) include symbolic circuit tests, graph searches, schedule checks and numerical bounds. The [theorem index](THEOREMS.md) lists the current questions across all parts.

## Next questions for Part III

1. Can a five-product formula beat the cancellation exponent 4/5 outside the fifth-root construction?
2. What exponent is achievable with six products, one short of exact rank seven?
3. What replaces the common exceptional index when the surplus dimension grows?

The papers are working drafts. No independent peer review or priority is claimed.
