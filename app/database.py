import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "mamba.db"


def get_connection():
    """Conexión con claves foráneas activas y filas accesibles como diccionario."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                stock INTEGER NOT NULL DEFAULT 0
            )""")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT,
                phone TEXT
            )""")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS sales (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL,
                date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                total REAL NOT NULL DEFAULT 0.0,
                FOREIGN KEY (customer_id) REFERENCES customers (id) ON DELETE RESTRICT
            )""")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS sale_details (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sale_id INTEGER NOT NULL,
                product_id INTEGER NOT NULL,
                quantity INTEGER NOT NULL,
                unit_price REAL NOT NULL,
                subtotal REAL NOT NULL,
                FOREIGN KEY (sale_id) REFERENCES sales (id) ON DELETE CASCADE,
                FOREIGN KEY (product_id) REFERENCES products (id) ON DELETE RESTRICT
            )""")

        # Migración: columna "estado" del cliente (la pauta pide mostrarlo)
        columns = [row["name"] for row in conn.execute("PRAGMA table_info(customers)")]
        if "status" not in columns:
            conn.execute("ALTER TABLE customers ADD COLUMN status TEXT NOT NULL DEFAULT 'activo'")

        # El email es el identificador unívoco que usa la búsqueda
        conn.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_customers_email ON customers (email)")
        conn.commit()
    finally:
        conn.close()
