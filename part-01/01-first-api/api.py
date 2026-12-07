# 단원과 랩은 같은 최상위 common 기능을 사용합니다.
import sys
from pathlib import Path
ROOT = next(p for p in Path(__file__).resolve().parents if (p / "common/client.py").is_file())
sys.path.insert(0, str(ROOT))
from common.client import api_request
from common.schemas import LogRecord
from common.storage import get_client, save_log, list_logs

from common.notes import create_note, list_notes, get_note, update_note, delete_note
