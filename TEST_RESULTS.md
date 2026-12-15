# Test results

Date: 2026-12-15

## Entry

Do not use the blue towel. That is where I hid the frog. He is sleeping.

72 characters, single line, inside the 1-140 character limit.

## Run

```bash
$ python3 main.py /tmp/mirror-test
Do not use the blue towel. That is where I hid the frog. He is sleeping.
72 characters -> /tmp/mirror-test/entry.txt

$ cat /tmp/mirror-test/entry.txt
Do not use the blue towel. That is where I hid the frog. He is sleeping.
```

`entry.txt` is 73 bytes: the 72-character line plus a trailing newline.

## Extra checks

- `python3 main.py a b` prints usage to stderr and exits 2.
- `validate()` rejects an empty string, a 141-character string,
  a string with a newline, leading/trailing padding, and a tab
  control character. All five rejections passed.

Result: pass.
