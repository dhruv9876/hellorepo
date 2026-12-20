import sys
from datetime import date

def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "World"
    print(f"Hello, {name}! Today is {date.today():%A, %d %B %Y}.")

if __name__ == "__main__":
    main()