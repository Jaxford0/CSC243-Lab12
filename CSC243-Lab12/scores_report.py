
def main():
    scores = {}

    # Part 2.a
    try:
        with open("scores.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")

                try:
                    name = data[0]
                    score = int(data[1])
                    scores[name] = score
                except ValueError:
                    continue

    except FileNotFoundError:
        print("File not found.")
        return

    print(scores["Karim"])
    print(len(scores))

    # Part 2.b
    scores["Maya"] = 88
    del scores["Nour"]

    with open("scores.txt", "w") as file:
        for name, score in scores.items():
            file.write(f"{name},{score}\n")

    with open("pass.txt", "w") as file:
        for name, score in scores.items():
            if score >= 60:
                file.write(f"{name}\n")


if __name__ == "__main__":
    main()
