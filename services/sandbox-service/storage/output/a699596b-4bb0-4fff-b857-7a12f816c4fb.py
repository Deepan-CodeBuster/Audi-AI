import matplotlib.pyplot as plt

values = [10, 20, 30]
labels = ['A', 'B', 'C']

plt.bar(labels, values)
plt.title('Test Chart')
plt.savefig('storage/output/test_chart.png')