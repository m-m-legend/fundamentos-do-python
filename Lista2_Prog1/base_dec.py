def validar_numero(numero, base):
    # Verifica se todos os dígitos do número são válidos para a base fornecida
    for digito in numero:
        if int(digito) >= base:
            return False
    return True

def converter_para_decimal(numero, base):
    # Converte o número de uma base para decimal
    decimal = 0
    potencia = len(numero) - 1
    for digito in numero:
        decimal += int(digito) * (base ** potencia)
        potencia -= 1
    return decimal

def main():
    # Ler o número e a base do usuário
    numero = input("Digite o número a ser convertido: ")
    base = int(input("Digite a base do número (2 a 9): "))
    
    # Validar a base
    if base < 2 or base > 9:
        print("A base deve ser entre 2 e 9.")
        return
    
    # Validar o número de acordo com a base
    if not validar_numero(numero, base):
        print(f"O número {numero} não é válido para a base {base}.")
        return
    
    # Converter o número para decimal
    resultado_decimal = converter_para_decimal(numero, base)
    
    # Imprimir o resultado
    print(f"O número {numero} na base {base} corresponde a {resultado_decimal} na base decimal.")

if __name__ == "__main__":
    main()
