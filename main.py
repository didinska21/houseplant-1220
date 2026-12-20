from pathlib import Path


# Write the 102-character entry as exact bytes, no trailing newline.
entry = b"It's fine. You water the plastic fern every Sunday; I've learned to admire consistency from a dry pot."
output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(entry)
