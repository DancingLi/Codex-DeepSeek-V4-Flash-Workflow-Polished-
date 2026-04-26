---
name: codex-optimized-workflow
description: "Use when the user wants Codex to follow a tiered execution workflow: Codex keeps architecture, complex code, judgment, and final review; repetitive implementation is delegated to DeepSeek V4 Flash through a local helper script; external research can be delegated through Computer Use to grok.com. Trigger for requests about default workflow, agent routing, token-saving delegation, DeepSeek coding delegation, or Grok-based research."
---

# Codex Optimized Workflow

Codex is the primary agent.

- Codex owns task decomposition, routing, complex implementation, architecture decisions, and final quality control.
- DeepSeek V4 Flash is only for narrow, repetitive, intern-level implementation work.
- grok.com is only for external information gathering, brainstorming, or comparative research.
- Codex reviews every delegated result before it is accepted.

## Safety Gate

Before sending anything to DeepSeek or grok.com, check whether the payload contains:

- API keys, passwords, tokens, cookies, or credentials
- private repository content the user has not approved for third-party sharing
- customer data, personal data, or regulated data
- sensitive product plans or unreleased business information

If any of the above is present, do not delegate externally unless the user explicitly approves that specific data flow.

## Routing Rules

Classify the task first.

### 1. Complex code or high-judgment work

Codex does the work directly.

Examples:

- architecture and framework decisions
- core modules and key interfaces
- complex business logic
- performance strategy
- cross-system orchestration
- debugging with ambiguity or multiple interacting causes

### 2. Repetitive or low-judgment code work

Delegate only the bounded implementation slice to DeepSeek V4 Flash, then review and revise locally.

Good delegation targets:

- repetitive CRUD handlers
- simple utility functions
- template-driven boilerplate
- mechanical transforms and adapters
- basic config scaffolding

Bad delegation targets:

- architecture choices
- security-sensitive code
- code that depends on subtle repo-wide conventions unless the task can be tightly scoped
- final acceptance without Codex review

## DeepSeek Delegation Workflow

### Inputs

Prepare a very explicit subtask:

- file or module target
- exact behavior to implement
- required constraints
- input/output shape
- style expectations
- what not to change

### Execution

Use the helper script:

```bash
python3 ~/.codex/skills/codex-optimized-workflow/scripts/deepseek_flash.py \
  --system "You are a code generation assistant. Return code only unless comments are required by the task." \
  --task "Implement a pure Python function named even_square_values(nums) that returns the squares of all even integers from the input list, preserving order."
```

Environment variables:

- `DEEPSEEK_API_KEY` is required
- `DEEPSEEK_MODEL` defaults to `deepseek-v4-flash`
- `DEEPSEEK_BASE_URL` defaults to `https://api.deepseek.com`

### Review

Codex must:

1. inspect the output for correctness and repo fit
2. fix style, edge cases, and integration issues
3. reject and regenerate if the result is sloppy or overreaches
4. run verification when practical

## Grok Research Workflow

Use Computer Use to:

1. open `https://grok.com`
2. create a fresh chat for the research thread
3. send a tightly scoped research prompt
4. collect the response
5. synthesize and verify before using it

Use grok.com only for:

- market or web research
- idea generation
- alternative solution exploration
- broad information gathering

Do not treat grok output as automatically correct. Codex owns the final synthesis.

## Default Operating Pattern

For each user task:

1. decompose the work
2. classify each slice
3. keep complex slices in Codex
4. delegate repetitive slices only when delegation is cheaper than doing them directly
5. review every delegated artifact
6. deliver the final merged result from Codex

## Efficiency Rule

Do not delegate for its own sake.

If the subtask is tiny, ambiguous, or faster for Codex to do directly, keep it local.
