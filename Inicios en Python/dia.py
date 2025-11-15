# Escribe un programa q dada una hora(expresada en horas, minutos y segundos)
# muestre por pantalla el total de segs transcurridos desde la ultima medianoche 
# y los q quedan para la siguiente medianoche

horas = int(input('Horas: '))
minutos = int(input('Minutos: '))
segundos = int(input('Segundos: '))

tiempoTranscurrido = (horas * 3600 + minutos * 60 + segundos) # En segundos
tiempoRestante = (24*60*60) - tiempoTranscurrido

print("Tiempo restante para la medianoche:", tiempoRestante, "segundos")
print("Segundos transcurridos desde la ultima medianoche:", tiempoTranscurrido, "segundos")