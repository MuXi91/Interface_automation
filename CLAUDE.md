# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working in this repository.

## Commands

Use the checked-in virtual environment (`.venv`) from the project root.

```sh
# Collect the currently pytest-discoverable box-detail test without sending a request
./.venv/bin/python -m pytest --collect-only -q cases/box/box_detail.py

# Run the box-detail test (sends an HTTP request to the configured service)
./.venv/bin/python -m pytest -v cases/box/box_detail.py

# Run a single test by node id
./.venv/bin/python -m pytest -v cases/box/box_detail.py::TestBoxDetail::test_normal_process_box_detail

# Filter this file by a pytest marker
./.venv/bin/python -m pytest -v cases/box/box_detail.py -m box
./.venv/bin/python -m pytest -v cases/box/box_detail.py -m smoke

# Check core modules for syntax errors
./.venv/bin/python -m py_compile base/request.py base/case.py read_host/read_config.py mysql/connect_mysql.py cases/box/box_detail.py
```

There is no build or lint configuration. Default repository-wide pytest discovery currently finds no tests (exit code 5); the API case files do not use pytest's default `test_*.py` / `*_test.py` filenames, so pass a case file explicitly. The explicit box-detail collection currently finds one test. Markers such as `title`, `priority`, `box`, and `smoke` are not registered in a pytest configuration, so pytest emits `PytestUnknownMarkWarning` for them.

Executing API cases requires the service host configuration: `.env` supplies `HOST`, and `~/host` maps that key to a host value. Collection-only does not execute the HTTP request.

## Architecture

- `cases/` contains API workflows. `base.case.case()` decorates a method with pytest metadata (`title`, `priority`, optional `groups`) and wraps execution with response logging and business-code validation. For pytest execution, use `Test*` class names and `test_*` method names; existing files are not all in that convention.
- `base/request.py` provides `Request`, which resolves the service host from `.env` plus `~/host`, builds request headers, and defines `raise_for_response()` for accepted business response codes. Case methods call this shared behavior either through the decorator or directly.
- `cases/__init__.py` also defines a `Case` metadata record and `select_cases()` filters for `main`, `full`, and `partial` modes. This registry is separate from pytest marker filtering. The root `main.py` is currently empty, so do not assume there is a working CLI runner for that registry.
- `read_host/read_config.py` parses key-value configuration files. `mysql/connect_mysql.py` provides the PyMySQL `DB` wrapper and transaction methods; `mysql/item.py` and `mysql/new_challenge.py` contain database-backed fixture lookups. Check the parser/caller contract before changing MySQL configuration: the current `DB` constructor passes `env_file` and `names` arguments to `read_host_config`, while the parser currently exposes only a `file_path` parameter.
- `cases/topup/normal_process_topup.py` is a multi-step payment workflow and uses both the application service and a payment sandbox; it is not a local-only test flow.

There is currently no README, pytest configuration, packaging/build file, or repository-local Cursor/Copilot instruction file to supplement this guidance.

## 代码编辑行为规范
1. 局部代码修改任务：仅操作用户明确指定的文件，禁止主动搜索、读取其他文件，不扩展修改范围。以最小的改动使用需求；
2. 同一个文件最多read 1次，不允许反复重复读取修改；
3. 优先局部行范围读取，尽量避免一次性读取整个文件；
4. 简单bug修复、单行逻辑调整，无需校验全局依赖；
5. 除非用户要求全局重构，否则禁止遍历整个项目目录。
6. 禁止臆测：不得凭空想象 API、函数、类、变量、文件路径、库的存在和需求。不确定时必须明示“不确定”或先询问，必须严格按照需求实现
7. 不允许擅自修改/优化代码，如果要修改之前的逻辑，除非用户要求修改或者经过同意，新需求必须不能影响到原逻辑