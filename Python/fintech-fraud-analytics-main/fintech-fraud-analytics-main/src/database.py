import os
from datetime import datetime
from pathlib import Path

from sqlalchemy import create_engine, event, text


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
SQL_DIR = PROJECT_ROOT / "sql"
REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"
TABLES_DIR = REPORTS_DIR / "tables"
DEFAULT_DATABASE_PATH = PROCESSED_DATA_DIR / "fraud_analytics.sqlite"
ACTIVE_DB_PATH_FILE = PROCESSED_DATA_DIR / ".active_db_path"


def get_database_path() -> Path:
    """Return the active database path, allowing an environment override."""
    env_path = os.getenv("FRAUD_DB_PATH")
    if env_path:
        return Path(env_path)

    if ACTIVE_DB_PATH_FILE.exists():
        active_path = Path(ACTIVE_DB_PATH_FILE.read_text(encoding="utf-8").strip())
        if active_path.exists():
            return active_path

    return DEFAULT_DATABASE_PATH


DATABASE_PATH = get_database_path()


def ensure_project_directories() -> None:
    """Create the folders used by the project if they do not exist yet."""
    for folder in [
        RAW_DATA_DIR,
        PROCESSED_DATA_DIR,
        REPORTS_DIR,
        FIGURES_DIR,
        TABLES_DIR,
        PROJECT_ROOT / "notebooks",
        PROJECT_ROOT / "app",
    ]:
        folder.mkdir(parents=True, exist_ok=True)


def get_engine(database_path: Path | None = None):
    """Return a SQLAlchemy engine connected to the SQLite database."""
    ensure_project_directories()
    database_path = Path(database_path or get_database_path())
    engine = create_engine(f"sqlite:///{database_path}", future=True, connect_args={"timeout": 30})

    @event.listens_for(engine, "connect")
    def set_sqlite_pragmas(dbapi_connection, _connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA journal_mode=MEMORY")
        cursor.execute("PRAGMA temp_store=MEMORY")
        cursor.execute("PRAGMA synchronous=NORMAL")
        cursor.close()

    return engine


def set_active_database_path(database_path: Path) -> None:
    """Persist the database path so separate scripts use the same SQLite file."""
    ensure_project_directories()
    ACTIVE_DB_PATH_FILE.write_text(str(database_path), encoding="utf-8")


def make_timestamped_database_path() -> Path:
    """Create a fallback database filename when the default file is locked."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return PROCESSED_DATA_DIR / f"fraud_analytics_{timestamp}.sqlite"


def initialize_database(database_path: Path | None = None) -> Path:
    """Create the SQLite database schema from sql/create_tables.sql."""
    ensure_project_directories()
    database_path = Path(database_path or get_database_path())

    try:
        if database_path.exists():
            database_path.unlink()

        journal_path = database_path.with_name(f"{database_path.name}-journal")
        if journal_path.exists():
            journal_path.unlink()
    except PermissionError:
        database_path = make_timestamped_database_path()

    sql_script = (SQL_DIR / "create_tables.sql").read_text(encoding="utf-8")
    engine = get_engine(database_path)

    with engine.begin() as connection:
        for statement in sql_script.split(";"):
            clean_statement = statement.strip()
            if clean_statement:
                connection.execute(text(clean_statement))

    set_active_database_path(database_path)
    return database_path


def load_named_queries(*sql_file_names: str) -> dict[str, str]:
    """Load SQL statements separated by '-- query: query_name' comments."""
    queries: dict[str, list[str]] = {}
    current_name: str | None = None

    for file_name in sql_file_names:
        sql_text = (SQL_DIR / file_name).read_text(encoding="utf-8")
        for line in sql_text.splitlines():
            stripped_line = line.strip()
            if stripped_line.lower().startswith("-- query:"):
                current_name = stripped_line.split(":", 1)[1].strip()
                queries[current_name] = []
            elif current_name:
                queries[current_name].append(line)

    return {name: "\n".join(lines).strip().rstrip(";") for name, lines in queries.items()}
