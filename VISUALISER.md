# NeetCode Visualiser

Plays back my NeetCode solutions step by step. NeetCode's GitHub Sync adds the
solutions; every deploy runs the latest submission of each problem and records it.

## Run locally

    npm install
    npm run dev

## Publish

Import this repo in Vercel and keep the detected Vite settings. Each push,
including NeetCode's automatic ones, redeploys the site.

## Add a newly solved problem

It shows up on the home page as "visual coming soon". Add one entry for its folder
name in `tracer/problems.py` (title, category, sample input, expected output), then
run `npm run dev` to check it.

Always `git pull --rebase` before pushing, because NeetCode commits here too.

## Teaching pages

A file in `tracer/lessons/<folder-name>.py` turns a problem into a lesson: the
explanation, the hints, and a clean solution whose `say()` calls become the
captions. Problems without one show the line-by-line playback of your submission.
