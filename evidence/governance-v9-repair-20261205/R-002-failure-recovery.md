# R-002 failure and recovery

- Pre-state: 修正版主文件與其他新證據未被修改；R-002 first run had `Result=FAIL`, Exit Code 1.
- Original command: `python3 tests/v9_repair_validation.py --all`
- Original actual: test checked presence of generic words `Merge`／`Release`, so it falsely rejected the prohibition clause itself.
- Root cause: test predicate was too broad; this was a test defect, not evidence of candidate promotion.
- Recovery change: narrowed predicate to reject only positive promotion phrases `已直接推 main`、`已 Merge`、`已 Release`; retained prohibition clauses.
- Recovery command: `python3 tests/v9_repair_validation.py --all`
- Post-recovery behavior: R-002 must pass while retaining `不得推送 main` prohibition.
- Original FAIL is intentionally preserved; no test result was deleted or overwritten as history.

- Second observed FAIL at 2026-12-05 04:28 Asia/Taipei: predicate expected a literal `Project Settings：NOT_SAVED`, while the inherited v9 header uses `平台設定儲存：... v8/v9 NOT_SAVED`.
- Second root cause: test relied on a non-canonical label not required by the repaired document.
- Second recovery: assert the actual required state token `NOT_SAVED`; no candidate document change.
