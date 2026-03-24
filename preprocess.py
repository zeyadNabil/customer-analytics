import sys
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import subprocess

df = pd.read_csv(sys.argv[1])

df = df.drop_duplicates()

for col in df.columns:
    if df[col].dtype != 'object':
        df[col] = df[col].fillna(0)
    else:
        df[col] = df[col].fillna("unknown")

for col in df.select_dtypes(include=['object']):
    df[col] = df[col].astype('category').cat.codes

scaler = StandardScaler()
df[df.columns] = scaler.fit_transform(df)

pca = PCA(n_components=2)
data = pca.fit_transform(df)

df = pd.DataFrame(data, columns=["PC1", "PC2"])

df["PC1_bin"] = pd.cut(df["PC1"], bins=3, labels=[0,1,2])

df.to_csv("data_preprocessed.csv", index=False)

print("Preprocessing done!")

subprocess.run(["python", "analytics.py", "data_preprocessed.csv"])
