# Six vectors and the regular icosahedron

[Read the two-page proof](SixVectors.pdf) · [LaTeX source](SixVectors.tex) · [Exact check](verify.py)

For six vectors in three dimensions whose squared lengths sum to 3, the maximum sum of the 20 absolute triple determinants is $\sqrt{10+4\sqrt{5}}$. Equality holds exactly when the vectors and their negatives form a regular icosahedron of circumradius $1/\sqrt{2}$.

The proof normalizes the rows of the coordinate matrix, projects onto the plane perpendicular to each column, and counts each volume three times. It also derives a bound for arbitrary numbers of vectors and proves strictness above six.

## Reproduce the calculation

Run `python3 -m pip install sympy==1.14.0` in a virtual environment and then `python3 verify.py`. The script uses exact arithmetic. Before scaling, ten determinants have magnitude $1+\sqrt5$ and ten have magnitude $3+\sqrt5$. The script checks attainment. The paper proves the upper bound and classifies the maximizers.

To rebuild the PDF with TeX Live, run `pdflatex -halt-on-error SixVectors.tex` twice.

## Sources and status

ChrP posed the [MathOverflow question](https://mathoverflow.net/q/507503). The [related discussion](https://math.stackexchange.com/q/5116113) identifies the candidate value and configuration. The planar inequality is due to Chakerian and Filliman, as cited in [Pandis, Theorem 1.7](https://arxiv.org/abs/2601.18436v1).

OpenAI ChatGPT generated the mathematical argument, exposition and verification code. This note has not undergone independent peer review. No claim of priority is made.
