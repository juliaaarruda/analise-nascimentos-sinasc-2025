from funcoes import limpar_dados, carregar_dados,resumir_categoricas,resumir_numericas,separar_partos,calcular_correlacao,histograma,boxplot,queda,matriz,classificar_gestacao,dispersao
import numpy as np
import pandas as pd
import matplotlib as plt
import scipy
import sys

#A tabela de correlação estava aparecendo '...' então isso foi colocado para a tabela ser mostrada de forma completa
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)
nomes = {"semanas_gestacao": "Semanas de gestação", "consultas_prenatal": "Consultas pré-natal", "tipo_parto": "Tipo de parto", "peso_g": "Peso (g)"}

#Leitura dos dados
caminho = "DNRE2025.csv"
colunas = ['CONSPRENAT',"SEMAGESTAC","PESO","PARTO"]
df = carregar_dados(caminho,colunas)

df_limpo, t_antes, t_meio, t_depois = limpar_dados(df)
print("=="*42)
print(f"Quantidade de linhas do banco de dados: {t_antes} linhas")
print(f"Quantidade de linhas depois da remoção das linhas faltantes: {t_meio} linhas")
print(f"Foram retiradas {t_antes-t_meio} linhas faltantes")
print(f"Há {t_meio-t_depois} linhas acima de 45 consultas")
print(f"Quantidade de linhas depois da limpeza dos dados: {t_depois} linhas")
print()
print(f"Total de linhas retiradas: {(t_antes-t_meio)+(t_meio-t_depois)}")
print("=="*42)

#Análise estatística
numericas = resumir_numericas(df_limpo,['consultas_prenatal','semanas_gestacao',"peso_g"])
numericas = numericas.rename(index={"mean": "Média","median": "Mediana","std": "Desvio padrão"})
categoricas = resumir_categoricas(df_limpo,['tipo_parto'])
print("Resumo das variáveis categóricas: ")
for nome, tabela in categoricas.items():
    tabela = tabela.rename(index={1:"Vaginal",2: "Cesáreo"})
    print(nome)
    print(tabela.round(2))
print("=="*42)
print("Resumo das variáveis numéricas: ")
print(numericas.round(2))
print("=="*42)

a_termo, prematuros = separar_partos(df_limpo,37)
print(f"Partos a termo: {len(a_termo)}")
print(f"Partos prematuros: {len(prematuros)}")
print()
print("            Consultas e peso por grupo de gestação")
df_classificado = classificar_gestacao(df_limpo,"semanas_gestacao","Grupo_gestacao","A termo","Prematuros") #manter os registros em um único df
grupos = df_classificado.groupby('Grupo_gestacao')[['consultas_prenatal',"peso_g"]].agg(['mean', 'median']).round(2)
grupos = grupos.rename(columns={"mean": "Média","median": "Mediana"})
print(grupos)
print("=="*42)

#Cálculo dos coeficientes de Pearson e Spearman
f_prematuros = df_limpo[(df_limpo['semanas_gestacao'] >=30) & (df_limpo['semanas_gestacao'] <=36)] #faixa de 30 a 36 semanas
c_p_todo, p_p_todo, tam_p_todo = calcular_correlacao(df_limpo,'semanas_gestacao','consultas_prenatal','pearson')
c_p_rest, p_p_rest, tam_p_rest = calcular_correlacao(a_termo,'semanas_gestacao','consultas_prenatal','pearson')
c_s_todo, p_s_todo, tam_s_todo = calcular_correlacao(df_limpo,'semanas_gestacao','consultas_prenatal','spearman')
c_s_rest, p_s_rest, tam_s_rest = calcular_correlacao(a_termo,'semanas_gestacao','consultas_prenatal','spearman')
c_p_prem, p_p_prem, tam_p_prem = calcular_correlacao(f_prematuros,"consultas_prenatal","semanas_gestacao",metodo='pearson')
c_s_prem, p_s_prem, tam_s_prem = calcular_correlacao(f_prematuros,"consultas_prenatal","semanas_gestacao",metodo='spearman')

percentual = queda(c_p_todo,c_p_rest)

