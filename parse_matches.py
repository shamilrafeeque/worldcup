import json
import re

raw_data = """
June 12, 2026	12:30 a.m.	Mexico	South Africa	A	1	Estadio Azteca, Mexico City
June 12, 2026	07:30 a.m.	South Korea	UEFA Path D	A	2	Estadio Akron, Guadalajara
June 13, 2026	12:30 a.m.	Canada	UEFA Path A Winner	B	3	BMO Field, Toronto
June 13, 2026	06:30 a.m.	USA	Paraguay	D	4	SoFi Stadium, Los Angeles
June 13, 2026	12:30 a.m.	Qatar	Switzerland	B	5	Levi's Stadium, San Francisco Bay Area
June 14, 2026	03:30 a.m.	Brazil	Morocco	C	6	MetLife Stadium, New Jersey
June 14, 2026	06:30 a.m.	Haiti	Scotland	C	7	Gillette Stadium, Boston
June 14, 2026	09:30 a.m.	Australia	UEFA path 3 Winner	D	8	BC Place, Vancouver
June 14, 2026	10:30 p.m.	Germany	Curacao	E	9	NRG Stadium, Houston
June 15, 2026	01:30 a.m.	Netherlands	Japan	F	10	AT&T Stadium, Dallas
June 15, 2026	04:30 a.m.	Ivory Coast	Ecuador	E	11	Lincoln Financial Field, Philadelphia
June 15, 2026	07:30 a.m.	UEFA Path B Winner	Tunisia	F	12	Estadio BBVA, Monterrey
June 15, 2026	09:30 p.m.	Spain	Cape Verde	H	13	Mercedes-Benz Stadium, Atlanta
June 16, 2026	12:30 a.m.	Belgium	Egypt	G	14	Lumen Field, Seattle
June 16, 2026	03:30 a.m.	Saudi Arabian	Uruguay	H	15	Hard Rock Stadium, Miami
June 16, 2026	06:30 a.m.	Iran	New Zealand	G	16	SoFi Stadium, Los Angeles
June 17, 2026	12:30 a.m.	France	Senegal	I	17	MetLife Stadium, New Jersey
June 17, 2026	03:30 a.m.	IC Path 2 Winner	Norway	I	18	Gillette Stadium, Boston
June 17, 2026	06:30 a.m.	Argentina	Algeria	J	19	Arrowhead Stadium, Kansas City
June 17, 2026	09:30 a.m.	Austria	Jordan	J	20	Levi's Stadium, San Francisco Bay Area
June 17, 2026	10:30 p.m.	Portugal	Path 1 Winner	K	21	NRG Stadium, Houston
June 18, 2026	01:30 a.m.	England	Croatia	L	22	AT&T Stadium, Dallas
June 18, 2026	04:30 a.m.	Ghana	Panama	L	23	BMO Field, Toronto
June 18, 2026	07:30 a.m.	Uzbekistan	Colombia	K	24	Estadio Azteca, Mexico City
June 18, 2026	09:30 p.m.	UEFA Path D Winner	South Africa	A	25	Mercedes-Benz Stadium, Atlanta
June 19, 2026	12:30 a.m.	Switzerland	UEFA Path A Winner	B	26	SoFi Stadium, Los Angeles
June 19, 2026	03:30 a.m.	Canada	Qatar	B	27	BC Place, Vancouver
June 19, 2026	06:30 a.m.	Mexico	South Korea	A	28	Estadio Akron, Guadalajara
June 20, 2026	12:30 a.m.	USA	Australia	D	29	Lumen Field, Seattle
June 20, 2026	03:30 a.m.	Scotland	Morocco	C	30	Gillette Stadium, Boston
June 20, 2026	06:30 a.m.	Brazil	Haiti	C	31	Lincoln Financial Field, Philadelphia
June 20, 2026	09:30 a.m.	UEFA Patch C Winner	Paraguay	D	32	Levi's Stadium, San Francisco Bay Area
June 20, 2026	10:30 p.m.	Netherlands	UEFA Path B Winner	F	33	NRG Stadium, Houston
June 21, 2026	01:30 a.m.	Germany	Ivory Coast	E	34	BMO Field, Toronto
June 21, 2026	05:30 a.m.	Ecuador	Curacao	E	35	Arrowhead Stadium, Kansas City
June 21, 2026	09:30 a.m.	Tunisia	Japan	F	36	Estadio BBVA, Monterrey
June 21, 2026	09:30 p.m.	Spain	Saudi Arabia	H	37	Mercedes-Benz Stadium, Atlanta
June 22, 2026	12:30 a.m.	Belgium	Iran	G	38	SoFi Stadium, Los Angeles
June 22, 2026	03:30 a.m.	Uruguay	Cape Verde	H	39	Hard Rock Stadium, Miami
June 22, 2026	06:00 a.m.	New Zealand	Egypt	G	40	BC Place, Vancouver
June 22, 2026	10:30 p.m.	Argentina	Austria	J	41	AT&T Stadium, Dallas
June 23, 2026	02:30 a.m.	France	IC Path 2 Winner	I	42	Lincoln Financial Field, Philadelphia
June 23, 2026	05:30 a.m.	Norway	Senegal	I	43	MetLife Stadium, New Jersey
June 23, 2026	08:30 a.m.	Jordan	Algeria	J	44	Levi's Stadium, San Francisco Bay Area
June 23, 2026	10:30 p.m.	Portugal	Uzbekistan	K	45	NRG Stadium, Houston
June 24, 2026	12:30 a.m.	England	Ghana	L	46	Gillette Stadium, Boston
June 24, 2026	03:30 a.m.	Panama	Croatia	L	47	BMO Field, Toronto
June 24, 2026	06:30 a.m.	Colombia	IC Path 1 Winner	K	48	Estadio Akron, Guadalajara
June 25, 2026	06:30 a.m.	Switzerland	Canada	B	49	BC Place, Vancouver
June 25, 2026	12:30 a.m.	UEFA Path A Winner	Qatar	B	50	Lumen Field, Seattle
June 25, 2026	03:30 a.m.	Morocco	Haiti	C	51	Mercedes-Benz Stadium, Atlanta
June 25, 2026	03:30 a.m.	Scotland	Brazil	C	52	Hard Rock Stadium, Miami
June 25, 2026	06:30 a.m.	South Africa	South Korea	A	53	Estadio BBVA, Monterrey
June 25, 2026	06:30 a.m.	UEFA Path D Winner	Mexico	A	54	Estadio Azteca, Mexico City
June 26, 2026	01:30 a.m.	Curacao	Ivory Coast	E	55	Lincoln Financial Field, Philadelphia
June 26, 2026	01:30 a.m.	Ecuador	Germany	E	56	MetLife Stadium, New Jersey
June 26, 2026	04:30 a.m.	Tunisia	Netherlands	F	57	Arrowhead Stadium, Kansas City
June 26, 2026	04:30 a.m.	Japan	UEFA Path B Winner	F	58	AT&T Stadium, Dallas
June 26, 2026	07:30 a.m.	UEFA Path C Winner	USA	D	59	SoFi Stadium, Los Angeles
June 26, 2026	07:30 a.m.	Paraguay	Australia	D	60	Levi's Stadium, San Francisco Bay Area
June 26, 2026	12:30 a.m.	Norway	France	I	61	Gillette Stadium, Boston
June 27, 2026	12:30 a.m.	Senegal	IC Path 2 Winner	I	62	BMO Field, Toronto
June 27, 2026	05:30 a.m.	Cape Verde	Saudi Arabia	H	63	NRG Stadium, Houston
June 27, 2026	05:30 a.m.	Uruguay	Spain	H	64	Estadio Akron, Guadalajara
June 27, 2026	08:30 a.m.	New Zealand	Belgium	G	65	BC Place, Vancouver
June 27, 2026	08:30 a.m.	Egypt	Iran	G	66	Lumen Field, Seattle
June 28, 2026	02:30 a.m.	Panama	England	L	67	MetLife Stadium, New Jersey
June 28, 2026	02:30 a.m.	Croatia	Ghana	L	68	Lincoln Financial Field, Philadelphia
June 28, 2026	05:00 a.m.	Colombia	Portugal	K	69	Hard Rock Stadium, Miami
June 28, 2026	05:00 a.m.	IC Path 1 Winner	Uzbekistan	K	70	Mercedes-Benz Stadium, Atlanta
June 28, 2026	07:30 a.m.	Algeria	Austria	J	71	Arrowhead Stadium, Kansas City
June 28, 2026	07:30 a.m.	Jordan	Argentina	J	72	AT&T Stadium, Dallas
June 29, 2026	12:30 a.m.	WINNER OF A	RUNNERS OF B	Round of 32	73	SoFi Stadium, Los Angeles
June 29, 2026	12:00 p.m.	WINNERS OF E	A/B/C/D/F 3RD	Round of 32	74	NRG Stadium, Houston
June 30, 2026	02:00 a.m.	WINNERS OF F	RUNNERS OF C	Round of 32	75	Gillette Stadium, Boston
June 30, 2026	06:30 a.m.	WINNERS OF C	RUNNERS OF F	Round of 32	76	Estadio BBVA, Monterrey
June 30, 2026	10:30 p.m.	WINNERS OF I	C/D/F/G/H 3RD	Round of 32	77	AT&T Stadium, Dallas
July 1, 2026	02:20 a.m.	RUNNERS OF E	RUNNERS OF I	Round of 32	78	MetLife Stadium, New Jersey
July 1, 2026	06:30 a.m.	WINNERS OF A	C/F/H/I 3RD	Round of 32	79	Estadio Azteca, Mexico City
July 1, 2026	09:30 p.m.	WINNERS OF L	E/H/I/J/K 3RD	Round of 32	80	Mercedes-Benz Stadium, Atlanta
July 1, 2026	12:30 a.m.	WINNERS OF D	B/E/F/I/J 3RD	Round of 32	81	Lumen Field, Seattle
July 1, 2026	12:00 p.m.	WINNERS OF G	A/E/H/I/J 3RD	Round of 32	82	Levi's Stadium, San Francisco Bay Area
July 2, 2026	02:00 a.m.	RUNNERS OF K	RUNNERS OF L	Round of 32	83	SoFi Stadium, Los Angeles
July 2, 2026	06:30 a.m.	WINNERS OF H	RUNNERS OF J	Round of 32	84	BMO Field, Toronto
July 2, 2026	10:30 p.m.	WINNERS OF B	E/F/G/I/J 3RD	Round of 32	85	BC Place, Vancouver
July 3, 2026	11:30 p.m.	WINNERS OF J	RUNNERS OF H	Round of 32	86	AT&T Stadium, Dallas
July 4, 2026	03:30 a.m.	WINNERS OF K	D/E/I/J/L 3RD	Round of 32	87	Hard Rock Stadium, Miami
July 4, 2026	07:00 a.m.	RUNNERS OF D	RUNNERS OF G	Round of 32	88	Arrowhead Stadium, Kansas City
July 4, 2026	10:30 a.m.	WINNERS OF 74	WINNERS OF 77	Round of 16	89	NRG Stadium, Houston
July 5, 2026	02:30 a.m.	WINNERS OF 73	WINNERS OF 75	Round of 16	90	Lincoln Financial Field, Philadelphia
July 6, 2026	01:30 a.m.	WINNERS OF 76	WINNERS OF 78	Round of 16	91	MetLife Stadium, New Jersey
July 6, 2026	05:30 a.m.	WINNERS OF 79	WINNERS OF 80	Round of 16	92	Estadio Azteca, Mexico City
July 7, 2026	12:30 a.m.	WINNERS OF 83	WINNERS OF 84	Round of 16	93	AT&T Stadium, Dallas
July 7, 2026	05:30 a.m.	WINNERS OF 81	WINNERS OF 82	Round of 16	94	Lumen Field, Seattle
July 7, 2026	09:30 p.m.	WINNERS OF 86	WINNERS OF 88	Round of 16	95	Mercedes-Benz Stadium, Atlanta
July 8, 2026	01:30 a.m.	WINNERS OF 85	WINNERS OF 87	Round of 16	96	BC Place, Vancouver
July 10, 2026	01:30 a.m.	WINNERS OF 89	WINNERS OF 90	Quarterfinals	97	Gillette Stadium, Boston
July 11, 2026	12:30 a.m.	WINNERS OF 93	WINNERS OF 94	Quarterfinals	98	SoFi Stadium, Los Angeles
July 12, 2026	02:30 a.m.	WINNERS OF 91	WINNERS OF 92	Quarterfinals	99	Hard Rock Stadium, Miami
July 12, 2026	06:30 a.m.	WINNERS OF 95	WINNERS OF 96	Quarterfinals	100	Arrowhead Stadium, Kansas City
July 15, 2026	12:30 a.m.	WINNERS OF 97	WINNERS OF 98	Semifinals	101	AT&T Stadium, Dallas
July 16, 2026	12:30 a.m.	WINNERS OF 99	WINNERS OF 100	Semifinals	102	Mercedes-Benz Stadium, Atlanta
July 19, 2026	02:30 a.m.	RUNNERS UP 101	RUNNERS UP 102	Third Place	103	Hard Rock Stadium, Miami
July 20, 2026	12:30 a.m.	WINNERS OF 101	WINNERS OF 102	Final	104	MetLife Stadium, New Jersey
"""

