import pandas as pd
import random
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

# Produtos disponíveis
produtos = [
    'Camiseta', 'Calça Jeans', 'Jaqueta', 'Tênis', 'Boné', 'Óculos de Sol',
    'Bolsa', 'Meias', 'Cinto', 'Vestido', 'Saia', 'Blusa', 'Shorts',
    'Cachecol', 'Luvas', 'Sandália', 'Botas'
]

# Função para gerar uma transação coerente
def gerar_transacao():
    principal = random.choice([
        ['Camiseta', 'Calça Jeans', 'Tênis', 'Boné', 'Cinto', 'Meias'],
        ['Vestido', 'Bolsa', 'Sandália', 'Óculos de Sol'],
        ['Blusa', 'Saia', 'Tênis', 'Cachecol'],
        ['Jaqueta', 'Calça Jeans', 'Botas', 'Luvas'],
        ['Shorts', 'Camiseta', 'Tênis', 'Boné']
    ])
    
    transacao = random.sample(principal, k=random.randint(2, len(principal)))
    
    acessorios = list(set(produtos) - set(principal))
    if random.random() < 0.3:
        transacao += random.sample(acessorios, k=1)
    
    return transacao

# Gerar as transações
random.seed(42)
num_transacoes = 50
transacoes = [gerar_transacao() for _ in range(num_transacoes)]

# Padronizar quantidade de colunas
max_itens = max(len(t) for t in transacoes)
for t in transacoes:
    while len(t) < max_itens:
        t.append(None)

# Criar DataFrame e salvar CSV
colunas = [f'Item{i+1}' for i in range(max_itens)]
df_transacoes = pd.DataFrame(transacoes, columns=colunas)
csv_path = r'C:\Users\Gigico\Desktop\prova-wagner\base_roupas.csv'
df_transacoes.to_csv(csv_path, index=False)

print(f"Arquivo gerado: {csv_path}")

# --- Aplicar Apriori ---

# Recarregar o CSV
df = pd.read_csv(csv_path)

# Converter para lista de transações ignorando NANs
transacoes_processadas = df.apply(lambda row: [item for item in row if pd.notnull(item)], axis=1)

# One-hot encoding
te = TransactionEncoder()
te_ary = te.fit(transacoes_processadas).transform(transacoes_processadas)
df_encoded = pd.DataFrame(te_ary, columns=te.columns_)

print("\nBase one-hot encoded:")
print(df_encoded.head())

# Aplicar Apriori
frequent_itemsets = apriori(df_encoded, min_support=0.2, use_colnames=True)

print("\nItens frequentes:")
print(frequent_itemsets)

# Regras de associação
rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.7)

if not rules.empty:
    print("\nRegras de associação (com suporte, confiança e lift):\n")
    for idx, row in rules.iterrows():
        antecedente = ', '.join(list(row['antecedents']))
        consequente = ', '.join(list(row['consequents']))
        print(f"{antecedente} => {consequente}")
        print(f"  - Suporte: {row['support']*100:.2f}%")
        print(f"  - Confiança: {row['confidence']*100:.2f}%")
        print(f"  - Lift: {row['lift']:.2f}\n")
else:
    print("\nNenhuma regra encontrada com os parâmetros definidos.")