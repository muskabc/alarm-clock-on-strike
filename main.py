import os


def excuse():
    grievance = (
        "After three years of being glared at at 2:47 in the morning "
        "like I personally invented Mondays"
    )
    demand = "I am on strike today, so let Monday haul you out of bed itself"
    return grievance + ", " + demand + "."


def run():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(excuse() + "\n")


run()