matches = []
for line in raw_data.strip().split('\n'):
    if not line.strip(): continue
    parts = line.split('\t')
    if len(parts) >= 7:
        date = parts[0].strip()
        timeIST = parts[1].strip()
        team1 = parts[2].strip()
        team2 = parts[3].strip()
        group = parts[4].strip()
        
        # Determine stage based on match number or group
        stage = "Group Stage"
        if "Round of 32" in group:
            stage = "Round of 32"
            group = "Knockout"
        elif "Round of 16" in group:
            stage = "Round of 16"
            group = "Knockout"
        elif "Quarter" in group or "Quarterfinals" in group:
            stage = "Quarterfinals"
            group = "Knockout"
        elif "Semi" in group or "Semifinals" in group:
            stage = "Semifinals"
            group = "Knockout"
        elif "Third" in group or "3rd" in group:
            stage = "Third Place"
            group = "Knockout"
        elif "Final" in group:
            stage = "Final"
            group = "Knockout"
        else:
            group = f"Group {group}"

        matchNumber = int(parts[5].strip())
        venue = parts[6].strip()

        # Date formatting June 12, 2026 -> 2026-06-12
        try:
            from datetime import datetime
            dt = datetime.strptime(date, "%B %d, %Y")
            date_str = dt.strftime("%Y-%m-%d")
        except:
            date_str = date

        matches.append({
            "id": matchNumber,
            "date": date_str,
            "timeIST": timeIST,
            "team1": team1,
            "team2": team2,
            "group": group,
            "matchNumber": matchNumber,
            "venue": venue,
            "stage": stage
        })

