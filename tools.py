"""
工具系统 - Agent 可调用的工具
"""

from typing import Callable, Any


class ToolRegistry:
    """工具注册中心"""

    def __init__(self):
        self._tools: dict[str, Callable] = {}

    def register(self, name: str, func: Callable, description: str = "") -> None:
        """注册一个工具"""
        if name in self._tools:
            raise ValueError(f"Tool '{name}' 已存在")
        self._tools[name] = {"func": func, "desc": description}

    def call(self, name: str, **kwargs) -> Any:
        """调用工具"""
        if name not in self._tools:
            return {"error": f"Tool '{name}' 不存在"}
        try:
            result = self._tools[name]["func"](**kwargs)
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "error", "error": str(e)}

    def list(self) -> list[dict]:
        """列出所有工具"""
        return [{"name": k, "description": v["desc"]} for k, v in self._tools.items()]
