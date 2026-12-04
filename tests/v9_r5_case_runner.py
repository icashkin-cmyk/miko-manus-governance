#!/usr/bin/env python3
import sys,json,importlib.util
from pathlib import Path
p=Path(__file__).parent/'v9_repair_validation_r5.py'; spec=importlib.util.spec_from_file_location('r5',p); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
r=m.case(sys.argv[1]); print(json.dumps(r,ensure_ascii=False)); raise SystemExit(0 if r['Result']=='PASS' else 1)