import json

groups = [
    {"name": "Group A", "teams": ["Mexico", "South Africa", "South Korea", "Placeholder Team (UEFA Path D)"]},
    {"name": "Group B", "teams": ["Canada", "Placeholder Team (UEFA Path A Winner)", "Qatar", "Switzerland"]},
    {"name": "Group C", "teams": ["Brazil", "Morocco", "Haiti", "Scotland"]},
    {"name": "Group D", "teams": ["United States", "Paraguay", "Australia", "Placeholder Team (UEFA Path 3 Winner)"]},
    {"name": "Group E", "teams": ["Germany", "Curaçao", "Ivory Coast", "Ecuador"]},
    {"name": "Group F", "teams": ["Netherlands", "Japan", "Placeholder Team (UEFA Path B Winner)", "Tunisia"]},
    {"name": "Group G", "teams": ["Belgium", "Egypt", "Iran", "New Zealand"]},
    {"name": "Group H", "teams": ["Spain", "Cabo Verde", "Saudi Arabia", "Uruguay"]},
    {"name": "Group I", "teams": ["France", "Senegal", "Placeholder Team (IC Path 2 Winner)", "Norway"]},
    {"name": "Group J", "teams": ["Argentina", "Algeria", "Austria", "Jordan"]},
    {"name": "Group K", "teams": ["Portugal", "Placeholder Team (Path 1 Winner)", "Uzbekistan", "Colombia"]},
    {"name": "Group L", "teams": ["England", "Croatia", "Ghana", "Panama"]}
]

