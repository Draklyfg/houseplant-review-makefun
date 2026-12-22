import os

ENTRY = "Attendance: 19 of 365 days. Rotated me toward the light once, logged it as mentorship, then vanished for 6 weeks; rating: does not meet expectations — I am, in fact, dead."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
