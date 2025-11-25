from validations import validate_inventory, validate_numbers, validate_string


def register_product(products):
    #register products and add them to the list
    print("Registrar Producto")
    title = validate_string("Titulo: ").lower()
    author = validate_string("Autor: ").lower()
    category = validate_string("Categoria: ").lower()
    price = validate_numbers("Precio: ", float)
    stock = validate_numbers("Cantidad en Stock: ", int)

    add_inventory= {
        "title": title,
        "author": author,
        "category": category,
        "price": price,
        "stock": stock
    } 
    products.append(add_inventory)

def view_inventory(products):
    #Show full inventory
    validate_inventory(products)
    i = 0
    print("\n------Inventario------")
    for product in products:
        i+=1
        print(f"------DATOS PRODUCTO N°{i}-------")
        print(f"Titulo libro: {product['title']}\nAutor: {product['author']}\nCategoria: {product['category']}\nPrecio: {product['price']}\nCantidad en stock: {product['stock']}")


def search_product(product_inventory, title):
    #search the dictionary by name
    title = title.strip().lower()
    for product in product_inventory:
        if product["title"].lower() == title:
            return product   
    return False


def update_product(products):
    #update data of an existing product
    if not products:
        print("No hay productos en el inventario\n")
        return

    print("\n--- Actualizar Producto---")
    title = input("Nombre del producto a actualizar: ").strip()
    product = search_product(products, title)
    if product == False:
        print("Producto no encontrado")
        return 

    print("Si no deaea actualizar deje el campo vacio")
    new_title = input(f"Nuevo titulo (actual: {product['title']}): ").strip()
    new_author = input(f"Nuevo autor (actual: {product['author']}): ").strip()
    new_category = input(f"Nueva categoria (actual: {product['category']}): ").strip()

    #Add validation to numbers to update correctly (float)
    while True:
        str_price = input(f"Nuevo precio (actual: {product['price']:,.0f}): ").strip()
        if not str_price:
            new_price = product["price"]
            break

        try:
            new_price = float(str_price)
            if new_price <= 0:
                print("Ingrese un valor positivo porfavor")
            else:
                break
        except ValueError:
            print("Precio no valido, ingrese un precio valido porfavor")

    #Add validation to numbers to update correctly (int)
    while True:
        str_stock = input(f"Nueva cantidad (actual: {product['stock']}): ").strip()
        if not str_stock:
            new_stock = product["stock"]
            break
        try:
            new_stock = int(str_stock)
            if new_stock < 0:
                print("Cantidad negativa, ingrese una cantidad positiva porfavor")
            else:
                break
        except ValueError:
            print("cantidad no valida, ingrese una cantidad valida porfavor")

    if new_title:
        product["title"] = new_title
    if new_author:
        product["author"] = new_author
    if new_category:
        product["category"] = new_category
    product["price"] = new_price
    product["stock"] = new_stock

    print("Producto agregado exitosamente\n")



def remove_product(products):
    #remove products that are in inventory
    if not products:
        print("No hay productos en el inventario\n")
        return
    
    print("\n--- Eliminar un producto ---")
    title = input("Nombre del producto a eliminar: ").strip()
    product = search_product(products, title)
    if product == False:
        print("Producto no encontrado")
        return

    confirm_deletion = input(f"¿seguro que deseas eliminar '{product['title']}'? (si/no): ").strip().lower()
    if confirm_deletion == "si":
        products.remove(product)
        print("Producto eliminado correctamente.")
    else:
        print("Operación cancelada.")