print("COEFICIENTES DE PEARSON")
print()
print(f"Coeficiente de Pearson do Banco de dados: {c_p_todo:.3f}")
print(f"Coeficiente de Pearson dos partos a termo: {c_p_rest:.3f}")
print(f"Coeficiente de Pearson dos partos na faixa 30 a 36 semanas: {c_p_prem:.3f}")
print()
print("COEFICIENTES DE SPEARMAN")
print()
print(f"Coeficiente de Spearman do Banco de dados: {c_s_todo:.3f}")
print(f"Coeficiente de Spearman dos partos a termo: {c_s_rest:.3f}")
print(f"Coeficiente de Spearman dos partos na faixa 30 a 36 semanas: {c_s_prem:.3f}")
print("=="*42)

#Cálculo da queda dos coeficientes para checar se passa do critério de 30% estabelecido antes do código ser rodado
queda_p = queda(c_p_todo,c_p_rest)
queda_s = queda(c_s_todo,c_s_rest)

print("PEARSON:")
print(f"Percentual de queda dos coeficientes de Pearson do banco de dados inteiro para os partos a termo: {queda_p:.1f}%")
print(f"p-valor do banco de dados: p<0,001. Tamanho: {tam_p_todo}")
print(f"p-valor dos partos a termo: p<0,001. Tamanho: {tam_p_rest}")
print(f"p-valor dos partos na faixa de 30 a 36 semanas: p<0,001. Tamanho: {tam_p_prem}")
print()
print("SPEARMAN")
print(f"Percentual de queda dos coeficientes de Spearman do banco de dados inteiro para os partos a termo: {queda_s:.1f}%")
print(f"p-valor do banco de dados: p<0,001. Tamanho: {tam_s_todo}")
print(f"p-valor dos partos a termo: p<0,001. Tamanho: {tam_s_rest}")
print(f"p-valor dos partos na faixa de 30 a 36 semanas: p<0,001. Tamanho: {tam_s_prem}")
#O p-valor de todos os cálculos resultaram em números muito pequenos por isso foi escrito 'p<0,001'
print()

if queda_p > 30:
    print("Pearson: a queda foi superior a 30%, logo a associação perde sustentação entre os nascimentos a termo.")
else:
    print("Pearson: queda não passou de 30%, logo a associação se mantém entre os nascimentos a termo.")

if queda_s > 30:
    print("Spearman: a queda foi superior a 30%, logo a associação perde sustentação entre os nascimentos a termo.")
else:
    print("Sparman: queda não passou de 30%, logo a associação se mantém entre os nascimentos a termo.")

print("=="*42)
mp = matriz(df_limpo,'pearson')
mp = mp.rename(index=nomes, columns=nomes)
ms = matriz(df_limpo,'spearman')
ms = ms.rename(index=nomes, columns=nomes)

print("Pearson: Matriz de correlação ")
print(mp)
print()
print("Spearman: Matriz de correlação")
print(ms)

print("=="*42)

# elaboração dos gráficos
histograma(df_limpo["semanas_gestacao"], "Distribuição das semanas de gestação", "Semanas de gestação", "hist_semanas.png", bins=np.arange(18.5, 46.5, 1), corte='Corte: 37 semanas',linhax=36.5)
histograma(df_limpo["consultas_prenatal"],"Distribuição das consultas pré-natal","Consultas pré-natal","hist_prenatal.png",bins=np.arange(0,41.5,1))
histograma(df_limpo["peso_g"],"Distribuição do peso dos recém-nascidos (g) ","Peso (g)","hist_peso.png")

boxplot([a_termo['consultas_prenatal'],prematuros['consultas_prenatal']],'Consultas pré-natal por grupo de gestação','Consultas pré-natal','boxplot_consultas.png',rot=['a termo', "prematuros"])

dispersao(df_limpo,'semanas_gestacao','consultas_prenatal',"Semanas de gestação",'Consultas pré-natal','Consultas pré-natal por semanas de gestação: todos os nascimentos','dispersao_todo.png',xlim=(18,46),ylim=(-1,42))
dispersao(a_termo,'semanas_gestacao','consultas_prenatal',"Semanas de gestação",'Consultas pré-natal','Consultas pré-natal por semanas de gestação: nascimentos a termo','dispersao.termo.png',xlim=(18,46),ylim=(-1,42))

#Bibliotecas utilizadas para a metodologia
print("Versão das bibliotecas utilizadas:")
print(f"Pandas: {pd.__version__}")
print(f"Numpy: {np.__version__}")
print(f"Matplotlib: {plt.__version__}")
print(f"Scipy: {scipy.__version__}")
print(f"Python: {sys.version}")

