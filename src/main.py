from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'gastos_sinteticos.csv'
OUT = ROOT / 'outputs'
OUT.mkdir(exist_ok=True)


def main():
    df = pd.read_csv(DATA, parse_dates=['mes'])
    required = {'mes', 'categoria', 'valor'}
    if not required.issubset(df.columns):
        raise ValueError(f'Colunas obrigatórias: {sorted(required)}')
    if df[list(required)].isna().any().any() or (df['valor'] < 0).any():
        raise ValueError('Verifique campos vazios e valores negativos.')

    mensal = df.groupby('mes', as_index=False)['valor'].sum().sort_values('mes')
    mensal['indice'] = np.arange(len(mensal), dtype=float)
    treino, teste = mensal.iloc[:-6], mensal.iloc[-6:]
    coef = np.polyfit(treino['indice'], treino['valor'], 1)
    teste_pred = np.polyval(coef, teste['indice'])
    mae = float(np.mean(np.abs(teste['valor'].to_numpy() - teste_pred)))

    idx = np.arange(len(mensal), len(mensal) + 3, dtype=float)
    datas = pd.date_range(mensal['mes'].max() + pd.offsets.MonthBegin(1), periods=3, freq='MS')
    central = np.maximum(0, np.polyval(coef, idx))
    result = pd.DataFrame({'mes': datas, 'cenario_conservador': central * .95,
                           'projecao_central': central, 'cenario_alto': central * 1.05})
    result.to_csv(OUT / 'previsao_gastos.csv', index=False, float_format='%.2f')

    plt.figure(figsize=(10, 5))
    plt.plot(mensal['mes'], mensal['valor'], marker='o', label='Gasto mensal sintético')
    plt.plot(result['mes'], result['projecao_central'], '--o', label='Projeção central')
    plt.fill_between(result['mes'], result['cenario_conservador'], result['cenario_alto'], alpha=.2, label='Sensibilidade ±5%')
    plt.title('Gastos sintéticos e cenários exploratórios')
    plt.xlabel('Mês'); plt.ylabel('Unidades monetárias fictícias'); plt.legend(); plt.grid(alpha=.25)
    plt.tight_layout(); plt.savefig(OUT / 'previsao_gastos.png', dpi=150); plt.close()
    print(f'MAE exploratório no período de teste (6 meses): {mae:.2f}')
    print(result.to_string(index=False))


if __name__ == '__main__':
    main()
