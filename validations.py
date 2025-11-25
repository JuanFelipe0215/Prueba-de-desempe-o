def validate_numbers (menssege, data_type):
    while True:
        try:
            data = data_type(input(menssege).strip())
            if data > 0:
                return data
            else: 
                print("\nIngrese un numero positivo\n")
                continue
        except (ValueError, TypeError):
            print("\nIngrese un valor valido\n")

def validate_string(message):
    #string validation
    while True:
        text = input(message).strip()
        if text:
            return text
        print("no puede estar vacio porfavor ingresa un dato")

def validate_inventory(products):
    if not products:
        print("No hay productos en el inventario\n")
        return


def discount_percentage(discount):
    #This is for the discount percentage
    while True:
        try:
            value = validate_numbers(discount, int)
            if value < 0 or value > 100:
                print("El descuento debe estar entre 0 y 100.")
            else:
                return value / 100.0
        except ValueError:
            print("Numero invalido. Ingrese un porcentaje valido.")