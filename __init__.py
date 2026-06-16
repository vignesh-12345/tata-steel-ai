# MINERVA root package
# This file ensures the project root is always on sys.path,
# fixing Streamlit Cloud's working-directory issues.
import sys
from pathlib import Path

_ROOT = Path(__file__).parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
