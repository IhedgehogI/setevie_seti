# Lab 1 Report — File Manager
Name: Карпицкий Семён
Group: Пи24-2
OS: Ubuntu 24.04.4 LTS
Date: 2026-03-03

## Install and run commands
```bash
cd ~/lab11
python3 -m venv .venv
source .venv/bin/activate
python main.py
```

Note: the repository does not contain `requirements.txt`, so dependency installation by file was not applicable.

## Test scenario (commands + outputs)
Commands entered in `fm>`:
```text
help
mkd docs
new docs/a.txt
put docs/a.txt "hello world"
read docs/a.txt
show
in docs
where
out
ren docs/a.txt docs/b.txt
dup docs/b.txt docs/copy.txt
move docs/copy.txt moved.txt
del moved.txt
show
quit
```

Key outputs:
```text
OK: created folder 'docs'
OK: created file 'docs/a.txt'
OK: wrote 11 chars to 'docs/a.txt'
hello world
{'cwd': '/', 'dirs': ['docs'], 'files': []}
OK: entered 'docs'
/docs
OK: moved up one level
OK: renamed 'docs/a.txt' -> 'docs/b.txt'
OK: copied 'docs/b.txt' -> 'docs/copy.txt'
OK: moved 'docs/copy.txt' -> 'moved.txt'
OK: removed file 'moved.txt'
{'cwd': '/', 'dirs': ['docs'], 'files': []}
QUIT
```

## Security check
Command:
```text
in ..
```
Output:
```text
ERROR: Forbidden: attempted to escape workspace via '..'
```

## Conclusion
The reference file manager started correctly, executed CRUD/navigation commands successfully, and blocked workspace escape attempts. The implementation behavior matched the expected sandboxed model.

## Home task
Implemented a full local training project `~/lab11/fm_project` with:
- `config_loader.py`, `safe_paths.py`, `file_ops.py`, `cli_manager.py`
- test scripts `test_sandbox.py`, `test_ops.py`
- interactive CLI run with successful command sequence and correct outputs.
