# Multi-Cloud Service Orchestration Framework

## Abstract
A lightweight ONAP-inspired platform was developed to orchestrate network functions across AWS, Azure, and OpenStack using YANG-defined service templates, a FastAPI backend, and a React visualization dashboard.

## Problem Statement
Telecom operators and enterprises struggle to coordinate VNFs across heterogeneous clouds. Manual deployments are error-prone and lack unified observability.

## Existing Solutions
Full-scale systems such as ONAP and OSM provide comprehensive orchestration but require significant infrastructure footprint and expertise, making them unsuitable for lightweight deployments or academic environments.

## Proposed Solution
Implement a modular orchestrator that:
- Ingests YANG models for consistency and validation.
- Abstracts cloud-specific operations via provider clients.
- Applies policy-driven scaling and monitoring loops.
- Exposes REST APIs consumed by a web dashboard for visibility.

## Methodology
1. Define YANG schema for VNFs and parse it with pyang.
2. Create provider adapters (boto3, azure-mgmt, openstacksdk).
3. Implement orchestration, monitoring, scaling, and policy engines.
4. Build FastAPI endpoints and MongoDB persistence.
5. Develop a React + Tailwind UI with Recharts for monitoring.

## Architecture
See `docs/architecture.md` for diagrams covering component interaction, deployment, scaling, and monitoring flows.

## Testing
- Unit-level checks of YANG parser and policy decisions.
- Mocked provider clients to ensure orchestration flows succeed without real credentials.
- Manual API testing via FastAPI docs and cURL.
- Frontend tested using Vite dev server with mocked backend responses.

## Results
- End-to-end deploy/scale/delete/status flows operational via REST.
- Dashboard renders resource inventory, monitoring charts, and synthetic logs.
- Policies can be updated dynamically to trigger scale-in/out decisions.

## Conclusion
The framework demonstrates a pragmatic approach to multi-cloud network service orchestration, balancing standards compliance (YANG) with developer-friendly tooling. Future work includes workflow automation, CI/CD integration, and closed-loop assurance leveraging real telemetry feeds.
