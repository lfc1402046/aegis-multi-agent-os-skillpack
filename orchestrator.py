"""
多 Agent 编排器 - 把多个 Agent 协同起来
支持：单 Agent 调用、串行流水线、并行多视角
"""

from typing import Any
from registry import Registry
from router import Router, RouteStrategy
from tools import ToolRegistry
from agent import Agent


class Orchestrator:
    """多 Agent 编排器"""

    def __init__(self):
        self.registry = Registry()
        self.tools = ToolRegistry()
        self.router = Router(self.registry, RouteStrategy.FIRST)

    def add_agent(self, agent: Agent) -> None:
        self.registry.register(agent)

    def add_tool(self, name: str, func, description: str = "") -> None:
        self.tools.register(name, func, description)

    def dispatch(self, task: dict) -> dict:
        """分派单个任务给一个 Agent"""
        agent = self.router.route(task)
        if not agent:
            return {
                "status": "error",
                "error": f"没有 Agent 能处理 task.type='{task.get('type')}'",
                "available_capabilities": self._all_capabilities(),
            }
        return agent.handle(task)

    def dispatch_parallel(self, task: dict) -> list[dict]:
        """并行分派给所有能处理的 Agent（多视角）"""
        agents = self.router.route_all(task)
        if not agents:
            return [{
                "status": "error",
                "error": f"没有 Agent 能处理 task.type='{task.get('type')}'",
            }]
        return [a.handle(task) for a in agents]

    def pipeline(self, tasks: list[dict]) -> list[dict]:
        """串行流水线（前一个输出可被后一个用）

        支持在 input / output 中用 {step_N} 占位符引用前一步的 output。
        """
        results = []
        context = {}
        for task in tasks:
            # 处理占位符替换（同时在 input 和 context 里）
            processed = self._resolve_placeholders(task, context)
            result = self.dispatch(processed)
            results.append(result)
            if result.get("status") == "success":
                context[f"step_{len(results)}"] = result.get("output")
        return results

    def _resolve_placeholders(self, task: dict, context: dict) -> dict:
        """替换 task 中的 {step_N} 占位符为 context 里的值"""
        import copy
        task = copy.deepcopy(task)

        def resolve(value):
            if isinstance(value, str) and "{" in value:
                try:
                    return value.format(**context)
                except KeyError:
                    return value
            if isinstance(value, dict):
                return {k: resolve(v) for k, v in value.items()}
            if isinstance(value, list):
                return [resolve(v) for v in value]
            return value

        return resolve(task)

    def _all_capabilities(self) -> list[str]:
        caps = set()
        for a in self.registry.all():
            caps.update(a.capabilities)
        return sorted(caps)
