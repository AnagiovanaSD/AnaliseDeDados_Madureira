import sqlite3
import pandas as pd

# Conecta ao banco de dados (Ou criar automaticamente, se não existir):
conexao = sqlite3.connect('vendas_online.db')

# Abre arquivo CSV
df = pd.read_csv('vendas_produtos.csv')

#Pega o arquivo CSV lido e armaena da tabela 'produtos' no banco de dados (bd):
df.to_sql('produtoos',conexao,if_exists='replace',index=False)

