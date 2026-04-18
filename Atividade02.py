def contador_caracteres():
    texto = input('Digite a palavra que você deseja contar os caracteres: ')
    contagem = len(texto)
    print(f'A palavra "{texto}" tem {contagem} caracteres.')

def main():
    contador_caracteres()

if __name__ == "__main__":
    main()