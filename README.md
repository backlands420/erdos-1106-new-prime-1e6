# Erdős #1106: every p(n) with 98 ≤ n ≤ 1,000,000 has a new prime factor, so F(n) > n for 116 ≤ n ≤ 1,000,000

p(n) is the partition function and F(n) the number of distinct primes dividing p(1)p(2)…p(n).
Erdős asked whether F(n) > n for all sufficiently large n. That question stays open; this is a finite check.

**Result (computation).** For 1 ≤ n ≤ 10^6, p(n) has no prime factor that is new (dividing no p(k) with
k < n) exactly for

    n = 1, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 21, 24, 33, 38, 39, 82, 97.

With F(115) = 115 and F(116) = 117 (full factorisation, OEIS A194259), each later n adds at least one prime, so
**F(n) ≥ n + 1 for every 116 ≤ n ≤ 1,000,000.**

## What was known

* OEIS A194259/A194260 (Heinz, Resta): n ≤ 10,000, with both statements conjectured there for all larger n.
* erdosproblemaday.com (11 August 2026): 116 ≤ n ≤ 10,100.
* Sully2490/erdos-1106 (1 December 2026): a new prime for every 98 ≤ n ≤ 300,000, and from a lower bound on
  F(300,000) and monotonicity, F(n) > n for 116 ≤ n ≤ 599,305.

The new range is 300,000 < n ≤ 1,000,000 for the new prime at every step and 599,305 < n ≤ 1,000,000 for F(n) > n.
We found nothing further on GitHub, Zenodo or the web on 24 December 2026; that is a search, not a proof of priority.

## Method (`src/newprime.cpp`, C++ with FLINT 3.4.0)

1. p(0..N) modulo 62 primes above 2^62 by power series inversion, then the Chinese remainder theorem
   (p(10^6) has 3678 bits). Every value is compared with p(n) modulo one more prime, and eight values
   with FLINT's Hardy–Ramanujan–Rademacher routine.
2. An accumulating remainder tree gives A_n = p(1)…p(n−1) mod p(n) for every n.
3. Repeated gcds remove from p(n) every prime it shares with A_n. What is left is c_n; p(n) has a new prime
   exactly when c_n > 1. No factorisation and no primality test is used.

The run to 10^6 takes 3.5 minutes on 4 cores. `cofactors_1e6.tsv.gz` (published in two parts, see the file note below) lists n, the bit length of c_n (0 means
c_n = 1) and c_n mod 2^61−1. (The last column is an optional test that was not run; it is 0.)

## Independent check (`independent/`)

A separate Claude instance, given only the question, wrote another program: p(n) from Euler's pentagonal
recurrence over the integers, and a two-sided tree that finds the part of p(n) coprime to **all other** p(k),
k ≤ 10^6. That part exceeds 1 for all but 200 values of n (the largest is 789); those were treated one by one.
It reached 10^6 with the same list of 20 values. c_n agrees (residue and length) at the eleven n it computed,
among them 300,000, 500,000, 999,999 and 1,000,000. A pure Python version confirms the list to 20,000, and full
factorisation confirms F(115) = 115 and F(116) = 117.

## Build

    g++ -O3 -march=native -fopenmp src/newprime.cpp -lflint -lgmp -o newprime
    ./newprime 1000000 31250 out.tsv       # N, block length, output   (N = 100000 takes seconds)

## Authorship

Claude Opus (Anthropic) wrote the program and this text; a separate Claude instance wrote the independent one.
No human mathematician has checked it. Submitted by backlands420.

## Second session (independent recheck, 24 Dec 2026)

A separate session, on another machine and without the authors' conversation, checked every file against `SHA256SUMS`, read the 1,000,000 rows of `cofactors_1e6.tsv.gz` (c_n = 1 exactly for the 20 listed n) and, with its own short program (pentagonal recurrence over the integers, gcd stripping against the running product), found the same 20 values of n up to 3000. It did not rerun the C++ program.

**File note.** To fit the web upload limit, `cofactors_1e6.tsv.gz` is published as two gzip files, `cofactors_1e6_part1.tsv.gz` (header and n ≤ 500,000) and `cofactors_1e6_part2.tsv.gz` (n > 500,000). `zcat cofactors_1e6_part1.tsv.gz cofactors_1e6_part2.tsv.gz` reproduces the original table byte for byte (sha256 of the uncompressed table: 49f9a61eb9f3f0115e9851b20cd6df65eab253d35957838e1ee2653319c23f53).
