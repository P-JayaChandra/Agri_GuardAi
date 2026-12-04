"""Independent production LOC and architecture audit tool for AgriGuard AI."""

import os
from typing import Dict


_LANG_MAP = {
    ".py": "Python",
    ".js": "JavaScript",
    ".html": "HTML",
    ".css": "CSS",
}
_EXCLUDED_DIRS = {".git", "__pycache__", ".venv", "node_modules", "dist", "build"}


def scan_repository_loc(root_dir: str = ".") -> Dict[str, object]:
    """Scan `root_dir` and return non-blank LOC separated by production, test, and generated."""
    prod_by_lang: Dict[str, int] = {}
    prod_files = 0
    test_files = 0
    test_loc = 0
    gen_files = 0
    gen_loc = 0

    for root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in dirs if d not in _EXCLUDED_DIRS]
        norm_root = root.replace(os.sep, "/")
        for fname in files:
            ext = os.path.splitext(fname)[1].lower()
            if ext not in _LANG_MAP:
                continue
            fpath = os.path.join(root, fname)
            with open(fpath, "r", encoding="utf-8", errors="ignore") as fh:
                loc = sum(1 for line in fh if line.strip())

            if "/tests" in norm_root or fname.startswith("test_"):
                test_files += 1
                test_loc += loc
            elif "/data/catalog_parts" in norm_root or fname == "generate_catalog.py":
                gen_files += 1
                gen_loc += loc
            else:
                prod_files += 1
                lang = _LANG_MAP[ext]
                prod_by_lang[lang] = prod_by_lang.get(lang, 0) + loc

    return {
        "production_files": prod_files,
        "production_loc": sum(prod_by_lang.values()),
        "production_by_language": prod_by_lang,
        "test_files": test_files,
        "test_loc": test_loc,
        "generated_files": gen_files,
        "generated_loc": gen_loc,
    }


if __name__ == "__main__":
    report = scan_repository_loc(".")
    print(report)
