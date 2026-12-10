# Previsão de Gastos | Protótipo Orçamentário

> **Status:** versão beta demonstrativa  
> **Escopo:** estudo independente com dados financeiros sintéticos. Nenhuma informação de empresa real é utilizada.

Protótipo de análise de gastos mensais por categoria, com consolidação dos valores, identificação de tendência e projeção exploratória para os três meses seguintes. A proposta é demonstrar uma etapa inicial de apoio ao planejamento orçamentário, sem reproduzir estrutura, contas ou indicadores de qualquer organização.

## Objetivo

Transformar lançamentos fictícios em uma visão mensal consolidada e estimar uma linha de referência para o planejamento de curto prazo.

## O que esta versão entrega

- Base sintética com quatro categorias de despesa.
- Consolidação dos valores por mês.
- Avaliação exploratória usando os últimos seis meses como período de teste.
- Projeção linear simples para três meses.
- Faixa ilustrativa de cenário com variação de -5% e +5%.
- Exportação da previsão em CSV e gráfico.

## Tecnologias

- Python
- Pandas
- NumPy
- Matplotlib

## Estrutura

```text
predicao-gastos-empresa/
├── data/
│   ├── gastos_sinteticos.csv
│   └── README.md
├── docs/
│   └── metodologia.md
├── outputs/
│   └── .gitkeep
├── src/
│   └── main.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Como executar

Requer Python 3.10 ou superior.

```bash
python -m venv .venv
```

Ative o ambiente virtual e instale as dependências:

```bash
pip install -r requirements.txt
python src/main.py
```

O script cria `outputs/previsao_gastos.csv` e `outputs/previsao_gastos.png`.

## Metodologia resumida

A primeira etapa soma os gastos de todas as categorias por mês. Em seguida, uma reta é ajustada sobre a série mensal consolidada. A projeção é comparada com os seis meses reservados para uma avaliação simples. Por fim, são calculados dois cenários ilustrativos aplicando uma variação de 5% sobre a projeção central.

A faixa de cenários não é um intervalo estatístico de confiança. Ela é apenas um recurso simples para mostrar como pequenas variações podem afetar o planejamento.

## Privacidade e anonimização

Os registros são inteiramente artificiais. Categorias e valores foram criados exclusivamente para demonstrar a lógica do protótipo. Não há dados contábeis, contratos, fornecedores, centros de custo ou qualquer referência a uma empresa real.

## Próximos passos

1. Separar despesas recorrentes e não recorrentes.
2. Comparar a tendência linear com médias móveis.
3. Tratar sazonalidade e eventos pontuais.
4. Permitir cenários parametrizados pelo usuário.

## Aviso

Protótipo educacional de análise orçamentária. As projeções não representam orçamento real, não substituem análise financeira e não devem ser utilizadas como previsão oficial.
