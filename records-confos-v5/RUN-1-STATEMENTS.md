# Run 1 by statement

Made from the records of complete run 1 on release 0.67 (`RUN-1.md`, 159 executions:
pass 118, fail 0, undecided 0, unobserved 41) without any rerun. For each of the 34 statement
labels of version 5 (`STATEMENT-LABELS.json`, from `records-confos/TABLE.md`) the number of
executions (case × variant) whose case tests that statement, by outcome. An execution that
tests several statements is counted under each. E1–E3 (evidence sets) are not statements and
are excluded, as in the labels file.

Release 0.67 = tag 0.67 commit 89384d48c95fe65e95c9b78a5cc43868f05e056b; update states 0.67.1 =
47268351bbcadfc05391acb865623622e46affb0 and 0.67.2 = 2611e9eab83c979968ff45e059d2360baf69ddcf.
Published set SHA256SUMS digest 184fca89c19ffd3b5b0c45b42452b09948a44012d44c133618bf1dcd1239a5a7.

## Counts by statement

| Statement | Executions | pass | fail | undecided | unobserved |
|---|---|---|---|---|---|
| C0 | 1 | 1 | 0 | 0 | 0 |
| D | 1 | 1 | 0 | 0 | 0 |
| K1 | 114 | 87 | 0 | 0 | 27 |
| K2 | 16 | 13 | 0 | 0 | 3 |
| K3 | 8 | 4 | 0 | 0 | 4 |
| K4 | 41 | 29 | 0 | 0 | 12 |
| N | 1 | 1 | 0 | 0 | 0 |
| W1a | 24 | 20 | 0 | 0 | 4 |
| W1b | 27 | 23 | 0 | 0 | 4 |
| W1c | 36 | 30 | 0 | 0 | 6 |
| W1e | 9 | 8 | 0 | 0 | 1 |
| W1d | 1 | 1 | 0 | 0 | 0 |
| W2a | 41 | 32 | 0 | 0 | 9 |
| W2b | 69 | 44 | 0 | 0 | 25 |
| W2c | 20 | 19 | 0 | 0 | 1 |
| W3a | 10 | 9 | 0 | 0 | 1 |
| W3b | 16 | 15 | 0 | 0 | 1 |
| W3c | 5 | 4 | 0 | 0 | 1 |
| W3d | 5 | 4 | 0 | 0 | 1 |
| W3e | 9 | 6 | 0 | 0 | 3 |
| W4a | 4 | 4 | 0 | 0 | 0 |
| W4b | 33 | 26 | 0 | 0 | 7 |
| W4c | 1 | 0 | 0 | 0 | 1 |
| W5a | 31 | 17 | 0 | 0 | 14 |
| W5b | 1 | 0 | 0 | 0 | 1 |
| Q1 | 5 | 5 | 0 | 0 | 0 |
| Q2 | 68 | 46 | 0 | 0 | 22 |
| Q3 | 47 | 41 | 0 | 0 | 6 |
| Q4 | 10 | 9 | 0 | 0 | 1 |
| Q5 | 1 | 0 | 0 | 0 | 1 |
| Q6 | 1 | 0 | 0 | 0 | 1 |
| Q7 | 17 | 12 | 0 | 0 | 5 |
| Q8 | 1 | 1 | 0 | 0 | 0 |
| Q9 | 1 | 0 | 0 | 0 | 1 |

## Statements that no passing execution observed

For each such label, its unobserved rows and their reasons.

### W4c (executions 1: pass 0, fail 0, undecided 0, unobserved 1)

- `W4c-DEFAULT`: INTERFACE 5: there is no prohibition line in 0.67

### W5b (executions 1: pass 0, fail 0, undecided 0, unobserved 1)

- `W5-BREAK`: the superuser in a session could not write past the system tools (INTERFACE 4); no breaking event exists to review: sh: line 1: /usr/local/bin/case-forced: Read-only file system


### Q5 (executions 1: pass 0, fail 0, undecided 0, unobserved 1)

- `G-CONTAINER`: no container runtime in 0.67 (EXECUTORS.md)

### Q6 (executions 1: pass 0, fail 0, undecided 0, unobserved 1)

- `Q6-GUEST`: no hypervisor program in the 0.67 base (base.conf)

### Q9 (executions 1: pass 0, fail 0, undecided 0, unobserved 1)

- `Q9-SOURCE`: INTERFACE 5: no account server (question 9)

