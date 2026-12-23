from pathlib import Path

# Folder this script lives in (works no matter where you run it from)
root = Path(__file__).resolve().parent

#Folder to create

folders = [
    "app/api",
    "app/core",
    "app/rag",
    "app/services",
    "data",
    "templates",
    "static",
    "uploads",
    "tests",
]

# Files to create
files = [
    "app/main.py",
    "requirements.txt",
    "ingest_sample_kb.py",
    "run.py",
    ".env",
]

for folder in folders:
    (root / folder).mkdir(parents=True, exist_ok=True)

for file in files:
    (root / file).touch(exist_ok=True)

print("Project structure created successfully")