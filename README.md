# Simple Workspace

This repository contains two Docker-based tasks:

- [t1/](t1/) — includes [t1/docker-compose.yaml](t1/docker-compose.yaml)
- [t2/](t2/) — includes:
  - [t2/docker-compose.yaml](t2/docker-compose.yaml)
  - [t2/book-storing-api/](t2/book-storing-api/)
  - [t2/book-storing-portal/](t2/book-storing-portal/)

## Project Layout

```text
t1/
  docker-compose.yaml
t2/
  docker-compose.yaml
  book-storing-api/
  book-storing-portal/
```

## Quick Start

### Task 1
From `t1`:
```bash
docker compose up --build
```

### Task 2
From `t2`:
```bash
docker compose up --build
```

## Component Docs

- Portal docs: [t2/book-storing-portal/README.md](t2/book-storing-portal/README.md)
- API docs: [t2/book-storing-api/README.md](t2/book-storing-api/README.md)
