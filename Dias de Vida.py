from datetime import date

def calcular_dias_de_vida():
    print("--- Calculadora de Dias de Vida ---")
    dia = int(input("Dia do nascimento: "))
    mes = int(input("Mês do nascimento: "))
    ano = int(input("Ano do nascimento: "))

    data_nascimento = date(ano, mes, dia)
    hoje = date.today()

    # A subtração de duas datas retorna um objeto 'timedelta'
    diferenca = hoje - data_nascimento
    
    print(f"Você está vivo há {diferenca.days} dias!")

# calcular_dias_de_vida()