from app.database import get_connection

COLS = "id, name, email, phone, status"


def get_all():
    conn = get_connection()
    try:
        rows = conn.execute(f"SELECT {COLS} FROM customers ORDER BY id").fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def get_by_id(customer_id: int):
    conn = get_connection()
    try:
        row = conn.execute(f"SELECT {COLS} FROM customers WHERE id = ?", (customer_id,)).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def get_by_email(email: str):
    """Búsqueda exacta por identificador unívoco (sin distinguir mayúsculas)."""
    conn = get_connection()
    try:
        row = conn.execute(
            f"SELECT {COLS} FROM customers WHERE LOWER(email) = LOWER(?)", (email.strip(),)
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def create(name: str, email: str, phone):
    conn = get_connection()
    try:
        cur = conn.execute(
            "INSERT INTO customers (name, email, phone) VALUES (?, ?, ?)", (name, email, phone)
        )
        conn.commit()
        return {"id": cur.lastrowid, "name": name, "email": email, "phone": phone, "status": "activo"}
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
