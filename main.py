from models.user import Usuario
from models.gestorUser import GestorUsuario

gestor = GestorUsuario()

while True:
    opcion = int(input(
        "\n1. Agregar usuario\n"
        "2. Listar usuarios\n"
        "3. Eliminar usuario\n"
        "4. Salir\n"
        "Opción: "
    ))

    match opcion:
        case 1:
            nombre = input("Nombre: ")
            edad = input("Edad: ")
            fecha = input("Fecha nacimiento: ")
            email = input("Email: ")
            contraseña = input("Contraseña: ")

            usuario = Usuario(
                id=None,
                nombre=nombre,
                edad=edad,
                fecha_nacimiento=fecha,
                email=email,
                contraseña=contraseña
            )

            gestor.agregar_usuario(usuario)

        case 2:
            gestor.listar_usuarios()

        case 3:
            id_eliminar = int(input("ID a eliminar: "))
            gestor.eliminar_usuario(id_eliminar)

        case 4:
            print("Programa cerrado 🚀")
            break
