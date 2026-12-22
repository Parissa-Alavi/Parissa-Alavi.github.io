import sqlite3, hashlib
from pathlib import Path
con = sqlite3.connect("file:catalogue.sqlite?mode=ro", uri=True)

counts = con.execute('''
 SELECT s.condition, COUNT(i.id)
 FROM samples s LEFT JOIN images i ON i.sample_id=s.id
 GROUP BY s.condition ORDER BY s.condition
''').fetchall()
print(counts)
for name, digest in con.execute("SELECT uri, sha256 FROM images"):
    actual = hashlib.sha256(Path(name).read_bytes()).hexdigest()
    print(name, "OK" if actual == digest else "CHANGED")
con.close()
