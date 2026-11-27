"""Build the light, GitHub-friendly dataset from the raw Oracle's Elixir CSV(s).

Usage (from the repository root):
    python src/make_processed.py

Reads every data/raw/*_LoL_esports_match_data_from_OraclesElixir.csv, keeps only the
team-level rows (position == 'team', two rows per game) and the columns that are
either known at 15 minutes or needed for the analysis, and writes
data/processed/lol_team_15min.csv.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed" / "lol_team_15min.csv"

META = ["gameid", "datacompleteness", "league", "year", "split", "playoffs", "date",
        "game", "patch", "side", "teamname", "teamid", "result"]
DRAFT = ["firstPick"] + [f"ban{i}" for i in range(1, 6)] + [f"pick{i}" for i in range(1, 6)]
EARLY_OBJECTIVES = ["firstblood", "firstdragon", "void_grubs", "opp_void_grubs",
                    "turretplates", "opp_turretplates"]
BORDERLINE = ["firsttower", "firstherald"]
TIMELINE_STATS = ["gold", "xp", "cs", "opp_gold", "opp_xp", "opp_cs", "golddiff", "xpdiff",
                  "csdiff", "kills", "assists", "deaths", "opp_kills", "opp_assists", "opp_deaths"]
TIMELINE = [f"{s}at{m}" for m in (10, 15) for s in TIMELINE_STATS]
EDA_ONLY = ["gamelength"]

COLUMNS = META + DRAFT + EARLY_OBJECTIVES + BORDERLINE + TIMELINE + EDA_ONLY


def main():
    files = sorted(RAW_DIR.glob("*_LoL_esports_match_data_from_OraclesElixir.csv"))
    if not files:
        raise FileNotFoundError(f"No Oracle's Elixir CSV found in {RAW_DIR}")
    frames = [pd.read_csv(f, low_memory=False) for f in files]
    raw = pd.concat(frames, ignore_index=True)
    team = raw.loc[raw["position"] == "team", COLUMNS].reset_index(drop=True)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    team.to_csv(OUT, index=False)
    print(f"{len(files)} raw file(s), {raw.shape} -> {team.shape}, "
          f"{OUT.stat().st_size / 1e6:.1f} MB written to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
