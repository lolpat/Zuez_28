# Analytics: refresh before every new clip

1. Buffer `list_posts` for org `6b290bd245cf8f629765ad79`, `status: ["sent"]`, `includeMetrics: true`,
   `first: 100`, sorted by `dueAt` desc (fetch a second page with `after` if the first page is all from the last week).
   The result is too big for the chat, so it is saved to a tool-results file: pass that file path on.
2. `python3 analytics/extract.py <saved result file> [page 2 file]` merges the posts into `analytics/data/posts.csv`
   (post facts and numbers only, no names or emails).
3. `python3 analytics/analyze.py` writes `analytics/REPORT.md` (per channel: posting time, weekday, length, topic,
   top and bottom posts, week by week, AI label). Posts younger than 24 h are left out.
4. Read the report, update `analytics/LESSONS.md` when something changed, and use the lessons for the new clip
   (hook, length, topic, posting time, how many posts per day).

Buffer refreshes the numbers about once a day, so a post's numbers can lag by up to 24 h.
