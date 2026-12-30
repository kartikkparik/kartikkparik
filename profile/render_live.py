#!/usr/bin/env python3
"""Run profile/render.py with the live solved-count fetchers from cp_stats.py."""
import cp_stats
import render

render.CP_FETCH.update(cp_stats.CP_FETCH)

print("rendering →", render.OUT)
st = render.load_stats()
achs, asample = render.load_achievements()
av = render.header(st)
render.about(av)
render.stack()
render.stats_card(st)
render.langs_card(st)
render.streak_card(st)
render.contrib(st)
render.activity(st)
render.trophies(st)
render.achievements(achs, asample)
render.coding()
try:
    rdata = render.fetch_repos()
    print(f"  repos: live ({len(rdata)})")
except Exception as e:
    print(f"  repos: fetch failed ({type(e).__name__}) — keeping existing cards")
    rdata = None
if rdata is not None:
    render.write_readme(render.repos(rdata))
render.connect()
