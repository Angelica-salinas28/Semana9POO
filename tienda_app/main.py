from servicios.inventario import Inventario
from modelos.producto import Producto


def menu():

    inventario = Inventario()

    while True:

        print("\n--- SISTEMA TIENDA ---")
        print("1. Añadir producto")
        print("2. Eliminar producto")
        print("3. Actualizar producto")
        print("4. Buscar producto")
        print("5. Mostrar inventario")
        print("6. Salir")

        opcion = input("Seleccione opción: ")

        if opcion == "1":

            id_producto = input("ID: ")
            nombre = input("Nombre: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))

            producto = Producto(id_producto, nombre, cantidad, precio)

            inventario.añadir_producto(producto)

        elif opcion == "2":

            id_producto = input("ID a eliminar: ")
            inventario.eliminar_producto(id_producto)

        elif opcion == "3":

            id_producto = input("ID a actualizar: ")

            cantidad = input("Nueva cantidad (Enter para omitir): ")
            precio = input("Nuevo precio (Enter para omitir): ")

            cantidad = int(cantidad) if cantidad else None
            precio = float(precio) if precio else None

            inventario.actualizar_producto(id_producto, cantidad, precio)

        elif opcion == "4":

            nombre = input("Nombre a buscar: ")

            resultados = inventario.buscar_producto(nombre)

            if resultados:
                for p in resultados:
                    print(p)
            else:
                print("No encontrado")

        elif opcion == "5":

            inventario.mostrar_inventario()

        elif opcion == "6":

            print("Saliendo...")
            break

        else:
            print("Opción incorrecta")


menu()
