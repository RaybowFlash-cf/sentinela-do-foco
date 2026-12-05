#!/usr/bin/env python3
"""Sentinela do Foco: sessões de estudo com medição de distrações."""
import argparse
import json
from datetime import datetime, timedelta
from pathlib import Path

LOG = Path(__file__).with_name("sessoes.json")


def load() -> list:
    if LOG.exists():
        return json.loads(LOG.read_text(encoding="utf-8"))
    return []


def save(items: list) -> None:
    LOG.write_text(json.dumps(items, indent=2, ensure_ascii=False), encoding="utf-8")


def score(minutos: int, distracoes: int) -> float:
    # atenção efetiva: cada distração "rouba" ~2 min de retomada cognitiva
    return max(0.0, (minutos - 2 * distracoes) / minutos * 100) if minutos else 0.0


def report(items: list) -> None:
    if not items:
        print("Nenhuma sessão registrada.")
        return
    total_min = sum(s["minutos"] for s in items)
    total_distr = sum(s["distracoes"] for s in items)
    media = sum(score(s["minutos"], s["distracoes"]) for s in items) / len(items)
    limpas = sum(1 for s in items if s["distracoes"] <= 1)
    print(f"Sessões: {len(items)} | Minutos: {total_min} | Distrações: {total_distr}")
    print(f"Atenção média: {media:.0f}/100 | Sessões limpas (<=1 distração): {limpas}")
    pior = max(items, key=lambda s: s["distracoes"])
    print(f"Pior sessão: {pior['data']} ({pior['minutos']} min, {pior['distracoes']} distrações)")


def main() -> int:
    ap = argparse.ArgumentParser(description="Sentinela do Foco")
    ap.add_argument("--demo", action="store_true", help="gera semana fictícia e relata")
    ap.add_argument("--real", action="store_true", help="registra uma sessão real")
    ap.add_argument("--minutos", type=int, default=25)
    ap.add_argument("--distracoes", type=int, default=0)
    args = ap.parse_args()

    if args.real:
        items = load()
        items.append({
            "data": datetime.now().isoformat(timespec="minutes"),
            "minutos": args.minutos,
            "distracoes": args.distracoes,
        })
        save(items)
        print("Sessão registrada.")
        report(items)
        return 0

    demo = [
        {"data": (datetime.now() - timedelta(days=d)).date().isoformat(),
         "minutos": m, "distracoes": x}
        for d, (m, x) in enumerate([(25, 1), (50, 4), (25, 0), (50, 7), (25, 2)])
    ]
    print("=== Demo (semana fictícia) ===")
    report(demo)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
