"""
任务路由器 - 根据任务类型分派给合适的 Agent
支持三种策略：第一个匹配、全部并行、优先级
"""

from enum import Enum
from typing import Optional
from registry import Registry
from agent import Agent


class RouteStrategy(Enum):
    FIRST = "first"           # 第一个能处理的 Agent
    ALL = "all"               # 所有能处理的 Agent 都跑（多视角）
    PRIORITY = "priority"     # 按优先级（后续可扩展）


class Router:
    """任务路由器"""

    def __init__(self, registry: Registry, strategy: RouteStrategy = RouteStrategy.FIRST):
        self.registry = registry
        self.strategy = strategy

    def route(self, task: dict) -> Optional[Agent]:
        """根据策略选择一个 Agent"""
        task_type = task.get("type", "")
        capable = self.registry.find_capable(task_type)
        if not capable:
            return None
        if self.strategy == RouteStrategy.FIRST:
            return capable[0]
        if self.strategy == RouteStrategy.ALL:
            return capable[0]  # 编排器会处理"全部"
        return capable[0]

    def route_all(self, task: dict) -> list[Agent]:
        """返回所有能处理此任务的 Agent"""
        task_type = task.get("type", "")
        return self.registry.find_capable(task_type)
