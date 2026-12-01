from app.database import get_connection


def _escape_like(text: str) -> str:
    """Evita que % y _ escritos por el usuario actúen como comodines."""
    return text.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def get_all():
    conn = get_connection()
    try:
        rows = conn.execute("SELECT id, name, price, stock FROM products ORDER BY id").fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def get_by_id(product_id: int):
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT id, name, price, stock FROM products WHERE id = ?", (product_id,)
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def search_by_name(name: str):
    """Coincidencia parcial: LIKE %nombre%."""
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT id, name, price, stock FROM products "
            "WHERE name LIKE ? ESCAPE '\\' ORDER BY name",
            (f"%{_escape_like(name)}%",),
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def create(name: str, price: float, stock: int):
    conn = get_connection()
    try:
        cur = conn.execute(
            "INSERT INTO products (name, price, stock) VALUES (?, ?, ?)", (name, price, stock)
        )
        conn.commit()
        return {"id": cur.lastrowid, "name": name, "price": price, "stock": stock}
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
