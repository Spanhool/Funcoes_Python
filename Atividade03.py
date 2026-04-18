def saudacao():
    horario = int(input('Digite a hora atual (0-23): '))

    if 0 <= horario < 12: 
        print('Bom dia!')
    elif 12 <= horario < 18:
        print('Boa Tarde!')
    else:
        print('Boa Noite!')

def main():
    saudacao()

if __name__ == "__main__":
    main()