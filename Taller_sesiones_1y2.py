# ejercicio 1

# a = [7,3,9,5,9]

# print(a[0])
# # Imprime el valor 7
# print(a[3])
# # Imprime el valor 5
# print(a[len(a)-1])
# # Imprime el último valor 9

# La longitud (lenght) del arreglo contiene 5 elementos, pero como cuenta desde el 0 entonces la
# posicion 5 no existe y generaria error de sintaxis. Se le resta 1 para que len quede en 4.

# ejercicio 2

# notas = [12, 8, 15, 19, 10, 14]
# notas_mayores = 0

# for i in notas:
#     if i >= 14:
#         notas_mayores = notas_mayores + 1
        
# print(f"Cantidad de notas >= 14: {notas_mayores}")

# ejercicio 3

# edades = [0, 0, 0, 0, 0]
# valores = [21, 18, 30, 25, 19]

# for i in range(len(edades)):
#     edades[i] = valores[i]
  
# print("Indice -> valor")
# for i in range(len(edades)):
#     print(f"  {i}    ->  {edades[i]}")
    
# # ejercicio 4

# nombres = ['Ana', 'Luis', 'Mar', 'Sofi']
# cambiar = 2

# nombres[cambiar] = 'Maria'

# print(f"{nombres[cambiar]} posicion: {cambiar}")
# print(f"Arreglo actualizado: {nombres}")

# # Ejercicio 5

# arr = [10, 20, 30, 40, None]
# inserta = 25
# posicion = 2

# print(f"Array inicial: {arr}")

# for i in range(len(arr) - 2, posicion - 1, -1):
#     arr[i + 1] = arr[i]
#     print(f"Moviendo {i} => {i+1}")
#     print(f"{arr}")
    
# arr[posicion] = inserta
# print(f"Array modificado: {arr}")

# ejercicio 6

# arr = [4, 6, 8, 10, 12]
# indice = 2

# print(f"Array original: {arr}")

# for i in range(indice, len(arr) -  1):
#     arr[i] = arr[i + 1]
#     print(f"Moviendo {arr[i]} (índice {i+1} -> {i})")
#     print(f"{arr}")
    
# arr[len(arr) -1] = None
# print(f"Array modificado: {arr}")

# ejercicio 7

# datos = [7, 2, 9, 4, 2]
# ocurrencia = 2
# localizado = False

# for i in range(len(datos)):
#     if datos[i] == ocurrencia:
#         print(f"Valor {ocurrencia} encontrado en el indice {i}")
#         localizado = True
#         break
    
# if not localizado:
#     print("No encontrado")

# Ejercicio 8

# a = [5, 1, 4, 2]
# print(f"Lista inicial: {a}")

# for i in range(len(a) - 1):
#     intercambio = False
    
#     for j in range(0, len(a) - 1 - i):
#         if a[j] > a[j + 1]:
#             a[j], a[j + 1] = a[j + 1], a[j]
#             intercambio = True
            
#     print(f"Traza tras Pasada {i + 1}: {a}")
    

#     if not intercambio:
#         break

# print(f"\nArreglo ordenado: {a}")

# Ejercicio 9

a = [9, 7, 8, 3]
print("inicial, a")

for i in range(1, len(a)):
    actual = a[i]
    j = i -1
    desplazamientos = 0
    while j >= 0 and a[j] > actual:
        a[j + 1] = a[j]
        j -= 1
        desplazamientos +=1
    a[j + 1] = actual

    print(f"i = {i}, actual={actual}, desplazamientos={desplazamientos}, arreglo={a}")

print("ordenado", a)