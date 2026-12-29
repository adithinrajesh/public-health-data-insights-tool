import os

DEFAULT_DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "db", "health_data.db"))


def get_db_path():
    """Return the SQLite database path; override with the HEALTH_DB_PATH environment variable."""
    return os.environ.get("HEALTH_DB_PATH", DEFAULT_DB_PATH)
