import json
from models.user import Usuario
from config import RUTA_JSON


class GestorUsuario:

    def __init__(self):
        self.usuarios = self.cargar_usuarios()

    def cargar_usuarios(self):
        try:
            with open(RUTA_JSON, 'r', encoding='utf-8') as archivo:
                datos = json.load(archivo)
                return [Usuario.from_dict(u) for u in datos]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def guardar_usuarios(self):
        with open(RUTA_JSON, 'w', encoding='utf-8') as archivo:
            json.dump(
                [u.to_dict() for u in self.usuarios],
                archivo,
                indent=4,
                ensure_ascii=False
            )

    def agregar_usuario(self, usuario: Usuario):
        if self.usuarios:
            usuario.id = self.usuarios[-1].id + 1
        else:
            usuario.id = 1

        self.usuarios.append(usuario)
        self.guardar_usuarios()

    def listar_usuarios(self):
        if not self.usuarios:
            print("No hay usuarios registrados.")
            return

        for u in self.usuarios:
            print("-" * 30)
            print(f"ID: {u.id}")
            print(f"Nombre: {u.nombre}")
            print(f"Edad: {u.edad}")
            print(f"Email: {u.email}")
            print("-" * 30)

    def eliminar_usuario(self, id_usuario):
        self.usuarios = [u for u in self.usuarios if u.id != id_usuario]
        self.guardar_usuarios()
