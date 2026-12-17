# The finite cost of a better exponent
Open finite-costs.pdf for the note. The editable file is finite-costs.tex. Run pdflatex twice from this directory with TeX Live including newpx and sourcesanspro. Keep gate-duality.png beside the source. 

Run sh check.sh with Python 3.10 or later and a C++17 compiler. It regenerates the witness files in f2, checks their outputs, cross-checks the search against the tabulated XOR minima, and reruns the exponent calculations. Run in a fresh copy if you edit any netlists. verification.txt records one run. The log uses q for the reciprocal exponent gap. The finite bounds and interpolation check use only Python's standard library.

To regenerate the optional figure, run python3 frontier.py inside exponent-overhead with Matplotlib and the Lato font installed. Copy gate-duality.png to the parent directory before rebuilding the PDF.
