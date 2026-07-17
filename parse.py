""" Obtenha um pequeno conjunto de dados,por 
exemplo, um CSV com duas colunas de numeros.
Escreva um script parse.py que leia o CSV
(use o pandas se quiser)
Calcule estatisticas simples: média, mediana
desvio padrão para cada coluna.
Gere um grafico de dispersão de uma coluna em 
relação a outra (aqui voce terá que usar o
matplotlib).
Execute o script.
Este exercicio mistura programação com um toque
de ciencia de dados. """

from turtle import color

import pandas as pd
import matplotlib.pyplot as plt

try:
    df = pd.read_csv('dados.csv', sep=';')
    print("\nDados CSV carregados com Sucesso!\n")
except FileNotFoundError:
   print("\nErro: O arquivo 'dados.csv' não foi encontrado.\n")
   exit()

print("--- Estatísticas Descritivas ---")
for coluna in df.columns:
    print(f"\nColuna> {coluna}")
    print(f" Média:        {df[coluna].mean():.2f}")
    print(f" Mediana:        {df[coluna].median():.2f}")
    print(f" Desvio Padrão:        {df[coluna].std():.2f}")
print("\n--------------------------------")

print("\nGerando grafico de dispersão...")
plt.figure(figsize=(10, 5))
plt.scatter(df.iloc[:, 0], df.iloc[:, 1],
           color='blue', edgecolors='black', alpha=0.7)

plt.title('Relação: Investimento em Marketing vs Vendas', fontsize=14)
plt.xlabel('Investimento em Marketing (USD)', fontsize=12)
plt.ylabel('Vendas (Unidades)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.show()