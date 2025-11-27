#Importamos math la libreria para operaciones avanzadas
import math

#Funcion para sumar 2 numeros
def sum(a,b):
    return a+b
#Funcion pra restar 2 numeros
def resta(a,b):
    return a - b
#funcion para multiplicar 2 numeros
def multiplicacion(a,b):
    return a * b
#funcion para dividir 2 numeros
def division(a,b):
    return a / b
#Funcion para elevar la potencia de 1 numero
def potencia(a,b):
    return a**b
#Funcion para calcular la raiz cuadrada de un numero
def raiz(a):
    raiz = math.sqrt(a) #Calculamos la raiz cuadrada
    raiz_formateada = math.floor(raiz) #Formateamos el resultado para que no muestre decimales
    return raiz_formateada 