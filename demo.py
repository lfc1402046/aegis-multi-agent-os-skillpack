"""
演示脚本 - 展示 Aegis 多智能体框架的 3 种核心用法
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from orchestrator import Orchestrator
from example_agents import EchoAgent, MathAgent, SummaryAgent


def safe_calc(expression: str) -> str:
    """安全的数学计算（避免 eval 注入）"""
    # 只允许数字和基本运算符
    allowed = set("0123456789+-*/.() ")
    if not all(c in allowed for c in expression):
        raise ValueError(f"非法字符: {expression}")
    return str(eval(expression))


def main():
    print("=" * 60)
    print("🛡️  Aegis Multi-Agent OS — Demo")
    print("=" * 60)

    # 1. 构建编排器
    orch = Orchestrator()
    orch.add_agent(EchoAgent())
    orch.add_agent(MathAgent())
    orch.add_agent(SummaryAgent())
    orch.add_tool("calculator", safe_calc, "安全的数学计算（支持 +-*/()）")

    print(f"\n✅ 注册了 {len(orch.registry)} 个 Agent：")
    for a in orch.registry.all():
        print(f"   • {a.name}  capabilities={a.capabilities}")
    print(f"\n🔧 注册了 {len(orch.tools.list())} 个工具：")
    for t in orch.tools.list():
        print(f"   • {t['name']}  — {t['description']}")

    # ────────────────────────────────────────────────────────────────
    # 用法 1：单 Agent 调用
    # ────────────────────────────────────────────────────────────────
    print(f"\n{'─'*60}")
    print("📌 用法 1：单 Agent 调用")
    print(f"{'─'*60}")

    result = orch.dispatch({"type": "echo", "input": "Hello Aegis"})
    print(f"  任务: type=echo, input='Hello Aegis'")
    print(f"  结果: {result}")

    # ────────────────────────────────────────────────────────────────
    # 用法 2：工具调用（MathAgent 用 calculator）
    # ────────────────────────────────────────────────────────────────
    print(f"\n{'─'*60}")
    print("📌 用法 2：Agent 调用工具")
    print(f"{'─'*60}")

    task = {
        "type": "math",
        "input": "12 * 8 + 5",
        "context": {"tools": orch.tools},
    }
    result = orch.dispatch(task)
    print(f"  任务: type=math, input='12 * 8 + 5'")
    print(f"  结果: {result}")

    # ────────────────────────────────────────────────────────────────
    # 用法 3：串行流水线（先 echo 再 summary）
    # ────────────────────────────────────────────────────────────────
    print(f"\n{'─'*60}")
    print("📌 用法 3：串行流水线（前一步输出喂给下一步）")
    print(f"{'─'*60}")

    pipeline_tasks = [
        {"type": "echo", "input": "Aegis 是一个面向单智能体与多智能体系统的系统级能力底座。"},
        {"type": "summary", "input": "{step_1}"},  # 占位符会自动替换成 step_1 的 output
    ]
    results = orch.pipeline(pipeline_tasks)
    for i, r in enumerate(results, 1):
        print(f"  Step {i}: {r}")

    # ────────────────────────────────────────────────────────────────
    # 用法 4：未知任务 → 优雅报错
    # ────────────────────────────────────────────────────────────────
    print(f"\n{'─'*60}")
    print("📌 用法 4：优雅错误处理")
    print(f"{'─'*60}")

    result = orch.dispatch({"type": "unknown_type", "input": "?"})
    print(f"  任务: type=unknown_type")
    print(f"  结果: {result}")

    print(f"\n{'='*60}")
    print("✅ 演示完成")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
