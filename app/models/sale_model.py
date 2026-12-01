from app.database import get_connection


def get_all():
    conn = get_connection()
    try:
        rows = conn.execute("SELECT id, customer_id, date, total FROM sales ORDER BY id DESC").fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def create_sale(customer_id: int, items: list[dict]):
    """
    Transacción atómica: valida stock, descuenta stock e inserta cabecera y detalle.
    Si algo falla se hace rollback de todo.
    ValueError -> regla de negocio incumplida (400). LookupError -> no existe (404).
    """
    conn = get_connection()
    try:
        customer = conn.execute("SELECT id FROM customers WHERE id = ?", (customer_id,)).fetchone()
        if customer is None:
            raise LookupError(f"Cliente {customer_id} no encontrado")

        cur = conn.execute("INSERT INTO sales (customer_id, total) VALUES (?, 0)", (customer_id,))
        sale_id = cur.lastrowid
        total = 0.0

        for item in items:
            product = conn.execute(
                "SELECT id, name, price, stock FROM products WHERE id = ?", (item["product_id"],)
            ).fetchone()
            if product is None:
                raise LookupError(f"Producto {item['product_id']} no encontrado")
            if product["stock"] < item["quantity"]:
                raise ValueError(
                    f"Stock insuficiente para '{product['name']}' (disponible: {product['stock']})"
                )

            subtotal = round(product["price"] * item["quantity"], 2)
            updated = conn.execute(
                "UPDATE products SET stock = stock - ? WHERE id = ? AND stock >= ?",
                (item["quantity"], product["id"], item["quantity"]),
            )
            if updated.rowcount != 1:
                raise ValueError(f"No se pudo reservar stock de '{product['name']}'")

            conn.execute(
                "INSERT INTO sale_details (sale_id, product_id, quantity, unit_price, subtotal) "
                "VALUES (?, ?, ?, ?, ?)",
                (sale_id, product["id"], item["quantity"], product["price"], subtotal),
            )
            total += subtotal

        total = round(total, 2)
        conn.execute("UPDATE sales SET total = ? WHERE id = ?", (total, sale_id))
        conn.commit()

        row = conn.execute(
            "SELECT id, customer_id, date, total FROM sales WHERE id = ?", (sale_id,)
        ).fetchone()
        return dict(row)
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
