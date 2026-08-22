"""
Agent 基类 - 所有 Agent 必须实现
"""

from abc import ABC, abstractmethod
from typing import Any


class Agent(ABC):
    """Agent 抽象基类"""

    def __init__(self, name: str, capabilities: list[str]):
        """
        Args:
            name: Agent 名称（唯一）
            capabilities: 能处理的任务类型列表（如 ["math", "writing"]）
        """
        self.name = name
        self.capabilities = capabilities

    def can_handle(self, task_type: str) -> bool:
        """判断是否能处理某种任务"""
        return task_type in self.capabilities or "*" in self.capabilities

    @abstractmethod
    def handle(self, task: dict) -> dict:
        """
        处理任务
        Args:
            task: {"type": "...", "input": "...", "context": {...}}
        Returns:
            {"status": "success"|"error", "output": "...", "agent": self.name}
        """
        pass

    def __repr__(self):
        return f"<Agent name={self.name} caps={self.capabilities}>"
