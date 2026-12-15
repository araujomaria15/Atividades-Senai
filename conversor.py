# Função que converte temperatura de graus Celsius para Fahrenheit
def celsius_para_fahrenheit(C):
    return (C * 1.8) + 32

# Função que converte distância de quilômetros para milhas
def km_para_milhas(KM):
    return KM * 0.6

# Função que converte massa de quilogramas para libras
def kg_para_libras(KG):
    return KG * 2.2

# Menu interativo principal com loop while
while True:
    print("\n--- CONVERSOR DE UNIDADES ---")
    print("1 - Celsius para Fahrenheit")
    print("2 - Quilômetros para Milhas")
    print("3 - Quilogramas para Libras")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        c = float(input("Digite a temperatura em Celsius: "))
        resultado = celsius_para_fahrenheit(c)
        print(f"{c}°C equivale a {resultado:.2f}°F")

    elif opcao == "2":
        km = float(input("Digite a distância em quilômetros: "))
        resultado = km_para_milhas(km)
        print(f"{km} km equivale a {resultado:.2f} milhas")

    elif opcao == "3":
        kg = float(input("Digite o peso em quilogramas: "))
        resultado = kg_para_libras(kg)
        print(f"{kg} kg equivale a {resultado:.2f} libras")

    elif opcao == "0":
        print("Encerrando o programa...")
        break

    else:
        print("Opção inválida. Tente novamente.")
