#Importamos las funciones del archivo de operacines
from operaciones import sum, resta, multiplicacion, division
#Funcion para mostrar el menu
def menu():
    print("***************************"
            "\nCalculadora simple:\n" \
            "1. Sumar\n" \
            "2. Restar\n" \
            "3. Multiplicar\n" \
            "4. Dividir\n" \
            "5. Salir\n" \
          "***************************")
#Funcion para cargar 2 numeros
def ingresar_2_numeros():
    a = int(input("Ingrese el primero numero: "))
    b = int(input("Ingrese el segundo numero: "))
    return a, b
#Bucle para correr el menu
def main():
    while True:
        menu() #Mostrar el menu
        op = input("Seleccione una opcion: ") #Pedimos 2 numeros
        if op == '5': 
            print("Saliendo...")
            break #Salir del bucle
        if op == '1':
            a, b = ingresar_2_numeros()
            print("Resultado de la suma:",sum(a,b)) #Resultado de la suma
        elif op == '2':
            a, b = ingresar_2_numeros()
            print("Resultado de la resta:",resta(a,b)) #Resultado de la resta
        elif op == '3':
            a, b = ingresar_2_numeros()
            print("Resultado de la multiplicacion:",multiplicacion(a,b)) #Resultado de la multiplicacion
        elif op == '4':
            a, b = ingresar_2_numeros()
            print("Resultado de la division:",division(a,b)) #Resultado de la division
        else:
            print("Opcion no valida, intente de nuevo.") #Default por si no esta dentro de las opciones

#Condicional para que se ejecute el main solo si es el archivo principal
if __name__ == "__main__":
    main()
