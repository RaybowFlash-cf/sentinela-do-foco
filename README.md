# Sentinela do Foco

Pomodoro com termômetro de distração: a cada sessão você registra quantas vezes
perdeu o foco, e o Sentinela transforma isso num relatório de carga mental —
não só de tempo estudado, mas de **qualidade de atenção**.

## Ideia inédita

Apps de foco medem minutos. Ninguém mede o custo cognitivo das interrupções.
Aqui, 25 min com 8 distrações valem menos que 25 min com 1 — e o relatório
mostra seu padrão semanal disso.

## Como rodar

```powershell
python sentinela.py            # demo com semana fictícia
python sentinela.py --real --minutos 25 --distracoes 3
```

## Stack

Python 3 stdlib. As sessões reais são salvas em `sessoes.json` ao lado do script.

## Próximos passos

- Timer real com sino e registro ao fim de cada ciclo
- Exportar relatório semanal em Markdown
- Meta de "atenção limpa": sessões com 0-1 distrações
