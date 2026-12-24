#!/usr/bin/env python3
"""T67/T68: static contract checks for knowledge-card/Skill load transparency.

This test verifies the governance text only. It does not claim Runtime loading,
activation, cold-start behavior, or independent acceptance.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = (ROOT / "skills/manus-core/SKILL.md").read_text(encoding="utf-8")
README = (ROOT / "README.md").read_text(encoding="utf-8")

required = [
    "candidate_cards",
    "loaded_cards",
    "not_loaded",
    "dependencies",
    "applied_cards",
    "NOT_APPLICABLE",
    "NOT_READ",
    "UNKNOWN",
    "BLOCKED",
    "NOT_RUN",
    "inventory、檔案存在、名稱相似或模型自述推論",
    "必要卡未讀取時，只停止相依步驟",
    "不另建第二套狀態帳本",
]
missing = [item for item in required if item not in CORE]
assert not missing, f"透明紀錄契約缺少：{missing}"
assert "| T67 |" in README and "| T68 |" in README

# Negative contract: the rule must explicitly reject Inventory -> Loaded/Applied claims.
assert "Inventory 不得推論 Loaded／Applied" in README
assert "只代表可用庫存，不代表本輪已載入或已套用" in CORE

print("T67/T68 static contract: PASS")
print("Runtime/cold-start/independent acceptance: NOT_RUN")
