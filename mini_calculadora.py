"""Mini calculadora (op simples)"""

def calcular(operador,num1,num2):
    if operador == "+":
        return num1 + num2
    elif operador == "-":
        return num1 - num2
    elif operador == "*":
        return num1 * num2
    elif operador == "/":
        if num2 == 0:
          raise ValueError("Error no se puede dividir por cero")
        return num1 / num2
    else:
        return ValueError(f"No ingreso opcion Valida {operador}")
    
def main():
    print("CALCULADORA DE PHYTON!")
    
    try:
       operador= print(input("Introduce un operador (+ - / *)")
       operadores_validos = ["+","-","/","*"]
       if operador is not in operadores_validos:
         print(f"{operador} No es un operador valido")       
         return
                       
       num1= float(input("Ingrese primer numero: "))
       num2= float(input("Ingrese segundo numero: "))
                       
                       
       resultado= calcular(operador, num1, num2)
       #round para redondear (3) a tres decimales
       print(f"el resultado es:{round(resultado,3)}"
             
    except ValueError as e:
       print(f"Error: {e}")
             
    print("Hasta la proxima")
             
if __name__== "__main__":
  main()
             
 #hace q el cod sea modular y evita errores            
             
             