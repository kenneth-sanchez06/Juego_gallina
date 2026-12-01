# -*- coding: utf-8 -*-
class JuegoGallina:
    def __init__(self):
        self.orilla_izquierda = {"granjero","lobo","gallina","maiz"}
        self.orilla_derecha = set()
        
    def mostrar_estado(self, paso):
        print(f"Paso: {paso}")
        print(f"Origen: {sorted(list(self.orilla_izquierda))}")
        print(f"Destino: {sorted(list(self.orilla_derecha))}")
        
    def verificar_reglas(self):
        if "lobo" in self.orilla_izquierda and "gallina" in self.orilla_izquierda and "granjero" not in self.orilla_izquierda:
            return "¡Alerta! El lobo se comió a la gallina"
        if "gallina" in self.orilla_izquierda and "maiz" in self.orilla_izquierda and "granjero" not in self.orilla_izquierda:
            return "¡Alerta! La gallina se comió el maiz"
        
        if "lobo" in self.orilla_derecha and "gallina" in self.orilla_derecha and "granjero" not in self.orilla_derecha:
            return "¡Alerta! El lobo se comió a la gallina"
        if "gallina" in self.orilla_derecha and "maiz" in self.orilla_derecha and "granjero" not in self.orilla_derecha:
            return "¡Alerta! La gallina se comió el maiz"    
        return "Todo seguro"
    
    def mover(self,item,direccion):
        if direccion == "ida":
            if "granjero" in self.orilla_izquierda and (item == "solo" or item in self.orilla_izquierda):
                self.orilla_izquierda.remove("granjero")
                if item != "solo":
                    self.orilla_izquierda.remove(item)
                
                self.orilla_derecha.add("granjero")
                if item != "solo":
                    self.orilla_derecha.add(item)
                return True
        elif direccion == "vuelta":
            if "granjero" in self.orilla_derecha and (item == "solo" or item in self.orilla_derecha): 
                self.orilla_derecha.remove("granjero")
                if item != "solo":
                    self.orilla_derecha.remove(item)
                    
                self.orilla_izquierda.add("granjero")
                if item != "solo":
                    self.orilla_izquierda.add(item)
                return True
        return False
        

    
