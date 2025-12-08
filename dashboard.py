import pandas as pd
import matplotlib.pyplot as plt

# ===========================
#  Carregar dados
# ===========================
df = pd.read_csv("results_all.csv")

# remover erros
df = df[df["tempo_ms"].notna()]

# ===========================
#  Tabela resumo por consulta
# ===========================
summary = df.groupby(["metodo", "consulta"]).agg({
    "tempo_ms": ["mean", "std"],
    "tamanho_bytes": ["mean", "std"]
})

print("\n========= TABELA RESUMO =========\n")
print(summary)

summary.to_csv("dashboard_summary.csv")
print("\nArquivo salvo: dashboard_summary.csv")

# ===========================
#  GRÁFICO 1 — Tempo médio por consulta (REST vs GraphQL)
# ===========================
plt.figure(figsize=(10,6))

tempo_mean = df.groupby(["consulta", "metodo"])["tempo_ms"].mean().unstack()

tempo_mean.plot(kind="bar")
plt.title("Tempo médio (ms) por consulta")
plt.xlabel("Consulta")
plt.ylabel("Tempo (ms)")
plt.legend(title="Método")
plt.tight_layout()
plt.savefig("dashboard_tempo_medio.png")
plt.close()

# ===========================
#  GRÁFICO 2 — Tamanho médio por consulta
# ===========================
plt.figure(figsize=(10,6))

tam_mean = df.groupby(["consulta", "metodo"])["tamanho_bytes"].mean().unstack()

tam_mean.plot(kind="bar")
plt.title("Tamanho médio da resposta (bytes)")
plt.xlabel("Consulta")
plt.ylabel("Bytes")
plt.legend(title="Método")
plt.tight_layout()
plt.savefig("dashboard_tamanho_medio.png")
plt.close()

# ===========================
#  GRÁFICO 3 — Boxplot geral tempo
# ===========================
plt.figure(figsize=(10,6))
df.boxplot(column="tempo_ms", by="metodo")
plt.title("Distribuição do tempo de resposta")
plt.suptitle("")
plt.ylabel("Tempo (ms)")
plt.tight_layout()
plt.savefig("dashboard_boxplot_tempo.png")
plt.close()

# ===========================
#  GRÁFICO 4 — Boxplot geral tamanho
# ===========================
plt.figure(figsize=(10,6))
df.boxplot(column="tamanho_bytes", by="metodo")
plt.title("Distribuição do tamanho das respostas")
plt.suptitle("")
plt.ylabel("Bytes")
plt.tight_layout()
plt.savefig("dashboard_boxplot_tamanho.png")
plt.close()

print("\nDashboard gerado com sucesso!")
print("Imagens salvas:")
print("- dashboard_tempo_medio.png")
print("- dashboard_tamanho_medio.png")
print("- dashboard_boxplot_tempo.png")
print("- dashboard_boxplot_tamanho.png")
