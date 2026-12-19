# Generative Abundance

Epistemic Externalities, Institutional Capture, and the Limits of Computational Progress. A long LaTeX monograph by Flyxion, Independent Researcher, in 51 chapters grouped into twelve parts, with 18 appendices (A to R) and a theorem programme.

## What the work argues

The monograph studies what happens to knowledge production when the cost of generating plausible intellectual artifacts falls toward zero while the cost of establishing that an artifact is correct does not. Its organizing claim is that the capacity to execute a computation, the validity of its result, the warrant for believing it and its admissibility under ethical and material constraints are separate properties, and that economic and institutional pressures act on the first while the others remain costly. The chapters develop this through counting arguments, queueing and congestion models, selection and screening results, contest and signaling models, dynamical systems with hysteresis, and a small calculus of admissibility. Every quantitative claim is a conditional result about a stated model. Numerical examples use stipulated parameters and are not estimates of any real system.

## Layout

The main file is `generative-abundance.tex`. It loads `preamble.tex` for packages and theorem environments, `macros.tex` for notation, `front.tex` for the abstract and contents, and `body.tex`, which includes the chapters in `chapters/` and the appendices in `appendices/`. The bibliography is a `thebibliography` environment inside the main file, so there is no separate `.bib` file. The first line of every chapter and appendix file records its status, which is one of empty, partial or draft, and `make status` prints the status of every file with its word count.

The directory `verification/` holds the working records that the protocol for the project requires. The file `theorem-registry.tsv` lists every theorem, proposition, lemma and corollary with its label, chapter and the results its proof depends on. The file `assumption-registry.tsv` lists the modelling assumptions and whether each needs empirical support. The file `citation-audit.tsv` records, for every bibliography entry, whether its details have been checked against an independent record or were entered from recall. The remaining files are a running mathematical audit, a collection of countermodels that mark the boundary of each claim, and a list of unresolved questions.

## Building

Running `make pdf` first runs `scripts/build_registry.py`, which checks that the dependency graph in the theorem registry is acyclic and that every registered label exists in the source, and writes `dependencies.tex`; it then runs `latexmk` to produce the PDF. Running `make clean` removes build products. A TeX Live installation with `latexmk`, `mathpazo` and `cleveref` is needed, and the index is generated with `makeindex` through `latexmk`.

## Scripts

The directory `scripts/` contains `build_registry.py` and `status.sh`, described above, together with two numerical scripts that need Python 3 with `numpy` and `scipy`. The script `simulate_overproduction.py` runs the discrete-time verification queue reported in Appendix P. The script `coupled_system.py` computes the regime thresholds and the hysteresis sweep reported at the end of Appendix J. Numerical values quoted in the chapters were checked by separate short computations, and the audit file records which.

## Status

All chapters and appendices have developed text. The citation audit shows which bibliography entries have been checked and which remain to be verified. Chapters 38, 45 and 50, on representational sovereignty, counterfactual biography and causal provenance, were added after the protocol was applied to the first 48, and their results are registered in the same way.

## License

Released into the public domain.
