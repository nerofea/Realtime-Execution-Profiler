# Local development API and CLI

Run from `repository root`. Python 3 standard library, no external dependencies.

```sh
python3 app.py operations
python3 app.py demo <operation>
python3 app.py run <operation> --json '{}'
python3 app.py serve --port 8103
curl http://127.0.0.1:8103/v1/operations
python3 -m unittest discover -s tests -v
```

POST JSON to `/v1/<operation>`; GET /health and /v1/operations. Loopback only; no public deployment, authentication or production guarantees. Put a reviewed authenticated gateway in front before remote access.

## Integration opportunities
Oloid workload deadline profiling; Portable Compute Observability latency datasets; industrial IPC diagnostics for Beachhead Market. Host results are not QNX measurements.

## Requirements source
https://qnx.devpost.com/rules
