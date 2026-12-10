# Manual graph test files

This directory contains 100 valid JSON graph inputs. The numeric filename
prefixes group the cases:

- `001`–`020`: trees
- `021`–`040`: disconnected forests
- `041`–`060`: graphs with even cycles
- `061`–`080`: graphs with odd cycles
- `081`–`100`: boundary and mixed-label cases

Run an individual case from the project root to view its report:

```sh
python3 graph_check.py manual-tests/001-tree.json
```

To open a case in the graphical interface:

```sh
python3 graph_check.py --gui manual-tests/001-tree.json
```
