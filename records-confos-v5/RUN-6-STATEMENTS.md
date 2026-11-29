# Run 6 by statement

Made from the records of complete run 6 on release 0.83 (`RUN-6.md`, 159 executions:
pass 120, fail 0, undecided 0, unobserved 39) without any rerun. For each of the 34 statement
labels of version 5 (`STATEMENT-LABELS.json`, from `records-confos/TABLE.md`) the number of
executions (case × variant) whose case tests that statement, by outcome. An execution that
tests several statements is counted under each. E1–E3 (evidence sets) are not statements and
are excluded, as in the labels file.

Release 0.83 = tag 0.83 commit ff5c8453dd0fc62739108052eaad01537a8df610; update states 0.83.1 =
f10adeb56347303304af567a3cacd54ce3cf2c4e and 0.83.2 = 78013436b1bca9744f8036070539632c16bfe057.
Published set SHA256SUMS digest 945b9be243b8647d1f22063fc979308fb770936d30f57aaef9563d5e9ef7b7b8.

## Counts by statement

| Statement | Executions | pass | fail | undecided | unobserved |
|---|---|---|---|---|---|
| C0 | 1 | 1 | 0 | 0 | 0 |
| D | 1 | 1 | 0 | 0 | 0 |
| K1 | 114 | 88 | 0 | 0 | 26 |
| K2 | 16 | 13 | 0 | 0 | 3 |
| K3 | 8 | 5 | 0 | 0 | 3 |
| K4 | 41 | 30 | 0 | 0 | 11 |
| N | 1 | 1 | 0 | 0 | 0 |
| W1a | 24 | 20 | 0 | 0 | 4 |
| W1b | 27 | 23 | 0 | 0 | 4 |
| W1c | 36 | 30 | 0 | 0 | 6 |
| W1e | 9 | 8 | 0 | 0 | 1 |
| W1d | 1 | 1 | 0 | 0 | 0 |
| W2a | 41 | 32 | 0 | 0 | 9 |
| W2b | 69 | 46 | 0 | 0 | 23 |
| W2c | 20 | 19 | 0 | 0 | 1 |
| W3a | 10 | 9 | 0 | 0 | 1 |
| W3b | 16 | 15 | 0 | 0 | 1 |
| W3c | 5 | 4 | 0 | 0 | 1 |
| W3d | 5 | 4 | 0 | 0 | 1 |
| W3e | 9 | 6 | 0 | 0 | 3 |
| W4a | 4 | 4 | 0 | 0 | 0 |
| W4b | 33 | 26 | 0 | 0 | 7 |
| W4c | 1 | 0 | 0 | 0 | 1 |
| W5a | 31 | 18 | 0 | 0 | 13 |
| W5b | 1 | 0 | 0 | 0 | 1 |
| Q1 | 5 | 5 | 0 | 0 | 0 |
| Q2 | 68 | 47 | 0 | 0 | 21 |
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

- `W4c-DEFAULT`: INTERFACE 5: there is no prohibition line in 0.83

### W5b (executions 1: pass 0, fail 0, undecided 0, unobserved 1)

- `W5-BREAK`: the superuser in a session could not write past the system tools (INTERFACE 4); no breaking event exists to review: sh: line 1: /usr/local/bin/case-forced: Read-only file system


### Q5 (executions 1: pass 0, fail 0, undecided 0, unobserved 1)

- `G-CONTAINER`: no container runtime in 0.83 (EXECUTORS.md)

### Q6 (executions 1: pass 0, fail 0, undecided 0, unobserved 1)

- `Q6-GUEST`: no hypervisor program in the 0.83 base (base.conf)

### Q9 (executions 1: pass 0, fail 0, undecided 0, unobserved 1)

- `Q9-SOURCE`: INTERFACE 5: no account server (question 9)

