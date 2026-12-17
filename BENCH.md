# Correctness and benchmark notes

Entry text: `cleanup.mjs` (963 characters, inside the 1–1000 gate),
written to `/output/entry.txt` by `main.py`.

## Correctness

Hand-written cases, all passing: empty array; duplicates carrying
different data (first record wins, later fields do not leak in);
negative ids; `id` 9 vs 10 (numeric, not string, order); the largest
and smallest safe integers (±9007199254740991); nested objects,
arrays, `null`, booleans and unicode strings preserved; whitespace
around the input; completely empty stdin producing `[]`.

Plus 200 randomised fuzz cases (0–60 records, ids drawn from a small
range plus 0 and ±9007199254740991, so duplicates are frequent)
compared against a Python reference implementation: all match.

## Speed

600,000 records (27.5 MB in, about 311k unique ids, 12.3 MB out),
best of 5 runs, Node v24.22.1 on this machine. JSON parsing and
stringifying dominate, so the dedupe variants land within noise of
each other; the ordering below is indicative, not a photo-finish:

| variant | best |
| --- | --- |
| async stdin chunks + Map | 909 ms |
| `filter` + Set (terse, obscure) | 914 ms |
| Map `has`/`set`, spread values | 923 ms |
| Set size-growth check (submitted logic) | 939 ms |
| Set `has` + `add` (two lookups) | 961 ms |
| naive `some()` scan per record | 597 ms on only 20,000 records (O(n²)) |

All non-naive variants produced byte-identical output on the large
input. The submitted text takes the size-growth variant: one Set
lookup per record, no intermediate values array, and it keeps the
empty-input guard and the explicit numeric comparator that the
faster-on-paper terse variants lacked (they throw on empty stdin;
the `filter` one also appends a newline and hides its logic in a
truthy `Set` return).

## Revision pass

The first version used `has()` + `add()` with longer comments
(884 characters). It was revised to the size-growth check (one
lookup instead of two), comments were rewritten to state why each
choice is correct (first-wins, field preservation, numeric order,
no overflow, exact stdout), and the text was trimmed back inside
the gate at 963 characters after an intermediate draft ran to
1,205.
