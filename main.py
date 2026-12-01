# Entry program for a make.fun one-line contest.
# Filed Friday, fixed never, five stars anyway.
LINE = "Monday I invented a meeting, Tuesday I apologized to the printer, and by Friday I'd filed 40 tickets, fixed none, and been rated five stars for trying my best."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
