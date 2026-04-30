'''
Elaborar um programa em Python que receba o valor do salário-mínimo, o turno de trabalho (“M” para período Matutino, “V” para período vespertino ou “N” para período  Noturno) e o número de horas trabalhadas de um funcionário. Calcule e mostre: 
•	O coeficiente do salário é calculado de acordo com a tabela a seguir. Dados de entrada (M, V ou N) – Deve obrigatoriamente usar o match.
Turno de trabalho	Valor do coeficiente
M – Matutino	9% do salário-mínimo
V – Vespertino	12% do salário-mínimo
N - Noturno	8% do salário-mínimo
•	O valor do salário bruto é calculado multiplicando o número de horas trabalhadas pelo valor do coeficiente do salário.
•	O valor do imposto é 5% do salário bruto.
•	 O valor do salário líquido será o salário bruto menos impostos.
Obs: Não é necessário validar as entradas de dados.

'''
salario_minimo = float(input("Digite o valor do salário-mínimo: "))
turno = input("Digite o turno de trabalho (M, V ou N): ").strip().upper()
horas_trabalhadas = float(input("Digite o número de horas trabalhadas: "))  
match turno:
    case 'M':
        coeficiente = 0.09 * salario_minimo  
    case 'V':
        coeficiente = 0.12 * salario_minimo  
    case 'N':
        coeficiente = 0.08 * salario_minimo  
    case _:
        print("Turno de trabalho inválido.")
        exit()  # Encerra o programa

salario_bruto = horas_trabalhadas * coeficiente
imposto = 0.05 * salario_bruto  
salario_liquido = salario_bruto - imposto
print(f"Valor do coeficiente do salário: R$ {coeficiente:.2f}")
print(f"Valor do salário bruto: R$ {salario_bruto:.2f}")
print(f"Valor do imposto: R$ {imposto:.2f}")
print(f"Valor do salário líquido: R$ {salario_liquido:.2f}")
