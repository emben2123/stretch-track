# Stretch track

A personal mobility, workout and breathing app that runs in the browser and installs to an iPhone home screen.

## Install on iPhone

1. Open the site in Safari.
2. Tap Share, then **Add to Home Screen**.
3. Open it from the home screen icon. It runs full screen and works offline after the first visit.

Data is saved on the phone only (localStorage). Use **Home → Backup → Download backup file** now and then.
A home screen app keeps its own storage, separate from Safari, so restore your backup inside the home screen app.

## Mobility

- **Daily mobility** (about 16 min) works hips, low back and shoulders every day and alternates two sets of extra moves. It switches after each day you complete, so a missed day never skips one.
- **Bedtime wind-down**, **Before travel** and **After travel** are fixed routines. The travel ones are all standing. The wind-down shows up on Home from 8 pm.
- Sources are in the app under **Mobility → Why these work**.

## Workouts

Home is the command center: a week calendar, the selected day's workout, daily targets and weekly stats.
The Workouts tab holds your workout plans (name, exercises, sets, rep ranges) and your history.
Plans repeat on the weekdays you pick, and any plan can be added to a single day.
To take something off today's list, hold any task and tap its ×. This only changes today: plans and logged sessions are kept.
Each time you open a workout, every set is filled in with a suggestion from double progression:
stay at a weight until every set hits the top of the range, then add the plan's increment and start back at the bottom.
You always log what you actually did. A deload week is suggested every 6 weeks.

Start weights are personal, so they are not in this repository. Put them in a backup file
(`{"sessions":[],"wk":{"start":{"exercise name":{"w":85}}}}`) and use **Restore from a file**.

## Moving data from the Claude version

In the Claude artifact: Home → Backup → **Copy backup**. In this app: Home → Backup → **Restore from backup**, paste, tap Restore again. Restoring merges, it never deletes.

## Updating

Change any file and bump `VERSION` in `sw.js` so installed copies pick up the update.
After editing the script in `index.html`, run `python3 check-csp.py` to refresh the script hash in the security policy, or the app will not run.

## Privacy and security

- No accounts, no server, no analytics, no tracking. Your data never leaves your phone unless you export a backup.
- The app only loads files from this site. Fonts and photos are self-hosted, so no requests go to Google or anyone else.
- A strict Content-Security-Policy blocks any script except the app's own, and links send no referrer.
- The repository holds no keys, passwords or personal data. Keep it that way: never commit a backup file.

## Credits

Fonts: Barlow and Barlow Condensed, SIL Open Font License (see `fonts/OFL.txt`).

Exercise photos: [free-exercise-db](https://github.com/yuhonas/free-exercise-db), released into the public domain (Unlicense). Moves without a close photo match link to a video search instead.
