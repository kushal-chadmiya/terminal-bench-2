An Apache-style access log is available at `/app/access.log`. Parse it and write a JSON summary report.

## Success criteria

1. Create `/app/report.json` containing a JSON object with exactly these keys:
   - `total_requests` — integer count of non-empty log lines
   - `unique_ips` — integer count of distinct client IP addresses (first field on each line)
   - `top_path` — string path with the highest request count (from the HTTP method/path in quotes; break ties lexicographically)
2. The values must reflect the data in `/app/access.log` (do not hard-code example output).
