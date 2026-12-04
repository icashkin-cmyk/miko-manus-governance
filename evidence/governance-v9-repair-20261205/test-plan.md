# Test Plan

R-001 structure and immutable originals; R-002 status and prohibition; R-003 claim ledger/flow lock; R-004 revision mapping completeness; R-005 original demand mapping; R-006 replacement chain; R-007 positive; R-008 negative; R-009 boundary; R-010 missing fields; R-011 format error; R-012 source conflict; R-013 rule contradiction; R-014 unauthorized write; R-015 writer conflict; R-016 unknown state; R-017 archive protection; R-018 hash mismatch; R-019 remote mismatch simulation; R-020 mid-failure and rollback; R-021 rollback behavior; R-022 delivery-state separation; R-023 macOS command compatibility; R-024 actual remote readback; R-025 strongest counterexample review.

每項由 `tests/v9_repair_validation.py` 實際執行並由 `test-records.md` 逐項保存命令、時間、Exit Code、stdout、stderr、Expected、Actual、Evidence Path、Result、Recovery。
