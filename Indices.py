texto= 'Olá mundo'
primeiro_caractere= texto[0]
ultimo_caractere= texto[-1]

print(f'primeiro_caractere: {primeiro_caractere}')
print(f'ultimo_caractere: {ultimo_caractere}')
sub_texto= texto[5:10]
print(f'substring (indices de 5 a 9): {sub_texto}')
saudacao= "Olá"
Nome= "Alice"
frase= saudacao + ", " + Nome + "!"
print(f'frase concatenada: {frase}')
lista_palavras= texto.split()
print(f'lista de palavras: {lista_palavras}')
texto_modificado= texto.replace("mundo","python")
print(f'texto modificado: {texto_modificado}')
texto_maisculo =texto.upper()
texto_minusculo =texto.lower()
print(f'Texto em maisculas: {texto_maisculo}')
print(f'Texto em minusculos: {texto_minusculo}')
texto_espacos=" Olá, Mundo!  "
texto_sem_espacos = texto_espacos.strip()
print(f'Texto sem espaços extras: {texto_sem_espacos}')
if "Mundo" in texto:
   print('a palavra "Mundo" está presente no texto.')
idade= 30
cidade= "São paulo"
frase_formatada= f'meu nome é {Nome}, tenho {idade} anos e moro em {cidade}.'
print(f'frase_formatada: {frase_formatada}')
frase_formatada2= "Meu nome é {}, tenho {} anos e moro em {}.".format(Nome, idade , cidade)
print(f' Outra fase formatada: {frase_formatada2}')
