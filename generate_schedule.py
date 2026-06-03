import json
import datetime
import random

venues = [
    "Los Angeles (SoFi Stadium)", "Mexico City (Estadio Azteca)", "Toronto (BMO Field)",
    "New York/New Jersey (MetLife Stadium)", "Miami (Hard Rock Stadium)", "Dallas (AT&T Stadium)",
    "Atlanta (Mercedes-Benz Stadium)", "Vancouver (BC Place)", "Seattle (Lumen Field)",
    "San Francisco (Levi's Stadium)", "Houston (NRG Stadium)", "Monterrey (Estadio BBVA)",
    "Guadalajara (Estadio Akron)", "Kansas City (Arrowhead Stadium)", "Philadelphia (Lincoln Financial Field)",
    "Boston (Gillette Stadium)"
]

groups = []
team_pool = ["Argentina", "Brazil", "France", "England", "Spain", "Germany", "Portugal", "Netherlands", "Italy", "Croatia", "Uruguay", "Morocco", "USA", "Colombia", "Mexico", "Senegal", "Japan", "Switzerland", "Denmark", "South Korea", "Australia", "Canada", "Ecuador", "Saudi Arabia", "Poland", "Wales", "Serbia", "Ghana", "Cameroon", "Iran", "Costa Rica", "Peru", "Chile", "Sweden", "Nigeria", "Egypt", "Algeria", "Ivory Coast", "Mali", "Turkey", "Ukraine", "Austria", "Hungary", "Scotland", "Czech Republic", "Norway", "Ireland", "Greece"]

teams_used = []
for i in range(12):
    group_name = f"Group {chr(65+i)}"
    group_teams = []
    for _ in range(4):
        team = random.choice([t for t in team_pool if t not in teams_used])
        teams_used.append(team)
        group_teams.append(team)
    groups.append({
        "name": group_name,
        "teams": group_teams
    })

# Ensure USA, Mexico, Canada are in Groups A, B, C respectively (for realism)
groups[0]['teams'][0] = "USA"
groups[1]['teams'][0] = "Mexico"
groups[2]['teams'][0] = "Canada"

matches = []
match_id = 1
start_date = datetime.date(2026, 6, 11)

times_ist = ["06:30 PM", "09:30 PM", "12:30 AM", "03:30 AM", "06:30 AM"]

# Group Stage: 72 matches
for day in range(15):
    current_date = start_date + datetime.timedelta(days=day)
    # usually 4-6 matches a day
    num_matches = 4 if day < 2 else (6 if day < 10 else 4)
    for _ in range(num_matches):
        if match_id > 72: break
        
        # Pick a random group for mock
        group = random.choice(groups)
        t1, t2 = random.sample(group['teams'], 2)
        
        matches.append({
            "id": match_id,
            "date": current_date.strftime("%Y-%m-%d"),
            "timeIST": random.choice(times_ist),
            "team1": t1,
            "team2": t2,
            "group": group['name'],
            "matchNumber": match_id,
            "venue": random.choice(venues),
            "stage": "Group Stage"
        })
        match_id += 1

# Knockout stages (32 matches left to make 104)
knockout_stages = [
    ("Round of 32", 16, 5),
    ("Round of 16", 8, 4),
    ("Quarterfinals", 4, 2),
    ("Semifinals", 2, 2),
    ("Third Place", 1, 1),
    ("Final", 1, 1)
]

current_date = start_date + datetime.timedelta(days=16)

for stage, num_games, days_for_stage in knockout_stages:
    games_per_day = max(1, num_games // days_for_stage)
    for day in range(days_for_stage):
        date_str = (current_date + datetime.timedelta(days=day)).strftime("%Y-%m-%d")
        for _ in range(games_per_day):
            if num_games == 0: break
            matches.append({
                "id": match_id,
                "date": date_str,
                "timeIST": random.choice(times_ist),
                "team1": f"TBD {match_id}A",
                "team2": f"TBD {match_id}B",
                "group": "Knockout",
                "matchNumber": match_id,
                "venue": random.choice(venues),
                "stage": stage
            })
            match_id += 1
            num_games -= 1
    current_date += datetime.timedelta(days=days_for_stage + 1)

# Sort by date and time
def sort_key(m):
    return m['date'] + " " + m['timeIST']
matches.sort(key=sort_key)

js_content = "export const matches = " + json.dumps(matches, indent=2) + ";\n\n"
js_content += "export const groups = " + json.dumps(groups, indent=2) + ";\n\n"
js_content += """export const localScreenings = [
  {
    id: 1,
    venue: 'Bocca Juniors Turf',
    location: 'Ezhara, Kannur',
    offer: 'Live Big Screen + Free entry for Club Members'
  },
  {
    id: 2,
    venue: 'Cafe De Kannur',
    location: 'Payyambalam Beach Road',
    offer: '10% off on all mocktails during the match'
  }
];\n"""

with open('src/data.js', 'w') as f:
    f.write(js_content)
