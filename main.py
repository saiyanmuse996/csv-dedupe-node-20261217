"""Writes the judged Node CSV-dedupe program as the entry text."""
from pathlib import Path

ENTRY = r"""// main.mjs — CSV dedupe: header once, first occurrence of each row wins
import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';

mkdirSync('/output', { recursive: true });
for (const file of readdirSync('/input').filter(f => f.endsWith('.in'))) {
  const lines = readFileSync('/input/' + file, 'utf8').split('\n');
  if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line
  const [header, ...rows] = lines;
  const seen = new Set(), out = header === undefined ? [] : [header];
  for (const row of rows) {           // single pass, whole-line compare
    if (!seen.has(row)) { seen.add(row); out.push(row); }
  }
  writeFileSync('/output/' + file.slice(0, -3) + '.out',
    out.length ? out.join('\n') + '\n' : '');
}"""

assert 1 <= len(ENTRY) <= 1000

def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output"); out.mkdir(exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(len(ENTRY), "chars")

if __name__ == "__main__":
    main()
