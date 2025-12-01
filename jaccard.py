### FORMA MAIS COMPLEXA

# Carrinhos de compras
carrinho_A = {"maçã", "banana", "pão", "leite", "queijo"}
carrinho_B = {"banana", "leite", "queijo", "arroz", "feijão"}
carrinho_C = {"maçã", "pão", "leite", "arroz"}
carrinho_D = {"banana", "leite", "queijo", "feijão"}

# Função para calcular a Similaridade de Jaccard
def similaridade_jaccard(A, B):
    interseção = A.intersection(B)
    união = A.union(B)
    return len(interseção) / len(união)

# Lista de carrinhos para facilitar o cálculo
carrinhos = {
    "A": carrinho_A,
    "B": carrinho_B,
    "C": carrinho_C,
    "D": carrinho_D
}

# Calculando todas as similaridades possíveis
for nome1, conjunto1 in carrinhos.items():
    for nome2, conjunto2 in carrinhos.items():
        if nome1 < nome2:  # Evita calcular a combinação duas vezes (A-B e B-A são iguais)
            similaridade = similaridade_jaccard(conjunto1, conjunto2)
            print(f"Similaridade entre {nome1} e {nome2}: {similaridade:.4f}")
                        
### FORMA MAIS SIMPLES
            
# Carrinhos de compras
carrinho_A = {"maçã", "banana", "pão", "leite", "queijo"}
carrinho_B = {"banana", "leite", "queijo", "arroz", "feijão"}

# Função para calcular a Similaridade de Jaccard
def similaridade_jaccard(A, B):
    interseção = A.intersection(B)
    união = A.union(B)
    return len(interseção) / len(união)

# Calculando a similaridade
similaridade = similaridade_jaccard(carrinho_A, carrinho_B)

# Exibindo o resultado
print(f"Similaridade de Jaccard: {similaridade:.4f}")