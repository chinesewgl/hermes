"""示例模块：演示一个可测试的函数。"""


def greet(name: str) -> str:
    """返回对 name 的问候语。"""
    if not name or not name.strip():
        raise ValueError("name 不能为空")
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet("World"))
