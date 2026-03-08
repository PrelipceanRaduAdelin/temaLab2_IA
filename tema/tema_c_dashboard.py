import matplotlib.pyplot as plt
import seaborn as sns

tips = sns.load_dataset('tips')
fig, axes = plt.subplots(2, 2, figsize=(12, 10))
fig.suptitle('Dashboard Dataset Tips', fontsize=16, fontweight='bold')

culori = {'Male': '#3498db', 'Female': '#e74c3c'}
for sex, culoare in culori.items():
    subset = tips[tips['sex'] == sex]
    axes[0, 0].scatter(subset['total_bill'], subset['tip'], label=sex, color=culoare, alpha=0.7)
axes[0, 0].set_title('Total Bill vs Tip')
axes[0, 0].set_xlabel('Total Bill ($)')
axes[0, 0].set_ylabel('Tip ($)')
axes[0, 0].legend(title='Sex')

sns.boxplot(data=tips, x='day', y='total_bill', order=['Thur', 'Fri', 'Sat', 'Sun'], ax=axes[0, 1])
axes[0, 1].set_title('Distributia Total Bill per Zi')
axes[0, 1].set_xlabel('Ziua')
axes[0, 1].set_ylabel('Total Bill ($)')

sns.histplot(data=tips, x='tip', hue='time', kde=True, ax=axes[1, 0])
axes[1, 0].set_title('Distributia Bacsisului (Lunch vs Dinner)')
axes[1, 0].set_xlabel('Tip ($)')

sns.barplot(data=tips, x='day', y='tip', order=['Thur', 'Fri', 'Sat', 'Sun'], errorbar='ci', ax=axes[1, 1])
axes[1, 1].set_title('Bacsis Mediu per Zi')
axes[1, 1].set_xlabel('Ziua')
axes[1, 1].set_ylabel('Bacsis Mediu ($)')

plt.tight_layout()
plt.savefig('dashboard_tips.png', dpi=150, bbox_inches='tight')
plt.show()