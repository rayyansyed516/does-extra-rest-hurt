"""Does extra rest hurt college football teams?

Works out each team's days off before every game, turns Elo ratings into win
chances, and compares expected wins with actual wins. Usage: python rest.py
"""
import numpy as np
import pandas as pd


def load():
    return pd.read_csv("data/games.csv", parse_dates=["date"])


def add_rest(games):
    """Days since each team's last game that season. Needs one row per team per game."""
    rows = pd.concat([
        games[["game_id", "season", "date", f"{side}_team"]].rename(columns={f"{side}_team": "team"})
        for side in ("home", "away")
    ]).sort_values("date")
    rows["rest"] = rows.groupby(["season", "team"])["date"].diff().dt.days
    for side in ("home", "away"):
        games = games.merge(
            rows[["game_id", "team", "rest"]].rename(columns={"team": f"{side}_team", "rest": f"{side}_rest"}),
            on=["game_id", f"{side}_team"], how="left")
    return games


def from_rested_side(games):
    """Turn each game around so it is seen from the team with more rest."""
    home = games["home_rest"] > games["away_rest"]

    def pick(col, rested=True):
        return np.where(home == rested, games[f"home_{col}"], games[f"away_{col}"])

    r = pd.DataFrame({
        "season": games["season"].values, "notes": games["notes"].fillna("").values,
        "rested": pick("team"), "other": pick("team", False),
        "extra": pick("rest") - pick("rest", False),
        "points": pick("points"), "other_points": pick("points", False),
        "elo": pick("pregame_elo"), "other_elo": pick("pregame_elo", False)})
    r["chance"] = 1 / (1 + 10 ** ((r["other_elo"] - r["elo"]) / 400))
    r["won"] = r["points"] > r["other_points"]
    return r


def postseason():
    g = add_rest(load())
    g = g[(g["season_type"] == "postseason") & (g["home_division"] == "fbs") & (g["away_division"] == "fbs")]
    g = g.dropna(subset=["home_points", "away_points", "home_rest", "away_rest",
                         "home_pregame_elo", "away_pregame_elo"])
    return from_rested_side(g)


def groups():
    """The eight playoff byes, then every other game split by the size of the rest gap."""
    r = postseason()
    bye = r["notes"].str.contains("Playoff Quarterfinal") & (r["season"] >= 2024)
    other = r[~bye]
    return {
        "Playoff teams with a bye": r[bye],
        "3 to 9 extra days": other[other["extra"].between(3, 9)],
        "10 or more extra days": other[other["extra"] >= 10],
    }


def is_army_navy(r):
    return r["other"].isin(["Army", "Navy"])


def summary(r):
    spread = 1.96 * np.sqrt((r["chance"] * (1 - r["chance"])).sum())
    e = r["chance"].sum()
    return {"games": len(r), "won": int(r["won"].sum()), "expected": round(e, 1),
            "luck_low": round(e - spread, 1), "luck_high": round(e + spread, 1)}


if __name__ == "__main__":
    g = groups()
    big = g["10 or more extra days"]
    g["  against Army or Navy"] = big[is_army_navy(big)]
    g["  against anyone else"] = big[~is_army_navy(big)]
    print(pd.DataFrame({k: summary(v) for k, v in g.items()}).T.to_string())
