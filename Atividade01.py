def calcular_idade():
    nascimento = int(input('Digite o seu ano de nascimento: '))
    ano_atual = 2026
    idade = ano_atual - nascimento
    print(f'Você tem {idade} anos.')

def main():
    calcular_idade()

if __name__ == "__main__":
    main()