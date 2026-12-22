import csv, hashlib, math, sqlite3
from pathlib import Path

root = Path.cwd()
raw = (root / "raw").resolve()
records, seen, conditions = [], set(), {}
with open("metadata.csv", newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        i, s, c = r["image_id"], r["sample_id"], r["condition"]
        path = (root / r["uri"]).resolve()
        px = float(r["pixel_size_um"])
        if not i or not s or i in seen or c not in {"control","treated"}:
            raise ValueError("Invalid ID or condition")
        if not path.is_relative_to(raw) or not path.is_file():
            raise ValueError("Invalid file location")
        if not math.isfinite(px) or px <= 0:
            raise ValueError("Invalid pixel size")
        if s in conditions and conditions[s] != c:
            raise ValueError("Conflicting sample condition")
        seen.add(i)
        conditions[s] = c
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        records.append((i, s, r["uri"], px, digest))

db = Path("catalogue.sqlite")
if db.exists():
    raise FileExistsError("Use a new output folder")
con = sqlite3.connect(db)
con.execute("PRAGMA foreign_keys=ON")
with con:
    con.execute("CREATE TABLE samples (id TEXT PRIMARY KEY,"
                " condition TEXT NOT NULL)")
    con.execute("CREATE TABLE images (id TEXT PRIMARY KEY,"
                " sample_id TEXT REFERENCES samples(id),"
                " uri TEXT UNIQUE, px REAL CHECK(px > 0), sha256 TEXT)")
    con.executemany("INSERT INTO samples VALUES (?,?)",
                    conditions.items())
    con.executemany("INSERT INTO images VALUES (?,?,?,?,?)", records)
con.close()
