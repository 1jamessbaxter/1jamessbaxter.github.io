# Small technical samples

[All projects](../README.md)

Two standalone, read-only utilities. Python 3.10+; standard library only.

| Sample | What to inspect |
| --- | --- |
| [Check local Markdown links](check_links.py) | Relative path resolution, missing files, clear exit codes |
| [Summarize check results](summarize_checks.py) | Validating JSON Lines input and handling incomplete results |

These are public demonstrations, separate from the private product code.

## Try them

From the repository root:

```text
python samples/check_links.py .
python samples/summarize_checks.py samples/example-checks.jsonl
python -m unittest discover -s samples -p "test_*.py"
```

The example results are synthetic and include an intentional failure. The summary exits with **1** for that fixture; **0** means all records passed, and **2** means missing, empty, or invalid input.

The link checker checks local inline Markdown links and images, including directory links. It skips external URLs and fragments. It does not check heading anchors, reference-style links, HTML, or remote availability.

Neither utility changes files or sends network requests. Their output is diagnostic, not a security audit.
