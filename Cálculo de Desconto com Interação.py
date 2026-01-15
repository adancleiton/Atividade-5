def calcular_preco_final():
    try:
        preco_original = float(input("Digite o preço do produto: "))
        porcentagem_desconto = float(input("Digite a porcentagem de desconto: "))

        valor_desconto = preco_original * (porcentagem_desconto / 100)
        preco_final = preco_original - valor_desconto

        # Arredondando para 2 casas decimais
        resultado = round(preco_final, 2)

        print(f"O valor do desconto é: R$ {valor_desconto:.2f}")
        print(f"O preço final com desconto é: R$ {resultado:.2f}")
    except ValueError:
        print("Por favor, insira valores numéricos válidos.")

# calcular_preco_final()