import sys
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import subprocess

df = pd.read_csv(sys.argv[1])

plt.figure(figsize=(12,5))

plt.subplot(1,3,1)
plt.hist(df["PC1"])

plt.subplot(1,3,2)
plt.scatter(df["PC1"], df["PC2"])

plt.subplot(1,3,3)
sns.heatmap(df.corr(), annot=True)

plt.tight_layout()
plt.savefig("summary_plot.png")

print("Visualization done!")

subprocess.run(["python", "cluster.py", sys.argv[1]])
