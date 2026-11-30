# Treinos-de-logica codando para manter a lógica em dia
def mover_disco(origem, destino):
    disco = origem.pop()
    destino.append(disco)

def imprimir_torres(torre_A, torre_B, torre_C):
    print('torre A:', torre_A)
    print('torre B:', torre_B)
    print('torre C:', torre_C)
    print()

def torres_de_hanoi_recursivo(num_discos, origem, destino, auxiliar):
    if num_discos == 1:
     mover_disco(origem, destino)
     imprimir_torres(torre_A, torre_B, torre_C)
    else:
          torres_de_hanoi_recursivo(num_discos - 1, origem, auxiliar, destino)
          mover_disco(origem, destino)
          imprimir_torres(torre_A, torre_B, torre_C)
          torres_de_hanoi_recursivo(num_discos - 1, auxiliar, destino, origem)

num_disco = 3
torre_A = list(range(num_disco, 0, -1))
torre_B = []
torre_C = []
imprimir_torres(torre_A, torre_B, torre_C)
torres_de_hanoi_recursivo(num_disco, torre_A, torre_B, torre_C)
