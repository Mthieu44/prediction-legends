# FF15 · Predicting pro League of Legends wins at 15 minutes

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Mthieu44/prediction-legends/blob/main/notebooks/FF15_phase1.ipynb)

Team project (team **FF15**, two students) for the *Apprentissage Automatique* course at IMT Atlantique (B. Said).

## Goal
Binary classification: predict whether a professional League of Legends team wins the game (`result`) using **only the
state of the game at 15 minutes**: context (league, side, patch, split, playoffs), gold / XP / CS / kills at 10 and 15
minutes for both teams, and early objectives decided before 15:00 (first blood, first dragon, void grubs, turret plates).
End-of-game statistics are excluded to avoid data leakage. The literature reports about 75 % accuracy at 15 minutes.

## Dataset
- Source: [Oracle's Elixir match data downloads](https://oracleselixir.com/tools/downloads) (Tim Sevenhuysen, from Riot's
  official match history), file `2026_LoL_esports_match_data_from_OraclesElixir.csv`: 119,160 rows × 165 columns,
  ~9,930 professional games from 44 leagues.
- The raw file (~80 MB, 12 rows per game) is not versioned (`data/raw/` is git-ignored). `src/make_processed.py` keeps the
  2 team rows per game and the columns known at 15 minutes and writes `data/processed/lol_team_15min.csv` (~8 MB), which the
  notebooks load directly from GitHub.

To rebuild the light file: download the yearly CSV(s) from Oracle's Elixir into `data/raw/`, then run
`python src/make_processed.py` from the repository root.

## Repository structure
```
data/
  raw/          raw Oracle's Elixir CSV(s), git-ignored
  processed/    lol_team_15min.csv, light team-level dataset used by the notebooks
notebooks/
  FF15_phase1.ipynb              phase 1: EDA, unsupervised exploration, preprocessing, baseline & ensemble models
  FF15_what_did_not_work.ipynb   experiments that did not improve the models
src/
  make_processed.py              raw -> processed dataset
```

## Open the notebooks in Google Colab
| Notebook | |
|---|---|
| Phase 1 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Mthieu44/prediction-legends/blob/main/notebooks/FF15_phase1.ipynb) |
| What did not work | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Mthieu44/prediction-legends/blob/main/notebooks/FF15_what_did_not_work.ipynb) |

The notebooks run end to end on Colab with no setup: the data are read from this repository and every library is
pre-installed. All random seeds are fixed to 42.

## Status
- **Phase 1** (due Nov. 29): EDA and unsupervised exploration, preprocessing and game-grouped train/validation/test
  splits, baseline results with regularised linear and ensemble models.
