import pandas as pd

df = pd.read_csv("clientes.csv")
filtrados = df[df["cidade"] == "Rio de Janeiro"]

filtrados.to_csv("clientes_filtrados.csv", index=False)

print(f"Total: {len(filtrados)} clientes do RJ.")
