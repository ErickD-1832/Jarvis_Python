import json
import os

class Jarvis:
    def __init__(self, data_folder="Data"):
        self.data_folder = data_folder
        self.base_conocimiento = []
        self.cargar_todos_los_json()

    def cargar_todos_los_json(self):
        for archivo in os.listdir(self.data_folder):
            if archivo.endswith(".json"):
                ruta = os.path.join(self.data_folder, archivo)
                with open(ruta, "r", encoding="utf-8-sig") as f:  
                    datos = json.load(f)
                    self.base_conocimiento.extend(datos)

    def responder(self, mensaje_usuario):
        mensaje_usuario = mensaje_usuario.lower().strip()
        for item in self.base_conocimiento:
            if item["pregunta"] == mensaje_usuario:
                return item["respuesta"]
        return "No entendí eso, ¿puedes repetirlo?"
