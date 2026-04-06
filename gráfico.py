import matplotlib.pyplot as plt

# Dados de exemplo
categorias = ['Flamengo', 'Grêmio', 'Palmeiras', 'Santos', 'São Paulo' ,'Cruzeiro', 'Internacional', 'Atlètico-MG', 'Botafogo', 'Corinthians', 'Fluminense', 'Vasco']
valores = [4,3,3,3,3,2,2,1,1,1,1,1]
cores = ['red', 'darkblue', 'green', 'grey', 'red', 'darkblue', 'red', 'black', 'black', 'red', 'brown', 'black']
# Criando o gráfico de barras

# Adicionando título e rótulos
plt.title('Libertadores 2025')
plt.xlabel('Times')
plt.ylabel('Quantidade de títulos')
plt.bar(categorias, valores, color=cores)

# Mostrando o gráfico
plt.show()

import seaborn as sns

sns.barplot(x=categorias, y=valores)
plt.show()