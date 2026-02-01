from user import Usuario

class GestorUsuario: 
    def __init__(self): 
        self.usuarios = [] 
         
    def agregar_usuario(self, usuario: Usuario): 
        self.usuarios.append(usuario) 
         
    def eliminar_usuario(self, usuario: Usuario): 
        self.usuarios.remove(usuario) 
         
    def listar_usuarios(self): 
        for usuario in self.usuarios: 
            usuario.ver_perfil()
        
            
