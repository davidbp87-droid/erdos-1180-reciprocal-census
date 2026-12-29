#!/usr/bin/env python3
"""Independent verifier for Erdős #1180 finite census (eps=1/2,1/3).
Second implementation: Python big-int bitsets with cyclic rotation,
plus plain set iteration for p<=2000. Negative controls included."""
import csv, collections, sys

def primes(n):
    s = bytearray(b"\1")*(n+1); s[0:2] = b"\0\0"
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = b"\0"*len(s[i*i::i])
    return [i for i in range(n+1) if s[i]]

def recompute(p, den):
    m = 1
    while (m+1)**den <= p: m += 1
    S = [pow(n, -1, p) for n in range(1, m+1)]
    mask = (1 << p) - 1
    cur = 1  # {0}
    cum = 0
    sizes = []
    while True:
        nxt = 0
        for s in S:
            nxt |= ((cur << s) | (cur >> (p - s))) & mask if s else cur
        cur = nxt
        cum |= cur
        sizes.append(bin(cum).count("1"))
        if sizes[-1] == p:
            return m, len(sizes), sizes

def recompute_set(p, den):
    m = 1
    while (m+1)**den <= p: m += 1
    S = [pow(n, -1, p) for n in range(1, m+1)]
    cur, cum, sizes = {0}, set(), []
    while True:
        cur = {(x+s) % p for x in cur for s in S}
        cum |= cur
        sizes.append(len(cum))
        if len(cum) == p:
            return m, len(sizes), sizes

def load(den):
    with open(f"data/eps1_{den}.csv") as f:
        return list(csv.DictReader(f))

def check_row(r, den):
    p, m, h = int(r["p"]), int(r["m"]), int(r["h"])
    sizes = [int(x) for x in r["sizes"].split(";")]
    assert m**den <= p < (m+1)**den, (p, m, den)
    assert len(sizes) == h and sizes[-1] == p, r
    assert all(sizes[i] < sizes[i+1] for i in range(h-1)), r
    assert sizes[0] == m, r
    return p, m, h, sizes

def main():
    summary = {}
    for den, lim in [(2, 200000), (3, 100000)]:
        rows = load(den)
        ps = [int(r["p"]) for r in rows]
        assert ps == [p for p in primes(lim) if p >= 3], f"prime list den={den}"
        parsed = [check_row(r, den) for r in rows]
        cnt = collections.Counter(h for _, _, h, _ in parsed)
        last = {t: max(p for p, _, h, _ in parsed if h == t) for t in cnt}
        summary[den] = (len(rows), dict(sorted(cnt.items())), last)
        # full independent recomputation for p<=2000 (set version)
        n_small = 0
        for p, m, h, sizes in parsed:
            if p <= 2000:
                assert recompute_set(p, den) == (m, h, sizes), (den, p)
                n_small += 1
        # bitset recomputation: every 997th row, all exceptional rows, last rows
        thresh = 3 if den == 2 else 6
        idx = set(range(0, len(rows), 997)) | {len(rows)-1, len(rows)-2}
        idx |= {i for i, (_, _, h, _) in enumerate(parsed) if h > thresh}
        for i in sorted(idx):
            p, m, h, sizes = parsed[i]
            assert recompute(p, den) == (m, h, sizes), (den, p)
        print(f"eps=1/{den}: {len(rows)} primes, h counts {dict(sorted(cnt.items()))}, "
              f"last p per h {last}; set-checked p<=2000: {n_small}, "
              f"bitset-checked rows: {len(idx)}")
    # spot rows (bitset-check the two smallest per den; largest den2 by census rerun in run.sh)
    with open("data/spot.csv") as f:
        spots = list(csv.DictReader(f))
    for r in spots:
        den, p = int(r["eps_den"]), int(r["p"])
        if p <= 1000000:
            m, h, sizes = recompute(p, den)
            assert (m, h, sizes) == (int(r["m"]), int(r["h"]),
                                     [int(x) for x in r["sizes"].split(";")]), r
    print("spot rows p<=10^6 bitset-checked:", sum(1 for r in spots if int(r["p"]) <= 1000000))
    # headline assertions
    assert summary[2][1] == {3: 17712, 4: 270, 5: 1}
    assert summary[2][2][4] == 6133 and summary[2][2][5] == 43
    assert summary[3][1] == {3: 1, 5: 1516, 6: 7187, 7: 711, 8: 127, 9: 26, 10: 13, 11: 7, 12: 3}
    assert summary[3][2][7] == 15373
    # negative controls: mutated rows must be rejected / disagree
    rows = load(2)
    bad = dict(rows[100]); bad["h"] = str(int(bad["h"]) + 1)
    try:
        check_row(bad, 2); raise SystemExit("negative control 1 FAILED")
    except AssertionError:
        pass
    bad = dict(rows[100]); bad["m"] = str(int(bad["m"]) + 1)
    try:
        check_row(bad, 2); raise SystemExit("negative control 2 FAILED")
    except AssertionError:
        pass
    p, m, h, sizes = check_row(rows[500], 2)
    assert recompute(p, 2) != (m, h, sizes[:-1] + [sizes[-1]-1])
    # wrong denominator bound changes the answer somewhere small (definition sensitivity)
    diffs = 0
    for pp in primes(500):
        if pp < 3: continue
        mm = 1
        while (mm+1)**2 <= pp: mm += 1
        # h with m+1 denominators via set version on modified bound
        S = [pow(n, -1, pp) for n in range(1, mm+2)]
        cur, cum, hh = {0}, set(), 0
        while len(cum) < pp:
            cur = {(x+s) % pp for x in cur for s in S}; cum |= cur; hh += 1
        if hh != recompute_set(pp, 2)[1]: diffs += 1
    assert diffs > 0
    print(f"negative controls: 3 mutations rejected; m+1-bound changes h for {diffs} primes <=500")
    print("PASS")

if __name__ == "__main__":
    main()
