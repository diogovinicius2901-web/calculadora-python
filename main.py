from operacoes import somar, subtrair, multiplicar, dividir
 
 
def mostrar_menu():
    print("\n==============================")
    print("      CALCULADORA PYTHON")
    print("==============================")
    print("1 - Adicao")
    print("2 - Subtracao")
    print("3 - Multiplicacao")
    print("4 - Divisao")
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
 
        if opcao not in ("1", "2", "3", "4"):
            print("Opcao invalida. Escolha 0, 1, 2, 3 ou 4.")
            continue
 
        try:
            a = float(input("Primeiro numero: "))
            b = float(input("Segundo numero: "))
        except ValueError:
            print("Digite somente valores numericos.")
            continue
 
        if opcao == "1":
            resultado = somar(a, b)
        elif opcao == "2":
            resultado = subtrair(a, b)
        elif opcao == "3":
            resultado = multiplicar(a, b)
        else:
            try:
                resultado = dividir(a, b)
            except ValueError as erro:
                print(erro)
                continue
 
        print(f"Resultado: {resultado}")

 
if __name__ == "__main__":
    executar()









