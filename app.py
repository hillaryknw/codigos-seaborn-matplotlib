#matplotlib
import matplotlib.pyplot as plt
import numpy as np
#Gráfico 1
x = np.array([0, 1, 2, 3]) #Define os pontos do gráfico do eixo X.
y = np.array([3, 8, 1, 10]) #Define os pontos do gráfico do eixo Y.

plt.subplot(1,2,1) #Define o número de linhas horizontais, colunas e a posição do gráfico.

plt.title('Gráfico de linha') #Serve para definir um título ao gráfico correspondente.
plt.grid(color='black', linewidth=0.5, linestyle='-')#Esse comando serve para adicionar uma grade de fundo.

plt.plot(x,y, marker = 'o', color = 'red') #Aqui ele irá "plotar" os "arrays" que você definiu nos pontos x e y, você também pode adicionar configurações como cor, tipo de linha e marcadores.

#Depois de já ter "plotado um gráfico", é possível criar um novo gráfico dentro da mesma imagem.
x = np.array([0, 1, 2, 3])
y = np.array([10, 20, 30, 40])


plt.subplot(1, 2, 2)

plt.grid(color='black', linewidth=0.5, linestyle='-')

plt.title('Gráfico de Dispersão')
plt.scatter(x,y)
plt.savefig("C:/Users/Aluno 02/Downloads/Meu gráfico.png")

plt.show() #Esse comando serve para visualizar os gráficos que você definiu anteriormente.


#seaborn
import seaborn as sns 
import matplotlib.pyplot as plt
import pandas as pd

meus_dados = pd.DataFrame({ 

'Conjunto de Pizzas': ['Marcelo', 'Dalva', 'Alberto', 'Carlão', 'Cleide', 'Talita', 'Roberto'],
'Quantidade': [5, 10, 3, 7, 2, 6, 1]
}) #Aqui estaremos criando um dataframe com o nome de "meus_dados". Ele funciona como se fosse um repositório de informações.

custom_params = {'axes.spines.right': False, 'axes.spines.top': False} #Aqui criamos uma variável chamada "custom_params" para customizar elementos específicos do gráfico - As bordas, nesse caso.
sns.set_theme(style='ticks', rc=custom_params, palette='flare')  #Aqui escolhemos nosso tema, definindo o estilo, cor e runtime.configuration (rc).

sns.barplot(x=meus_dados['Conjunto de Pizzas'], y=meus_dados['Quantidade']) #Aqui estamos definindo o tipo de gráfico e escolhendo as variáveis ou atributos do "datas" para as colunas "x" e "y".

plt.title('Pizzas', size=22) #Aqui definimos o título do gráfico e o tamanho da fonte dele
plt.legend(title='Quantidade de pizzas que cada casal tem', labels=['Porque eles teriam tantas?'], fontsize=13, title_fontsize=17) #Aqui criamos o título de uma legenda, a legenda em si e os tamanhos de cada um deles

plt.show() #Aqui damos o comando para mostrar o gráfico