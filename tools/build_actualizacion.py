#!/usr/bin/env python3
"""Digest de actualización: junta los cortes frescos de los repos hermanos.

Lee finance-analytics/outputs/market_refresh.json y
sports-analytics/docs/actualizacion-data.js (repos hermanos en el mismo
workspace) y escribe docs/actualizacion-data.js con lo mínimo para la
página digest. No descarga nada: las descargas viven en cada repo
herramienta, con su fuente y licencia declaradas ahí.
Uso: python3 tools/build_actualizacion.py
"""
from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WS = ROOT.parent


def main() -> None:
    fin = json.loads((WS / "finance-analytics/outputs/market_refresh.json").read_text())
    raw = (WS / "sports-analytics/docs/actualizacion-data.js").read_text()
    spo = json.loads(raw.removeprefix("window.ACTUALIZACION=").rstrip().rstrip(";"))
    lead, lag = fin["sectors"][0], fin["sectors"][-1]
    payload = {
        "meta": {"refreshed_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                 "market_cutoff": fin["meta"]["cutoff"]},
        "finance": {
            "leader": {"ticker": lead["ticker"], "name": lead["name"], "r3m": lead["r3m"]},
            "laggard": {"ticker": lag["ticker"], "name": lag["name"], "r3m": lag["r3m"]},
            "spy_r3m": fin["spy"]["r3m"],
            "vix": fin["vix"]["curve"][1]["value"],
            "vix_slope": fin["vix"]["slope_3m_minus_30d"],
            "mxn_diff_pp": fin["mxn_carry"]["diff_pp"],
            "mxn_diff_asof": fin["mxn_carry"]["diff_asof"],
            "mxn_spot_12m_pct": fin["mxn_carry"]["spot_chg_12m_pct"],
            "url": "https://eeramos.github.io/finance-analytics/market-refresh.html",
        },
        "sports": {
            "nfl_week": spo["nfl"]["week"], "nfl_games_in": spo["nfl"]["games_in"],
            "nfl_top_team": spo["nfl"]["week_teams"][0]["team"],
            "nfl_top_diff": spo["nfl"]["week_teams"][0]["diff"],
            "nba_best": spo["nba"]["best_record"]["name"],
            "nba_record": f"{spo['nba']['best_record']['wins']}-{spo['nba']['best_record']['losses']}",
            "f1_champion": spo["f1"]["champion"]["name"],
            "f1_margin": spo["f1"]["margin_pts"],
            "url": "https://eeramos.github.io/sports-analytics/actualizacion.html",
        },
    }
    (ROOT / "docs/actualizacion-data.js").write_text(
        "window.ACTUALIZACION=" + json.dumps(payload, ensure_ascii=False) + ";\n")
    print(json.dumps(payload, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
