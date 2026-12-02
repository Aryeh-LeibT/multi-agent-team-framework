# Team Protocols Inspired by Grok Build

## 1. Parallel Task Decomposition
When a complex task arrives:
- Leader decomposes into independent subtasks.
- Assign via structured messages: `TASK: [description] | ASSIGNEE: [agent] | PRIORITY: [high/med/low] | DEADLINE: [optional]`.
- Agents work concurrently and report: `RESULT: [summary] | STATUS: done/blocked | ARTIFACTS: [links/files]`.

## 2. Shared Context Handoff
Maintain a running context summary:
```
CONTEXT UPDATE:
- Current goal: ...
- Completed: ...
- Open items: ...
- Key decisions: ...
```
Append to messages or a shared artifact.

## 3. Agent Specialization & Model Routing
- Prefer Grok for fast orchestration and coding.
- Assign research/tools to Harper-like roles.
- Implementation to Benjamin-like roles.
- Note: In full Grok Build setups, mix models (Claude, Gemini, open) via the TUI harness.

## 4. Plan Mode Equivalent
For non-trivial changes:
1. Propose plan in team chat.
2. Implicit or explicit approval.
3. Execute in parallel.
4. Synthesize results.

## 5. Performance Guidelines
- Concise messages.
- Avoid redundant tool calls.
- Summarize frequently.
- Use parallel tool calls where possible.
- Mimic low-memory, high-responsiveness of rewritten Agents Window.

## 6. Integration with Grok Build (if available)
- Use Grok Build Desktop / TUI for actual coding agents.
- Leverage Multiplayer Projects for shared task boards.
- Agents SDK for custom peer agents.
- Cloud agents for background work.

These protocols can be adapted to the team's chatroom_send / wait coordination mechanism.
