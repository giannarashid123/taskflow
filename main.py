print("MAIN.PY STARTED")  # debug print

from app.cli import CLI
from app.database import init_db

if __name__ == "__main__":
    init_db()
    CLI().menu()
