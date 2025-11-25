from inventory_functions import view_inventory, register_product, update_product, remove_product
from sales_functions import register_a_sale, view_sales
from data import sale, inventory
from validations import validate_numbers
from reports_funtions import best_sellers, sales_report, report_income


#Inventory menu
def menu():
    print("\n*** menu de inventario ***")
    print("1. Mostrar productos")
    print("2. Añadir producto")
    print("3. Actualizar producto")
    print("4. Eliminar producto")
    print("5. Volver al menú principal")

def inventory_menu(products):
    while True:
        menu()

        option = validate_numbers("Ingrese una opcion: ", int)

        if option == 1:
            view_inventory(products)
        elif option == 2:
            register_product(products)
        elif option == 3:
            update_product(products)
        elif option == 4:
            remove_product(products)
        elif option == 5:
            break
        else:
            print("Opcion invalida, ingrese una valida porfavor")


#sale menu
def sale_menu():
    print("\n*** menu de ventas ***")
    print("1. Realizar venta")
    print("2. Mostrar ventas")
    print("3. Volver al menú principal")


def sales_menu(products):
    while True:
        sale_menu()

        option = validate_numbers("Ingrese una opcion: ", int)

        if option == 1:
            register_a_sale(products, sale)
        elif option == 2:
            view_sales(sale)
        elif option == 3:
            break
        else:
            print("Opcion invalida, ingrese una valida porfavor")

#report menu
def report_menu():
    print("\n*** menu de reportes ***")
    print("1. Top 3")
    print("2. Ventas totales por autor")
    print("3. Ingresos neto y bruto")
    print("4. Volver al menú principal")


def reports_menu(products):
    while True:
        report_menu()

        option = validate_numbers("Ingrese una opcion: ", int)

        if option == 1:
            best_sellers(products)
        elif option == 2:
            sales_report(products)
        elif option == 3:
            report_income(products)
        elif option == 4:
            break
        else:
            print("Opcion invalida, ingrese una valida porfavor")



def main():
    while True:
        print("\n===== Sistema de gestión de inventario y ventas =====")
        print("1. Gestion de inventario")
        print("2. Gestion de ventas")
        print("3. Reportes")
        print("4. Salir")

        option = validate_numbers("Elija una opcion: ", int)

        if option == 1:
            inventory_menu(inventory)
        elif option == 2:
            sales_menu(inventory)
        elif option == 3:
            reports_menu(sale)
        elif option == 4:
            print("Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            print("Opcion invalida. Intente de nuevo.")