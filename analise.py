import os
import time

print("PASSO 1: Iniciando a extração de dados...")
# Executa o script de extração
os.system("python extracao.py")

print("\nPASSO 2: Gerando gráfico...")
# Executa o script de visualização passando o nome "grafico-cdi"
os.system("python visualizacao.py grafico-cdi")

print("\nPROCESSO FINALIZADO! Verifique o arquivo 'grafico-cdi.png' na pasta.")