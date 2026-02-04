class Usuario:
    def __init__(self, id, nombre, edad, fecha_nacimiento, email, contraseña):
        self.id = id
        self.nombre = nombre
        self.edad = edad
        self.fecha_nacimiento = fecha_nacimiento
        self.email = email
        self.contraseña = contraseña

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "edad": self.edad,
            "fecha_nacimiento": self.fecha_nacimiento,
            "email": self.email,
            "contraseña": self.contraseña
        }

    @staticmethod
    def from_dict(data):
        return Usuario(
            data["id"],
            data["nombre"],
            data["edad"],
            data["fecha_nacimiento"],
            data["email"],
            data["contraseña"]
        )

    
