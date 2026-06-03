# Hello World Node

A small Simplicity-style Python node for Module 0 training.

## Features
- asyncio-based publisher/subscriber
- in-memory mock pub/sub bus
- internal-style topic naming
- unit test

## Setup (Ubuntu)

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

```
hello_world_node/
├── pyproject.toml
├── README.md
├── .gitignore
├── scripts/
│   └── run_local.sh
├── src/
│   └── hello_world_node/
│       ├── __init__.py
│       ├── main.py
│       ├── node.py
│       ├── bus.py
│       └── messages.py
└── tests/
    └── test_node_unit.py
```
