lista= [10,20,30,40,50]
primeiro_elemento = lista[0]
Segundo_elemento= lista[1]
print(f'primeiro elemento da lista é{primeiro_elemento}')
print(f'segundo elemento da lista é{Segundo_elemento}')
lista.append(60)
print(f'lista após adicionar 60:{lista}')
lista.insert(2,25)
print(f'lista após inserir 25 na posição 2:{lista}')
lista.remove(40)
print(f'lista após remover 40:{lista}')
ultimo_elemento = lista.pop()
print(f'elemento removido:{ultimo_elemento}')
print(f'lista após remover o ultimo elemento:{lista}')
sub_lista= lista[1:4]
print(f'sub-lista(elementos de indice 1 a 3:{sub_lista}')
lista.sort()
print(f'lista ordenada:{lista}')
print(f'iterando sobre a lista:')
for elemento in lista:
 print(elemento)
