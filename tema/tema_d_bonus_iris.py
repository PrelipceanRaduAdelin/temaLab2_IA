import matplotlib.pyplot as plt
import seaborn as sns

iris = sns.load_dataset('iris')

pairplot = sns.pairplot(iris, hue='species', diag_kind='kde')
pairplot.fig.suptitle('Pairplot Dataset Iris', y=1.02, fontsize=16)
pairplot.savefig('pairplot_iris.png', dpi=150, bbox_inches='tight')
plt.show()

fig, axes = plt.subplots(1, 4, figsize=(20, 5))
fig.suptitle('Violinplots pentru Dataset Iris', fontsize=16, fontweight='bold')

variabile = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
for i, var in enumerate(variabile):
    sns.violinplot(data=iris, x='species', y=var, hue='species', split=False, ax=axes[i], legend=False)
    axes[i].set_title(f'Distributia {var}')
    axes[i].set_xlabel('Species')
    axes[i].set_ylabel(var)

plt.tight_layout()
plt.savefig('violinplots_iris.png', dpi=150, bbox_inches='tight')
plt.show()