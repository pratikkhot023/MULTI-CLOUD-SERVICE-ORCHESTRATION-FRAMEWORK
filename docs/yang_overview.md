# YANG Overview

## Why YANG?

- Provides a vendor-neutral schema language to describe networking and NFV services.
- Enables intent-based automation with strict typing, defaults, and validation.
- Facilitates interoperability between orchestrator modules and external systems.

## VNF Model Structure

The sample `vnf.yang` defines:

- `vnf-spec` container with service-level attributes (name, cloud).
- `resources` sub-container describing CPU, memory, storage, and region.
- `networking` with VPC/subnet/security references.
- `scaling` rules specifying min/max instances and thresholds.

```
module vnf {
  container vnf-spec {
    leaf name { type string; }
    container resources { leaf cpu_cores { type uint8; default 2; } }
    container scaling { leaf cpu_threshold { type uint8; default 70; } }
  }
}
```

## Parser Pipeline

1. `YangParser` loads models from `backend/src/yang/models` using `pyang` repositories.
2. Model validation is performed; parse errors raise `YangParserError` with context.
3. Containers and leaves are traversed and converted into nested dictionaries capturing `type`, `default`, `enum`, and `description` metadata.
4. The orchestrator uses parsed metadata to derive deployment parameters (instance types, policy defaults, etc.).

```
graph TD
  A[YANG File] --> B[pyang Context]
  B --> C[YangParser]
  C --> D[Python Dict Spec]
  D --> E[Service Orchestrator]
```
