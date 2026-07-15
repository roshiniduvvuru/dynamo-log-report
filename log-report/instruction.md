An Apache-style access log is at /app/access.log. Each line is a standard access-log
entry, e.g. `192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024`.

Parse it and write a JSON object to /app/report.json with exactly these three keys:
- "total_requests": the number of request lines in the log (integer).
- "unique_ips": the number of distinct client IP addresses, taken from the first
  whitespace-separated field of each line (integer).
- "top_path": the most frequently requested path — the target of the HTTP request,
  e.g. /index.html (string).

Do not modify /app/access.log. The report is correct when:
1. /app/report.json exists and contains valid JSON.
2. It is a JSON object with the keys total_requests, unique_ips, and top_path.
3. total_requests equals the number of request lines in /app/access.log.
4. unique_ips equals the number of distinct client IP addresses in the log.
5. top_path equals the most-requested path in the log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
