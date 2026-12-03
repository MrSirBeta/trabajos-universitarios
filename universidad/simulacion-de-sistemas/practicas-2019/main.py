import random as rd
intentos = int(input('¿Cuántos juegos?'))
ganancias = []
utilidad = 0
positiva = 0 
negativa = 0
y = 0
for i in range(intentos):
  x = 0
  cara = 0
  sello = 0
  while x != 3:
    prob = rd.random() 
    if prob > 0.5:
      cara += 1
    else:
      sello += 1
    x = abs(cara - sello)
  ganancias += [[8-cara-sello,cara+sello]] #Utilidad y lanzamientos
for i in ganancias:
  utilidad += i[0]
  if i[0] > 0:
    positiva += 1
  else:
    negativa += 1
if utilidad > 0 or negativa/intentos < 0.3 :  #Probabilidad mayor a 70% o utilidad promedio positiva
  msj = 'se recomienda jugar'
else :
  msj = 'no se recomienda jugar'
print('Probabilidad de tener utilidad positiva: ', round((positiva/intentos)*100),'%')
print('Probabilidad de tener utilidad negativa: ', round((negativa/intentos)*100),'%')
for i in ganancias:
  y += i[1]
print('La utilidad total promedio de todos los juegos es :', utilidad/intentos , '\n',
'Por tanto',msj)