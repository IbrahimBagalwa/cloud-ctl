# CloudCTL

A simple cloud simulation CLI tool.

## Commands

### Create resources:

```bash
python main.py create --file examples/infra.yaml
```

### List resources:

```bash
python main.py delete --name web-1
```

## Your Task

Fill in the TODOs inside:

cloudctl/core
cloudctl/cli
cloudctl/models

---

# CLI LAYER

---

## `cloudctl/cli/parser.py`

```python
import argparse

def parse_args():
    parser = argparse.ArgumentParser(description="CloudCTL CLI")

    subparsers = parser.add_subparsers(dest="command")

    # CREATE
    create = subparsers.add_parser("create")
    create.add_argument("--file", required=True)
    create.add_argument("--dry-run", action="store_true")

    # LIST
    subparsers.add_parser("list")

    # DELETE
    delete = subparsers.add_parser("delete")
    delete.add_argument("--name", required=True)

    # UPDATE (stretch)
    update = subparsers.add_parser("update")
    update.add_argument("--name", required=True)
    update.add_argument("--cpu", type=int)
    update.add_argument("--memory", type=int)

    return parser.parse_args()
```
