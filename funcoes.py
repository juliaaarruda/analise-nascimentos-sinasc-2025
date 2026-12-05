import pandas as pd
from scipy import stats #calcular os coeficientes pearson e spearman
import matplotlib.pyplot as plt 
import numpy as np

def carregar_dados(caminho,colunas):
    """
    Objetivo: Ler o arquivo CSV e devolver as colunas selecionadas
    Parâmetros: Caminho e colunas que interessam do dataframe
    Retorno: dataframe lido
    """
    df = pd.read_csv(caminho, encoding="utf-8", usecols=colunas)
    return df


def limpar_dados(df):
    """
    Objetivo: Remover linhas com valores faltantes no Dataframe, consultas acima de 45,
    converter float para int e renomear colunas, medir o tamanho do df conforme etapas de limpeza
    Parâmetros: Dataframe com os dados brutos
    Retorno: Dataframe ajustado conforme objetivos, tamanho do df antes das linhas faltantes,
    tamanho do df depois da limpeza das linhas faltantes, tamanho do df depois do filtro de 45 consultas
    """
    t_antes = len(df)
    df = df.dropna() #remove valores ausentes
    t_meio = len(df)
    df = df.astype(int) #transforma em inteiro
    df = df.rename(columns={"CONSPRENAT": "consultas_prenatal","SEMAGESTAC": "semanas_gestacao","PESO": "peso_g","PARTO": "tipo_parto"})
    df = df[df['consultas_prenatal'] <= 45] #máximo de 45 consultas (igual ao máximo de semanas observado)
    t_depois = len(df)
    return df, t_antes,t_meio, t_depois

def resumir_numericas(df,colunas_numericas):
    """
    Objetivo: Realizar uma análise descritiva das colunas selecionadas
    Parâmetros: dataframe e as colunas selecionadas (variaveis numericas)
    Retorno: dataframe contendo o resumo da análise descritiva
    """
    numericas = df[colunas_numericas]
    resumo = numericas.agg(["mean","median","std"])
    return resumo

def resumir_categoricas(df,colunas_categoricas):
    """
    Objetivo: Realizar uma análise das colunas selecionadas
    Parâmetros: dataframe e as colunas selecionadas (variaveis categoricas)
    Retorno: dicionário com uma tabela por coluna
    """
    resultado = dict()
    for coluna in colunas_categoricas:
        contagem = df[coluna].value_counts() #quantas vezes cada valor aparece na coluna
        percentual = df[coluna].value_counts(normalize=True) * 100
        tabela = pd.DataFrame({"contagem": contagem, "percentual": percentual,})
        resultado[coluna] = tabela
    return resultado

def separar_partos(df,limite=37):
    """
    Objetivo: Separar os nascimentos a termo (37 ou mais semanas de gestação)
    e prematuros (abaixo de 37 semanas de gestacao)
    Parâmetros: Dataframe e o limite de 37 (numero inteiro de semanas)
    Retorno: Dois dataframes: o primeiro é dos partos a termo e o segundo dos partos prematuros
    """
    a_termo = df[df['semanas_gestacao'] >= limite]
    prematuros = df[df['semanas_gestacao'] < limite]
    return a_termo, prematuros

def calcular_correlacao(df,col_a,col_b,metodo='pearson'):
    """
    Objetivo: Calcular o coeficiente de spearman ou pearson das duas colunas selecionadas
    Parâmetros: Dataframe, duas colunas de interesse e o metodo=pearson como padrão
    Retorno: coeficiente escolhido, p-valor e o tamanho do dataframe (len(df))
    """
    if metodo == "spearman":
        coef, p = stats.spearmanr(df[col_a],df[col_b])
    elif metodo == "pearson":
        coef, p = stats.pearsonr(df[col_a],df[col_b])
    else:
        raise ValueError("Método não aceito, escolha pearson ou spearman")
    return coef,p,len(df) #coeficiente, p-valor, tamanho do dataframe

def histograma(dados,titulo,x,arq,bins=30,corte=None,linhax=None):
    """
    Objetivo: plotar histograma
    Parâmetros: dados, titulo do histograma, eixo x, arquivo, quantidade de barras,
    nome do corte (se houver), linha onde o grafico será cortado (se houver)
    Retorno: Não há retorno, a figura é salva no arquivo indicado
    """
    plt.hist(dados,bins=bins,color="blue",edgecolor='black')
    if linhax is not None:
        plt.axvline(x=linhax, color="red", linestyle="--", label=corte)
        plt.legend(loc="upper left")

    plt.title(titulo)
    plt.xlabel(x)
    plt.ylabel("Número de nascimentos")
    plt.savefig(arq, dpi=300)
    plt.close()

def boxplot(dados,titulo,y,arq,rot=None):
    """
    Objetivo: gerar um boxplot
    Parâmetros: Dados, titulo a ser dado ao box plot, eixo y, arquivo como será salvo,
    rot = lista com um nome por vez
    Retorno: Nenhum, o boxplot é salvo no arquivo indicado
    """
    plt.boxplot(dados,showmeans=True, tick_labels=rot)
    plt.title(titulo)
    plt.ylabel(y)
    plt.savefig(arq, dpi=300)
    plt.close()

def dispersao(df,cola,colb,eixox, eixoy,titulo,arq,xlim=None,ylim=None,alfa=0.025):
    """
    Objetivo: gerar um gráfico de dispersão
    Parâmetros: dataframe, colunas a serem analisadas, eixo x e y, titulo do grafico, alfa valor entre (0,1), arquivo a ser salvo
    Retorno: Nenhum, o gráfico é salvo no arquivo indicado
    """
    plt.scatter(df[cola],df[colb],color='blue',alpha=alfa)
    plt.xlabel(eixox)
    plt.ylabel(eixoy)
    plt.title(titulo)
    if xlim is not None:
        plt.xlim(xlim)
    if ylim is not None:
        plt.ylim(ylim)
    plt.savefig(arq, dpi=300)
    plt.close()

def queda(c_todos,c_restrito):
    """
    Objetivo: Calcular o percentual de queda do coeficiente de correlação do dataframe inteiro para o dataframe restringido
    Parâmetros: coeficiente do dataframe todo e coeficiente do dataframe restringido
    Retorno: percentual de queda

    """
    if c_todos == 0:
        raise ValueError("Divisão por zero!")
    else:
        percentual = ((abs(c_todos) - abs(c_restrito)) / abs(c_todos))* 100
        return percentual

def matriz(df,metodo):
    """
    Objetivo: Criar uma tabela de correlação
    Parâmetros: dataframe e o método a ser utilizado (Pearson ou Spearman)
    Retorno: Tabela de correlação arredondada em 2 casas decimais
    """
    tabela = df.corr(metodo).round(2) #pandas
    return tabela

def classificar_gestacao(df,col,col_nova,a,b,limite=37):
    """
    Objetivo: Criar um dataframe com uma coluna a mais
    Parâmetros: dataframe, coluna a ser analisada, coluna nova a ser criada,
    a = para dados que >= limite, b = para dados que < limite, limite
    Retorno: dataframe com uma coluna a mais
    """
    df_novo = df.copy() #cópia independente para nao alterar o original
    df_novo[col_nova] = np.where(df_novo[col] >= limite,a,b) #verifica uma condição por cada linha
    return df_novo









