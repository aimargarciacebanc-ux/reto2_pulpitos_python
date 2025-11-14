informacion = {} #informacion del curriculum
validador = True

while validador:
    print("")
    print("====== MENU OPCIONES ======")
    print("1 - Crear currículum")
    print("2 - Anonimizador de CVs")
    print("3 - Validador de CV")
    print("4 - Test de habilidades básicas")
    print("5 - Calculadora salarial")
    print("6 - Salir")
    print("")

    opcion = input("Elige una opción (1-6): ")

    # Programa Aimar
    if opcion == "1":
        print("=== CREADOR CURRÍCULUM ===")
        informacion["nombre"] = input("Nombre: ")
        informacion["apellidos"] = input("Apellidos: ")
        informacion["profesion"] = input("Profesión o título: ")
        informacion["email"] = input("Correo electrónico: ")
        informacion["telefono"] = input("Teléfono: ")
        informacion["sobre_ti"] = input("Sobre ti (breve descripción): ")

        print("")
        print("=== TU CURRÍCULUM ===")
        print(f"Nombre: {informacion["nombre"]}")
        print(f"apellidos: {informacion["apellidos"]}")
        print(f"profesion: {informacion["profesion"]}")
        print(f"email: {informacion["email"]}")
        print(f"telefono: {informacion["telefono"]}")
        print(f"sobre_ti: {informacion["sobre_ti"]}")
        print("")
    # Fin Programa Aimar
    
    # Programa Aaron
    elif opcion == "2":
        if informacion:
            print("=== ANONIMIZADOR ===")
            informacion["nombre"] = "[ANONIMIZADO]"
            informacion["apellidos"] = "[ANONIMIZADO]"
            informacion["email"] = "[ANONIMIZADO]"
            informacion["telefono"] = "[ANONIMIZADO]"
            print("Datos personales eliminados.")

            print()
            print("=== TU CURRÍCULUM ===")
            print(f"Nombre: {informacion["nombre"]}")
            print(f"apellidos: {informacion["apellidos"]}")
            print(f"profesion: {informacion["profesion"]}")
            print(f"email: {informacion["email"]}")
            print(f"telefono: {informacion["telefono"]}")
            print(f"sobre_ti: {informacion["sobre_ti"]}")
            print()
    

        else:
            print()
            print("No hay currículum creado para anonimizar. Usa la opción 1 primero.")
            print()
    # Fin Programa Aaron
    
    # Programa Jon
    elif opcion == "3":
        print(" ")
        if informacion:
            if informacion["nombre"].strip() == "":
                print("El campo 'nombre' está incompleto")
            if informacion["apellidos"].strip() == "":
                print("El campo 'apellidos' está incompleto")
            if informacion["profesion"].strip() == "":
                print("El campo 'profesión' está incompleto")
            if informacion["email"].strip() == "":
                print("El campo 'email' está incompleto")
            if informacion["telefono"].strip() == "":
                print("El campo 'teléfono' está incompleto")
            if informacion["sobre_ti"].strip() == "":
                print("El campo 'sobre ti' está incompleto")
        else:
            print("No hay CV creado para validar. Usa la opción 1 primero.")
        print("curriculum validado")
    
    # Fin Programa Jon
    
    # Programa Ibai
    elif opcion == "4":
        print("=== TEST DE HABILIDADES BÁSICAS ===")
        puntaje = 0

        respuesta = input(
            "Dime tu sector en el que trabajas o quieres trabajar:"
            "Informatica, Electricista, Mecanica o Hosteleria: "
        ).strip().lower()

        if respuesta == "informatica":
            respuesta1 = input(
                "¿Qué es un algoritmo?"+ "\n"
                "a) Una receta de cocina "+ "\n"
                "b) Un conjunto de instrucciones para resolver un problema "+ "\n"
                "c) Un tipo de computadora "+ "\n"
                "Respuesta: "+ "\n"
            ).lower()
            if respuesta1 == "b":
                puntaje += 1

            respuesta2 = input(
                "¿Qué lenguaje se utiliza para crear páginas web? "+ "\n"
                "a) HTML "+ "\n"
                "b) Python "+ "\n"
                "c) C++ "+ "\n"
                "Respuesta: "+ "\n"
            ).lower()
            if respuesta2 == "a":
                puntaje += 1

            respuesta3 = input(
                "¿Qué es un sistema operativo? "+ "\n"
                "a) Un programa que gestiona los recursos del hardware "+ "\n"
                "b) Un tipo de software antivirus "+ "\n"
                "c) Un lenguaje de programación "+ "\n"
                "Respuesta: "+ "\n"
            ).lower()
            if respuesta3 == "a":
                puntaje += 1

        elif respuesta == "electricista":
            respuesta1 = input(
                "¿Qué es la corriente eléctrica? "+ "\n"
                "a) El flujo de electrones a través de un conductor "+ "\n"
                "b) La resistencia de un material "+ "\n"
                "c) La capacidad de un material para almacenar carga "+ "\n"
                "Respuesta: "+ "\n"
            ).lower()
            if respuesta1 == "a":
                puntaje += 1

            respuesta2 = input(
                "¿Qué herramienta se utiliza para medir el voltaje? "+ "\n"
                "a) Multímetro "+ "\n"
                "b) Amperímetro "+ "\n"
                "c) Osciloscopio "+ "\n"
                "Respuesta: "+ "\n"
            ).lower()
            if respuesta2 == "a":
                puntaje += 1

            respuesta3 = input(
                "¿Qué es un circuito eléctrico? "+ "\n"
                "a) Un camino cerrado por el que fluye la corriente eléctrica "+ "\n"
                "b) Un tipo de batería "+ "\n"
                "c) Un dispositivo de protección eléctrica "+ "\n"
                "Respuesta: "+ "\n"
            ).lower()
            if respuesta3 == "a":
                puntaje += 1

        elif respuesta == "mecanica":
            respuesta1 = input(
                "¿Qué es la ley de Newton? "+ "\n"
                "a) Una teoría sobre la gravedad "+ "\n"
                "b) Un conjunto de principios que describen el movimiento de los objetos "+ "\n"
                "c) Una fórmula para calcular la velocidad "+ "\n"
                "Respuesta: "+ "\n"
            ).lower()
            if respuesta1 == "b":
                puntaje += 1

            respuesta2 = input(
                "¿Qué herramienta se utiliza para medir la presión de los neumáticos? "+ "\n"
                "a) Manómetro "+ "\n"
                "b) Calibrador "+ "\n"
                "c) Micrómetro "+ "\n"
                "Respuesta: "+ "\n"
            ).lower()
            if respuesta2 == "a":
                puntaje += 1

            respuesta3 = input(
                "¿Qué es un motor de combustión interna? "+ "\n"
                "a) Un motor que funciona con electricidad "+ "\n"
                "b) Un motor que quema combustible para generar energía "+ "\n"
                "c) Un tipo de motor hidráulico "+ "\n"
                "Respuesta: "+ "\n"
            ).lower()
            if respuesta3 == "b":
                puntaje += 1

        elif respuesta == "hosteleria":
            respuesta1 = input(
                "¿Qué es la mise en place? "+ "\n"
                "a) La preparación y organización de los ingredientes y utensilios antes de cocinar "+ "\n"
                "b) Un tipo de plato típico "+ "\n"
                "c) Una técnica de cocción "+ "\n"
                "Respuesta: "+ "\n"
            ).lower()
            if respuesta1 == "a":
                puntaje += 1

            respuesta2 = input(
                "¿Cuál es la temperatura ideal para almacenar alimentos perecederos? "+ "\n"
                "a) Entre 0°C y 4°C "+ "\n"
                "b) Entre 10°C y 15°C "+ "\n"
                "c) Entre 20°C y 25°C "+ "\n"
                "Respuesta: "+ "\n"
            ).lower()
            if respuesta2 == "a":
                puntaje += 1

            respuesta3 = input(
                "¿Qué es el maridaje? "+ "\n"
                "a) La combinación armoniosa entre alimentos y bebidas "+ "\n"
                "b) Un tipo de postre "+ "\n"
                "c) Una técnica de presentación de platos "+ "\n"
                "Respuesta: "+ "\n"
            ).lower()
            if respuesta3 == "a":
                puntaje += 1

        else:
            print("Sector no reconocido. Por favor, elige entre Informatica, Electricista, Mecanica o Hosteleria.")
            puntaje = None

        if puntaje is not None:
            print(f"Tu puntaje total es: {puntaje} de 3")
            if puntaje == 3:
                print("Has aprobado")
            else:
                print("Has suspendido")
        # Fin Programa Ibai

        # Programa Hugo
    elif opcion == "5":
        print("=== CALCULADORA SALARIAL ===")
        especialidad = input("Introduce tu especialidad: ")
        salario_hora = float(input("Salario por hora ($): "))
        horas_dia = float(input("Horas trabajadas por día: "))
        dias_semana = int(input("Días trabajados por semana: "))

        semanal = salario_hora * horas_dia * dias_semana
        mensual = semanal * 4
        anual = mensual * 12

        print(f"Especialidad: {especialidad}")
        print(f"Salario semanal: ${semanal:.2f}")
        print(f"Salario mensual: ${mensual:.2f}")
        print(f"Salario anual: ${anual:.2f}")

        # Fin Programa Hugo

    elif opcion == "6":
        print("Saliendo del programa...")
        validador = False

    else:
        print("Opción no válida. Por favor, elige un número del 1 al 6.")
