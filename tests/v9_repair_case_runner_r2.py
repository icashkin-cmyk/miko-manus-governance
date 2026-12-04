#!/usr/bin/env python3
import json, sys, importlib.util
from pathlib import Path
base=Path(__file__).parent/'v9_repair_validation_r2.py'
spec=importlib.util.spec_from_file_location('v',base); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
if len(sys.argv)!=2: raise SystemExit('usage: python3 tests/v9_repair_case_runner_r2.py R-001')
r=m.case(sys.argv[1]); print(json.dumps(r,ensure_ascii=False))
raise SystemExit(0 if r['Result']=='PASS' else 1)
