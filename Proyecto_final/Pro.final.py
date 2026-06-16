from datetime import datetime

ARCHIVO = "usuarios.txt"


def registrar_usuario():

    try:
        nombre = input("Ingrese el nombre del usuario: ").strip()

        if nombre == "":
            print("El nombre no puede estar vacío.")
            return

        try:
            with open(ARCHIVO, "r", encoding="utf-8") as archivo:

                for linea in archivo:

                    datos = linea.strip().split(",")

                    if datos[0].lower() == nombre.lower():
                        print("Ese usuario ya está registrado.")
                        return

        except FileNotFoundError:
            pass

        edad = int(input("Ingrese la edad del usuario: "))

        if edad < 0:
            print("La edad no puede ser negativa.")
            return

        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(ARCHIVO, "a", encoding="utf-8") as archivo:
            archivo.write(f"{nombre},{edad},{fecha}\n")

        print("Usuario registrado correctamente.")

    except ValueError:
        print("La edad debe ser un número.")
    except PermissionError:
        print("No tienes permisos para escribir en el archivo.")
    except Exception as error:
        print("Ocurrió un error:", error)


def mostrar_usuarios():

    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:

            lineas = archivo.readlines()

            if len(lineas) == 0:
                print("No hay usuarios registrados.")
                return

            print("\n===== USUARIOS REGISTRADOS =====")

            numero_linea = 1

            for linea in lineas:

                try:
                    datos = linea.strip().split(",")

                    if len(datos) != 3:
                        print(f"Error en la línea {numero_linea}: formato incorrecto")
                        numero_linea += 1
                        continue

                    nombre = datos[0]
                    edad = datos[1]
                    fecha = datos[2]

                    int(edad)

                    print(f"Nombre: {nombre}")
                    print(f"Edad: {edad}")
                    print(f"Fecha de registro: {fecha}")
                    print("-------------------------")

                except ValueError:
                    print(f"Error en la línea {numero_linea}: edad no numérica")

                numero_linea += 1

    except FileNotFoundError:
        print("No existe el archivo de usuarios.")
    except PermissionError:
        print("No tienes permisos para leer el archivo.")
    except Exception as error:
        print("Ocurrió un error:", error)


def buscar_usuario():

    try:
        nombre_buscar = input("Ingrese el nombre a buscar: ").strip()

        encontrado = False

        with open(ARCHIVO, "r", encoding="utf-8") as archivo:

            for linea in archivo:

                datos = linea.strip().split(",")

                if datos[0].lower() == nombre_buscar.lower():

                    print("\nUsuario encontrado:")
                    print(linea)

                    encontrado = True
                    break

            if not encontrado:
                print("Usuario no encontrado.")

    except FileNotFoundError:
        print("No existe el archivo.")
    except PermissionError:
        print("No tienes permisos para leer el archivo.")
    except Exception as error:
        print("Ocurrió un error:", error)


def procesar_archivo():

    try:
        archivo_entrada = input("Ingrese el nombre del archivo a procesar: ")

        with open(archivo_entrada, "r", encoding="utf-8") as entrada, \
             open("usuarios_validos.txt", "w", encoding="utf-8") as validos, \
             open("errores.txt", "w", encoding="utf-8") as errores:

            for linea in entrada:

                datos = linea.strip().split(",")

                if len(datos) != 2:
                    errores.write(linea.strip() + " (Formato incorrecto)\n")
                    continue

                nombre = datos[0]
                edad = datos[1]

                if nombre == "":
                    errores.write(linea.strip() + " (Nombre vacío)\n")
                    continue

                try:
                    edad_num = int(edad)

                    if edad_num < 0:
                        errores.write(linea.strip() + " (Edad negativa)\n")
                    else:
                        validos.write(linea)

                except ValueError:
                    errores.write(linea.strip() + " (Edad no numérica)\n")

        print("Proceso terminado.")
        print("Se generaron los archivos usuarios_validos.txt y errores.txt")

    except FileNotFoundError:
        print("No se encontró el archivo.")
    except PermissionError:
        print("No tienes permisos para acceder al archivo.")
    except Exception as error:
        print("Ocurrió un error:", error)


def contar_usuarios():

    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:

            cantidad = 0

            for linea in archivo:
                if linea.strip() != "":
                    cantidad += 1

            print("Cantidad de usuarios registrados:", cantidad)

    except FileNotFoundError:
        print("No existe el archivo.")
    except Exception as error:
        print("Ocurrió un error:", error)


def edad_promedio():

    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:

            suma = 0
            cantidad = 0

            for linea in archivo:

                datos = linea.strip().split(",")

                if len(datos) >= 2:

                    suma += int(datos[1])
                    cantidad += 1

            if cantidad > 0:
                promedio = suma / cantidad
                print("Edad promedio:", round(promedio, 2))
            else:
                print("No hay usuarios registrados.")

    except FileNotFoundError:
        print("No existe el archivo.")
    except Exception as error:
        print("Ocurrió un error:", error)


def eliminar_usuario():

    try:
        nombre = input("Ingrese el nombre del usuario a eliminar: ")

        nuevas_lineas = []
        eliminado = False

        with open(ARCHIVO, "r", encoding="utf-8") as archivo:

            for linea in archivo:

                datos = linea.strip().split(",")

                if datos[0].lower() != nombre.lower():
                    nuevas_lineas.append(linea)
                else:
                    eliminado = True

        with open(ARCHIVO, "w", encoding="utf-8") as archivo:
            archivo.writelines(nuevas_lineas)

        if eliminado:
            print("Usuario eliminado correctamente.")
        else:
            print("Usuario no encontrado.")

    except FileNotFoundError:
        print("No existe el archivo.")
    except Exception as error:
        print("Ocurrió un error:", error)


def ordenar_usuarios():

    try:
        usuarios = []

        with open(ARCHIVO, "r", encoding="utf-8") as archivo:

            for linea in archivo:
                usuarios.append(linea.strip())

        usuarios.sort()

        print("\n===== USUARIOS ORDENADOS =====")

        for usuario in usuarios:
            print(usuario)

    except FileNotFoundError:
        print("No existe el archivo.")
    except Exception as error:
        print("Ocurrió un error:", error)


def menu():

    opcion = ""

    while opcion != "9":

        print("\n===== SISTEMA DE GESTIÓN DE USUARIOS =====")
        print("1. Registrar usuario")
        print("2. Mostrar usuarios")
        print("3. Buscar usuario")
        print("4. Procesar archivo con errores")
        print("5. Contar usuarios")
        print("6. Calcular edad promedio")
        print("7. Eliminar usuario")
        print("8. Ordenar usuarios por nombre")
        print("9. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_usuario()

        elif opcion == "2":
            mostrar_usuarios()

        elif opcion == "3":
            buscar_usuario()

        elif opcion == "4":
            procesar_archivo()

        elif opcion == "5":
            contar_usuarios()

        elif opcion == "6":
            edad_promedio()

        elif opcion == "7":
            eliminar_usuario()

        elif opcion == "8":
            ordenar_usuarios()

        elif opcion == "9":
            print("Programa finalizado.")

        else:
            print("Opción no válida. Intente nuevamente.")


menu()
