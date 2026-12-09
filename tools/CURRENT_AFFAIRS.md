# Daily current affairs: how each morning's issue is made

PAUSED on 9 Dec 2026 (Anil: "hid that current affairs session for now ... donot add anymore current affairs for now ... remind me after 2 months").
No new issues; menu links removed; pages not in the sitemap; the scheduled task is disabled; reminder set for 9 Feb 2027.

Portal: https://learnwithanil.in/current-affairs/ (code: tools/current_affairs.py, called from tools/build.py).
One file a day: src/current-affairs/YYYY-MM-DD.json, where the date is the day of publishing (IST) and `covers` is the day the news is from
(normally the previous day). See the docstring of tools/current_affairs.py for the exact format; src/current-affairs/2026-12-09.json is the
approved model (Anil approved the sample on 9 Dec 2026).

## Anil's rules
- Sections: national, andhra-pradesh, telangana, karnataka, maharashtra, odisha (only these states for now; Odisha added 9 Dec 2026).
- National items must suit all major exams (UPSC, SSC, Banking, Railways, State PSC, Police): schemes, appointments, international
  relations, defence, economy, environment, science & tech, art & culture, sports, important days, exam updates.
- State pages: that state's news + an "Exam updates" item (exam: true) for that state's exams on our site (APPSC / AP Police / AP DSC;
  TGPSC / TGPRB / TG TET; KPSC / KEA / Karnataka Police; MPSC; OPSC / OSSSC / OLM).
- Every item ends with its source link(s). Use ONLY government sources:
  PIB (pib.gov.in; national list reg=3, regional: Hyderabad 5, Vijayawada 45, Bengaluru 20, Mumbai 1, Bhubaneswar 21), All India Radio News
  (newsonair.gov.in; its WordPress API /wp-json/wp/v2/posts?search=...&after=... works in the browser), state government portals,
  and the official commission websites. Only when no government source has a state's news may another outlet be used: set "gov": false
  so the page marks it "Non-government source".
- Write everything in our own words (no copying sentences), 2–4 sentences per item, then one "Exam angle" line with the likely MCQ fact.
- Size: about 12–18 national items, 4–8 per state; quiz of 5 MCQs (one clearly correct option, answers spread) from the national items.
- Facts must match the source exactly (names, numbers, dates). If unsure, leave the item out.

## Steps
1. Gather the previous day's releases (PIB national + the five regional offices, newsonair, state portals, APPSC/TGPSC/TGPRB/KEA/KPSC/MPSC/OPSC/OSSSC).
2. Write src/current-affairs/<today>.json.
3. Build, run the smoke test (must print ERRORS: none), deploy as usual (docs/), and check the live page.
