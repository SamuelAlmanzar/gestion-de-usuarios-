import json 
from config import RUTA_JSON

def agregar_datos_json(nuevo_datos, nombre_archivo=RUTA_JSON): 
    try: 
        with open(nombre_archivo, 'r', encoding='utf-8') as file:
            data = json.load(file)
            
            if not isinstance(data, list): 
                data = [data]
    
    except(FileNotFoundError, json.JSONDecodeError): 
        data = []
        
    #Buscar la forma de agregar los datos desde otro archivo
    data.append(nuevo_datos)
    
    with open(nombre_archivo, 'w', encodig='utf-8') as file: 
        json.dump(data, file, indent=4, ensure_asccii=False)
    