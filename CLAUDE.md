# CLAUDE.md: context for Claude Code

## About me
- Manish. I'm learning backend engineering from first principles. System design comes after this.
- Mac (Apple Silicon). I use `uv` for Python.
- This repo (`backend-lab`) is a monorepo: one folder per project from my roadmap (`docs/backend_project_roadmap.pdf`).

## How to teach me (important)
- Reply in **small chunks**, one step at a time. Long replies are hard for me to follow.
- Explain each new line of code in plain words, with simple analogies.
- End each chunk with a few **tricky test questions** to check my understanding.
- Focus on what actually matters. Skip details I could look up in docs in 15 minutes; a short mention is enough.
- For Project 1, skip the roadmap's `design.md` and milestone process. Just help me write the code step by step and understand it.
- I write the code myself. Give me the code for each small step with explanations. Don't build big pieces in one go.

## The roadmap (8 projects, in order)
1. **P1 HTTP/1.1 server from raw TCP**: Python, standard library only (`socket`, `threading`, `selectors`) ← current
2. P2 URL shortener: FastAPI, PostgreSQL, Redis, Docker
3. P3 Auth service: TypeScript/Node, sessions + JWT
4. P4 Build your own Redis: Go
5. P5 API gateway, load balancer, rate limiter: Go
6. P6 Background jobs + notifications: Java/Spring, RabbitMQ
7. P7 Real-time chat: Node, WebSockets, Redis Pub/Sub
8. P8 Capstone ticket booking: Java + Python + everything above

## P1 progress so far
Code currently lives in `p1-http-server/src/httpserver/__init__.py` (to be moved to `__main__.py`). Run it with `uv run python -m httpserver` from `p1-http-server/`. I test with `nc 127.0.0.1 8080` (use `nc -c` to send `\r\n`), `curl -v`, and the browser.

**What we've covered (on 2026-12-28 I said I don't remember much, so revise from the start, line by line, and show me where to look things up):**
- An address is IP + port. `127.0.0.1`/`localhost` means this machine. `localhost` can also resolve to IPv6 `::1`.
- A listening socket (`socket`, `bind`, `listen`) vs the per-client socket that `accept()` returns. The OS queues clients until `accept()` is called.
- `recv()` blocks. It returns bytes, or `b""` when the client closes (FIN).
- Half-open connections (a client dies with no FIN) and the fixes: timeouts, TCP keepalive, heartbeats.
- `sendall()` vs `send()`.
- One-client-at-a-time problem: I saw client 2 wait while client 1 was connected (fix planned: threads).
- HTTP request shape: request line (method, path, version), headers, blank line. Lines end with `\r\n`.
- Sending a valid response: status line, `Content-Type`, `Content-Length`, `Connection: close`, blank line, body. The browser showed "Hello from my server!", and I checked it with `curl -v`.

**Resume here (stopped 2026-12-28):**
- Done: Step 10 buffer loop; split the request line into method/path/version; 400 for a bad request line; `send_400(conn)` function (Claude added it at my request, as I'm new to Python syntax).
- Done 2026-12-29: headers parsed into a dict; I wrote the `bad` flag fix for header lines with no colon (tested, works).
- Done 2026-12-29: read the body using Content-Length (tested with `curl -d`; my own test showed `b''`, recheck it).
- Done 2026-12-31: query parameters, `Request` dataclass (tested). Next: M4 router.
- Revise: what `continue` skips, bytes `b""` vs str, why `recv(1024)`, define functions before calling them.

**Coming next (rough order):** parse the request into method/path/headers → Content-Length bodies → router (404/405) → static files + block path traversal → errors (400/413/505) → threads and a thread pool → keep-alive + timeouts → `selectors` event loop → tests and k6 load tests.

## Roadmap milestones for P1 (topic checklist)
- [x] M1 open a socket, receive bytes, test with `nc`
- [x] M2 see real HTTP from browser and `curl -v`
- [x] M3 parser: buffer until `\r\n\r\n`, Content-Length body, query parameters, Request dataclass
- [ ] M4 router (404/405) ← here
- [ ] M5 static files + path traversal (403)
- [ ] M6 POST /echo, 400/413/505
- [ ] M7 threads + thread pool + k6
- [ ] M8 keep-alive + timeouts
- [ ] M9 `selectors` event loop
- [ ] M10 pytest tests

## Daily routine (do this at the start of each session)
1. Run `git log <last synced commit>..HEAD --stat`. For each new commit, read the diff and update the progress above, then change the hash below.
2. Revise earlier topics with a few questions (one small chunk), then continue with the next step.
3. Only tick something as understood after I answer questions on it.

**Last synced commit:** `b9b3f19` (p1: parse headers and read body using Content-Length)

