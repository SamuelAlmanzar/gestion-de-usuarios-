
from models.gestorUser import GestorUsuario 
from models.user import Usuario

gestor = GestorUsuario()


while True: 
    Respuesta_user = int(input("Elija una de las siguientes opciones: \n" 
                           "1. Agregar usuario \n" 
                           "2. Listar Usuario\n"
                           "3. Eliminar usuario \n"))



    match Respuesta_user: 
        case 1: 
            nombre = input("Ingrese su nombre: ")
            edad = input("Ingrese su edad: ")
            fecha_nacimiento = input("Ingrese su fecha de nacimiento: ")
            email = input("Ingrese su email: ")
            contraseña = input("Ingrese su contraseña: ")

            usuario = { 
                'nombre': nombre,
                'edad': edad,
                'fecha_nacimiento': fecha_nacimiento,
                'email': email,
                'contraseña': contraseña
                }
            gestor.guardar_usuario_json(usuario)
            
        case 2: 
            gestor.listar_usuarios()
        
        case 3:
            gestor.eliminar_usuario(nombre)
        case _: 
            print("nada")