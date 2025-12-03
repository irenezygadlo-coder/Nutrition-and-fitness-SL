# Nutrition and fitness SL
genero = input("Introduzca su género (hombre/mujer): ")

# Cálculo del IMC
peso= float(input ("Introduzca su peso en kg: "))
altura= float(input("Introduzca su altura en metros: "))
imc = (peso / (altura ** 2))
print ("Su imc es: (imc)",imc)
if imc < 18.5:
    print("Clasificación: Infrapeso")
elif 18.5 <= imc < 25:
    print("Clasificación: Peso normal")
    print ("- Continue con una alimentación equilibrada y trate de llevar una vida activa.")
elif 25 <= imc < 30:
    print("Clasificación: Sobrepeso")
    print ("- Realice un déficit calórico moderado y trate de llevar una vida activa.")
else:
    print("Clasificación: Obesidad")

if imc > 30:
    plan= input("¿Quiere un plan de ejercicios?:")
    if plan == ("si"):
        print ("- PLAN DE EJERCICIO -")
        print ("- Comience con cardio suave diario (caminar, bici estática)")
        print ("- Entrene fuerza 2 veces a la semana")
        print ("- Si hay limitaciones físicas: ejercicios en agua o sentado")
    else:
        print("Esa no es la actitud")
    dieta= input("¿Quiere un plan de dieta?:")
    if dieta == ("si"):
        print("- PLAN DE DIETA -")
        print ("- Siga un plan hipocalórico equilibrado")
        print ("- Controle sus porciones")
        print ("- Evite ultraprocesados")
    else:
        print("En ese caso, esperamos que le hayamos podido ayudar.")


if imc < 18.5:
    plan2= input("¿Quiere un plan de ejercicios?:")
    if plan2 == ("si"):
        print ("- PLAN DE EJERCICIO -")
        print("- El objetivo es ganar peso y masa muscular")
        print ("- Entrene fuerza 2-3 veces por semana ")
        print ("- Evite cardio intenso")
    if plan2 == ("no"):
            print("Esa no es la actitud")
    dieta2= input("¿Quiere un plan de dieta?:")
    if dieta2 ==("si"):
        print ("- PLAN DE DIETA -")
        print("- Aumente ingesta calórica")
        print ("- Coma 5-6 veces al día")
        print ("- Priorice proteínas y alimentos densos en nutrientes")
        print ("- Evite alimentos ultraprocesados")
    else:
        print("En ese caso, esperamos que le hayamos podido haber ayudado.")

