📈 Extração e Visualização da Taxa CDI
Pipeline automatizado em Python para extração, processamento e visualização gráfica dos dados da taxa CDI.

💻 Sobre o Projeto
Este projeto automatiza o ciclo de vida do dado financeiro para a taxa CDI. Ele foi estruturado de forma modular para demonstrar boas práticas de engenharia de dados, separando as responsabilidades de coleta, tratamento e geração de saída visual.

O projeto é composto por três scripts principais que trabalham em conjunto para transformar dados brutos em um gráfico informativo (grafico-cdi.png).

🏗️ Estrutura do Pipeline
O fluxo de dados segue estas etapas:

Extração (extracao.py): Script responsável por obter os dados brutos e salvá-los no arquivo taxa-cdi.csv.

Análise (analise.py): Realiza a leitura do arquivo CSV utilizando Pandas, executando a limpeza e o tratamento dos dados necessários.

Visualização (visualizacao.py): Utiliza a biblioteca Matplotlib para gerar o gráfico final de linha, permitindo a análise visual da variação da taxa.

⚙️ Funcionalidades
[x] Modularização: Scripts independentes para cada etapa do processo (Extração, Análise e Visualização).

[x] Persistência de Dados: Armazenamento dos resultados em CSV para histórico e auditoria.

[x] Automação Visual: Geração automática de arquivo .png com o gráfico de tendência.

🚀 Tecnologias Utilizadas
Python 3.10+

Pandas: Para manipulação e limpeza de dados estruturados.

Matplotlib: Para criação de visualizações de alta qualidade.

CSV: Formato de armazenamento intermediário.

🔧 Como Executar
Pré-requisitos
Certifique-se de ter o Python e as dependências instaladas:

Bash
pip install pandas matplotlib
Ordem de Execução
Para garantir que os dados estejam atualizados, execute os scripts na seguinte ordem:

Bash
python extracao.py
python analise.py
python visualizacao.py
👤 Autor
Desenvolvido por Julio Couteau.
