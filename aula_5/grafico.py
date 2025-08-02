#pandas, ultilizado para Datascience, Machine learning e 
# analise de datos e estatisca
import pandas as pd 
import matplotlib.pyplot as plt
#ler o csv 
df = pd.read_csv("aula_5/vendas_lojas.csv")

#nome das colunas
#criar colunas chamada receita
df["Receita"] = df["Quantidade"] * df["Preço_Unitario"]

#sum -> somar

total_receita = df["Receita"].sum()
print("Total de vendas R$", total_receita)


media_receita = df["Receita"].mean()
print("Media de receita R$", media_receita)
#produto mais vendido em quantidade

produto_mais_vendido = df.groupby("Produto")["Quantidade"].sum().idxmax()
# idmax -> pegar o maior valor 
print("O produto mais vendido", produto_mais_vendido)

categoria_top_receita =df.groupby("Categoria")["Receita"].sum().idxmax()
print("O top produto foi o:", categoria_top_receita)

#grafico de barras - receita por categoria 
df.groupby("Categoria")["Receita"].sum().plot(kind="bar", title="Receita por Categoria")
plt.ylabel("Receita (R$)")
plt.tight_layout()
plt.show()

df["Data"] = pd.to_datetime(df["Data"])
df["Mes"] = df["Data"].dt.to_period("M") #capturando o M _> Mes da data

df.groupby("Mes")["Receita"].sum().plot(kind="line", title="Receita Mensal")
plt.ylabel("Receita R$")
plt.xlabel("Mes")
plt.tight_layout()
plt.show()