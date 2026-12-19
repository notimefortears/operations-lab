# rent-check

Validate an entire rent roll before import. Account IDs must be unique within a batch. All conflicting rows go to review, including the first. Output is a JSON audit with source row numbers. Amounts use decimal commas or points and are converted to integer cents.

From this directory with Python 3.11+ run:

```sh
python app.py demo.csv
python -m unittest -v
```

Use the header in demo.csv for your own fixtures. All examples are synthetic.
