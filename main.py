# A tiny program with one job: hand the judges a single line.
# I kept the setup plain so the last image does the laughing work.
# The voice stays first-person, like a culprit explaining himself.
# Nothing else is printed, because extra words would blunt the sting.
# Revision pass: one concrete late-night purchase carries the complaint,
# and the final word is the accusation the wallet resents most.
import os

LINE = "★★☆☆☆ He pats his pocket to check I'm alive, then empties me at 2 a.m. on a glowing sword for a game he quit in March — and calls me broke."

def main():
    # The harness reads the entry from a fixed output folder.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Echoing the line makes a manual run easy to eyeball.
    print(LINE)

if __name__ == "__main__":
    main()
