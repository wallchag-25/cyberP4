# P4 — Silent Execution

## Topic

A harmless Python simulation of a ransomware-style incident. It includes a working calculator, fictional browser-profile categories, and a fake file registry stored only in memory.

**The program does not read, modify, or block any real files or browser data.** Each "file" is a dictionary entry that changes status from `available` to `blocked` and back.

## Features

- Calculator with input validation (invalid numbers, unsupported operations, division by zero, non-finite values)
- Display of fictional profile-category counts, including a `MISSING` check
- Simulated incident that changes registry entries from `available` to `blocked`
- Repeated incident attempts are detected and ignored
- Restoration of simulated entries, with repeated restores also ignored
- Timestamped event log

# AI assistance disclosure
honestly AI was used to help plan the project steps, explain Python concepts I reviewed, ran, and modified the code myself
