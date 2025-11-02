import numpy as np
import json

# Parâmetros do Rolamento 6205
N_REGISTROS = 10000 

# Definindo as Médias (µ0) e Desvios Padrão (σ) para simulação
# PESO (KG)
MU_PESO = 0.1400  # 140.0 gramas
SIGMA_PESO = 0.001 # 1.0 grama de desvio

# DIMENSÕES (MM)
MU_DI = 25.000
MU_DE = 52.000
MU_LARGURA = 15.000
SIGMA_DIM = 0.005 # 5 mícrons (tolerância muito apertada)

# Gerando os dados simulados
np.random.seed(42) # Para resultados reproduzíveis

dados = []
for i in range(1, N_REGISTROS + 1):
    peca = {
        "id_peca": i,
        # np.random.normal(média, desvio_padrão)
        "peso_kg": np.random.normal(MU_PESO, SIGMA_PESO),
        "diametro_interno_mm": np.random.normal(MU_DI, SIGMA_DIM),
        "diametro_externo_mm": np.random.normal(MU_DE, SIGMA_DIM),
        "largura_mm": np.random.normal(MU_LARGURA, SIGMA_DIM)
    }
    dados.append(peca)

# Salvar em arquivo JSON
with open('rolamentos_lote.json', 'w') as f:
    json.dump(dados, f, indent=2)

print(f"Arquivo 'rolamentos_lote.json' com {N_REGISTROS} registros criado com sucesso!")

# Para rodar a análise, use o código Python sugerido acima.