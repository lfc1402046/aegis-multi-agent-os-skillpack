"""
Aegis 多智能体框架单元测试
"""

import unittest
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from orchestrator import Orchestrator
from example_agents import EchoAgent, MathAgent, SummaryAgent


def safe_calc(expression: str) -> str:
    allowed = set("0123456789+-*/.() ")
    if not all(c in allowed for c in expression):
        raise ValueError("非法字符")
    return str(eval(expression))


class TestAegis(unittest.TestCase):

    def setUp(self):
        self.orch = Orchestrator()
        self.orch.add_agent(EchoAgent())
        self.orch.add_agent(MathAgent())
        self.orch.add_agent(SummaryAgent())
        self.orch.add_tool("calculator", safe_calc, "安全计算")

    def test_dispatch_echo(self):
        r = self.orch.dispatch({"type": "echo", "input": "hi"})
        self.assertEqual(r["status"], "success")
        self.assertEqual(r["agent"], "echo")
        self.assertEqual(r["output"], "Echo: hi")

    def test_dispatch_math_uses_tool(self):
        r = self.orch.dispatch({
            "type": "math", "input": "3 + 4",
            "context": {"tools": self.orch.tools},
        })
        self.assertEqual(r["status"], "success")
        self.assertEqual(r["output"], "7")
        self.assertEqual(r["agent"], "math")

    def test_exact_match_priority_over_wildcard(self):
        """精准匹配的 Agent 优先于通配符 Agent"""
        r = self.orch.dispatch({"type": "math", "input": "10-3",
                                "context": {"tools": self.orch.tools}})
        self.assertEqual(r["agent"], "math")

    def test_wildcard_fallback(self):
        """未知类型 → 通配符兜底"""
        r = self.orch.dispatch({"type": "unknown", "input": "?"})
        self.assertEqual(r["agent"], "echo")

    def test_pipeline_placeholder(self):
        """pipeline 占位符替换"""
        tasks = [
            {"type": "echo", "input": "Hello"},
            {"type": "summary", "input": "{step_1}"},
        ]
        results = self.orch.pipeline(tasks)
        self.assertEqual(len(results), 2)
        # step_2 的 input 应该是 step_1 的 output
        self.assertIn("Echo: Hello", results[1]["output"])

    def test_parallel_dispatch(self):
        """并行分派给所有能处理的 Agent"""
        results = self.orch.dispatch_parallel({"type": "echo", "input": "hi"})
        # echo 是唯一能处理 echo 类型的
        self.assertGreater(len(results), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
