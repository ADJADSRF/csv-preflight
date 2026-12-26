# CSV Preflight

Find broken rows before importing a CSV into a database or spreadsheet. The checker reads one record at a time on your computer, leaves the original file untouched and reports field positions without printing cell values.

## Try the sample

Choose **Code → Download ZIP**, unzip the folder and open a terminal in it. With Python 3.9 or newer, run the following command. No packages are required.

```sh
python3 preflight.py sample.csv
```

On Windows, replace `python3` with `py`. The sample contains two deliberate mistakes.

```text
3 rows | 3 columns | 2 issues
Line 3: blank value in column 3
Line 4: expected 3 fields, found 2
```

Line 3 ends with a comma, so the score exists but is blank. Line 4 has only two fields. Add a score after the comma on line 3 and append `,92` to line 4. Save and rerun to see zero issues.

## Check your own data

```sh
python3 preflight.py sales.csv --json
python3 preflight.py export.tsv --delimiter tab
python3 preflight.py records.csv --delimiter ";"
```

Use UTF-8 with an optional BOM and a header row. The default separator is a comma. Tab, semicolon and pipe are also supported. Choose the correct separator explicitly because a wrong one can make a file look like a valid single column.

- Empty and repeated headers are flagged after trimming spaces and ignoring case.
- Every whitespace-only or empty field counts as an issue, even in optional columns.
- Short and long rows count once per width mismatch. For quoted multiline records, the line number is the final physical line.
- Reports count all issues and show the first 20. The checker does not validate data types or repair files.

## Automation

Exit codes are **0** for clean input, **1** for findings and **2** for argument, file or parsing errors. JSON reports include `rows`, `columns`, `issues` and `examples`. Errors go to standard error.

## Contributing

Run `python3 -m unittest -v` before opening a pull request. Include a small synthetic example and a regression test for any bug fix. Please keep private datasets out of issues. A useful first contribution would be a flag to allow blanks in selected columns.

MIT licensed.
