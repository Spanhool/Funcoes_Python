telefones = ["11987654321", "21912345678", "31987654321", "11911223344"]

def converter_telefone_inteiro(telefones):
    numeros_convertidos = []

    for telefone in telefones:
        numeros_convertidos.append(int(telefone))

    return numeros_convertidos


def checagem_telefone(telefones):
    for telefone in telefones:
        if not isinstance(telefone, int):
            return False
    return True

def main():
    convertidos = converter_telefone_inteiro(telefones)
    print(convertidos)
    resultado = checagem_telefone(convertidos)
    print(resultado)

if __name__ == "__main__":
    main()