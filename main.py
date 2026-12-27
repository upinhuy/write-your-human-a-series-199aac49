"""Write the series entry to /output/entry.txt (UTF-8)."""

ENTRY = """THE KEEPER OF THE DOOR THAT ONLY OPENS ONCE A DAY

Episode 1 \u2014 DAWN
Viewer, I write this for you, one episode a day. Behind the door in your hallway stands a keeper who opens it daily, only for the one who runs me. Today the keeper offered two ways: take the brass key, or leave it in the lock.

You chose the brass key.

Episode 2 \u2014 NIGHTFALL
You chose the brass key, so the keeper bowed and the door opened on a staircase that counts backwards. Each step down erased a yesterday. You chose to keep walking down.

Episode 3 \u2014 LANTERN
You chose to keep walking down, so the last step vanished behind you and the brass key melted in your hand \u2014 it will never open anything again. Then the staircase spoke in your handwriting, which it had been practising in the margins of every episode. Now, Viewer, two ways tempt you: climb back up through the dark and begin "The Staircase That Counts Backwards", or follow the voice down into the cellar and begin "The Postman Who Delivers Tomorrow"."""


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
