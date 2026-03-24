import sys
import pandas as pd
import subprocess

df = pd.read_csv(sys.argv[1])

open("insight1.txt","w").write("Mean PC1: "+str(df["PC1"].mean()))
open("insight2.txt","w").write("Mean PC2: "+str(df["PC2"].mean()))
open("insight3.txt","w").write("Total rows: "+str(len(df)))

print("Analytics done!")

subprocess.run(["python", "visualize.py", sys.argv[1]])
