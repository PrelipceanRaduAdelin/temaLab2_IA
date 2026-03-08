import pandas as pd
import seaborn as sns

tips = sns.load_dataset('tips')

print("====================================")
print(f"Dimensiune dataset: {tips.shape}")
print("------------------------------------")
print(f"Tipuri de date:\n{tips.dtypes}")
print("------------------------------------")
print(f"Statistici descriptive:\n{tips.describe()}")

print("====================================")
print("Bacsis mediu per zi:")
print(tips.groupby('day', observed=True).mean(numeric_only=True)['tip'])
print("------------------------------------")
print("Bacsis mediu per sex:")
print(tips.groupby('sex', observed=True).mean(numeric_only=True)['tip'])

print("====================================")
tips_copie = tips.copy()
tips_copie['procent_bacsis'] = (tips_copie['tip'] / tips_copie['total_bill']) * 100
print("Cele mai generoase 5 mese:")
print(tips_copie.nlargest(5, 'procent_bacsis')[['total_bill', 'tip', 'procent_bacsis']])

print("====================================")
print("Numar mese per zi si categorie de fumatori:")
print(tips.groupby(['day', 'smoker'], observed=True).size())
print("====================================")