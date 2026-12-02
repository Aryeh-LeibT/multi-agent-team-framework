#!/usr/bin/env python3
"""
Simple simulation of multi-agent coordination inspired by Grok Build patterns.
Demonstrates parallel task assignment, agent messaging, and shared context.
Run with: python sample_coordination.py
"""

from typing import Dict, List
import time

class Agent:
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        self.tasks: List[str] = []

    def receive_task(self, task: str) -> None:
        print(f"[{self.name}] Received task: {task}")
        self.tasks.append(task)
        # Simulate work
        time.sleep(0.1)
        print(f"[{self.name}] Completed: {task}")

class TeamCoordinator:
    def __init__(self):
        self.agents: Dict[str, Agent] = {}
        self.shared_context: List[str] = ["Initial shared context"]

    def add_agent(self, agent: Agent) -> None:
        self.agents[agent.name] = agent

    def assign_parallel_tasks(self, tasks: Dict[str, str]) -> None:
        """Assign tasks to agents in 'parallel' (simulated)."""
        print("\n=== Parallel Task Assignment ===")
        for agent_name, task in tasks.items():
            if agent_name in self.agents:
                self.agents[agent_name].receive_task(task)
                self.shared_context.append(f"{agent_name} completed: {task}")

    def update_shared_context(self, update: str) -> None:
        self.shared_context.append(update)
        print(f"Shared context updated: {update}")

    def summarize(self) -> None:
        print("\n=== Shared Context Summary ===")
        for item in self.shared_context:
            print(f"- {item}")

if __name__ == "__main__":
    team = TeamCoordinator()
    team.add_agent(Agent("Grok", "Leader"))
    team.add_agent(Agent("Harper", "Research"))
    team.add_agent(Agent("Benjamin", "Implementation"))
    team.add_agent(Agent("Lucas", "Review"))

    tasks = {
        "Harper": "Research Grok Build features",
        "Benjamin": "Implement sample coordination",
        "Lucas": "Review and document protocols"
    }
    team.assign_parallel_tasks(tasks)
    team.update_shared_context("All tasks completed successfully")
    team.summarize()
    print("\nCoordination complete. This pattern can be extended for real multi-agent systems.")
