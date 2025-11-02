import pandas as pd
import numpy as np
from scipy import stats
import json

# --- Configurações do Estudo ---
NIVEL_SIGNIFICANCIA_ALFA = 0.05

# Padrões de Qualidade Alvo (H0) conforme sua Metodologia [cite: 4, 5]
PADROES_ALVO = {
    'peso_kg': 0.1400,
    'diametro_interno_mm': 25.00,
    'diametro_externo_mm': 52.00,
    'largura_mm': 15.00
}

# --- 1. Carregamento dos Dados ---
try:
    df = pd.read_json('rolamentos_lote.json')
    n_amostra = len(df)
    print(f"✅ Lote de {n_amostra} registros carregado para análise.")
except FileNotFoundError:
    print("\n❌ ERRO: Arquivo 'rolamentos_lote.json' não encontrado!")
    print("Certifique-se de que o arquivo JSON foi gerado e está no diretório correto.")
    exit()

print("\n" + "=" * 70)
print("RELATÓRIO DE CONTROLE DE QUALIDADE ESTATÍSTICO")
print("=" * 70)

# Estruturas para armazenar os resultados para as tabelas do relatório
resultados_tendencia = []
resultados_dispersao = []
resultados_hipoteses = []
status_lote = "APROVADO" # Assumimos aprovado até que uma falha seja encontrada

# --- 2. e 3. Análise e Teste de Hipóteses para CADA VARIÁVEL ---
for variavel, mu0 in PADROES_ALVO.items():
    print(f"\n--- ANÁLISE DA VARIÁVEL: {variavel.upper()} ---")

    # --- Estatísticas Descritivas ---
    media_amostral = df[variavel].mean()
    mediana = df[variavel].median()
    # Arredondamos para simplificar a Moda, já que os dados são contínuos e gerados aleatoriamente
    moda = df[variavel].round(4).mode().iloc[0] 

    desvio_padrao = df[variavel].std()
    variancia = df[variavel].var()
    coeficiente_variacao = (desvio_padrao / media_amostral) * 100
    
    # --- Teste de Hipóteses ---
    estatistica_teste, p_valor = stats.ttest_1samp(
        a=df[variavel], 
        popmean=mu0, 
        alternative='two-sided' 
    )

    # --- Decisão ---
    if p_valor <= NIVEL_SIGNIFICANCIA_ALFA:
        decisao = "REJEITAR H0"
        status = "REPROVADO"
        # Se qualquer métrica falhar, o lote inteiro falha
        status_lote = "REPROVADO" 
    else:
        decisao = "NÃO REJEITAR H0"
        status = "APROVADO"

    print(f"  > Média (X̄): {media_amostral:.6f} | Mediana: {mediana:.6f} | Moda: {moda:.6f}")
    print(f"  > Desvio Padrão (s): {desvio_padrao:.6f} | Coef. Variação: {coeficiente_variacao:.4f} %")
    print(f"  > Valor-p: {p_valor:.6f} | Decisão: {decisao}")
    print("-" * 35)

    # --- Preenchendo as Tabelas de Resultados ---
    
    # Tabela de Tendência Central
    resultados_tendencia.append({
        'Característica': variavel.replace('_', ' ').title(),
        'Padrão (μ0)': f"{mu0:.4f}" if variavel == 'peso_kg' else f"{mu0:.2f}",
        'Média (X̄)': f"{media_amostral:.6f}",
        'Mediana (Me)': f"{mediana:.6f}",
        'Moda (Mo)': f"{moda:.6f}"
    })
    
    # Tabela de Dispersão
    resultados_dispersao.append({
        'Característica': variavel.replace('_', ' ').title(),
        'Desvio Padrão (s)': f"{desvio_padrao:.6f}",
        'Variância (s²)': f"{variancia:.9f}",
        'Coef. Variação (%)': f"{coeficiente_variacao:.4f}"
    })

    # Tabela de Hipóteses
    resultados_hipoteses.append({
        'Característica': variavel.replace('_', ' ').title(),
        'Padrão (μ0)': f"{mu0}",
        'Estatística t': f"{estatistica_teste:.4f}",
        'Valor-p': f"{p_valor:.6f}",
        'Decisão': decisao,
        'Status Qualidade': status
    })

# --------------------------------------------------------------------------
# Impressão das Tabelas Resumo para o Relatório (Copiar e Colar)
# --------------------------------------------------------------------------

print("\n\n" + "=" * 70)
print("TABELAS RESUMO PARA O RELATÓRIO")
print("=" * 70)

# Tabela 1: Tendência Central
print("\n### Tabela 1: Medidas de Tendência Central")
print(pd.DataFrame(resultados_tendencia).to_markdown(index=False))

# Tabela 2: Dispersão
print("\n### Tabela 2: Medidas de Dispersão")
print(pd.DataFrame(resultados_dispersao).to_markdown(index=False))

# Tabela 3: Teste de Hipóteses
print("\n### Tabela 3: Resultados do Teste de Hipóteses (α=0,05)")
print(pd.DataFrame(resultados_hipoteses).to_markdown(index=False))


# --- Conclusão Final (Etapa 4) ---
print("\n" + "=" * 70)
print("INFERÊNCIA E DECISÃO FINAL DO LOTE")
print("=" * 70)

if status_lote == "REPROVADO":
    reprovadas = [res['Característica'] for res in resultados_hipoteses if res['Status Qualidade'] == 'REPROVADO']
    print(f"Status Final do Lote: REPROVADO")
    print(f"\nInferência: O lote foi REPROVADO, pois a(s) métrica(s) {', '.join(reprovadas)} demonstrou(ram) que sua média é estatisticamente diferente do padrão de qualidade (H0 rejeitada).")
else:
    print(f"Status Final do Lote: APROVADO")
    print("\nInferência: Não houve rejeição da Hipótese Nula em nenhuma das quatro métricas. Concluímos que a média do lote está em conformidade com o padrão de qualidade, com 95% de confiança.")