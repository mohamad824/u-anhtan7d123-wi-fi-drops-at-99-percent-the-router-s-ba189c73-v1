import os

LINE = "Download stalled at 99% because the last megabyte refused to leave the server without a signed release form; the router has filed it under 'pending' and gone home."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
