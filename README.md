# 🛡️ env-guard-cli

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

A lightweight, zero-hassle CLI tool to validate `.env` files against a defined JSON schema. Prevent production crashes caused by missing or incorrectly typed environment variables.

## ✨ Features
- 🔍 Checks for missing required variables.
- 🧪 Validates basic data types (`str`, `int`, `bool`).
- ⚡ Blazing fast, written in Python with `typer`.
- 🛠️ Zero configuration required beyond a simple `schema.json`.

## 🚀 Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/env-guard-cli.git
cd env-guard-cli

# Install via pip (editable mode)
pip install -e .
