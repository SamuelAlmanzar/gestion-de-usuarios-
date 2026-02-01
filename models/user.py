# Clase de usuario 
class Usuario: 
    def __init__(self, nombre, edad, fecha_nacimiento, email, contraseña): 
        self.nombre = nombre 
        self.edad = edad 
        self.fecha_nacimiento = fecha_nacimiento 
        self.email = email 
        self.contraseña = contraseña
        
    def ver_perfil(self):
        print(f"Nombre: {self.nombre} \n Edad: {self.edad} \n Fecha de Nacimiento: {self.fecha_nacimiento} \n Email: {self.email} \n Contraseña: {self.contraseña} \n")
        
    def modificar_datos(self, cambios: dict): 
        for campo, valor in cambios.items(): 
            if hasattr(self, campo): 
                setattr(self, campo, valor)
        print("Datos actualizados correctamente.")
        
    
    
    
