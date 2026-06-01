personas = []
def agua_recomendada(peso, actividad): # El agua recomendada se calcula en ml
    if actividad == 1:
        agua = peso * 35 * 0.9
    elif actividad == 2:
        agua = peso * 35
    elif actividad == 3:
        agua = peso * 35 * 1.1
    else:
        return ("Nivel de actividad no válido.")
    return agua
def estado_hidratacion(agua, agua_beber):
    try:
        agua_porcentaje = (agua / agua_beber) * 100
    except ZeroDivisionError:
        return "El agua recomendada no puede ser cero."
    except TypeError:
        return "Los valores de agua y agua recomendada deben ser numéricos."
    if agua > agua_beber:
        return "Bebiste suficiente por " + str(agua_porcentaje) + "%, sigue así"
    elif agua_porcentaje == 100:
        return "Bebiste exactamente lo recomendado, sigue así"
    else:
        porcentaje_falta = 100 - agua_porcentaje
        return "Bebiste un " + str(agua_porcentaje) + "%, necesitas beber un " + str(porcentaje_falta) + "% más para llegar al objetivo. Debes beber " + str(agua_beber - agua) + "ml más para llegar al objetivo"

while True:
    try:
        nombre = input("Ingrese el nombre de la persona: ")
        peso= float(input("Ingrese su peso en kilogramos: "))
        actividad= int(input("Ingrese su nivel de actividad: 1= bajo; 2= medio; 3= alto: "))
        agua= float(input("Ingrese cuanto bebió hoy en ml: "))
        agua_beber= agua_recomendada(peso, actividad)
    except ValueError as e:
        print("Ingrese valores numéricos válidos.")
        print("Error:", e)
        continue
    print("El agua recomendada es:", agua_beber)
    print(estado_hidratacion(agua, agua_beber))
    persona = {
        "nombre": nombre,
        "peso": peso,
        "actividad": actividad,
        "agua": agua,
        "agua_beber": agua_beber,
        "estado_hidratacion": estado_hidratacion(agua, agua_beber)
    }
    personas.append(persona)
    visualizar_personas= input("¿Desea visualizar la lista de personas ingresadas? (0=no, 1=sí): ")
    if visualizar_personas == '1':
        for r in personas: # Pongo r porque es mi letra favorita ajask
            print(r)
    continuar= input("¿Desea ingresar a otra persona? (0=frenar, 1=continuar): ")
    if continuar == '0':
        for r in personas: # Pongo r porque es mi letra favorita ajask y hasta le añado jujujuju
            print(r)
        break
