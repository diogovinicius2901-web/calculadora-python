from operacoes import somar, subtrair, multiplicar, dividir

historico = []


def mostrar_menu():
    print("\n==============================")
    print("      CALCULADORA PYTHON")
    print("==============================")
    print("1 - Adicao")
    print("2 - Subtracao")
    print("3 - Multiplicacao")
    print("4 - Divisao")
    print("5 - Historico")
    print("0 - Sair")


def ler_numero(mensagem):
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            return float(texto)
        except ValueError:
            print("Valor invalido. Digite somente numeros (ex.: 10 ou 2.5).")


def executar():
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "0":
            print("Encerrando a calculadora. Ate mais!")
            break

        if opcao == "5":
            if historico:
                print("\nHistorico de calculos:")
                for item in historico:
                    print(item)
            else:
                print("Nenhum calculo realizado ainda.")
            continue

        if opcao not in ("1", "2", "3", "4"):
            print("Opcao invalida. Tente novamente.")
            continue

        a = ler_numero("Primeiro numero: ")
        b = ler_numero("Segundo numero: ")

        if opcao == "1":
            resultado = somar(a, b)
            simbolo = "+"
        elif opcao == "2":
            resultado = subtrair(a, b)
            simbolo = "-"
        elif opcao == "3":
            resultado = multiplicar(a, b)
            simbolo = "*"
        else:
            try:
                resultado = dividir(a, b)
                simbolo = "/"
            except ValueError as erro:
                print(erro)
                continue

        print(f"Resultado: {resultado}")
        historico.append(f"{a} {simbolo} {b} = {resultado}")


if __name__ == "__main__":
    executar()