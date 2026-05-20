galones =0.0
kilometros_recorridos =0.0
octanaje = 0

total_galones_acumulados = 0.0
total_kilometros_acumulados =0.0
numero_tanqueos_validos = 0
mejor_rendimiento_individual = 0.0
tanqueos_con_octanaje_alto = 0




galones = float(input())

while galones > 0:
    kilometros_recorridos = float(input())
    octanaje = int(input())

    while not (octanaje >= 81 and octanaje <=98):
        print("octanaje invalido")
        octanaje= int(input())

    rendimiento= kilometros_recorridos / galones

    total_galones_acumulados = total_galones_acumulados + galones
    total_kilometros_acumulados =total_kilometros_acumulados + kilometros_recorridos
    numero_tanqueos_validos = numero_tanqueos_validos + 1

    if numero_tanqueos_validos == 1 or rendimiento > mejor_rendimiento_individual:
        mejor_rendimiento_individual = rendimiento

    if octanaje >= 90 :
        tanqueos_con_octanaje_alto = tanqueos_con_octanaje_alto + 1

    galones = float(input())

if numero_tanqueos_validos == 0 :
    print("no data provied.")
else :
    promedio_general = total_kilometros_acumulados / total_galones_acumulados

    porcentaje_octanaje_extra = (tanqueos_con_octanaje_alto * 100.0)/ numero_tanqueos_validos

    print (f"AVG:{promedio_general:.2f}")
    print (f"BEST :{mejor_rendimiento_individual :2f}")
    print (f"EXTRA :{porcentaje_octanaje_extra:.2f}%")