
def best_sellers(sales):
    #I'm showing the best-selling products, which are the top 3 in sales.
    if not sales:
        print("\nNo hay ventas registradas.")
        return

    quantity_of_products = {}
    for record in sales:
        title = record["product_title"]
        quantity = record["quantity"]
        quantity_of_products[title] = quantity_of_products.get(title, 0) + quantity

    sorted_products = sorted(
        quantity_of_products.items(),
        key=lambda item: item[1],
        reverse=True
    )

    print("\n--- Top 3 productos más vendidos ---")
    for title, quantity in sorted_products[:3]:
        print(f"Título: {title} - Cantidad vendida: {quantity}")


def sales_report(sales):
    #Total sales grouped by author
    if not sales:
        print("\nNo hay ventas registradas.")
        return

    author_data = {}

    for record in sales:
        author = record["author"]
        quantity = record["quantity"]
        total = record["total"]

        if author not in author_data:
            author_data[author] = {
                "quantity": 0,
                "total_sales": 0.0
            }

        author_data[author]["quantity"] += quantity
        author_data[author]["total_sales"] += total

    print("\n--- Reporte de ventas por autor ---")
    for author, data in author_data.items():
        print(
            f"\nAutor: {author}"
            f"\nCantidad total vendida: {data['quantity']}"
            f"\nVentas totales: {data['total_sales']:,.0f}"
        )


def report_income(sales):
    #I use lambda to display revenue.
    if not sales:
        print("\nNo hay ventas registradas.")
        return

    total_gross = sum(map(lambda g: g["subtotal"], sales))
    total_net = sum(map(lambda n: n["total"], sales))

    print("\n--- Reporte de ingresos ---")
    print(f"Ingreso bruto (sin descuento): {total_gross:,.0f}")
    print(f"Ingreso neto (con descuento): {total_net:,.0f}")