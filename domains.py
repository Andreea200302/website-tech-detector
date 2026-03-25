import pandas as pd

df = pd.read_parquet("part-00000-66e0628d-2c7f-425a-8f5b-738bcd6bf198-c000.snappy.parquet")

# Salvează domeniile în domains.txt
with open("domains.txt", "w") as f:
    for domain in df["root_domain"]:
        f.write(domain + "\n")

print(f"Salvate {len(df)} domenii în domains.txt")