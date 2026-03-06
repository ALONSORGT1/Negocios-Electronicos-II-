# Método Push
# Inventario inicial
inventario = 10
# Pronóstico de demanda para 5 días
pronostico = [25, 30, 20, 35, 25] 
demanda_real = [30, 25, 40, 30, 20]  # Cambié el nombre a demanda_real
# Producción planeada (Push) según pronóstico
produccion = pronostico.copy()
print("Día | Pronóstico | Producción | Demanda | Inventario final")
print("--------------------------------------------------------")
for dia in range(5):
    # Se produce antes de que llegue la demanda (Push)
    inventario += produccion[dia]
    
    # Demanda real del día
    demanda_dia = demanda_real[dia]
    
    # Se atiende la demanda
    if inventario >= demanda_dia:
        inventario -= demanda_dia
        demanda_atendida = demanda_dia
    else:
        # si no alcanza, se atiende lo que hay
        demanda_atendida = inventario
        inventario = 0
    
    # Mostrar resultados del día
    print(dia+1, "   |", pronostico[dia], "        |", produccion[dia], 
          "        |", demanda_atendida, "     |", inventario)