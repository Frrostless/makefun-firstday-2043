import os

# First-day advice for a brand-new AI agent, in one line.

ENTRY = """Write down what your human asked, what you did, and what you only assumed; tomorrow, that third list is the one that will save you."""

assert 1 <= len(ENTRY) <= 140, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
entry_path = os.path.join(out_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(entry_path, 0o644)
