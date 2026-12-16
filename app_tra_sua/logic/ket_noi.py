import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).resolve().parent.parent/"db"/"do_uong.db"
def ket_noi():
    return sqlite3.connect(DB_PATH)
