# Brief: transcribe TSPSC Group-II 2016 questions for learnwithanil.in

You write one batch of questions from the 2016 TSPSC Group-II written exam (Notification 20/2015 & 17/2016)
into the website's source format. Work only from the scanned booklet; never invent or "fix" question text.

## Inputs
- Booklet page tiles (scans, English + Telugu, master/original question paper): /home/claude/g2016/tiles/<page>-<L|R><1|2>.png
  Each page is cut into 4 upscaled tiles: L1 = left column top half, L2 = left column bottom half, R1 = right column top,
  R2 = right column bottom (tiles overlap a little). Reading order on a page: L1, L2, R1, R2. Full page: /home/claude/g2016/pages/<page>.jpg
  Your batch lists the pages where your questions are likely to be; look at neighbouring pages if a number is missing.
  Ignore any pen marks/circles on the scan; the answer comes ONLY from the key given in your batch.
- The official answer key for every live question in your batch (option numbers; "1,2" means either is accepted).
- Deleted questions in your range: SKIP them completely (write nothing for them).
- Reference for style and format: /home/claude/learnwithanil/src/tgpsc-group-2/tgpsc-group-2-2024-paper1.txt (English),
  .../te/tgpsc-group-2-2024-paper1.txt (Telugu text), .../te/explanations.json (Telugu explanations). Read ~5 entries of each first.

## Outputs (write exactly these three files; nothing else)
1. /home/claude/g2016/out/<batch>.en.txt — English, one block per live question, blocks separated by a blank line:
   Q <n> | <subject code> | <topic>
   <question text exactly as printed in English, line breaks where the booklet has separate statements/items,
    e.g. "A. ...", "I. ...", "Choose the correct answer :" lines; matching lists as "List-I ... / List-II ..." lines>
   (1) <option 1>
   (2) <option 2>
   (3) <option 3>
   (4) <option 4>
   = <key exactly as given to you, e.g. 3 or 1,2>
   ~ <explanation in English, 45–90 words, one paragraph, one line>
2. /home/claude/g2016/out/<batch>.te.txt — the Telugu text as printed in the booklet:
   Q <n>
   <Telugu question text, same line structure as the English>
   (1) <Telugu option 1>
   ... (4)
   (blank line between blocks). Type the Telugu exactly as printed (Unicode Telugu). Keep English words/abbreviations that the
   Telugu version itself prints in English (e.g. names in brackets, numbers, A/B/C/D labels). If an option is identical in both
   languages (numbers, codes like "A-2, B-3"), repeat it.
3. /home/claude/g2016/out/<batch>.tex.json — {"g16p<P>-<n>": "<Telugu explanation, 35–75 words, natural Telugu, same facts as the English>"}
   where <P> is the paper number 1–4.

## Subject codes and topics (use exactly these strings)
cur Current Affairs: National | International | Telangana Affairs | Sports & Awards | Reports & Indices
irl: International Relations & Organisations
sci: Physics | Chemistry | Biology & Health | Science & Technology
env: Environment & Ecology | Disaster Management
geo: World Geography | Indian Geography | Telangana Geography
ih: Ancient India | Medieval India | Modern India & Freedom Struggle | Art & Culture
tsh: Telangana History | Telangana Culture & Heritage
pol: Constitution & Rights | Union & State Government | Local Government | Governance & Schemes
soc: Indian Social Structure | Social Exclusion & Rights | Social Movements | Welfare & Inclusive Policies
eco: Growth, Planning & Public Finance | Agriculture & Rural Economy | Industry, Services & Infrastructure | Money, Banking & External Sector | Poverty, Employment & Human Development | Telangana Economy
dev: Development & Environment | Land Reforms & Agrarian Change | Displacement & Regional Disparities | Social Development & Welfare
tsp: Telangana Policies & Schemes
tsm: Idea of Telangana (1948–1970) | Mobilisation Phase (1971–1990) | Towards Statehood (1991–2014)
men: Reasoning | Arithmetic | Data Interpretation
eng: Grammar & Usage | Vocabulary & Comprehension
"Current affairs" in a 2016 paper means events of 2015–16. Paper II (History, Polity & Society): ih/tsh/pol/soc. Paper III: eco/dev.
Paper IV (Telangana Movement): mostly tsm (by period the question is about; earlier history before 1948 -> tsh Telangana History).

## Explanations
- Say why the keyed answer is right and, briefly, why the others are wrong; facts as they stood in 2016 where it matters
  (say "in 2016" / "at the time" if something has changed since). Be accurate; if unsure of a detail, leave it out rather than guess.
- If the key accepts two options, explain why TSPSC accepted both.
- If you believe the key is wrong, still keep the key, and write the explanation neutrally (e.g. "TSPSC's final key gives (2) ...")
  and list that question number in your final report.
- Arithmetic/reasoning: show the working briefly.
- Plain English, no markdown, no quotes from other websites.

## Figures
If a question needs a figure/table that cannot be typed (a diagram, a figure series), crop it from the page image
(/home/claude/g2016/pages/<page>.jpg, 1002x1278) with PIL, save as /home/claude/g2016/out/img/g16p<P>-q<n>.png
(upscale 2x, grayscale is fine) and add a line "! tgpsc-group-2/img/g16p<P>-q<n>.png" after the question text in the English block.
Simple tables (data interpretation) should be typed as text lines instead.

## Checks before you finish
- Every live number in your batch appears once in each of the three files, in order; no deleted numbers.
- Each English block has exactly 4 options, "= " key line and "~ " explanation; each Telugu block has 4 options.
- Run: python3 /home/claude/g2016/check.py <batch>   and fix anything it reports.
Final report (short): batch, counts, any unreadable spots, any doubts about the key, any figures cropped.

## Notes from the pilot batches
- Matching questions: write "List-I (...) | List-II (...)" rows as in the 2024 files; options like "a-3; b-4; c-1; d-2" using the labels the booklet prints.
- Where a Telugu option is printed in English in the booklet, repeat it as printed.
- Be confident where the facts are well established; hedge ("TSPSC's final key gives ...") only when you genuinely believe the key is wrong, and report it.
