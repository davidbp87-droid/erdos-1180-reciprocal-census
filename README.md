# Erdős Problem #1180 — exact finite census for ε = 1/2 and ε = 1/3

**Author:** David Balsa <davidbp87@gmail.com> (consent: yes)
**Disclosure:** Prepared with Muse (Meta) Spark 1.3 at David's authorisation;
David did not personally check the computation. No peer review.
**Claim class:** finite PARTIAL result only. This does **not** solve #1180,
is not a complete/emerald/diamond result, and #1180 carries no Erdős prize
that this could qualify for. The optimal-constant question
(C_ε ≤ ε^{-1-o(1)}) remains open.

## Problem

Erdős–Graham (erdosproblems.com/1180): for ε > 0, is there C_ε such that for
every prime p, every residue mod p is a sum of at most C_ε elements of
{n^{-1} mod p : 1 ≤ n ≤ p^ε} (repetitions allowed)? Shparlinski proved yes
with C_ε ≪ ε^{-3}, Glibichuk improved to ≪ ε^{-2}; whether
C_ε ≤ ε^{-1-o(1)} is possible is open. December 2026 Zenodo preprints
(10.5281/zenodo.24716111, 10.5281/zenodo.24731848) claim O(1/ε) summands
for almost all primes; they are cited, not duplicated, and not relied on.

## What is computed here

For ε = 1/2 (denominators n ≤ √p) and ε = 1/3 (n ≤ p^{1/3}), define
h_ε(p) = least h such that every residue mod p is a sum of **at most** h
elements of S = {n^{-1} mod p : 1 ≤ n ≤ p^ε}. Exact values:

- **ε = 1/2, all 17,983 primes 3 ≤ p ≤ 199,999:**
  h = 3 for 17,712 primes, h = 4 for 270 primes, h = 5 for one prime (p = 43).
  The largest prime needing 4 summands in range is **p = 6133**
  (at most 3 summands cover 6132 of 6133 residues).
  Hence h_{1/2}(p) = 3 for every prime 6133 < p ≤ 199,999.
- **ε = 1/3, all 9,591 primes 3 ≤ p ≤ 99,991:**
  h counts {3:1, 5:1516, 6:7187, 7:711, 8:127, 9:26, 10:13, 11:7, 12:3}
  (h = 4 never occurs in range). Largest prime needing ≥ 7 summands:
  **p = 15373** (h = 7). Hence h_{1/3}(p) ≤ 6 for 15373 < p ≤ 99,991.
- Spot primes: h_{1/2} = 3 at p = 999983, 9999937, 99999989;
  h_{1/3} = 5 at p = 999983, 9999937. (data/spot.csv, with cumulative
  covered-residue counts at each summand number.)

Full tables (p, m = ⌊p^ε⌋, h, cumulative sizes |∪_{k≤j} kS| for j = 1..h)
are in data/eps1_2.csv and data/eps1_3.csv.

## Method and verification

- `census.c`: exact sumset iteration. 2-fold (and 3-fold for ε=1/3) by
  direct pair/triple enumeration; higher folds by cyclic bitset shifts
  with early stop only when the exact fold already covers all residues
  (so reported cumulative sizes are exact). Run in 20,000-wide checkpoint
  chunks under `nice -n 10`.
- `verify.py`: independent second implementation (Python big-int cyclic
  bitsets; plain set iteration for all p ≤ 2000). It rechecks the prime
  lists, every exceptional row (h above the eventual value), a deterministic
  sample, spot rows ≤ 10^6, headline counts, and negative controls
  (mutated h/m/sizes rejected; using m+1 denominators changes h for
  25 primes ≤ 500, so the bound is definition-sensitive as expected).
- `run.sh`: rebuilds census, regenerates a 20,000-wide chunk and the
  largest spot prime, diffs against the shipped data, runs verify.py.

## Novelty check (2026-12-29, before computing and again before publishing)

Searched OEIS by the h_{1/2} initial terms (3,3,4,3,4,4,3,4,…) and by
definition, Erdős Problem a Day submissions/reports for #1180, Zenodo and
DataCite by problem number, and teorth/claims from December 2026. Located:
the two almost-all-primes Zenodo preprints above; no finite h_ε(p) table
for ε = 1/2 or 1/3 was located. A negative search is not a priority claim:
no priority or record is claimed for these values.

## Reproduce

    ./run.sh        # clean-copy check (a few seconds to ~1 minute)
    gcc -O2 -o census census.c -lm
    ./census 2 3 200000 out.csv    # ε=1/2 census
    ./census 3 3 100000 out3.csv   # ε=1/3 census
    python3 verify.py
