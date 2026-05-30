# Importando as bibliotecas
from collections import Counter
import pandas as pd
import matplotlib.pyplot as plt

# Preparando o ambiente
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

# Caminho do arquivo
caminho_arquivo=r'Space_Corrected.csv'
df=pd.read_csv(caminho_arquivo)

# Ex2-a
# criando o dataframe da tabela
dados_discreta=df[['Year', 'Year Missions']].dropna()
dados_discreta=dados_discreta.drop_duplicates()
dados_discreta=dados_discreta.sort_values(by='Year')
# Frequência Absoluta
fi = dados_discreta['Year Missions']
# Frequência Absoluta Acumulada
fia=fi.cumsum()
# Frequência Relativa
fr=(100*fi/fi.sum())
# Frequência Relativa Acumulada
fra=fr.cumsum()
# Montando a tabela
tabela_discreta=pd.DataFrame({
    'Ano': dados_discreta['Year'].values,
    'Frequencia_Absoluta': fi.values,
    'Frequencia_Absoluta_Acumulada': fia.values,
    'Frequencia_Relativa (%)': fr.values.round(1),
    'Frequencia_Relativa_Acumulada (%)': fra.values.round(1)
})
# Linha total
total_discreta=pd.DataFrame([{
    'Ano': 'Total',
    'Frequencia_Absoluta': fi.sum(),
    'Frequencia_Absoluta_Acumulada': pd.NA,
    'Frequencia_Relativa (%)': round(fr.sum(), 1),
    'Frequencia_Relativa_Acumulada (%)': pd.NA
}])
# Tabela final
tabela_discreta=pd.concat([
    tabela_discreta,
    total_discreta
], ignore_index=True)
print("\nTABELA DISCRETA\n")
print(tabela_discreta)

# Ex2-b
# criando o dataframe da tabela e transformando em numeros
df["Rocket"]=df["Rocket"].astype(str).str.replace(",", "")
df["Rocket"]=pd.to_numeric(df["Rocket"], errors="coerce")
# Tratando linhas vazias
dados_continua=df["Rocket"].dropna()
# definindo os intervalos
bins=[0, 20, 40, 60, 80, 100, 120]
classes=pd.cut(dados_continua, bins=bins, right=False)
# Frequência Absoluta
fi=classes.value_counts().sort_index()
# Frequência Absoluta Acumulada
fia=fi.cumsum()
# Frequência Relativa
fr=(100*fi/fi.sum()).round(2)
# Frequência Relativa Acumulada
fra=fr.cumsum()
# Montando a tabela
tabela_continua=pd.DataFrame({
    'Frequencia_Absoluta': fi,
    'Frequencia_Absoluta_Acumulada': fia,
    'Frequencia_Relativa (%)': fr,
    'Frequencia_Relativa_Acumulada (%)': fra
})
# Linha total
total_continua=pd.Series({
    'Frequencia_Absoluta': fi.sum(),
    'Frequencia_Absoluta_Acumulada': pd.NA,
    'Frequencia_Relativa (%)': fr.sum().round(2),
    'Frequencia_Relativa_Acumulada (%)': pd.NA
}, name='Total')
# Tabela final
tabela_continua=pd.concat([
    tabela_continua,
    total_continua.to_frame().T
])
print("\nTABELA CONTÍNUA\n")
print(tabela_continua)

# Ex3-a
anos=df[['Year', 'Year Missions']].dropna()
# Removendo repetidos
anos=anos.drop_duplicates()
# Ordenando pelos anos
anos=anos.sort_values(by='Year')
# Eixos
labels = list(anos['Year'])
values = list(anos['Year Missions'])
# Cor
colors = ["skyblue"]
# Criando o gráfico
plt.figure(figsize=(16,6))
plt.bar(labels,values,color=colors,edgecolor="black",label="Missões")
# Título
plt.title("Quantidade de Missões Espaciais por Ano")
# Nome dos eixos
plt.xlabel("Ano")
plt.ylabel("Quantidade de Missões")
# Legenda
plt.legend(loc="upper left")
# Grade
plt.grid(axis='y',linestyle='--',alpha=0.5)
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

# Ex3-b
# Removendo linhas vazias
dados=df["Rocket"].dropna()
# Criando figura
plt.figure(figsize=(10,6))
# Histograma
plt.hist(dados,bins=6,color="green",edgecolor="black",label="Custos")
# Título
plt.title("Histograma dos Custos das Missões Espaciais")
# Nome dos eixos
plt.xlabel("Intervalos dos Custos")
plt.ylabel("Frequência")
# Legenda
plt.legend(loc="upper right")
# Grade
plt.grid(axis='y',linestyle='--',alpha=0.5)
# Ajustando margens
plt.tight_layout()
# Exibindo
plt.show()

#Ex4-a
df["Rocket"]=df["Rocket"].astype(str).str.replace(",", "")
df["Rocket"]=pd.to_numeric(df["Rocket"], errors="coerce")
dados1=df["Rocket"].dropna()
print("\nMEDIDAS DE TENDÊNCIA CENTRAL\n")
print(f"Média: {dados1.mean()}")
print(f"Mediana: {dados1.median()}")
print(f"Moda: {dados1.mode()}")
print("\nMEDIDAS DE DISPERSÃO\n")
print(f"Máximo: {dados1.max()}")
print(f"Minimo: {dados1.min()}")
amplitude1=dados1.max()-dados1.min()
print(f"Amplitude: {amplitude1}")
print(f"Variancia: {dados1.var()}")
print(f"Desvio padrao: {dados1.std()}")
cv1=(dados1.std()/dados1.mean())*100
print(f"Coeficiente de variação: {cv1}")
print("\nQUARTIS\n")
print(dados1.quantile([0.25, 0.50, 0.75]))

# Ex4-b
dados2=df["Year Missions"].dropna()
print("\nMEDIDAS DE TENDÊNCIA CENTRAL\n")
print(f"Média: {dados2.mean()}")
print(f"Mediana: {dados2.median()}")
print(f"Moda: {dados2.mode()}")
print("\nMEDIDAS DE DISPERSÃO\n")
print(f"Máximo: {dados2.max()}")
print(f"Mínimo: {dados2.min()}")
amplitude2 = dados2.max() - dados2.min()
print(f"Amplitude: {amplitude2}")
print(f"Variância: {dados2.var()}")
print(f"Desvio Padrão: {dados2.std()}")
cv2=(dados2.std() / dados2.mean()) * 100
print(f"Coeficiente de Variação: {cv2}")
print("\nQUARTIS\n")
print(dados2.quantile([0.25, 0.50, 0.75]))