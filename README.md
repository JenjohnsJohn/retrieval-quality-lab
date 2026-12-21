# retrieval-quality-lab

Compare reciprocal rank with recall at a cutoff.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

With relevant IDs a and b, `metrics(["a","b"], ["x","a","a"], 3)` returns reciprocal rank 0.5 and recall 0.5. Moving a to first place improves only reciprocal rank. Offline ID comparisons use no model calls.

## Limitations

Binary relevance labels. Duplicate hits consume positions and add no coverage. Queries with no labels are excluded.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
