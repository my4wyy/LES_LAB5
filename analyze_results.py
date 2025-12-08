import sys
import os
import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
from scipy.stats import norm

def mkdir(p):
    if not os.path.exists(p):
        os.makedirs(p)

if len(sys.argv) != 2:
    print("Uso: python analyze_results.py results_all.csv")
    sys.exit(1)

df = pd.read_csv(sys.argv[1])
df = df[df["tempo_ms"].notna()]  # remove erros

consultas = df["consulta"].unique()
metricas = ["tempo_ms", "tamanho_bytes"]

mkdir("plots")
resultados = []

for consulta in consultas:
    for metrica in metricas:

        rest = df[(df["metodo"] == "REST") & (df["consulta"] == consulta)][metrica].values
        gql  = df[(df["metodo"] == "GraphQL") & (df["consulta"] == consulta)][metrica].values

        # pareamento
        n = min(len(rest), len(gql))
        rest = rest[:n]
        gql = gql[:n]

        if n < 3:
            continue

        diff = rest - gql

        # Teste de normalidade
        shapiro_p = stats.shapiro(diff).pvalue

        if shapiro_p >= 0.05:
            test = "t-test pareado"
            stat, p = stats.ttest_rel(rest, gql)
            effect = diff.mean() / diff.std() if diff.std() > 0 else float("nan")
        else:
            test = "Wilcoxon"
            stat, p = stats.wilcoxon(rest, gql)
            z = norm.isf(p/2)
            effect = abs(z) / np.sqrt(n)

        resultados.append({
            "consulta": consulta,
            "metrica": metrica,
            "media_rest": rest.mean(),
            "media_gql": gql.mean(),
            "diff": diff.mean(),
            "teste": test,
            "p": p,
            "tamanho_efeito": effect
        })

        # Gráficos
        plt.figure()
        plt.boxplot([rest, gql], tick_labels=["REST", "GraphQL"])
        plt.title(f"{consulta} - {metrica}")
        plt.savefig(f"plots/{consulta}_{metrica}.png")
        plt.close()

# --- SALVAR RESULTADOS ---
df_summary = pd.DataFrame(resultados)
df_summary.to_csv("summary_results.csv", index=False)

print("\nResumo salvo em summary_results.csv")
print("Gráficos gerados em: ./plots/")
