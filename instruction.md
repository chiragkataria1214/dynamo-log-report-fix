Parse the Apache-style access log at /app/access.log and write a JSON report to /app/report.json. Do not modify /app/access.log.

A "request" is one non-empty line of the log. Each line begins with the client IP address (the first whitespace-separated field) and contains a quoted request field of the form "METHOD path PROTOCOL" (for example "GET /index.html HTTP/1.1").

/app/report.json must satisfy all of the following success criteria:

1. It is a single JSON object containing exactly these three keys and nothing else: "total_requests" (integer), "unique_ips" (integer), "top_path" (string).
2. "total_requests" is the number of non-empty lines (requests) in /app/access.log.
3. "unique_ips" is the count of distinct client IP addresses across those requests.
4. "top_path" is the request path that appears in the most requests. If two or more paths tie for the most requests, use the one whose path string is smallest lexicographically.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
