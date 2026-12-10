from pathlib import Path
import sys
import time

def listavailablepackages(animateprint=False):
    """
    V1.0 Standard:
    Read the packagelist.txt as a database file and print the available packages by Cloudberry Pi Foundations.
    """
    db_path = Path(__file__).parent / "packagelist.txt"

    if not db_path.exists():
        print("Error: packagelist.txt database file not found.")
        return

    with open(db_path, "r", encoding="utf-8") as file:
        content = file.read()

    if animateprint:
        for letter in content:
            sys.stdout.write(letter)
            sys.stdout.flush()
            time.sleep(0.01)
        print()
    else:
        print(content)

def listextpackages(animateprint=False):
    """
    V1.0 Standard:
    Read the packagelist.txt as a database file and print the available packages by the Cloudbian Lite community.
    """
    db_path = Path(__file__).parent / "extpackagelist.txt"

    if not db_path.exists():
        print("Error: packagelist.txt database file not found.")
        return

    with open(db_path, "r", encoding="utf-8") as file:
        content = file.read()

    if animateprint:
        for letter in content:
            sys.stdout.write(letter)
            sys.stdout.flush()
            time.sleep(0.01)
        print()
    else:
        print(content)
if __name__ == "__main__":
    listavailablepackages(True)