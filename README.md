# CivicLens

Reconcile proposed and actual spending by public budget category.

Compare spending within one period and currency. Amounts are integer cents. Negative variances indicate actual spending below plan. Blank percentage cells represent categories with zero planned spending. Verify categorization and financial context against the source documents.

## Run

Use Python 3.11 or later. The app uses only the standard library.

```sh
python -m unittest discover -s tests -v
python app.py --port 8768
```

Open http://127.0.0.1:8768, edit the synthetic example and choose **Run analysis**. Read the result table or expand the JSON report. Each array is capped at 300 rows. See [example.json](example.json) for keys and value types.

## Architecture

The loopback HTTP handler accepts one bounded form submission, decodes the JSON, and calls the pure `analyze` function. Validation checks each row before rendering. The result table and JSON are escaped before delivery to the browser. Source and results stay in request memory. The app has zero runtime package dependencies and makes zero external requests.

## Deployment

Extract the tested source artifact produced by the GitHub Actions workflow. Run the commands above on the destination machine and connect using that machine's browser. Keep the app bound to loopback. The server is designed for local operation. Public or multi-user operation would require a separate production server and access controls.
