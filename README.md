# Python Study Note

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Language](https://img.shields.io/badge/Python-3.8%2B-3776AB)

A structured collection of Python study notes, data-type deep dives, file-handling guides, 520+ beginner-friendly practice problems, and runnable reference scripts created during **Computer Science & Technology (CST) Diploma** learning.

## Study Notes & Companion Code Index

| Resource | Companion Script | Description |
| :--- | :--- | :--- |
| [`python-day-1/Python_Data_Types.md`](./python-day-1/Python_Data_Types.md) | [`python-day-1/data_types_demo.py`](./python-day-1/data_types_demo.py) | Day 1 — Python data types, variables, and core examples |
| [`files_type.md`](./files_type.md) | [`examples/file_inspector.py`](./examples/file_inspector.py) | Comprehensive guide to file types, MIME types, and double-extension safety |
| [`520+easy_problem.md`](./520+easy_problem.md) | [`examples/starter_solutions.py`](./examples/starter_solutions.py) | 520+ easy Python practice problems with tested starter solutions |

## Topics Covered

- Python syntax, variables, and operators
- Core data types (`int`, `float`, `str`, `list`, `tuple`, `dict`, `set`, `bool`, `NoneType`)
- Control flow (`if`/`elif`/`else`, `for`/`while` loops)
- Functions, modules, and code organization
- Object-Oriented Programming (classes and inheritance)
- File types, MIME types, file I/O, and exception handling
- 520+ hands-on practice exercises with automated `unittest` examples

## Repository Structure

```text
Python_study_note/
├── python-day-1/
│   ├── Python_Data_Types.md   # Python data types study note
│   └── data_types_demo.py     # Runnable built-in data types demo
├── examples/
│   ├── file_inspector.py      # Extension, MIME type & double-extension checker
│   └── starter_solutions.py   # Reference solutions for selected easy problems
├── tests/
│   └── test_study_notes.py    # Automated unittest suite
├── 520+easy_problem.md        # 520+ beginner practice problems
├── files_type.md              # File types & handling reference
├── .gitignore
├── LICENSE                    # MIT License
└── README.md
```

## How to Run & Test

```bash
git clone https://github.com/MahediIslamNadim/Python_study_note.git
cd Python_study_note

python3 python-day-1/data_types_demo.py
python3 examples/file_inspector.py
python3 examples/starter_solutions.py
python3 -m unittest discover -s tests -v
```

## Author & License

Maintained by **Mahedi Islam Nadim**. Licensed under the MIT License — see [LICENSE](./LICENSE) for details.
