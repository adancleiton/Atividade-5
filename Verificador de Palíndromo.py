def verificar_palindromo(texto):
    # Remove espaços e coloca em minúsculo
    texto_limpo = "".join(texto.split()).lower()
    
    # Inverte a string e compara
    if texto_limpo == texto_limpo[::-1]:
        return "Sim"
    else:
        return "Não"

# Exemplo de uso:
# print(verificar_palindromo("Arara")) # Retorna "Sim"