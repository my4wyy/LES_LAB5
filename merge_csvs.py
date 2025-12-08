import sys
import pandas as pd

if len(sys.argv) != 4:
    print("Uso: python merge_csvs.py rest.csv graphql.csv saida.csv")
    sys.exit(1)

rest = pd.read_csv(sys.argv[1])
gql  = pd.read_csv(sys.argv[2])

df = pd.concat([rest, gql], ignore_index=True)
df.to_csv(sys.argv[3], index=False)

print("Arquivo mesclado salvo como:", sys.argv[3])
