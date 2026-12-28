# P5 Gate 1, part 3 - the official nst program rebuilds the 12 published records byte for byte (2026-12-25)

- Source: WFDB Software Package 10.7.0 (github.com/bemoody/wfdb, tag 10.7.0, commit de6b1d3981d69060e6a4d1b4e86375fb0d3ed2d1),
  C source files not modified. Built on Windows 11 with `zig cc` (clang), -DMSDOS (Windows path separator), network access of the library switched off.
- Commands: those of `nstdbgen-` (trailing hyphen), the original script of 3 August 1992 distributed with the NSTDB (nst -i 118 em -o 118e24 -s 24 -F 212, ...).
  Inputs: MIT-BIH 118 / 119 and the em record of NSTDB 1.0.0.
- Result: all 12 .dat files (both channels) are byte-identical to the published files (`cmp`); the 12 .hea files have the same text.
- So the published records are the output of nst, and the current source code is the code that explains them.

## Gains used by nst, channel 0 / channel 1 (printed by the program)

- [rec 118e00, sig 0] = [rec 118, sig 0] + 2.96227 * [rec em, sig 0]
- [rec 118e00, sig 1] = [rec 118, sig 1] + 7.64746 * [rec em, sig 1]
- [rec 118e06, sig 0] = [rec 118, sig 0] + 1.48465 * [rec em, sig 0]
- [rec 118e06, sig 1] = [rec 118, sig 1] + 3.83281 * [rec em, sig 1]
- [rec 118e12, sig 0] = [rec 118, sig 0] + 0.744088 * [rec em, sig 0]
- [rec 118e12, sig 1] = [rec 118, sig 1] + 1.92096 * [rec em, sig 1]
- [rec 118e18, sig 0] = [rec 118, sig 0] + 0.372928 * [rec em, sig 0]
- [rec 118e18, sig 1] = [rec 118, sig 1] + 0.962758 * [rec em, sig 1]
- [rec 118e24, sig 0] = [rec 118, sig 0] + 0.186907 * [rec em, sig 0]
- [rec 118e24, sig 1] = [rec 118, sig 1] + 0.482522 * [rec em, sig 1]
- [rec 118e_6, sig 0] = [rec 118, sig 0] + 5.9105 * [rec em, sig 0]
- [rec 118e_6, sig 1] = [rec 118, sig 1] + 15.2587 * [rec em, sig 1]
- [rec 119e00, sig 0] = [rec 119, sig 0] + 2.56478 * [rec em, sig 0]
- [rec 119e00, sig 1] = [rec 119, sig 1] + 4.2445 * [rec em, sig 1]
- [rec 119e06, sig 0] = [rec 119, sig 0] + 1.28544 * [rec em, sig 0]
- [rec 119e06, sig 1] = [rec 119, sig 1] + 2.12729 * [rec em, sig 1]
- [rec 119e12, sig 0] = [rec 119, sig 0] + 0.644245 * [rec em, sig 0]
- [rec 119e12, sig 1] = [rec 119, sig 1] + 1.06617 * [rec em, sig 1]
- [rec 119e18, sig 0] = [rec 119, sig 0] + 0.322887 * [rec em, sig 0]
- [rec 119e18, sig 1] = [rec 119, sig 1] + 0.53435 * [rec em, sig 1]
- [rec 119e24, sig 0] = [rec 119, sig 0] + 0.161827 * [rec em, sig 0]
- [rec 119e24, sig 1] = [rec 119, sig 1] + 0.26781 * [rec em, sig 1]
- [rec 119e_6, sig 0] = [rec 119, sig 0] + 5.11742 * [rec em, sig 0]
- [rec 119e_6, sig 1] = [rec 119, sig 1] + 8.46888 * [rec em, sig 1]

## SHA-256 of the rebuilt files (= published)

- e4174f9def17dff5a3520e14425b70a66b51c596b568bec52c193471f30c64d3 118e00.dat
- ac6848a54bcdb05a3bf8266cca7970d97f8575334ec6e28bdd88b6d24e568ff1 118e06.dat
- 7d25e59e68400aa40b435caed153b32f0333f2445f2f21d7409c612c0dc3761c 118e12.dat
- d0e5b78460e1b2fbcd6ca7435fa64b102ce747d3fdc4685f6761f6cf79cac9d8 118e18.dat
- fe313df01e72c7134cc1caee92394d02966569ac4ef6f5cc571a4cd70d94d78c 118e24.dat
- 6cd17f65bf51bec446cefd3daf6bea9b285d280298fc3abae7c3661a34cb442e 118e_6.dat
- 776efbffe8a4f3ec2dc86d4cd0c82c2fc659c911412df4b1581d9dd09430d720 119e00.dat
- 08866e9afb2dc7e0dbcca61044b3da60d1361983f12a7155d77461a0639f0319 119e06.dat
- d0aa322b0d5e8ea56d5245ce6660fd9effc6a170b1772c08493438a51c08465c 119e12.dat
- 0d879b564d94bfbf7f8f57e2fe3adb5e2d9f58210aa22c9e16b68b2e112d8129 119e18.dat
- affba7ddda1f1f86b2fb79449e8c79ff9b674a3b480b5ab12139c7c435941acb 119e24.dat
- e01f43c58c57d15519707b60e5d5d59e115d85894c8418c9054758bb21dc399b 119e_6.dat
