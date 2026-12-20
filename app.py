# 파일명 app.py | 경로 app.py | 목적 기존 Streamlit 배포 경로 호환 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20
import runpy
import sys
from pathlib import Path

lab = Path(__file__).resolve().parent / "bi-sql-lab"
if str(lab) not in sys.path:
    sys.path.insert(0, str(lab))
runpy.run_path(str(lab / "app.py"), run_name="__main__")
