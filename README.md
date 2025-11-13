# CSV Automation Project

A simple Python project that reads a CSV file, filters client data by city, and exports the filtered results into a new CSV.

## Features

* Reads a CSV file containing client information
* Filters clients by city (Rio de Janeiro)
* Counts how many clients match the filter
* Exports a new CSV file with filtered results
* Beginner-friendly and easy to customize

## How to Run

```bash
pip install pandas
python automacao_csv_clientes.py
```

## Example Output

```
Total: 3 clients from Rio de Janeiro.
```

## Code

```python
import pandas as pd

df = pd.read_csv("clientes.csv")
filtrados = df[df["cidade"] == "Rio de Janeiro"]

filtrados.to_csv("clientes_filtrados.csv", index=False)

print(f"Total: {len(filtrados)} clients from Rio de Janeiro.")
```

## Technologies

* Python
* CSV data handling
* Pandas library
