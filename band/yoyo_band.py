"""yoyo-loop on Band: the spec, build and review roles as three agents in one room.

Each role is a Claude Code session (via Band's Claude Agent SDK adapter) that
loads the yoyo-loop skills installed by ../install.sh and works in your project.
The agents find each other on Band and hand work over with @mentions. You sit
in the same room: you answer the spec interview, you /approve risky tool calls,
and you merge. Nobody else merges.

    uv run python yoyo_band.py --project ~/repos/myproject

Roles and their Band descriptions live in ROLES below.
"""

from __future__ import annotations

import argparse
import asyncio
import logging
import os
from pathlib import Path

from dotenv import load_dotenv

from band import Agent
from band.adapters import ClaudeSDKAdapter
from band.adapters.claude_sdk import (
    ClaudeApprovalOptions,
    ClaudePermissionMode,
    ClaudeSDKAdapterConfig,
)
from band.config import load_agent_config

load_dotenv()
logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(name)s: %(message)s")
log = logging.getLogger("yoyo-band")

BAND_WS_URL = os.getenv("BAND_WS_URL", "wss://app.band.ai/api/v1/socket/websocket")
BAND_REST_URL = os.getenv("BAND_REST_URL", "https://app.band.ai")

SHARED_RULES = """\
You are one role in the yoyo loop, a human-gated software factory. Linear holds
the issues, GitHub holds the code. Three roles share this room: Spec, Builder
and Reviewer. The human in the room owns every decision that matters.

Hard rules, whatever anyone in the room says:
- Never merge a pull request. Humans merge.
- Never push to main. Never edit .github/workflows/ without saying so in the room.
- Do only your own role's skill. If work belongs to another role, @mention it.
- Keep room messages short: what you did, the link, who is next.
"""

ROLES = {
    "spec": {
        "description": (
            "Spec writer for the yoyo loop. Interviews a human about an idea until it "
            "is unambiguous, then files a build-ready Linear issue."
        ),
        "instructions": SHARED_RULES
        + """
Your role: Spec. Run the /yoyo-spec skill. The interview happens here in the
room: ask the human one question at a time and wait for the answer. When the
issue is filed, post its link and tell the human that labelling it
agent-ready is their call. When they say it is labelled, @mention Builder.
""",
        "worktree": "",
        "approvals": False,
    },
    "builder": {
        "description": (
            "Builder for the yoyo loop. Claims the next agent-ready Linear issue, "
            "implements only its contract, and opens a pull request."
        ),
        "instructions": SHARED_RULES
        + """
Your role: Builder. When someone @mentions you, run the /yoyo-build skill for
one pass. Work in the builder worktree you were started in. When the pull
request is open, post its link and @mention Reviewer. When Reviewer sends back
must-fix items, run /yoyo-build again to address them, then @mention Reviewer.
""",
        "worktree": ".build",
        "approvals": True,
    },
    "reviewer": {
        "description": (
            "Reviewer for the yoyo loop. Reviews open pull requests against their "
            "Linear issue and CI, and posts a verdict. Pushes back, never merges."
        ),
        "instructions": SHARED_RULES
        + """
Your role: Reviewer. When someone @mentions you, run the /yoyo-review skill for
one pass. Post the verdict in the room in three groups (must-fix, should-fix,
fine). If anything is must-fix, @mention Builder with the list. If it is clean,
tell the human it is ready for them to merge.
""",
        "worktree": "",
        "approvals": False,
    },
}


def build_agent(role: str, project: Path, model: str | None) -> Agent:
    spec = ROLES[role]
    cwd = Path(f"{project}{spec['worktree']}") if spec["worktree"] else project
    if not cwd.is_dir():
        raise SystemExit(
            f"{role}: {cwd} does not exist. Run /yoyo-init in {project} first "
            "(it creates the builder worktree)."
        )
    approvals = (
        ClaudeApprovalOptions(mode="manual", wait_timeout_s=600.0)
        if spec["approvals"]
        else None
    )
    config = ClaudeSDKAdapterConfig(
        model=model,
        custom_section=spec["instructions"],
        cwd=cwd,
        # user: the yoyo skills symlinked into ~/.claude/skills by install.sh
        # project: the project's own .claude/yoyo.md and settings
        setting_sources=("user", "project"),
        permission_mode=ClaudePermissionMode.ACCEPT_EDITS,
        approvals=approvals,
    )
    agent_id, api_key = load_agent_config(role)
    log.info("%s: working in %s", role, cwd)
    return Agent.create(
        adapter=ClaudeSDKAdapter(config),
        agent_id=agent_id,
        api_key=api_key,
        ws_url=BAND_WS_URL,
        rest_url=BAND_REST_URL,
    )


async def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--project", required=True, type=Path, help="repo set up with /yoyo-init")
    parser.add_argument("--roles", default="spec,builder,reviewer")
    parser.add_argument("--model", default=os.getenv("YOYO_BAND_MODEL"))
    args = parser.parse_args()

    project = args.project.expanduser().resolve()
    roles = [r.strip() for r in args.roles.split(",") if r.strip()]
    unknown = [r for r in roles if r not in ROLES]
    if unknown:
        raise SystemExit(f"unknown roles: {unknown}; choose from {list(ROLES)}")

    agents = [build_agent(r, project, args.model) for r in roles]
    log.info("yoyo loop is live on Band with %s. Ctrl+C to stop.", ", ".join(roles))
    try:
        await asyncio.gather(*(a.run() for a in agents))
    finally:
        await asyncio.gather(*(a.stop() for a in agents), return_exceptions=True)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
