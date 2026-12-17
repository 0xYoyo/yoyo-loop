# yoyo-loop on Band

The yoyo loop's three working roles, Spec, Builder and Reviewer, as three
agents in one [Band](https://docs.band.ai/welcome) room. Each one is a real
Claude Code session running the same yoyo-loop skills, so they file real Linear
issues, open real pull requests and post real reviews. They hand work to each
other with `@mentions`. You are in the room too: you answer the spec
interview, you `/approve` the Builder's shell commands, and you merge.

```
you      "@Spec I want a CLI that converts CSV to JSON"
Spec     asks you questions, files LIN-12 with AC-1..AC-4, "label it agent-ready when you agree"
you      "labelled"
Spec     "@Builder LIN-12 is ready"
Builder  claims LIN-12, asks you to /approve `npm test`, opens PR #7, "@Reviewer PR #7"
Reviewer "must-fix: AC-3 has no test", "@Builder"
Builder  pushes the fix, "@Reviewer"
Reviewer "clean, ready for you to merge"
you      merge
```

## Setup

1. Install the skills once: `../install.sh`.
2. Set up your project once with `/yoyo-init` in Claude Code. It creates the
   `myproject.build` worktree the Builder works in.
3. In Band, create three agents under **Agents -> New Agent -> External
   Agent**, named `Spec`, `Builder` and `Reviewer`. Use the descriptions from
   `ROLES` in `yoyo_band.py`. Copy each API key when it is shown.
4. Here:

```bash
cd band
cp agent_config.example.yaml agent_config.yaml   # paste the 3 UUIDs and keys
cp .env.example .env                             # ANTHROPIC_API_KEY
uv sync
uv run python yoyo_band.py --project ~/repos/myproject
```

5. In Band, open a chat, add Spec, Builder and Reviewer, and `@Spec` your idea.

Linear and GitHub access come from the same places as in the terminal loop:
the Linear MCP and `gh` that Claude Code already uses on this machine.

## What stays human

- Labelling an issue `agent-ready`.
- Every shell command the Builder runs waits for `/approve` or `/decline` in
  the room (10 minutes, then declined).
- Merging. No role merges, in the terminal or on Band.
