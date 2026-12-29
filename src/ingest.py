import os
from pathlib import Path

IGNORED_DIRS = {".git", "target", "bin", ".idea" }
ALLOWED_EXTENSIONS = {".java", ".md",".xml", ".properties"}

def scan_repository(repo_path) :
    matching_paths = []
    for dirpath, dirnames, filenames in os.walk(repo_path):
        dirnames[:] = [d for d in dirnames if d not in IGNORED_DIRS]
        for filename in filenames:
            filepath = Path(dirpath) / filename
            if filepath.suffix in ALLOWED_EXTENSIONS:
                matching_paths.append(filepath)

    return matching_paths            



