# ============================================
# ACTIVITY 5: FILE HANDLING: Reading Processing, and Writing Data
# ============================================

from pathlib import Path
import shutil
import json
import csv
import time

student_id = "TUPM-2025-1300"
student_name = "Mercolita"

# Create main folder
documents_path = Path.home() / "Documents" / "Mercolita_Activity_5"
documents_path.mkdir(parents=True, exist_ok=True)

print("\n📁 Working Folder:", documents_path)

# ------------------------------------------------
# 1. CREATE AND WRITE FILE
# ------------------------------------------------
file_path = documents_path / f"intro_{student_id}.txt"
file_path.write_text(f"Welcome {student_name} (ID: {student_id}) to File Handling in Python!")
print("✔ File created")

# ------------------------------------------------
# 2. READ FILE
# ------------------------------------------------
print("\n📖 File Content:")
print(file_path.read_text())

# ------------------------------------------------
# 3. APPEND FILE
# ------------------------------------------------
with file_path.open("a") as f:
    f.write("\nThis is a new line.")
print("✔ Line appended")

# ------------------------------------------------
# 4. WRITE MULTIPLE LINES
# ------------------------------------------------
lines_file = documents_path / f"lines_{student_id}.txt"
lines = ["Line 1", "Line 2", "Line 3"]

with lines_file.open("w") as f:
    f.write("\n".join(lines))

print("✔ Multiple lines written")

# ------------------------------------------------
# 5. READ LINE BY LINE
# ------------------------------------------------
print("\n📄 Lines:")
with lines_file.open("r") as f:
    for line in f:
        print(line.strip())

# ------------------------------------------------
# 6. WORD COUNT
# ------------------------------------------------
text = lines_file.read_text()
print(f"\n🧮 Word Count:", len(text.split()))

# ------------------------------------------------
# 7. COPY FILE
# ------------------------------------------------
copy_file = documents_path / f"intro_copy_{student_id}.txt"
shutil.copy(file_path, copy_file)
print("✔ File copied")

# ------------------------------------------------
# 8. RENAME FILE
# ------------------------------------------------
renamed_file = documents_path / f"intro_renamed_{student_id}.txt"
copy_file.rename(renamed_file)
print("✔ File renamed")

# ------------------------------------------------
# 9. DELETE FILE
# ------------------------------------------------
if renamed_file.exists():
    renamed_file.unlink()
    print("✔ File deleted")

# ------------------------------------------------
# 10. CREATE DIRECTORY
# ------------------------------------------------
data_dir = documents_path / f"data_{student_id}"
data_dir.mkdir(exist_ok=True)
print("✔ Subdirectory created")

# ------------------------------------------------
# 11. WRITE JSON
# ------------------------------------------------
json_file = data_dir / f"student_{student_id}.json"
data = {"name": student_name, "id": student_id, "course": "Python Programming"}

with json_file.open("w") as f:
    json.dump(data, f, indent=4)

print("✔ JSON written")

# ------------------------------------------------
# 12. READ JSON
# ------------------------------------------------
with json_file.open("r") as f:
    print("\n📊 JSON:", json.load(f))

# ------------------------------------------------
# 13. WRITE CSV
# ------------------------------------------------
csv_file = documents_path / f"students_{student_id}.csv"

rows = [
    ["Name", "Student ID", "Score"],
    ["Anna", "2025-1001", 90],
    ["Ben", "2025-1002", 85],
    [student_name, student_id, 95]
]

with csv_file.open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

print("✔ CSV file created")

# ------------------------------------------------
# 14. READ CSV
# ------------------------------------------------
print("\n📋 CSV Content:")
with csv_file.open("r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# ------------------------------------------------
# 15. FILE NOT FOUND HANDLING
# ------------------------------------------------
missing_file = documents_path / f"missing_{student_id}.txt"

try:
    print(missing_file.read_text())
except FileNotFoundError:
    print("⚠ File not found")

# ------------------------------------------------
# 16. COUNT TXT FILES
# ------------------------------------------------
txt_files = list(documents_path.glob("*.txt"))

print(f"\n📂 Found {len(txt_files)} .txt files:")
for file in txt_files:
    print("-", file.name)

# ------------------------------------------------
# 17. FILE METADATA
# ------------------------------------------------
if file_path.exists():
    stat = file_path.stat()
    print("\n📌 File Info:")
    print("Size:", stat.st_size, "bytes")
    print("Last Modified:", time.ctime(stat.st_mtime))

# ------------------------------------------------
# 18. UPPERCASE + NUMBER
# ------------------------------------------------
lines = lines_file.read_text().splitlines()

with lines_file.open("w") as f:
    for i, line in enumerate(lines, 1):
        f.write(f"{i}: {line.upper()}\n")

print("✔ Lines formatted")

# ------------------------------------------------
# 19. REVERSE FILE
# ------------------------------------------------
lines = lines_file.read_text().splitlines()
lines.reverse()

with lines_file.open("w") as f:
    f.write("\n".join(lines))

print("✔ Lines reversed")

# ------------------------------------------------
# 20. MERGE FILES
# ------------------------------------------------
merged_file = documents_path / f"merged_{student_id}.txt"

with merged_file.open("w") as f:
    f.write(file_path.read_text())
    f.write("\n")
    f.write(lines_file.read_text())

print("✔ Files merged")

# ------------------------------------------------
print("\n🎉 YAYY!! TYL I'M DONE!!!")