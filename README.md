# Paper tools for the ChatGPT traffic builder (21 Dec 2026). Never merge this branch into main.
Used on 21 Dec for 11 papers (KAS 2017 and 2015, UGC NET 2017-18, RRB NTPC): 38 writers side by side took 3-11 minutes, 38 checkers 0.5-3 minutes.
1. Put these files in one scratch folder W. Download the PDFs with the Google Drive connector (download_file_content by id; ids in claude/official-paper-sources.md) and copy them to W/<pdf>.pdf with the names below; `pip install --break-system-packages pymupdf`; for each: `mkdir <pdf>; pdftoppm -r 90 -png <pdf>.pdf <pdf>/p`.
2. New paper: find the page of every question (ocr with tesseract, see ocrmap.sh), add it to parts.json (question ranges and pages per part, 20-30 questions each) and to the table in SPEC.md. An official key goes into key.json: lint.py then stops a wrong answer line.
3. One writer agent per part, all in ONE message: "W = <folder>. Read W/SPEC.md and follow it exactly. Your part: <s> = ..., <P> = ...". Then one checker per part, all in one message, with CHECK.md.
4. merge.py (its list M) writes src/<exam>/, the second language and the pictures; site.py is only an example of the edits build.py needs.
5. Seal the exam's explanations (claude/official-paper-pipeline-ssc.md, step 8), then build.
## Ready to write next (page maps already in parts.json, spec rows in SPEC.md; no key found, so the answers are worked out)
- c21g (Drive 1LKqg8e7P-hoYC7nI7xelngV_VPLGkdlE), c21m (1BUB__28ubnVsiYzBP1ufXWGQ85pY1HCP), c21e (1ifpvSK6EqRtLLqLx39iMCnjQwwa_MjpO): UPSC CDS (I) 2021 GK (5 parts), Maths (4), English (4).
- d21g (18IvOagXisQA1mpsUnhfh7sqiFisddYl3), d21m (18SKgPE2Gciui3wRQKi0CosLGCwmG-d0p): UPSC NDA (I) 2021 GAT (6 parts), Maths (5).
- DSSSB: ds1 (1Txbu51j56Eb6-KflP3AcEHzRx9hBr3i9, Junior Secretariat Assistant 1 April 2022 Shift 2) and ds2 (1-pV9amQWlK1cNePEQWKzcxy1E0qVXY_U, Laboratory Attendant 22 March 2022 Shift 2): downloaded and readable (text layer), not mapped yet.
- The CDS and NDA scans of 2022 and 2023 on Drive are over the connector's 10 MB limit.
