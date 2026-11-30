tupla_hetereogenea= (1, "Olá", 3.14, [10, 20, 30], {"chave": "valor"})
print(f'inteiro: {tupla_hetereogenea[0]}')
print(f'String: {tupla_hetereogenea[1]}')
print(f'Float: {tupla_hetereogenea[2]}')
print(f'Lista: {tupla_hetereogenea[3]}')
print(f'Dicionario: {tupla_hetereogenea[4]}')
tupla_hetereogenea[3].append(40)
print(f'Lista modificada: {tupla_hetereogenea[3]}')
valor_dict =  tupla_hetereogenea[4]["chave"]
print(f'valor no dicionario: {valor_dict}')
for elemento in tupla_hetereogenea:
   print(f'chave: {elemento}, Tipo: {type(elemento)}')
