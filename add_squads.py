import json

# List of the 48 teams (or we can just generate a generic squad generator)
teams = [
  "Mexico", "South Africa", "South Korea", "UEFA Path D",
  "Canada", "UEFA Path A Winner", "Qatar", "Switzerland",
  "Brazil", "Morocco", "Haiti", "Scotland",
  "USA", "Paraguay", "Australia", "UEFA path 3 Winner", "UEFA Patch C Winner", "UEFA Path C Winner",
  "Germany", "Curacao", "Ivory Coast", "Ecuador",
  "Netherlands", "Japan", "UEFA Path B Winner", "Tunisia",
  "Belgium", "Egypt", "Iran", "New Zealand",
  "Spain", "Cape Verde", "Saudi Arabian", "Saudi Arabia", "Uruguay",
  "France", "Senegal", "IC Path 2 Winner", "Norway",
  "Argentina", "Algeria", "Austria", "Jordan",
  "Portugal", "Path 1 Winner", "IC Path 1 Winner", "Uzbekistan", "Colombia",
  "England", "Croatia", "Ghana", "Panama"
]

squads = {}

for team in set(teams):
    if team == "Argentina":
        squads[team] = ["E. Martínez", "N. Molina", "C. Romero", "N. Otamendi", "N. Tagliafico", "R. De Paul", "E. Fernández", "A. Mac Allister", "L. Messi", "J. Álvarez", "A. Di María"]
    elif team == "France":
        squads[team] = ["M. Maignan", "J. Koundé", "D. Upamecano", "W. Saliba", "T. Hernandez", "A. Tchouaméni", "A. Rabiot", "A. Griezmann", "O. Dembélé", "K. Mbappé", "O. Giroud"]
    elif team == "Brazil":
        squads[team] = ["Alisson", "Danilo", "Marquinhos", "Gabriel Magalhães", "Wendell", "Bruno Guimarães", "João Gomes", "Lucas Paquetá", "Raphinha", "Rodrygo", "Vinícius Júnior"]
    elif team == "England":
        squads[team] = ["J. Pickford", "K. Walker", "J. Stones", "H. Maguire", "L. Shaw", "D. Rice", "J. Bellingham", "B. Saka", "P. Foden", "H. Kane", "O. Watkins"]
    elif team == "Portugal":
        squads[team] = ["Diogo Costa", "João Cancelo", "Rúben Dias", "Pepe", "Nuno Mendes", "João Palhinha", "Vitinha", "Bruno Fernandes", "Bernardo Silva", "Rafael Leão", "Cristiano Ronaldo"]
    elif team == "Spain":
        squads[team] = ["Unai Simón", "Dani Carvajal", "Le Normand", "Laporte", "Cucurella", "Rodri", "Fabián Ruiz", "Pedri", "Lamine Yamal", "Nico Williams", "Álvaro Morata"]
    elif team == "Germany":
        squads[team] = ["M. Neuer", "J. Kimmich", "A. Rüdiger", "J. Tah", "M. Mittelstädt", "R. Andrich", "T. Kroos", "I. Gündoğan", "J. Musiala", "F. Wirtz", "K. Havertz"]
    else:
        squads[team] = [f"Player {i}" for i in range(1, 12)]

with open("src/data.js", "a") as f:
    f.write("\nexport const teamSquads = ")
    f.write(json.dumps(squads, indent=2))
    f.write(";\n")

print("Squads added.")
