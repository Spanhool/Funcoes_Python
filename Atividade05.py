def vendas():
    total_vendas = input('Digite o total de vendas do mês: ')
    total_vendas = total_vendas.split()

    numeros_validos = []

    for venda in total_vendas:
        numeros_validos.append(int(venda))
    
    soma_vendas = sum(numeros_validos)
    print(f'O total de vendas do mês é: {soma_vendas}')

def main():
    vendas()

if __name__ == "__main__":
    main()