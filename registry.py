"""
Agent 注册表 - 管理所有 Agent
支持按能力查找、按名称查找
"""

from typing import Optional
from agent import Agent


class Registry:
    """Agent 注册中心"""

    def __init__(self):
        self._agents: dict[str, Agent] = {}

    def register(self, agent: Agent) -> None:
        """注册一个 Agent"""
        if agent.name in self._agents:
            raise ValueError(f"Agent '{agent.name}' 已存在")
        self._agents[agent.name] = agent

    def get(self, name: str) -> Optional[Agent]:
        """按名称获取 Agent"""
        return self._agents.get(name)

    def find_capable(self, task_type: str) -> list[Agent]:
        """查找能处理某类型任务的所有 Agent

        优先级：精准匹配 > 通配符 *
        """
        # 优先精准匹配
        exact = [a for a in self._agents.values()
                 if task_type in a.capabilities]
        # 通配符（兜底）
        wildcards = [a for a in self._agents.values()
                     if "*" in a.capabilities and a not in exact]
        # 精准匹配存在则只用精准匹配；否则才用通配符
        return exact if exact else wildcards

    def all(self) -> list[Agent]:
        """所有 Agent"""
        return list(self._agents.values())

    def __len__(self):
        return len(self._agents)

    def __repr__(self):
        return f"<Registry agents={list(self._agents.keys())}>"
