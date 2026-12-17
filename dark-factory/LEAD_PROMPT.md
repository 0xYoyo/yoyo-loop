# The one message you send (the only human input of the judged run)

Paste this into the room, addressed to the coordinator seat, after replacing
`<WORKSPACE>` with the absolute path that `setup.sh` printed. Send nothing else until
the coordinator posts its final report: no "continue", no hints, no approvals.

```text
@coordinator You are the lead seat for our factory. Build all four stages, coordinating
@implementer and @reviewer and keeping every stage in its own complete, buildable folder.

Workspace root: <WORKSPACE>
Working folder: <WORKSPACE>/starfield-buildathon-2026
Track: exposure
Result repository: <WORKSPACE>/band-work/result
Check command (run by @reviewer, one at a time, a fresh --out folder each run):
  cd <WORKSPACE>/starfield-buildathon-2026 && . .venv/bin/activate && \
  python -m harness run --track exposure --repo <WORKSPACE>/band-work/result --stage N \
    --out <WORKSPACE>/band-work/checks/sN-XX
Final check of each stage: the same command with --mode isolated.

Specs: <WORKSPACE>/starfield-buildathon-2026/challenges/exposure/spec/stage-1.md to stage-4.md
Folder layout in the result repository: stage-1/, stage-2/, stage-3/, stage-4/.
Read each spec only when its stage starts and build what it asks. Paste the complete
task and spec text into every handoff. Keep earlier stages unchanged once the next
spec is open. Each stage folder needs its own Dockerfile, RUN.md and source, and no
.git directory of its own.

Save wall-clock time: run independent work in parallel, such as reviewing while checks
run. Avoid repeating work another seat has already verified. Run one check at a time,
since parallel checks overload the machine and time out.

Do not ask me anything until you post the final report. If you are blocked, record the
blocker and its evidence in the room as the outcome.
```
