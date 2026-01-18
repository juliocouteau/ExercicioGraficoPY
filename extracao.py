import os
import time
import json
from random import random
from datetime import datetime
import requests

URL = 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados/ultimos/1?formato=json'


if not os.path.exists('./taxa-cdi.csv'):
    with open(file='./taxa-cdi.csv', mode='w', encoding='utf8') as fp:
        fp.write('data,hora,taxa\n')


print("Iniciando a extração de dados (vai levar uns 10 segundos)...")
for _ in range(0, 10):
    try:
        response = requests.get(url=URL)
        response.raise_for_status()
    except requests.HTTPError as exc:
        print("Dado não encontrado, continuando.")
        cdi = None
    except Exception as exc:
        print("Erro, parando a execução.")
        raise exc
    else:
       
        dado = json.loads(response.text)[0]['valor']
        cdi = float(dado) + (random() - 0.5)

        
        if os.path.exists('./taxa-cdi.csv'):
            data_atual = datetime.now().strftime('%Y-%m-%d')
            hora_atual = datetime.now().strftime('%H:%M:%S')
            
            with open(file='./taxa-cdi.csv', mode='a', encoding='utf8') as fp:
                fp.write(f'{data_atual},{hora_atual},{cdi}\n')
            
            print(f"Capturado: {data_atual} {hora_atual} - Taxa: {cdi:.2f}")

    
    time.sleep(1)

print("Extração concluída!")