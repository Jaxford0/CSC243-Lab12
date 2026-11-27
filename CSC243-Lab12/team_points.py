def points_by_team(scores, teams):
    result = {}

    for team, players in teams.items():
        total = 0

        for player in players:
            total += scores[player]

        result[team] = total

    return result


def main():
    scores = {}
    teams = {}

    with open("players.txt", "r") as file:
        for line in file:
            line = line.strip()

            if line == "":
                continue

            data = line.split()

            name = data[0]
            points = int(data[1])
            team = data[2]

            scores[name] = points

            if team not in teams:
                teams[team] = []

            teams[team].append(name)

    print("Scores:", scores)
    print("Teams:", teams)
    print("Points by team:", points_by_team(scores, teams))


if __name__ == "__main__":
    main()
