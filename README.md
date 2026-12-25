<div align="center">

# 📐 Unit Converter

**Converts length, mass, time and temperature from sentences such as 5 km to mi.**

<a href="https://github.com/fifthdivisionghost/unit-converter/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/unit-converter/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-60a5fa?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-60a5fa?style=flat-square">

<img src="assets/demo.svg" alt="Unit Converter running in a terminal">

</div>

## ✨ Features

- Understands a plain sentence instead of a chain of menus
- Refuses mixed units, unknown units and temperatures below absolute zero
- Shows how the number's type changes from int to float

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/unit-converter.git
cd unit-converter
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`int and float` · `Type conversion` · `math module` · `round` · `Nested dictionaries`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`converter.py`](converter.py) | The logic, with no input or printing |
| [`main.py`](main.py) | Prompts and printing |
| [`test_converter.py`](test_converter.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
