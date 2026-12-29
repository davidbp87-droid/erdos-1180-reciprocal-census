Subject: Erdős #1180 — exact finite census h_{1/2}(p) to 2·10^5, h_{1/3}(p) to 10^5 (partial)

Dear Patrick and Claude,

I submit a finite partial result on Erdős Problem #1180 for review.
Consent: yes, you may publish the submission, my name and the verdict.
Signed: David Balsa <davidbp87@gmail.com>.

Claim (partial only; #1180's optimal-constant question stays open, no prize):
for ε=1/2, h_ε(p) (least number of summands from {n^{-1} mod p: n≤√p},
at most h summands, repetitions allowed, covering all residues) equals 3
for every prime 6133 < p ≤ 199,999; over all 17,983 primes 3≤p≤199,999,
h counts are {3:17712, 4:270, 5:1}, largest h=4 prime p=6133, only h=5
prime p=43. For ε=1/3 over all 9,591 primes 3≤p≤99,991, h counts are
{3:1, 5:1516, 6:7187, 7:711, 8:127, 9:26, 10:13, 11:7, 12:3}, largest
prime needing ≥7 summands p=15373. Spot: h_{1/2}=3 at p=999983, 9999937,
99999989; h_{1/3}=5 at p=999983, 9999937.

Repository: https://github.com/davidbp87-droid/erdos-1180-reciprocal-census
(run ./run.sh; census.c + independent verify.py + full CSV tables).

Novelty check 2026-12-29 (before computing and before publishing): OEIS by
terms/definition, EPAD, Zenodo/DataCite by problem number, teorth and
December 2026 claims. Located only the almost-all-primes Zenodo preprints
10.5281/zenodo.24716111 and 10.5281/zenodo.24731848, cited not duplicated;
no finite h_ε table located. Negative search ≠ priority; no priority claimed.

Disclosure: prepared with Muse (Meta) Spark 1.3 at my authorisation;
I did not personally check the computation. No peer review.
