


def celsius_para_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def media(temperaturas):
    return sum(temperaturas) / len(temperaturas)

def temperaturas_acima_da_media(temperaturas, media):
    return [temp for temp in temperaturas if temp > media]

def main():
    temperaturas_celsius = []
    
    print("Digite 50 valores de temperaturas em graus Celsius:")
    for _ in range(50):
        while True:
            try:
                temp = float(input())
                temperaturas_celsius.append(temp)
                break
            except ValueError:
                print("Por favor, insira um número válido.")
    
    temperaturas_fahrenheit = [celsius_para_fahrenheit(temp) for temp in temperaturas_celsius]
    
    media_celsius = media(temperaturas_celsius)
    media_fahrenheit = media(temperaturas_fahrenheit)
    
    temperaturas_acima_media_fahrenheit = temperaturas_acima_da_media(temperaturas_fahrenheit, media_fahrenheit)
    
    print(f"Média das temperaturas em Celsius: {media_celsius:.2f}°C")
    print(f"Média das temperaturas em Fahrenheit: {media_fahrenheit:.2f}°F")
    print(f"Quantidade de temperaturas acima da média em Fahrenheit: {len(temperaturas_acima_media_fahrenheit)}")

if __name__ == "__main__":
    main()
