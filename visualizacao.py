import csv
import sys
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

try:
    
    nome_grafico = sys.argv[1]
except IndexError:
    
    nome_grafico = "meu_grafico_padrao"

print(f"Gerando gráfico: {nome_grafico}.png ...")


df = pd.read_csv('./taxa-cdi.csv')


grafico = sns.lineplot(x='hora', y='taxa', data=df)


plt.xticks(rotation=45)


grafico.get_figure().savefig(f"{nome_grafico}.png")

print("Gráfico salvo com sucesso!")