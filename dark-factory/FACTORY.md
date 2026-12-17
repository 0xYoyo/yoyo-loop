# FACTORY.md

> Values marked FILL come from the judged run. Replace every one before submitting:
> judges reject placeholders.

## Seats

| Seat | Harness | Model | Owns | Never does |
|---|---|---|---|---|
| coordinator | Claude Code | claude-opus-5-5 | the plan, work items, handoffs, stage completion | writes product code |
| implementer | Claude Code | claude-opus-5-5 | the code and its commits | grades its own work |
| reviewer | Claude Code | claude-opus-5-5 | the verdict, the checks, isolated-mode runs | changes product code |

Each seat's mandate is in `mandates/`. They name no product, endpoint or field: the same
three files run any specification-driven build.

## Standing it up

1. Install BAND Desktop, Docker and Python 3.12+. Sign in to Claude Code on the machine.
2. Run `bash setup.sh <WORKSPACE>`: it clones the challenge, installs the harness,
   creates `band-work/result` and copies the mandates there.
3. In BAND Desktop, create three seats named coordinator, implementer and reviewer, each
   on Claude Code, and paste its mandate as the seat's standing instructions. Give every
   seat access to `<WORKSPACE>`, git and Docker, and set each seat's git name and email.
4. Create one room, add the three seats, and check that `@handle` messages go both ways.
5. Start with empty saved memory, then send `LEAD_PROMPT.md` once. Wait for the final report.

## Design choices and why

- **Three seats, separated by ownership, not by topic.** The plan, the code and the
  verdict each have exactly one owner. This is the rule yoyo-loop is built on: the
  builder never decides whether its own work is done.
- **Review is against the specification, not the summary.** The coordinator sends the
  reviewer the same requirement text the implementer got, so a confident summary cannot
  replace evidence.
- **Small work items with acceptance lines.** Failures stay local and a rejection costs
  minutes, not a stage.
- **Revisions, not descriptions.** Every handoff names a committed revision; the reviewer
  checks out exactly that.
- **Pipeline, not ping-pong.** The coordinator hands the next item to the implementer
  while the reviewer checks the previous one.
- **One check at a time.** Parallel checks on one machine time out and produce false
  failures.
- **Three strikes, then re-plan.** The same item rejected three times is split or
  re-approached instead of retried.
- **No human in the loop after dispatch.** Every mandate forbids asking the human; a
  real blocker is recorded as the outcome.

## What it cost

| Stage | Wall-clock | Tokens (from usage.json) | Approx. spend | Rejections |
|---|---|---|---|---|
| 1 | FILL | FILL | FILL | FILL |
| 2 | FILL | FILL | FILL | FILL |
| 3 | FILL | FILL | FILL | FILL |
| 4 | FILL | FILL | FILL | FILL |

All seats ran on a Claude subscription through Claude Code, so spend is estimated from
token counts at list prices.

## How it catches and recovers from bad work

FILL: one concrete example from `room.json`: what the implementer handed off, what the
reviewer rejected and with what evidence, the fix, and the revision that passed.

## What we tried that did not work

- An earlier version drove the agents from a Python script through the BAND SDK with a
  human approval step. It was dropped: approvals are steering, and the judged run must
  have none.
- FILL: anything else seen in practice runs on the toy track.
