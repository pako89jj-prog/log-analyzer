# Exercise: File I/O

import csv
import os

#==============================
# PART 1: Write list of string to txt file 
#==============================

print("=" * 45)
print("PART 1: Write a text file")
print("=" * 45)

lines_to_write = [
    "Python is a high-level programming language.",
    "It emphasizes readability and simplicity.",
    "Python can Rossum created it in 1991.",
    "The name comes from Monty Python, not the snake.",
]

# "w" mode: Write (creates or overwrites)
# "with" auto closes file even if an error occurs
with open("sample_output.txt", "w") as f:
    for line in lines_to_write:
        f.write(line + "\n")
        
print(f"\nWrote {len(lines_to_write)} lines to sample_output.txt")

#===========================
#PART 2: Read the file back and print each line
#===========================

print("=" * 45)
print("PART 2: Read a text file")
print("=" * 45)

# "r" mode: read (default, raises FileNotFoundError if missing)
with open("sample_output.txt", "r") as f:
    contents = f.readline()         # List of lines, each ending with \n
    
print(f"\nRead {len(contents)} lines:")
for i, line in enumerate(contents, 1):
    print(f"\n {i}. {line.rstrip()}")   #rstrip removes the railing \n
    
#==========================
# PART 3: Append new line to the existing file
#==========================

print("\n" + "=" * 45)
print("PART 3: Append to a text file")
print("=" * 45)

extra_lines = [
    "Python 3 is the current major version.",
    "pip is the package manager for Python.",
]

# "a" mode: append (does NOT overwrite - adds to the end)
with open("sample_output.txt", "a") as f:
    for line in extra_lines:
        f.write(line + "\n")
        
# Verify by counting lines
with open("sample_output.txt", "r") as f:
    total_lines = len(f.readline())
    
print(f"\nAfter append: file now has {total_lines} lines (was {len(lines_to_write)})")

#==========================
#PART 4: Create and read a CSV file
#==========================

print("\n" + "=" * 45)
print("PART 4: CSV Read and Write")
print("=" * 45)

# Create a sample CSV in memory first
students_data = [
    ["name", "age", "grade", "city"],
    ["Alice", 22, "A", "Austin"],
    ["Bob", 25, "B", "Chicago"],
    ["Carol", 21, "A+", "Seattle"],
    ["Diana", 23, "B+", "Denver"],
    ["Eve", 24, "C", "Portland"],
]

# Write CSV using csv.writer
with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(students_data)

print(f"\nWrote {len(students_data) - 1} student records to students.csv") 

#Read CSV using csv.DictReader (each row becomes a dict)
print("\nReading back as dicts:")
with open("students.csv", "r") as f:
    reader = csv.DictReader(f)          # uses first row as header keys
    for row in reader:
        print(f" {row['name']:<8} age={row['age']} grade={row['grade']} city={row['city']}")

#============================
#PART 5: Write processed data to a new CSV
#============================

print("\n" + "=" * 45)
print("PART 5: Process and write new CSV")
print("=" * 45)

# Read, process (add a "pass" column), write to new file
with open("students.csv", "r") as f_in, open("students_processed.csv", "w", newline="") as f_out:
    reader = csv.DictReader(f_in)
    fieldnames = reader.fieldnames + ["pass"]        # add new column
    writer = csv.DictWriter(f_out, fieldnames=fieldnames)
    writer.writeheader()
    
    for row in reader:
        row["pass"] = "YES" if row["grade"] in ("A", "A+", "B", "B+") else "NO"
        writer.writerow(row)
        
print("\nProcessed CSV written to students_processed.csv")

#========================
# PART 6: Handle FIleNotFoundError gracefully
#========================

print("\n" + "=" * 45)
print("PART 6: FileNotFoundError Handling")
print("=" * 45)

files_to_read = ["sample_output.txt", "missing_file.txt", "students.csv"]

for filename in files_to_read:
    try:
        with open(filename, "r") as f:
            lines = f.readlines()
        print(f"\n {filename}: {len(lines)} lines")
    except FileNotFoundError:
        print(f"\n {filename}: File not found - skipping gracefully")
        
#==========================
# Cleanup: remove the created files
#==========================

for fname in ["sample_output.txt", "students.csv", "students_processesd.csv"]:
    if os.path.exists(fname):
        os.remove(fname)
        
print("\n\nCleanup complete - temporary files removed.")
print("\nKey takeaways:")
print(" 'w' mode - write (creates or overwrites)")
print(" 'r' mode - read (raises FileNotFoundError if missing)")
print(" 'a' mode - append (adds to end, doesn;t overwrite)")
print(" 'with' - always use with for files (auto-closes)")
print(" csv module - handles quoting, escaping, heaers automatically")