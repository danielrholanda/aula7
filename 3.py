fruta = ['maça','banana','laranja', 'pitaya', 'mamao']
print(fruta)

print(f'todas as frutas ==> {fruta[2]}')
tamanho = len(fruta)
print(f'O tamanho da lista é {tamanho}')

print('--------')
fruta[1] = 'uva' #alterando fruta 1
print(f'todas as frutas ===> {fruta}')
fruta.insert(1,'abacaxi') #inserir outra fruta no indice 1
print(f'lista atualizada ===> {fruta}')

#remover item da lista pelo indice

fruta.pop (1)
print(fruta)

#remover item da lista pelo valor especifico
fruta.remove('mamao')
print(fruta)


