There is an Apache-style access log at `/app/access.log`. Parse it and write a
JSON summary report to `/app/report.json` with exactly these three keys:

- `total_requests`: total number of log lines (integer)
- `unique_ips`: number of distinct client IP addresses (integer)
- `top_path`: the request path (e.g. `/index.html`) that appears most often;
  if there is a tie, any of the tied paths is acceptable

Example output shape:

```json
{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
```
