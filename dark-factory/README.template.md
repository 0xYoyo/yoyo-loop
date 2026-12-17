# yoyo-loop factory: Dark Factory Hackathon entry

Team: Yoav Zrihan (solo). Track: exposure. Stages reached: STAGE_REACHED.

This repository is the output of one hands-off run of a three-seat band in BAND
Desktop. The only human input was one dispatch message to the coordinator seat; every
line under `stage-N/` was written by the seats in the room.

How to read it:
- `FACTORY.md`: the seats, why the factory is built this way, what it cost, and how it
  catches bad work.
- `mandates/`: one file per seat, the generic standing instructions each seat runs on.
- `room.json`: the full room log of the judged run, downloaded unchanged from BAND.
- `usage.json`: tokens per model, from `python -m harness usage`.
- `stage-1/` to `stage-N/`: each a complete service with its own `Dockerfile` and `RUN.md`.

The factory's design comes from yoyo-loop (https://github.com/0xYoyo/yoyo-loop), a set of
Claude Code skills I use to run spec, build and review as separate roles with strict
handoffs and "review decides, builder never grades itself" as the core rule.
