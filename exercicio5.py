"""
Altere o programa anterior permitindo ao usuário informar as populações
 e as taxas de crescimento iniciais. Valide a entrada e permita repetir a operação.
"""

popa = float(input('Digite a população A: '))
taxaa = float(input('Digite a taxa de A: '))
taxaa = taxaa / 100
popb = float(input('Digite a população B: '))
taxab = float(input('Digite a taxa de B: '))
taxab = taxab / 100
ano = 0

while popa <= popb:
    popa += popa * taxaa
    popb += popb * taxab
    ano += 1 

    print(f'Ano {ano} : Pop a = {int(popa)}   , Pop b = {int(popb)}')
    print(f'A população A ultrapossou ou igulou B em {ano}')


