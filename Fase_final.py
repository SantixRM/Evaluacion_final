# Nombre del estudiante: David Santiago Rubiano Moncada
# Grupo: 213022_1080
# Programa INGENIERÍA EN INTELIGENCIA ARTIFICIAL Y CIENCIA DE DATOS
# Código Fuente: autoría propia

limitehoras = 40

def calcular_horas(fila_empleado):
    nombre = fila_empleado[0]
    suma_horas = 0

    for i in range(1, 6):
        suma_horas = suma_horas + fila_empleado[i]
    if suma_horas > limitehoras:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"
    return nombre, suma_horas, clasificacion


print("--- REGISTRO DE EMPLEADOS Y HORAS ---\n") 

datos_equipo = [] 
dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]  

for i in range(4): 
    print("Registro del empleado #", i + 1)  
    empleado = input("Ingrese el nombre del empleado : ")
    fila_nueva = [empleado]
    
    for dia in dias:  
        horas = float(input("Ingrese las horas trabajadas el " + dia + ": "))
        fila_nueva.append(horas) 
    datos_equipo.append(fila_nueva)
    print()

print("--- CONSOLIDADO DE RECURSOS Y HORAS ---\n") 
for empleado in datos_equipo:
    nombre_recurso, total_semanal, jornada = calcular_horas(empleado)
    
    print("Trabajador :", nombre_recurso)
    print("Total horas semanales :", total_semanal)
    print("Clasificación :", jornada)
    print("-------------------------------------------")