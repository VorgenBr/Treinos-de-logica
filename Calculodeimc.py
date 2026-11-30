def ler_numero(mensagem, maximo, tipo=float):
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            valor = tipo(texto)
        except ValueError:
            print("Entrada inválida. Digite um número.")
            continue

        if 0 < valor <= maximo:
            return valor
        print(f"Digite um valor maior que 0 e no máximo {maximo}.")


def classificar_imc(imc):
    if imc < 18.5:
        return "abaixo do peso"
    elif imc < 25:
        return "com peso normal"
    elif imc < 30:
        return "com sobrepeso"
    elif imc < 35:
        return "com obesidade grau 1"
    elif imc < 40:
        return "com obesidade grau 2"
    else:
        return "com obesidade grau 3. Procure um médico"


def main():
    nome = input("Digite seu nome: ").strip()
    idade = ler_numero("Digite sua idade: ", 120, int)
    altura = ler_numero("Digite sua altura em metros: ", 2.8)
    peso = ler_numero("Digite seu peso em kg: ", 500)

    imc = peso / altura ** 2

    print(f"\nNome: {nome}")
    print(f"Idade: {idade}")
    print(f"Altura: {altura:.2f} m")
    print(f"Peso: {peso:.1f} kg")
    print(f"IMC: {imc:.2f}")

    if 20 <= idade < 60:
        print(f"Você está {classificar_imc(imc)}.")
    else:
        print("Para sua idade, a classificação usa outros critérios. Consulte um profissional de saúde.")


if __name__ == "__main__":
    main()
