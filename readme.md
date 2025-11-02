# 📈 Análise Estatística Aplicada ao Controle de Qualidade Industrial

## ⚙️ Estudo de Caso: Validação de Lote de Rolamentos de Esferas

Este projeto demonstra a aplicação de fundamentos de **Estatística Descritiva** e **Teste de Hipóteses (Inferência Estatística)** para monitorar e validar a qualidade de um lote de peças industriais. Utilizando uma simulação de **$10.000$ registros**, o estudo infere se um lote de rolamentos está em conformidade com as especificações técnicas da Engenharia.

---

## 🎯 Objetivo do Projeto

Realizar uma análise estatística amostral para decidir, com um nível de confiança de **95%** ($\alpha = 0,05$), se a produção de um lote de **$10.000$ rolamentos** atende aos padrões de peso e dimensionais pré-estabelecidos.

### 🌟 Entregáveis Estatísticos

1.  **Amostragem:** Simulação de um lote de $10.000$ unidades para garantir a viabilidade da análise em alta escala.
2.  **Estatísticas Descritivas:** Cálculo de Medidas de Tendência Central (Média, Mediana, Moda) e Dispersão (Desvio Padrão e Coeficiente de Variação) para 4 características.
3.  **Teste de Hipóteses (Teste t de 1 Amostra):** Comparação da média amostral ($\bar{X}$) com o padrão ($\mu_0$), utilizando as Hipóteses $H_0$ e $H_1$.
4.  **Inferência Estatística:** Decisão final de **Aprovação ou Reprovação** do lote baseada no Valor-p.

---

## 🛠️ Tecnologias e Dependências

Este projeto foi desenvolvido utilizando o ambiente Python para a geração de dados e a realização das análises estatísticas complexas, fundamentais na área de **Big Data & Analytics**.

### Requisitos Mínimos

| Ferramenta | Uso |
| :--- | :--- |
| **Python 3.x** | Linguagem principal de programação. |
| **VS Code (ou IDE similar)** | Para desenvolvimento e execução dos scripts. |
| **Biblioteca `pandas`** | Estruturação e manipulação dos dados (DataFrames). |
| **Biblioteca `numpy`** | Geração da base de dados simulada e cálculos numéricos. |
| **Biblioteca `scipy`** | Execução do Teste t de Hipóteses (`ttest_1samp`). |

Para instalar as bibliotecas necessárias, utilize o seguinte comando:

```bash
pip install pandas numpy scipy
```

---

## 📂 Estrutura do Projeto

O projeto é composto pelos seguintes arquivos principais:

| Arquivo | Função |
| :--- | :--- |
| `rolamentos_lote.json` | **Base de Dados.** Contém os $10.000$ registros simulados, representando a amostra do lote. |
| `analise_qualidade_completa.py` | **Script de Análise Principal.** Realiza os cálculos de estatística descritiva e o Teste de Hipóteses para todas as 4 métricas de qualidade, gerando as tabelas de resumo. |
| `dataset.py` | **Script para gerar base de dados.**  Cria dados um arquivo json com 10000 dados aleatórios para análise. Não se esqueça de alterar o nome do arquivo em analise.py, caso altere o json.
| `README.md` | Documentação do projeto. |

---

## 📝 Métricas de Qualidade Analisadas ($\mu_0$)

As Hipóteses Nulas ($H_0$) do Teste de Hipóteses são baseadas nos seguintes padrões de qualidade, definidos pela Engenharia:

| Característica | Padrão Alvo ($\mu_0$) |
| :--- | :--- |
| **Peso** | $0.1400$ kg |
| **Diâmetro Interno** | $25.00$ mm |
| **Diâmetro Externo** | $52.00$ mm |
| **Largura** | $15.00$ mm |

---

## 🧑‍💻 Desenvolvedor

| Nome | Curso | Ano |
| :--- | :--- | :--- |
| **Marcus Vinicius Candido de Oliveira** | 2ADS | 2025 |