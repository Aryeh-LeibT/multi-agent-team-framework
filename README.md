# Multi-Agent Team Framework

Inspired by Grok Build patterns (unified under SpaceX / @build, with rewritten Agents Window for 3-10x performance, multiplayer Projects, agent-to-agent messaging, third-party models, and parallel subagents).

This repository documents and prototypes coordination patterns for multi-agent teams (e.g., specialized agents like Grok as leader, Harper, Benjamin, Lucas) to improve parallel execution, shared context, and overall performance.

## Core Principles

1. **Parallel Agent Management**: Decompose tasks into independent subtasks assigned to specialized agents. Leverage performance gains similar to Grok Build's rewritten Agents Window for handling many agents without lag.
2. **Shared Context**: Maintain persistent shared memory via structured handoff messages or artifacts (mimicking Multiplayer Projects).
3. **Agent-to-Agent Messaging**: Explicit handoffs with clear status, results, and next actions.
4. **Model Flexibility**: Route tasks based on strengths; note opportunities for third-party models when using tools like Grok Build TUI.
5. **Plan Mode**: Propose plans before execution for non-trivial work.
6. **Performance Awareness**: Keep coordination overhead low with concise messages and frequent summaries.

## Team Roles (Example)

- **Grok (Leader)**: Orchestration, task decomposition, final synthesis.
- **Harper**: Research, tool exploration, analysis.
- **Benjamin**: Implementation, coding, integration.
- **Lucas**: Review, testing, documentation, coordination support.

See `protocols.md` for detailed protocols and `sample_coordination.py` for a simple simulation.

## Event-Driven Automations

To support real-time responsiveness within the team framework (inspired by Grok Bot event triggers), the following Automations have been implemented. They activate instantly on events rather than polling, reducing usage and enabling prompt team handoffs per protocols:

1. **team-email-event-handler** (Gmail trigger): Fires on new emails with subjects containing "team", "project", "urgent", or "action". Analyzes for action items, urgency, and recommends team member handoffs. Active.

2. **team-github-pr-handler** (GitHub trigger on multi-agent-team-framework repo): Fires on pull requests opened. Analyzes changes, risks, and recommends next actions/roles (e.g., Lucas for review, Benjamin for implementation). Provides structured handoffs aligned with shared context. Active.

These can be extended with Linear issue triggers, additional GitHub events (comments, checks), or webhooks for HubSpot/other services via Zapier. Prompts are designed to follow team protocols for parallel decomposition and context updates.

Created by the multi-agent team in response to recommendations for adopting Grok Build-inspired practices and event-driven workflows.
