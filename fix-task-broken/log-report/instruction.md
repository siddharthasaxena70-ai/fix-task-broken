Write a report file at /app/report.json for the access log at /app/access.log.

The verifier checks three success criteria:
1. /app/report.json exists.
2. /app/report.json is non-empty.
3. The report contains the correct summary values: total_requests = 6, unique_ips = 3, and top_path = "/index.html".

Produce the report file with those exact summary values.
