```python
import pandas as pd
import matplotlib.pyplot as plt

data = {'IT': 120, 'HR': 80, 'Finance': 60}
df = pd.Series(data)

plt.figure(figsize=(8, 6))
df.plot(kind='bar', color=['skyblue', 'orange', 'green'])
plt.title('Audit Completion by Department')
plt.xlabel('Department')
plt.ylabel('Number of Audits')
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig('output.png')
```