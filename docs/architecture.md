# Architecture

## System Overview

The framework exposes a FastAPI backend that parses YANG service definitions and orchestrates deployments across AWS, Azure, and OpenStack. A React dashboard visualizes inventory, monitoring, and policy-driven scaling decisions.

## Component Diagram

```
graph TD
  A[YANG Models] --> B[Parser]
  B --> C[Service Orchestrator]
  C --> D[Scaling Engine]
  C --> E[Monitoring Engine]
  D --> F[AWS]
  D --> G[Azure]
  D --> H[OpenStack]
  E --> F
  E --> G
  E --> H
  C --> I[MongoDB]
  C --> J[REST API]
  J --> K[React Dashboard]
```

## Deployment Flow

1. Operator uploads/chooses a YANG VNF model via the dashboard.
2. FastAPI endpoint invokes the YANG parser to transform the model into a normalized spec.
3. Service orchestrator determines the target cloud and calls the provider client.
4. Provider clients (boto3, azure-mgmt, openstacksdk) create the resource and return metadata.
5. Orchestrator persists deployment metadata and responds to the UI.

## Request Flow

```
sequenceDiagram
  participant UI as React Dashboard
  participant API as FastAPI Layer
  participant ORCH as Service Orchestrator
  participant DB as MongoDB
  UI->>API: REST request (/deploy,/scale,...)
  API->>ORCH: Invoke orchestration method
  ORCH->>DB: Persist/retrieve state
  ORCH-->>API: Response payload
  API-->>UI: Rendered result
```

## Orchestration Flow

```
graph TD
  YANG[YANG Parser] --> SPEC[Normalized Spec]
  SPEC --> ORCH[Service Orchestrator]
  ORCH --> POL[Policy Engine]
  ORCH --> MON[Monitoring Engine]
  POL --> SCALE[Scaling Engine]
  SCALE --> Clouds[AWS/Azure/OpenStack]
  MON --> API[REST API]
  API --> UI[Dashboard]
```

## Scaling Flow

```
sequenceDiagram
  participant M as Monitoring Engine
  participant P as Policy Engine
  participant S as Scaling Engine
  participant C as Cloud Client
  M->>P: Metrics (cpu, memory)
  P->>S: Decision {scale_out|scale_in}
  S->>C: scale_instance(resource_id, direction)
  C-->>S: Result
  S-->>UI: Update status
```

## Monitoring Flow

```
graph LR
  subgraph Clouds
    AWS[AWS CloudWatch]
    Azure[Azure Monitor]
    OS[OpenStack Telemetry]
  end
  AWS -->|metrics| ME[Monitoring Engine]
  Azure -->|metrics| ME
  OS -->|metrics| ME
  ME --> API[REST /metrics]
  API --> UI[React Charts]
```
