# migrations/env.py
from __future__ import annotations

import os
import sys
from logging.config import fileConfig
from alembic import context
from sqlalchemy import engine_from_config, pool

# ---- 1) Config Alembic ----
config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# ---- 2) Asegura que Python vea src/ ----
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC_DIR = os.path.join(BASE_DIR, "src")
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

# ---- 3) Importa Base y modelos (tu estructura real) ----
from app.models import Base            # Base = SQLModel
from app.models import user as _user   # importa el módulo para registrar la tabla

target_metadata = Base.metadata

# ---- 4) Garantiza carpeta para SQLite ----
url = config.get_main_option("sqlalchemy.url")
if url.startswith("sqlite:///./"):
    db_relative = url.replace("sqlite:///", "").lstrip("./")
    db_path = os.path.join(BASE_DIR, db_relative)
    os.makedirs(os.path.dirname(db_path), exist_ok=True)

# ---- 5) Runners ----
def run_migrations_offline() -> None:
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        compare_type=True,
    )
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online() -> None:
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
