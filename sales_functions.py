from validations import validate_numbers,validate_string, discount_percentage
from inventory_functions import search_product


def register_a_sale(products, sales):
    #register a new sale
    print("\n--- Registrar venta ---")
    if not products:
        print("No hay productos en el inventario.\n")
        return

    customer_name = validate_string("Ingrese nombre del cliente: ").lower()
    title = validate_string("Nombre del producto: ").lower()

    product = search_product(products, title)
    if product == False:
        print("Producto no encontrado\n")
        return

    print(f"Stock disponible de '{product['title']}': {product['stock']}")
    quantity_stock = validate_numbers("Ingrese la cantidad a vender: ", int)

    if quantity_stock > product["stock"]:
        print("No hay suficiente stock para realizar la venta.")
        return

    apply_discounts = input(f"Se aplicara descuento al producto {product['title']} (si/no): ").strip().lower()
    if apply_discounts == "si":
        discount = discount_percentage("Ingrese el porcentaje para descuento (0 - 100): ")
    else:
        discount = 0

    subtotal_products = product["price"] * quantity_stock
    total_discount = subtotal_products * discount
    total = subtotal_products - total_discount

    sale_date= input("Fecha de la venta (dd/mm/aaaa)").strip()


    sale_record = {
        "client": customer_name,
        "product_title": product["title"],
        "author": product["author"],
        "quantity": quantity_stock,
        "unit_price": product["price"],
        "subtotal": subtotal_products,
        "discount_percentage": discount,
        "total_discount": total_discount,
        "total": total,
        "date": sale_date
    }

    sales.append(sale_record)

    # update stock
    product["stock"] -= quantity_stock

    print("\nVenta registrada correctamente.")
    print(f"Subtotal: {subtotal_products:.2f}")
    print(f"Descuento: {total_discount:.2f}")
    print(f"Total a pagar: {total:.2f}")



def view_sales(sales):
    #All sales will be displayed
    if not sales:
        print("\nNo hay ventas registradas en el momento.")
        return

    print("\n------ Ventas registradas ------")
    for i, register in enumerate(sales, start=1):
        print(
            f"\nVenta N°{i}:"
            f"\nCliente: {register['client']}"
            f"\nProducto: {register['product_title']}"
            f"\nAutor: {register['author']}"
            f"\nCantidad: {register['quantity']}"
            f"\nPrecio unitario: {register['unit_price']:.2f}"
            f"\nSubtotal: {register['subtotal']:.2f}"
            f"\nDescuento aplicado: {register['total_discount']:.2f}"
            f"\nTotal: {register['total']:.2f}"
            f"\nFecha: {register['date']}"
        )


