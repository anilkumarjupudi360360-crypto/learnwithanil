# How to write one part of an exam paper (for learnwithanil.in)
W = this folder. Your task names the paper id <s> and the part <P>; parts.json gives for each part [first question, last question, first page, last page]. Page images: W/<pdf>/p-NN.png (pdf name in parts.json). Read every page of your part with the Read tool (several Read calls in one message). Small print unclear: `pdftoppm -r 170 -f N -l N -png W/<pdf>.pdf W/work/zoom-<s><P>`. W/txt/<s><P>.txt has the pulled text for u*, n18m, n24m, n08j (fractions, powers, pictures and Hindi are lost there: compare with the image).

| <s> | paper | languages in the booklet | the answer |
|---|---|---|---|
| u18, u17n, u17j | UGC NET Paper 1, 8 July 2018 / 5 November 2017 / 22 January 2017 (CBSE) | English and Hindi | CBSE's official final key in W/key.json. A question whose key is 9 (marks to all) is left out. |
| n18m, n24m | RRB NTPC Graduate CBT-1, 18 and 24 March 2026, Shift 1 | English | the option with the green tick (options A-D = 1-4; also in key.json) |
| n28d, n08j | RRB NTPC CBT-1, 28 December 2020 and 8 January 2021, Shift 1 | English | the option with the green tick (key.json) |
| k17a, k17b | KPSC KAS (Gazetted Probationers) Prelims, 20 August 2017, Paper I (code 261) and Paper II (code 262), booklet series A | even pages Kannada, odd pages English | KPSC's own key as finally revised, in W/key.json |
| k14a, k14b | KPSC KAS (Gazetted Probationers) Prelims, 19 April 2015 (notification of 2014), Paper I and II | Kannada and English | NO key: work it out |
| c21g, c21m, c21e | UPSC CDS (I) 2021: General Knowledge, Elementary Mathematics, English (7 February 2021) | English (take only the English) | NO key: work it out |
| d21g, d21m | UPSC NDA & NA (I) 2021: General Ability Test, Mathematics (18 April 2021) | English (take only the English) | NO key: work it out |

Write in W/work/ :
1. <s><P>.en.txt, one block per question, a blank line between blocks, exactly:
Q 12 | rea | Series
<question as printed, line breaks kept for statements and match lists>
(1) option
(2) option
(3) option
(4) option
= 2
~ <explanation in English, one paragraph>
UPSC options (a)-(d) become (1)-(4).
2. u*, n*, k* only (and never for English-language questions): <s><P>.l2.txt: the same question and options in the second language; first line of a block is just `Q 12`; four options; no answer line, no explanation. u*: the booklet's own Hindi exactly as printed. k*: the booklet's own Kannada exactly as printed (type it from the image; do not translate afresh). n*: your own careful Hindi translation, worded as RRB's Hindi papers word such questions (letter codes, numbers and symbols stay as they are).
3. The same papers: <s><P>.l2exp.json: {"12": "<explanation in simple Hindi (u, n) or simple Kannada (k)>", ...}
4. k*, c*, d* only: <s><P>.doubt.json: {"12": "why this answer is doubtful"} for every question whose answer you are not fully sure of ({} if none).

Rules
- Copy question and options exactly as printed (repair only a line-break or an obvious misprint). Use _______ for blanks. If a word is underlined or bold because the question asks about it, put it in 'single quotes'. Fractions 3/4 (mixed 2 2/3), powers x^2, roots √5, with × ÷ −. No blank line inside a block. Match lists: one line per row, "A. text - I. text"; code options "A-IV, B-III, C-II, D-I".
- Reading comprehension passages (a printed prose passage with several questions): leave out those questions completely and list their numbers in your report. Put the numbers in <s><P>.skip.json as a list. (A short poem or a data table is not a passage: a table is typed before the question text in EVERY question that uses it.) Cloze tests are kept: the passage is put before every question that uses it.
- A question or option that needs a picture (graph, figure series, geometry figure that cannot be put in words): run `python3 W/crop.py <s> <question> <label>:<page>:x0,y0,x1,y1 ...` (pixels on the page PNG; label q for the question's picture, 1-4 for option pictures; leave out ticks and crosses). It writes work/img/<s>-<question>.png; look at it; then put `! img/<s>-<question>.png` directly after the "= " line, and write picture options as "(1) Figure 1" ... "(4) Figure 4". No picture where text will do.
- Subject code and topic: only from W/topics.json, the block of the exam (ugc for u*, ntpc for n*, kas for k*, cds for c*, nda for d*).
- Explanations: 45 to 120 words in English, and the same content in the second language. Plain words a student can follow: full working for maths and reasoning; for general knowledge why the option is right and what the others are; for English the rule or meaning and why the others do not fit. Only facts you are sure of: leave out a detail rather than guess it. No headings, bullet points or filler. Never write "the key" or "official" in k*, c*, d* explanations.
- Solve every question yourself. With an official answer that looks wrong: look once more; if it still does, explain it honestly and end the English explanation with "(Official key; some sources differ.)" and list it in the report.
- No key (k*, c*, d*): work each answer out as it stood on the exam date; for a doubtful fact use WebSearch (standard mode) if you have it. If no option or more than one option is right, or you cannot settle it, still give your best option and list it in doubt.json with the reason.
- When done run: python3 W/lint.py <s> <P>  and fix what it reports. Write nothing outside W/work/. Do not touch the website repository, git or any running build or test.
Be quick (about 6 minutes): read all pages in one message, then write the files directly, no redrafting. Report in under 80 words: number of questions, skipped, pictures, doubtful answers.
