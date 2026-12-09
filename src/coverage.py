import json, csv
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
rows = [json.loads(x) for x in (ROOT/"data"/"golden.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
by_type = Counter()
by_difficulty = Counter()
for r in rows:
    # Change document type labels to match your actual corpus.
    doc_type = "unanswerable" if not r["answerable"] else Path(r["source_document"]).suffix.lower() or "unknown"
    by_type[doc_type] += 1
    by_difficulty[r["difficulty"]] += 1
out = ROOT/"results"
out.mkdir(exist_ok=True)
with (out/"coverage.csv").open("w", newline="", encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["dimension","category","question_count"])
    for k,v in sorted(by_type.items()): w.writerow(["document_type",k,v])
    for k,v in sorted(by_difficulty.items()): w.writerow(["difficulty",k,v])
print("Total questions:",len(rows))
print("Difficulty coverage:",dict(by_difficulty))
print("Document-type coverage:",dict(by_type))
print("Saved results/coverage.csv")
print("Peer review: ask a peer to mark 10 questions clear/unclear and record suggested edits in results/peer_review.csv.")
