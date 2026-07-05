There is an Apache-style access log at `/app/access.log`. Each line begins with the
client IP address, followed by the rest of a standard combined-log-format entry,
including a quoted request line such as `"GET /index.html HTTP/1.1"`.

Parse the log and write a JSON summary to the file `/app/report.json`. The file must
contain a single JSON object with exactly these three keys:

- `total_requests` (integer): the number of request entries in the log (one per
  non-empty line).
- `unique_ips` (integer): the count of distinct client IP addresses (the first
  whitespace-separated field of each line).
- `top_path` (string): the request path that appears most frequently across all
  requests (the path from the quoted request line, e.g. `/index.html`).

Success criteria:

1. `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` equals the number of request entries in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path in the log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
