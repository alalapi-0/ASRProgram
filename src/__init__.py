"""ASRProgram 顶层包，用于聚合 asr/cli/utils 子模块。"""  # 模块文档字符串提供中文说明。

# 重新导出常用子模块，便于通过 `python -m src` 形式访问内部功能。  # 中文注释说明导出原因。
from . import asr, cli, utils  # noqa: F401

__all__ = ["asr", "cli", "utils"]  # 显式声明可导出符号列表。
