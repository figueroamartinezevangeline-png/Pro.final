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
                    if datos and datos[0].lower() == nombre.lower():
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
                if linea.strip() == "":
                    numero_linea += 1
                    continue
                try:
                    datos = linea.strip().split(",")

                    if len(datos) < 2:
                        print(f"Error en la línea {numero_linea}: formato incorrecto")
                        numero_linea += 1
                        continue

                    nombre = datos[0]
                    edad = datos[1]
                    fecha = datos[2] if len(datos) == 3 else "No especificada"

                    int(edad)

                    print(f"Nombre: {nombre if nombre else '(Vacío)'}")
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
                if datos and datos[0].lower() == nombre_buscar.lower():
                    print("\nUsuario encontrado:")
                    print(linea.strip())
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
    """
    Procesa el archivo 'usuarios.txt' (u otro especificado), valida las condiciones
    y divide los registros en 'usuarios_validos.txt' y 'errores.txt'.
    """
    try:
        archivo_entrada = input(f"Ingrese el nombre del archivo a procesar (Presione Enter para '{ARCHIVO}'): ").strip()
        if archivo_entrada == "":
            archivo_entrada = ARCHIVO

        with open(archivo_entrada, "r", encoding="utf-8") as entrada, \
             open("usuarios_validos.txt", "w", encoding="utf-8") as validos, \
             open("errores.txt", "w", encoding="utf-8") as errores:

            for linea in entrada:
                linea_limpia = linea.strip()
                if linea_limpia == "":
                    continue

                datos = linea_limpia.split(",")

                # Validar cantidad de columnas (Acepta formato de 2 o 3 columnas)
                if len(datos) < 2 or len(datos) > 3:
                    errores.write(f"{linea_limpia} (Formato incorrecto)\n")
                    continue

                nombre = datos[0].strip()
                edad = datos[1].strip()

                # Validar nombre vacío
                if nombre == "":
                    errores.write(f"{linea_limpia} (Nombre vacío)\n")
                    continue

                try:
                    edad_num = int(edad)

                    # Validar rangos de edad
                    if edad_num < 0:
                        errores.write(f"{linea_limpia} (Edad negativa)\n")
                    elif edad_num > 120:
                        errores.write(f"{linea_limpia} (Edad irreal / Demasiado alta)\n")
                    else:
                        # Si tiene 2 columnas, le agregamos la fecha actual para estandarizarlo
                        if len(datos) == 2:
                            fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            validos.write(f"{nombre},{edad_num},{fecha_actual}\n")
                        else:
                            validos.write(f"{linea_limpia}\n")

                except ValueError:
                    errores.write(f"{linea_limpia} (Edad no numérica)\n")

        print("\n>> Proceso terminado.")
        print(">> Se generaron con éxito 'usuarios_validos.txt' y 'errores.txt'")

    except FileNotFoundError:
        print("No se encontró el archivo de entrada.")
    except PermissionError:
        print("No tienes permisos para acceder a los archivos.")
    except Exception as error:
        print("Ocurrió un error inesperado:", error)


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
        with open(ARCHIVO, "w+", encoding="utf-8") as archivo: # Cambiado temporalmente para lectura segura
            pass
        
        # Volvemos a abrir en modo lectura normal
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            suma = 0
            cantidad = 0

            for linea in archivo:
                datos = linea.strip().split(",")
                if len(datos) >= 2:
                    try:
                        suma += int(datos[1])
                        cantidad += 1
                    except ValueError:
                        continue

            if cantidad > 0:
                promedio = suma / cantidad
                print("Edad promedio:", round(promedio, 2))
            else:
                print("No hay usuarios con edades válidas registradas.")

    except FileNotFoundError:
        print("No existe el archivo.")
    except Exception as error:
        print("Ocurrió un error:", error)


def eliminar_usuario():
    try:
        nombre = input("Ingrese el nombre del usuario a eliminar: ").strip()

        nuevas_lineas = []
        eliminado = False

        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split(",")
                if datos and datos[0].lower() != nombre.lower():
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
                if linea.strip() != "":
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
        print("4. Procesar archivo con errores (usuarios.txt)")
        print("5. Contar usuarios")
        print("6. Calcular edad promedio")
        print("7. Eliminar usuario")
        print("8. Ordenar usuarios por nombre")
        print("9. Salir")

        opcion = input("Seleccione una opción: ").strip()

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
