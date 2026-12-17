---
description: Start the Sloperator playground on the given port (default 8080) unless a server is already running
---

Currently listening TCP ports:

!`lsof -nP -iTCP -sTCP:LISTEN`

Requested port: $ARGUMENTS
If the requested port is empty, use 8080.

Check the listening ports above for an existing Sloperator playground server. If one is already running, report it and stop — do not start another. Otherwise start `uv run playground/server.py <port>` in the background and report the URL.
