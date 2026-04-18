def numeros_pares():
    numeros = []

    numeros_digitados = input("Digite os números separados por espaço: ")
    numeros_str = numeros_digitados.split(' ')
    for num_str in numeros_str:
        try:
            num = int(num_str)
            numeros.append(num)
        except ValueError:
            print(f"'{num_str}' não é um número válido e será ignorado.")
        
    print(f'Numeros pares: {[num for num in numeros if num % 2 == 0]}')