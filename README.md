# Can too much rest hurt a college football team?

In the 12-team college football playoff, the top four teams skip the first round. In the first two years, they won just **1 of their 8** next games. I checked if the long break was the reason.

A few extra days off didn't hurt. For a two-week gap, there aren't enough games to say.

![Games won compared with what the ratings expected](images/rest_gap.png)

## What I found

| Games where one team had more rest | Games | Rested team won | Ratings expected |
|---|---|---|---|
| Playoff teams with a bye, 2024 and 2025 | 8 | 1 | 3.7 |
| 3 to 9 extra days | 156 | 83 | 76.0 |
| 10 or more extra days | 20 | 3 | 8.0 |

The last row looked like proof that a long break hurts. Then I checked who those teams were playing.

![The 20 games with the biggest rest gaps](images/army_navy.png)

Army or Navy was the less rested team in 14 of the 20 games, and they won 13. They play each other in mid-December, after most teams have finished, so they go into bowl games with less time off.

That makes it impossible to tell if the long break was the problem, or if it was just Army and Navy. In the other 6 games, the rested team won 2, and the ratings expected 2.2.

## How it works

1. **Find the rest days.** The data has one row per game and doesn't say how rested anyone was. I split each game into two rows, one per team, sort by date, and count the days since each team's last game.
2. **Adjust for team strength.** A rested team can lose because it was the weaker team. I turn both teams' Elo ratings into a chance to win, then add up the chances to get expected wins.
3. **Compare.** I look at expected and actual wins for small gaps and big gaps, with the playoff byes kept separate.

## Limits

- Eight playoff games and 20 big-gap games are small samples.
- The Elo ratings come with the data. I didn't build them.
- They don't know about injuries, or players who skip bowl games.
- It covers postseason games between top-division (FBS) teams, from the 2014 season to December 29, 2026.

## Run it

```
pip install -r requirements.txt
python rest.py
python make_charts.py
```

- `rest.py`: rest days, win chances and results
- `make_charts.py`: the charts on this page
- `data/games.csv`: 11,320 games, with only the columns used here

## Data

Data: [SportsDataverse](https://github.com/sportsdataverse/cfbfastR-data), CC BY 4.0. I kept only the columns I needed and converted game times to Eastern dates.

I used AI tools to help write the code.
