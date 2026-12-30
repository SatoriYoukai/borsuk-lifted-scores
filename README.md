# A 32-point obstruction to partitions by lifted affine scores in four dimensions

[Paper](main.pdf) · [Theorem 1](main.pdf#page=1) · [LaTeX](main.tex) · [Exact example](verify.py) · [Checksums](SHA256SUMS)

**Can one of 100 frames always produce five parts of smaller diameter?** No. The question concerns a particular rule for four-dimensional Borsuk partitions. Keep three of the four contacts of the smallest enclosing ball as score vectors. Lift one base by 0.6 and lower another by 0.6 in the direction perpendicular to the contact hyperplane. Each base can independently be the origin or any of the four contacts. A point goes to a highest-scoring label, with a freely chosen additive offset for each label.

The [100-frame question](https://github.com/Sager611/riemann/blob/88e6303c2ad28f8e8a725f2ae448793ba80cbdec/Borsuk/agents/borsuklift4/RULE.md) remained open after [a 58-point example](https://github.com/Sager611/riemann/blob/88e6303c2ad28f8e8a725f2ae448793ba80cbdec/Borsuk/agents/borsuklift4/BARRIER.md) ruled out ten earlier frames and four of the 100.

For every squared radius strictly between 1/4 and 1/3, [one 32-point set](main.pdf#page=3) defeats all 100 frames and the earlier ten, even when the frame, offsets and tie-breaking are chosen after seeing the set. Each of the 14 possible vectors strictly wins the ends of its own unit edge against all its possible rivals at baseline offsets. [Changing the offsets](main.pdf#page=2) always preserves at least one such win within the chosen frame.

The unit edges are disjoint. Their endpoints can be colored with two colors, and the four contacts are isolated. The general four-dimensional Borsuk problem remains open.

## Checking the example

Run `python -IBS -X utf8 verify.py` with Python 3.10 or later. The program uses only the standard library. It constructs [a rational example](main.pdf#page=4) with radius 57/100, checks the contact conditions, tests all 496 distances and checks all 4,400 comparisons with exact fractions. No input files, optimization or external data are needed.

```text
radius^2 = 3249/10000 | 4 balanced contacts spanning H, 28 interior points
496 pairs | 14 disjoint unit edges | 100 + 10 frames | 4400 strict comparisons
score gaps > 3/10^9 | nonedge squared distances < 1 - 1/10^15
```

Run `sha256sum -c SHA256SUMS` before rebuilding. The PDF was built with Tectonic 0.17.0 using `SOURCE_DATE_EPOCH=1798634700 tectonic main.tex`. The timestamp is a build constant. See the Git history for publication dates.

## Contributions

Siyuan Li organized the project and set its goals and review criteria. OpenAI Codex with GPT models developed the constructions and proofs, wrote the paper and verification program, and conducted the internal reviews. There has been no independent human verification.
