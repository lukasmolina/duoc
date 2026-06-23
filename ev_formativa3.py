while True:
    pikachu = 1
    otaku = 1
    pulpo = 1
    anguila = 1
    while True:
        print("\n***** MENU SUSHI *****")
        print("1. Pikachu Roll $4500")
        print("2. Otaku Roll $5000")
        print("3. Pulpo Venenoso Roll $5200")
        print("4. Anguila Eléctrica Roll $4800")
        print("5. Terminar pedido")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            pikachu += 1
        elif opcion == "2":
            otaku += 1
        elif opcion == "3":
            pulpo += 1
        elif opcion == "4":
            anguila += 1
        elif opcion == "5":
            break
        else:
            print("Opción inválida")
    subtotal = (pikachu * 4500) + (otaku * 5000) + (pulpo * 5200) + (anguila * 4800)
 
    descuento = 0
    tiene_codigo = input("¿Posee código de descuento? (S/N): ")
    if tiene_codigo == "S":
        while True:
            codigo = input("Ingrese código (X para salir): ")

            if codigo == "soyotaku":
                descuento = subtotal * 0.10
                print("¡Código aplicado!")
                break
            elif codigo == "x":
                break
            else:
                print("Código no válido")

    total = subtotal - descuento
    total_productos = pikachu + otaku + pulpo + anguila

    print("\n******************************")
    print("TOTAL PRODUCTOS:", total_productos)
    print("******************************")
    print("Pikachu Roll:", pikachu)
    print("Otaku Roll:", otaku)
    print("Pulpo Venenoso Roll:", pulpo)
    print("Anguila Eléctrica Roll:", anguila)
    print("******************************")
    print("Subtotal por pagar: $", subtotal)
    print("Descuento por código: $", int(descuento))
    print("TOTAL: $", int(total))

    continuar = input("¿Desea realizar otro pedido? (S/N): ")
    if continuar != "S":
        print("Programa finalizado")
        break
