import pyodbc
import json


class GestorUsuarios:

    def __init__(self):

        try:

            with open('config.json', 'r') as archivo:

                config = json.load(archivo)

            servidor = config['name_server']
            database = config['database']
            driver = config['controlador_odbc']

            self.connection_string = f'''
            DRIVER={{{driver}}};
            SERVER={servidor};
            DATABASE={database};
            Trusted_Connection=yes;
            '''

            self.conexion = pyodbc.connect(self.connection_string)

            print("✅ Conexión exitosa")

        except Exception as e:

            print("❌ Error de conexión:", e)

    # INSERTAR
    def insertar_usuario(self):

        try:

            nombre = input("Nombre: ")
            email = input("Email: ")
            tipo = input("Tipo (Free/Premium): ")

            cursor = self.conexion.cursor()

            cursor.execute("""
                EXEC Usuarios.sp_InsertarUsuario ?, ?, ?
            """, (
                nombre,
                email,
                tipo
            ))

            self.conexion.commit()

            print("✅ Usuario insertado")

        except Exception as e:

            print("❌ Error:", e)

    # CONSULTAR
    def consultar_usuarios(self):

        try:

            cursor = self.conexion.cursor()

            cursor.execute("""
                EXEC Usuarios.sp_ConsultarUsuarios
            """)

            registros = cursor.fetchall()

            print("\n===== LISTA DE USUARIOS =====\n")

            for r in registros:

                print(f"""
ID: {r.id_Usuario}
Nombre: {r.nombre}
Email: {r.Email}
Tipo: {r.tipo}
----------------------------
""")

        except Exception as e:

            print("❌ Error:", e)

    # ACTUALIZAR
    def actualizar_usuario(self):

        try:

            id_usuario = int(input("ID Usuario: "))

            nombre = input("Nuevo nombre: ")
            email = input("Nuevo email: ")
            tipo = input("Nuevo tipo: ")

            cursor = self.conexion.cursor()

            cursor.execute("""
                EXEC Usuarios.sp_ActualizarUsuario ?, ?, ?, ?
            """, (
                id_usuario,
                nombre,
                email,
                tipo
            ))

            self.conexion.commit()

            print("✅ Usuario actualizado")

        except Exception as e:

            print("❌ Error:", e)

    # ELIMINAR
    def eliminar_usuario(self):

        try:

            id_usuario = int(input("ID Usuario a eliminar: "))

            cursor = self.conexion.cursor()

            cursor.execute("""
                EXEC Usuarios.sp_EliminarUsuario ?
            """, (id_usuario,))

            self.conexion.commit()

            print("✅ Usuario eliminado")

        except Exception as e:

            print("❌ Error:", e)

    # MENU
    def ejecutar_menu(self):

        while True:

            print("\n===================================")
            print(" SISTEMA CRUD OOP STREAM MUSIC")
            print("===================================")
            print("1. Insertar Usuario")
            print("2. Consultar Usuarios")
            print("3. Actualizar Usuario")
            print("4. Eliminar Usuario")
            print("5. Salir")

            opcion = input("Seleccione una opción: ")

            if opcion == '1':

                self.insertar_usuario()

            elif opcion == '2':

                self.consultar_usuarios()

            elif opcion == '3':

                self.actualizar_usuario()

            elif opcion == '4':

                self.eliminar_usuario()

            elif opcion == '5':

                print("👋 Saliendo...")

                self.conexion.close()

                break

            else:

                print("❌ Opción inválida")


# PROGRAMA PRINCIPAL
gestor = GestorUsuarios()
gestor.ejecutar_menu()