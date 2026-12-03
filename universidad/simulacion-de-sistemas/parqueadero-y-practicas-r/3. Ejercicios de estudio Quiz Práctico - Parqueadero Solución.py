# -*- coding: utf-8 -*-
#Tienda con 6 puestos para estacionamiento de carros
from random import random
import math

#Función que retorna valores de una variable aleatoria exponencial
def llegaC():
    ale=random()
    return -6*math.log(1-ale)

#Función que halla el mínimo valor de un vector
#  * Recibe como parametro el vector que guarda la hora de
#    finalización de los carros que hacen uso del parqueadero.
#  * Retorna la posición del elemento mínimo.
def minimo(t):
    tamaño=len(t)#Tamaño del vector que recibe como parámetro
    min=t[0]#Auxiliar que guardará el elemento minimo
    indice=0#Variable entera que almacenará la posición del elemento mínimo
    #del vector
    for i in range(1,tamaño+1):
        if t[i-1]<=min:
            min=t[i-1]
            indice=i-1
    return indice

#Función principal 
def parqueo():
    
    #Declaración de variables
    tfin=0#Variable entera que almacena el tiempo de salida de un carro del
    #estacionamiento
    disponible=0#Contador de clientes que pueden tener un puesto para su carro
    espacioD=0#Acumulador de la cantidad de espacios disponibles cuando llega
    #un cliente
    ocupado=0#Variable que cuenta la cantidad de puestos que se ocupan cuando
    #van llegando los clientes
    hora=0#Variable que controla el reloj de la simulación
    clienteT=0#Variable que cuenta la cantidad de clientes que necesitan un
    #puesto en el parqueadero
    clienteP=0#Variable entera que cuenta los clientes que se pierden por no 
    #haber puesto disponible
    guardarT=[]# Vector que almacena los tiempos de finalización de los carros
    
    print(' {0}     {1}    {2}     {3}     {4}    {5}'.format(' N.C','TLL(min)',
          'Reloj(min)','Ocupados','Du.P(min)','T.Final(min)'))
 
    while hora<660:#11 horas
        tiempo=round(llegaC())
        clienteT=clienteT+1
        hora=hora+tiempo
		
        #Controlar cuando se va el carro del estacionamiento
        #próximos carros que salen del estacionamiento
        while len(guardarT)>0:
            i_minimo=minimo(guardarT)
            if hora>=guardarT[i_minimo]:#¿El carro se va?
                ocupado=ocupado-1
                guardarT.pop(i_minimo)
            else: break
        if ocupado<6:
            #Para imprimir una tabla
            print(repr(clienteT).rjust(5),repr(tiempo).rjust(9),
                  repr(hora).rjust(10),repr(ocupado).rjust(13), end='')
            
            disponible=disponible+1
            espacioD=6-ocupado+espacioD
            ocupado=ocupado+1
            ale=random()
            duracion=round(10+20*ale)
            tfin=hora+duracion
            #Para imprimir una tabla
            print(repr(duracion).rjust(13),repr(tfin).rjust(15))
            guardarT.append(tfin)
        else:
            clienteP=clienteP+1
            #Para imprimir una tabla
            print(repr(clienteT).rjust(5),repr(tiempo).rjust(9),
                  repr(hora).rjust(10),repr(ocupado).rjust(13))
    promedio=espacioD/disponible
    print("El porcentaje de clientes perdidos es:", round(100*clienteP/clienteT, 1),"%")
    print("La probabilidad de encontrar un espacio es:", round(disponible/clienteT, 2))
    print(promedio)
    print("El porcentaje promedio de espacios disponibles:", round(100*promedio/6, 1),"%")
parqueo()
            
        