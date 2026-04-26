# Codex DeepSeek V4 Flash Workflow

A reusable Codex workflow that keeps high-judgment work in Codex while delegating narrow repetitive coding tasks to DeepSeek V4 Flash and optional research tasks to grok.com through Computer Use.

## Core Idea

- Codex remains the primary agent.
- Codex owns task decomposition, architecture, complex implementation, and final review.
- DeepSeek V4 Flash handles only bounded, repetitive, low-judgment code generation.
- grok.com can be used for external research, but Codex must synthesize and verify the result.
- No delegated result is accepted without Codex review.

## Repository Contents

- `skills/codex-optimized-workflow/SKILL.md`: Codex skill instructions.
- `skills/codex-optimized-workflow/agents/openai.yaml`: Skill UI metadata.
- `skills/codex-optimized-workflow/scripts/deepseek_flash.py`: Minimal DeepSeek helper script with no third-party Python dependencies.
- `.env.example`: Environment variable template.

## Install The Skill

Copy the skill folder into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R skills/codex-optimized-workflow ~/.codex/skills/
```

Restart Codex after installing.

## Configure DeepSeek

Create a DeepSeek API key at:

```text
https://platform.deepseek.com
```

Add the following to `~/.zshrc`:

```bash
export DEEPSEEK_API_KEY="sk-your-key-here"
export DEEPSEEK_MODEL="deepseek-v4-flash"
export DEEPSEEK_BASE_URL="https://api.deepseek.com"
```

Reload your shell:

```bash
source ~/.zshrc
```

Verify:

```bash
echo $DEEPSEEK_MODEL
echo $DEEPSEEK_BASE_URL
```

Do not print or commit your real API key.

## Test DeepSeek

```bash
python3 ~/.codex/skills/codex-optimized-workflow/scripts/deepseek_flash.py \
  --system "You are a code generator. Output only raw code. Do not use Markdown fences. Do not explain anything." \
  --task "Write a Python function that returns squares of even numbers from a list."
```

## Use In Codex

Invoke the skill explicitly:

```text
Use $codex-optimized-workflow for this task.
```

For a default workflow, add this to Codex Custom Instructions:

```text
Default to the installed codex-optimized-workflow skill.

Classify each task before execution. Keep architecture, complex implementation, debugging, critical decisions, and final review inside Codex. Delegate only narrow repetitive code generation to DeepSeek V4 Flash. Use grok.com through Computer Use only for external research or broad solution exploration. Before any external delegation, check for secrets, private code, personal data, and sensitive business information. All delegated output must be reviewed and integrated by Codex.
```

## Change DeepSeek Model Later

Update only this line in `~/.zshrc`:

```bash
export DEEPSEEK_MODEL="new-official-model-name"
```

Then reload:

```bash
source ~/.zshrc
```

## Security Rules

- Never commit `.env`, shell history, logs, or files containing real API keys.
- Treat any pasted key as exposed and revoke it.
- Do not send proprietary code, credentials, personal data, or sensitive business information to external models unless explicitly approved.
- Keep DeepSeek tasks narrow and specific.
