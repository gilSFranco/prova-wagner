import math

# Notas dos usuários
usuario_A = [5, 4, 3]
usuario_B = [4, 5, 2]

# Função para calcular a distância euclidiana
def distancia_euclidiana(A, B):
    soma = 0
    for i in range(len(A)):
        soma += (A[i] - B[i]) ** 2
    return math.sqrt(soma)

# Calculando a distância
distancia = distancia_euclidiana(usuario_A, usuario_B)
print(f"Distância Euclidiana: {distancia:.2f}")