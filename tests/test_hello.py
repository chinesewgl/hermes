"""hello 模块的单元测试。"""

import sys
from pathlib import Path

# 把 src/ 加入 import 路径
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import pytest  # noqa: E402

from hello import greet  # noqa: E402


def test_greet_normal():
    assert greet("Alice") == "Hello, Alice!"


def test_greet_chinese():
    assert greet("小明") == "Hello, 小明!"


def test_greet_empty_raises():
    with pytest.raises(ValueError):
        greet("")