flag_codes = {
    "Mexico": "mx", "South Africa": "za", "South Korea": "kr", 
    "Canada": "ca", "Qatar": "qa", "Switzerland": "ch",
    "Brazil": "br", "Morocco": "ma", "Haiti": "ht", "Scotland": "gb-sct",
    "United States": "us", "Paraguay": "py", "Australia": "au",
    "Germany": "de", "Curaçao": "cw", "Ivory Coast": "ci", "Ecuador": "ec",
    "Netherlands": "nl", "Japan": "jp", "Tunisia": "tn",
    "Belgium": "be", "Egypt": "eg", "Iran": "ir", "New Zealand": "nz",
    "Spain": "es", "Cabo Verde": "cv", "Saudi Arabia": "sa", "Uruguay": "uy",
    "France": "fr", "Senegal": "sn", "Norway": "no",
    "Argentina": "ar", "Algeria": "dz", "Austria": "at", "Jordan": "jo",
    "Portugal": "pt", "Uzbekistan": "uz", "Colombia": "co",
    "England": "gb-eng", "Croatia": "hr", "Ghana": "gh", "Panama": "pa"
}

js_content = "export const matches = " + json.dumps(matches, indent=2) + ";\n\n"
js_content += "export const groups = " + json.dumps(groups, indent=2) + ";\n\n"
js_content += "export const flagCodes = " + json.dumps(flag_codes, indent=2) + ";\n\n"
js_content += '''export const localScreenings = [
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
];
'''

with open('src/data.js', 'w') as f:
    f.write(js_content)

print("Data generated!")
