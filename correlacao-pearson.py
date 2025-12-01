import numpy as np

# Dados
tempo_estudo = [5, 10, 15, 20, 25]
notas = [6, 8, 9, 10, 9]

# Calculando a correlação de Pearson
correlacao = np.corrcoef(tempo_estudo, notas)[0, 1]

# Exibindo o resultado
print(f"Correlação de Pearson: {correlacao:.3f}")