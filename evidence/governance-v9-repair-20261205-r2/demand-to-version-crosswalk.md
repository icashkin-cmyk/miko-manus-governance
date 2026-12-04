# Original demand → v8 → v9 → r2 crosswalk

| Demand ID | User requirement / prior audit gap | v8 clause | v9 clause | r2 evidence / test |
|---|---|---|---|---|
| D-01 | preserve originals and replacement chain | §5 | §11.1 | R2-001, mapping JSONL |
| D-02 | claim labels and flow lock | §9 | §11.2 | R2-003, main final line |
| D-03 | official source metadata | §6 | §11.3 | source-register.md |
| D-04 | authorization/platform/capability separation | §1.4, §8 | §11.4 | R2-004 |
| D-05 | write-before/after readback | §5 | §11.5 | R2-005 |
| D-06 | unique Writer | §3.3, §9.1 | §11.6 | writer-evidence-r2.md |
| D-07 | full acceptance and independent QA | §4, §6 | §11.7 | R2-006, prior audit |
| D-08 | ten delivery states | user requirement | §11.8 | R2-003 |
| D-09 | complete test records and recovery | §6, §9.1 | §11.16 | R2-002, raw case outputs |
| D-10 | C1–C16 separate from AC | §6 | §11.15 | C1-C16-mapping preserved |
| D-11 | no main/Merge/Release/Runtime promotion | §5, §8.2 | §11.18 | R2-004 |
| D-12 | stale remote evidence must not be reused | prior independent audit AC-05/06 | r2 §11.19 | external delivery readback |
