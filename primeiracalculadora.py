print("=== Calculadora do Pedro Caua ===")

while True:
    print("\nEscolha a operação que voce quer:")
    print("1 - Adiçao (+)")
    print("2 - Subtraçao (-)")
    print("3 - Multiplicaçao (*)")
    print("4 - Divisao (/)")

    opcao = input("Digite sua escolha: ")

    if opcao in ["1", "2", "3", "4"]:
        n1 = float(input("Digite o primeiro numero: "))
        n2 = float(input("Digite o segundo nmero: "))

        if opcao == "1":
            print(f"Resultado: {n1} + {n2} = {n1 + n2}")
        elif opcao == "2":
            print(f"Resultado: {n1} - {n2} = {n1 - n2}")
        elif opcao == "3":
            print(f"Resultado: {n1} * {n2} = {n1 * n2}")
        elif opcao == "4":
            if n2 != 0:
                print(f"Resultado: {n1} / {n2} = {n1 / n2}")
            else:
                print("Divisoes por 0 nao sao permitidas")
    else:
        print("opçao invalida, meu chegado. tente novamente.")