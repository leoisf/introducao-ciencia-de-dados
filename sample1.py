import pandas as pd
import matplotlib.pyplot as plt

# Criando um dataset simples
dados = {
    'produto': ['A', 'B', 'C', 'D'],
    'vendas': [100, 200, 150, 300]
}

df = pd.DataFrame(dados)

# Visualizando
print(df.head())

df.plot(kind='bar', x='produto', y='vendas')
plt.show()
