# Access log summary report

An Apache-style access log is available at `/app/access.log`. Each line is a
standard combined/common log entry, for example:

```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
```

Parse the log and write a JSON summary to `/app/report.json` containing exactly
these three keys:

- `total_requests` — the number of request lines in the log (integer).
- `unique_ips` — the number of distinct client IP addresses, taken from the
  first whitespace-separated field of each line (integer).
- `top_path` — the request path (the target of the HTTP request, e.g.
  `/index.html`) that appears most frequently across all requests (string).

## Success criteria

1. A file exists at `/app/report.json` and contains valid JSON.
2. The JSON is an object with the keys `total_requests`, `unique_ips`, and
   `top_path`.
3. `total_requests` equals the total number of request lines in `/app/access.log`.
4. `unique_ips` equals the number of distinct client IP addresses in the log.
5. `top_path` equals the most-requested path in the log.
