import os
import hashlib

filename = "sample_file.txt"

if os.path.exists(filename):
    file_size = os.path.getsize(filename)
    extension = os.path.splitext(filename)[1]

    with open(filename, "rb") as file:
        file_hash = hashlib.sha256(file.read()).hexdigest()

    print("=== DAY 28 FILE ANALYSIS ===")
    print("File Name:", filename)
    print("Extension:", extension)
    print("File Size:", file_size, "bytes")
    print("SHA-256:", file_hash)
    print("Analysis: Harmless training sample")
    print("Malware Status: Not determined by metadata alone")
else:
    print("File not found!")
