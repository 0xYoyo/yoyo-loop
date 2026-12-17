# Runbook: from zero to submitted

Deadline: Mon Dec 21, 17:00 UTC (19:00 Israel). Submissions can be edited until then.

## Once (about 45 minutes)
1. Register on the event page: sign in with GitHub and accept the event rules.
2. Install Docker Desktop and start it. Install BAND Desktop:
   https://docs.band.ai/band-desktop/install
3. `bash setup.sh ~/dark-factory-ws` and note the WORKSPACE it prints.
4. In BAND Desktop: three seats (coordinator, implementer, reviewer) on Claude Code,
   each with its mandate from `mandates/`. One room with all three.

## Practice (optional, about 30 minutes, not judged)
5. Run the toy track once to make sure seats can reach each other and Docker works:
   follow "Practice on the toy example" in the participant guide.

## The judged run (hands off, a few hours)
6. Fresh room, fresh `band-work/result` (delete and re-run setup.sh if you practised in
   it), empty saved memory.
7. Start screen recording of the BAND room (for the video).
8. Paste `LEAD_PROMPT.md` once. Do not type anything else in the room until the
   coordinator posts the final report.

## Packaging (about 20 minutes)
9. Download the room: room menu, Open in Band, then Download, Download full session.
   Save it as `band-work/result/room.json`, unchanged. Read it for secrets first.
10. `python -m harness usage <WORKSPACE> --out <WORKSPACE>/band-work/result/usage.json`
11. Copy `README.template.md` to `band-work/result/README.md` and `FACTORY.md` into the
    result repo. Fill every FILL from room.json and usage.json.
12. `python -m harness check <WORKSPACE>/band-work/result --track exposure`
13. Push `band-work/result` to a new public GitHub repo, clone it fresh, run step 12 there.
14. Upload the video to YouTube (up to 5 minutes) and export the presentation as PDF.
15. Event page, Go to your event hub, Submit your project.
