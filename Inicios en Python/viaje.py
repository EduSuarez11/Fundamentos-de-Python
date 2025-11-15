# Una industria mantiene una flota de camiones para repartir productos. 
# en cada viaje, el conductor anota la distancia recorrida en km, los litros de gasoil utilizados, 
# el coste de gasoil y los demas costes de mantenimiento del camion, como parte del proceso de constabilidad, 
# el contador necesita calcular, para cada camion, y para cada viaje, los km recorridos por litro, el coste total del viaje 
# y el coste por km. Con 12 km recorridos, 3 litros utilizados, coste de mantenimiento de 20 euros y el precio de la gasolina de 2,5  diseña un programa sencillo que lleve a cabo estos calculos para un camion en un viaje.


distancia = float(input('Introduce la distancia que ha recorrido (km): '))
litros = float(input('Introduce los litros de gasolina utilizados: '))
precioGasolina = float(input('Introduce el precio de la gasolina: '))
costeMantenimiento = float(input('Introduce el coste del mantenimiento: '))


kilometroPorLitro = (distancia / litros)
costeTotal = (precioGasolina * litros) + costeMantenimiento
costePorKilometro = costeTotal / distancia

print("******** RESULTADO FINAL ********")
print("Km/L:", kilometroPorLitro)
print ("Coste total del viaje:", costeTotal)
print('Coste/Km:', costePorKilometro)
