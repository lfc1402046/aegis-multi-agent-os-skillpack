"""
3 个示例 Agent + 2 个示例工具
展示 Aegis 多智能体框架的核心能力
"""

from agent import Agent


class EchoAgent(Agent):
    """简单回声 Agent（用于演示）"""

    def __init__(self):
        super().__init__("echo", capabilities=["echo", "*"])

    def handle(self, task: dict) -> dict:
        return {
            "status": "success",
            "agent": self.name,
            "output": f"Echo: {task.get('input', '')}",
        }


class MathAgent(Agent):
    """数学计算 Agent - 调用 calculator 工具"""

    def __init__(self):
        super().__init__("math", capabilities=["math", "calculation"])
        # 依赖注入：在 handle 时通过 context 拿到 tools
        self.tools = None  # 由 orchestrator 注入

    def handle(self, task: dict) -> dict:
        expression = task.get("input", "")
        # 通过 context 拿到工具
        ctx = task.get("context", {})
        tool = ctx.get("tools")
        if tool is None:
            return {"status": "error", "agent": self.name, "error": "缺少工具"}

        result = tool.call("calculator", expression=expression)
        return {
            "status": result["status"],
            "agent": self.name,
            "output": result.get("result", result.get("error")),
        }


class SummaryAgent(Agent):
    """摘要 Agent - 接收文本并返回摘要（演示版：取前50字）"""

    def __init__(self):
        super().__init__("summary", capabilities=["summary", "text"])

    def handle(self, task: dict) -> dict:
        text = task.get("input", "")
        summary = text[:50] + "..." if len(text) > 50 else text
        return {
            "status": "success",
            "agent": self.name,
            "output": summary,
        }
