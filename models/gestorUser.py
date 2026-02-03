from models.user import Usuario
import json 
from config import RUTA_JSON


class GestorUsuario: 
    def __init__(self): 
        self.usuarios = [] 
         
    def agregar_usuario(self, usuario: Usuario): 
        self.usuarios.append(usuario) 
        
    def eliminar_usuario(self, usuario: Usuario): 
        self.usuarios.remove(usuario) 
         
    def listar_usuarios(self): 
        try: 
            with open(RUTA_JSON, 'r') as archivo:
                datos = json.load(archivo)
                
        except Exception: 
            print("Error leyendo usuario.")
            print("Presiones ENTER para volver al menu")
            return
        
        if not datos:
            print("No se han encontrado usuarios registrados.")
            print("Presiones ENTER para volver al menu")
            return  
        
        
        for i, u in enumerate(datos, start=1):
            print("-" * 30)
            print(f"Usuario #{i}")
            print(f"Nombre: {u['nombre']}")
            print(f"Edad: {u['edad']}")
            print(f"Fecha Nacimiento: {u['fecha_nacimiento']}")
            print(f"Email: {u['email']}")
            print(f"Contraseña: {u['contraseña']}")
            print("-" * 30)
            
    def guardar_usuario_json(self, usuario: dict):
        try:
            with open(RUTA_JSON, 'r', encoding='utf-8') as archivo:
                datos = json.load(archivo)
        except (FileNotFoundError, json.JSONDecodeError):
            datos = []

        datos.append(usuario)

        with open(RUTA_JSON, 'w', encoding='utf-8') as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
                
