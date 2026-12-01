# Exploration scripts used during the session.

These were written against a specific checkout and are kept for reproducibility,
not as polished tools. Before running one, adjust the path constants at the top
of the file (`REPO`, the `goldbach-work` root, or the `tasks_all.json` location)
to point at your own checkout.

| script | what it does |
|---|---|
| `catalogue_diff.py` | fetches the full `tasks` payload once, stores it, and prints the ids that appeared or disappeared since the previous snapshot. The list is sorted by points, so a genuine new task shows up at the bottom with a tiny score. |
| `survey_catalogue.py` | aggregates a saved snapshot: per track counts, uncontended counts, and the structural families ("premise of a cut", "same bound", "redundant condition", "small/large range", ...). |
| `hunt_proven_statements.py` | parses every `Cut*.lean` / `Task*.lean`, extracts hypothesis statements and theorem conclusions, hashes them with the content-addressed task scheme, and reports which available task ids can be matched to an already-proven statement. |
| `read_discussion.py` | reads one GitHub Discussion (body, comments, replies) through `gh api graphql`; useful for auditing a task before claiming it. |

Notes learned the hard way:

* `git`/`gh` output captured through a pipe is blocked in some sandboxes; dump to
  a file instead.
* the desk pretty-prints statements, so hash matching on raw `Cut*.lean` text
  mostly fails — compare semantically, or reverse-engineer the printed form.
* the `tasks` list is live and sorted by points, so any snapshot ages within
  minutes; claim immediately after listing.
