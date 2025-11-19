# API Reference

Base URL: `http://localhost:8000/api`

## POST /deploy
- Deploy service from a YANG model stored on the backend.
- Request Body:
```json
{
  "service_name": "sample-vnf",
  "yang_file": "vnf.yang"
}
```
- Response:
```json
{
  "status": "deployed",
  "cloud": "aws",
  "resource_id": "i-012345"
}
```
- Example:
```bash
curl -X POST http://localhost:8000/api/deploy \
  -H 'Content-Type: application/json' \
  -d '{"service_name":"sample-vnf","yang_file":"vnf.yang"}'
```

## POST /scale
- Trigger manual scaling with observed metrics.
- Request Body:
```json
{
  "resource_id": "i-012345",
  "cloud": "aws",
  "metrics": {"cpu": 80, "memory": 70}
}
```
- Example:
```bash
curl -X POST http://localhost:8000/api/scale -H 'Content-Type: application/json' \
  -d '{"resource_id":"i-012345","cloud":"aws","metrics":{"cpu":80}}'
```

## POST /delete
- Deletes a deployed resource.
- Request Body:
```json
{
  "resource_id": "i-012345",
  "cloud": "aws"
}
```

## GET /status
- Returns orchestrator inventory.
- Response:
```json
{
  "resources": [
    {"resource_id": "i-012345", "cloud": "aws"}
  ]
}
```

## GET /metrics
- Returns the latest metrics snapshot for tracked resources.
- Response:
```json
[
  {"resource_id": "i-012345", "cpu": 32.5, "memory": 48.2}
]
```

## POST /policy
- Set/override scaling policy thresholds.
- Request Body:
```json
{
  "cpu_threshold": 70,
  "memory_threshold": 75,
  "scale_out": true,
  "scale_in": true
}
```
- Example:
```bash
curl -X POST http://localhost:8000/api/policy -H 'Content-Type: application/json' \
  -d '{"cpu_threshold":65,"scale_out":true}'
```
