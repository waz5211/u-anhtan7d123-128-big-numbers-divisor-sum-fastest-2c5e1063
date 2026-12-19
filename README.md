# Divisor Sum

Computes sigma(X), the sum of all positive divisors, for up to 128 integers
up to 2^62 - 1. Trial division by primes below 1000, a perfect-square
shortcut, deterministic Miller-Rabin for numbers below 2^64, and Pollard's
rho with Brent cycle search and batched gcd factor each number; sigma is
then the product of (p^(e+1) - 1) / (p - 1) over prime powers.

Run: `python3 -P -s main.py` — reads the only file in `MAKEFUN_INPUT_DIR`
(fallback `/input`), writes answers, one per line, to the same basename with
a `.out` extension in `MAKEFUN_OUTPUT_DIR` (fallback `/output`).
