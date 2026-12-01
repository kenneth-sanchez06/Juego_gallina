# -*- coding: utf-8 -*-
from Reglas import JuegoGallina
#Inicia el juego
juego = JuegoGallina()
juego.mostrar_estado(0)

#Plan de movimientos
plan_experto = [
    ("gallina","ida"),
    ("solo","vuelta"),
    ("lobo","ida"),
    ("gallina","vuelta"),
    ("maiz","ida"),
    ("solo","vuelta"),
    ("gallina","ida")    
    ]

exito_total = True
#Evalua las reglas
for i, (item, direccion) in enumerate(plan_experto,1):
    exito = juego.mover(item, direccion)
    if not exito:
        print("Movimiento invalido")
        exito_total = False
        break
    alerta = juego.verificar_reglas()
    if alerta != "Todo seguro":
        print(f"Reglas rotas {alerta}")
        exito_total = False
        break
    juego.mostrar_estado(i)
    print(f"Evaluacion: {alerta}")

if exito_total:
    print("Felicidades, ya lograste pasar a todos")
    