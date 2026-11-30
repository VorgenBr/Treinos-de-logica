Nome = dicionario["nome"]
Idade = dicionario["idade"]
Cidade = dicionario["cidade"]

print(f'Nome: {Nome}')
print(f'Idade: {Idade}')
print(f'Cidade: {Cidade}')

dicionario["profissão"]="Engenharia"
print(f'Dicionario após adicionar profissão: {dicionario}')

dicionario["idade"]=26
print(f'dicionario após modificar idade: {dicionario}')

del dicionario["cidade"]
print(f'dicionario após remover a cidade: {dicionario}')

chaves =dicionario.keys()
valores = dicionario.values()

print(f'chaves: {list(chaves)}')
print(f'valores: {list(valores)}')

print(f'iterando sobre os dicionarios')
for chave, valor in dicionario.items():
 print(f'{chave}: {valor}')

if "nome" in dicionario:
 print(f'O nome no dicionario é: {dicionario["nome"]}')
else:
  print('a chave "nome"não esta no dicionario')

profissao = dicionario.get("profissão","desconhecido")
print(f'profissao: {profissao}')

dicionario.clear()
print(f'dicionario após limpar todos os elementos: {dicionario}'    )
