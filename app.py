import streamlit as st
from dados_alunos import dic_alunos
import random
import pandas as pd

st.set_page_config(
    page_title="Trabalho - Consumo de Energia Elétrica",
    page_icon="⚡",
    layout="wide"
)

st.title('Trabalho - Consumo de Energia Elétrica', anchor=False, help=None)

col1, col2, col3 = st.columns(3)

with col1:
    escola = st.selectbox(
        'Escolha uma escola:',
        ['CCM Newton Guimarães', 'CEEP Castaldi'],
        )

with col2:
    if escola == 'CCM Newton Guimarães':
        turma = st.selectbox(
            'Escolha uma turma:',
            ['3º A', '3º B', '3º C', '3º D'],
        )
    elif escola == 'CEEP Castaldi':
        turma = st.selectbox(
            'Escolha uma turma:',
            ['3º ADM', '3º INFO', '3º MECA'],
        )

with col3:
    nome = st.selectbox(
            'Escolha um nome:',
            dic_alunos[escola][turma],
        )

st.markdown('### Calcule o valor a ser pago, em reais, pelo consumo mensal de cada equipamento e responda as questões 1-9 do formulário. Depois, o valor a ser pago total e responda a última questão.')    
st.markdown('### Todas as informações necessárias estão na tabela abaixo:')    
st.markdown('### 1 kWh custa R$0,84.')    


random.seed(escola + turma + nome)
potencia_geladeira = random.choice([150, 175, 200, 225, 250, 275, 300])
potencia_chuveiro = random.choice([5000, 5500, 6000, 6500, 7000, 7500])
potencia_tv = random.choice([100, 110, 120, 130, 140, 150])
potencia_lampada = random.choice([10, 11, 12, 13, 14, 15])
potencia_maquina_lavar = random.choice([1000, 1100, 1200])
potencia_ferro = random.choice([900, 950, 1000, 1050, 1100])
potencia_microondas = random.choice([750, 1400])
potencia_computador = random.choice([300, 400, 500, 600])
potencia_liquidificador = random.choice([300, 500, 700, 900])

tempo_geladeira = 24
tempo_chuveiro = random.choice([60, 90])
tempo_tv = random.choice([2, 3, 4, 5])
tempo_lampada = 5
tempo_maquina_lavar = random.choice([60, 90, 120])
tempo_ferro = random.choice([2, 3])
tempo_microondas = random.choice([5, 10, 15])
tempo_computador = random.choice([1, 2, 3, 4, 5])
tempo_liquidificador = random.choice([5, 10])


col4, col5, col6 = st.columns([2, 2, 2])

with col5:
    st.write(f'''
    | Aparelho               | Potência (W) | Tempo de uso     |
    | ---------------------- | ------------ | ---------------- |
    | Geladeira              | {potencia_geladeira} W        | {tempo_geladeira} h por dia     |
    | Chuveiro elétrico      | {potencia_chuveiro} W       | {tempo_chuveiro} min por dia      |
    | Televisor LED          | {potencia_tv} W        | {tempo_tv} h por dia      |
    | Lâmpadas (8 unid.)     | {potencia_lampada} W cada    | {tempo_lampada} h por dia      |
    | Máquina de lavar roupa | {potencia_maquina_lavar} W       | {tempo_maquina_lavar} min por semana |
    | Ferro de passar roupa  | {potencia_ferro} W       | {tempo_ferro} h por semana   |
    | Micro-ondas            | {potencia_microondas} W       | {tempo_microondas} min por dia   |
    | Computador             | {potencia_computador} W        | {tempo_computador} h por dia      |
    | Liquidificador         | {potencia_liquidificador} W        | {tempo_liquidificador} min por dia   |
    ''')

# with col6:
#     st.write(f'''
#     | Valor (R$)               |
#     | ---------------------- |
#     | {valor_a_pagar_geladeira}              |
#     | {valor_a_pagar_chuveiro}      |
#     | {valor_a_pagar_tv}          |
#     | {valor_a_pagar_lampada}     |
#     | {valor_a_pagar_maquina_lavar} |
#     | {valor_a_pagar_ferro}  |
#     | {valor_a_pagar_microondas}            |
#     | {valor_a_pagar_computador}             |
#     | {valor_a_pagar_liquidificador}         |
#     | Total: {valor_total}        |
#     ''') 

