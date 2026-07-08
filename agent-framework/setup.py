"""
🔥 AgentForge — 轻量级 Python AI 智能体框架

一个面向 2026 年 AI 智能体技术趋势的轻量级开源框架。
注重多智能体协作、多模态交互、工具调用和任务编排。
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="agent-forge",
    version="0.1.0",
    author="AgentForge Team",
    author_email="team@agent-forge.dev",
    description="🔥 轻量级 Python AI 智能体框架 - 多智能体协作、工具调用、任务编排",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/agent-forge/agent-forge",
    project_urls={
        "Documentation": "https://agent-forge.dev",
        "Source": "https://github.com/agent-forge/agent-forge",
        "Bug Tracker": "https://github.com/agent-forge/agent-forge/issues",
    },
    packages=find_packages(include=["agent_forge", "agent_forge.*"]),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.9",
    install_requires=requirements,
    keywords=[
        "ai", "agent", "multi-agent", "llm", "framework",
        "智能体", "AI框架", "多智能体",
    ],
)
