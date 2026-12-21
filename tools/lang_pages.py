"""Regional-language PYQs pages, /te/<exam>/pyqs.html (ChatGPT traffic roadmap, workstream W6; 14 Dec 2026).

The weekly check of 13 Dec found ChatGPT answering Telugu questions ("APPSC గ్రూప్ 2 పాత ప్రశ్నపత్రాలు") from our English papers pages. A page written
in the student's language answers those questions directly. Each page listed in src/lang-pages.json is built only from the site's own data:
  - an answer-first Telugu heading and lede (papers, years, questions, whose key, how many questions carry the official Telugu text, what is free);
  - a byline (link to /about.html) with the date;
  - one table of every paper (year, paper in Telugu with its English name, held on, questions, link to the paper page);
  - questions per subject (links to the subject PYQ pages);
  - a few of the latest questions in the official Telugu text with the official answer (no explanations: paid model);
  - an FAQ in Telugu (FAQPage data) answered from the counts;
  - hreflang both ways with the English /<exam>/pyqs.html (pyq_page adds the same links there), llms.txt lines, sitemap.
A new page is a new entry in the JSON file. Since 14 Dec 2026 (W6 batch 5) the sentences are in WORDS, one set per language: Telugu ('te') and
Kannada ('kn', /kn/<exam>/pyqs.html for the Karnataka exams); since 15 Dec 2026 (W6 batch 7) Hindi ('hi', /hi/<exam>/pyqs.html for UPSC and the
Hindi-belt exams; subject names from the exam's subj_te, which holds the Hindi names there). Hindi guides would need GW['hi'] first.
"""
import json
import os
import re
from collections import Counter

SAMPLE = 15          # latest questions shown in the page's language
PER_PAPER = 3        # at most this many from one paper, so the sample spans papers and subjects
MONTHS_TE = ['జనవరి', 'ఫిబ్రవరి', 'మార్చి', 'ఏప్రిల్', 'మే', 'జూన్', 'జూలై', 'ఆగస్టు', 'సెప్టెంబర్', 'అక్టోబర్', 'నవంబర్', 'డిసెంబర్']
MONTHS_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
MONTHS_KN = ['ಜನವರಿ', 'ಫೆಬ್ರವರಿ', 'ಮಾರ್ಚ್', 'ಏಪ್ರಿಲ್', 'ಮೇ', 'ಜೂನ್', 'ಜುಲೈ', 'ಆಗಸ್ಟ್', 'ಸೆಪ್ಟೆಂಬರ್', 'ಅಕ್ಟೋಬರ್', 'ನವೆಂಬರ್', 'ಡಿಸೆಂಬರ್']
MONTHS_HI = ['जनवरी', 'फ़रवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर']
SCRIPT = {'te': r'[ఀ-౿]', 'kn': r'[ಀ-೿]', 'hi': r'[ऀ-ॿ]'}
# The sentences of the PYQs page in each language (W6, 14 Dec 2026: Telugu first, then Kannada for the Karnataka exams). Numbers come in already formatted.
WORDS = {
  'te': dict(
    lang_name='Telugu', native='తెలుగు', in_='తెలుగులో:', months=MONTHS_TE, suffix=' ప్రశ్నపత్రం సమాధానాలతో', upd='అప్‌డేట్',
    lede='Learn with Anil లో {name} {n} అధికారిక పాత ప్రశ్నపత్రాలు ఉన్నాయి ({span}, మొత్తం {Q} ప్రశ్నలు), {board} అధికారిక కీ ప్రకారం సరైన సమాధానాలతో; '
         'వీటిలో {k} ప్రశ్నలు {board} ఇచ్చిన అధికారిక తెలుగు పాఠంతో ఉన్నాయి. ',
    free_part=('ప్రతి ప్రశ్న, దాని అధికారిక సమాధానం పేపర్ పేజీలలో ఉచితంగా చదవవచ్చు; కొన్ని పేపర్లను ఆన్‌లైన్ టెస్ట్‌గా కూడా ఉచితంగా రాయవచ్చు. '
               'మిగతా పేపర్లను టెస్టులుగా రాయడం, అన్ని వివరణలు, మాక్ టెస్టులు ₹{price} ఆల్-ఇన్-వన్ పాస్‌తో.'),
    free_all=('ప్రతి పేపర్‌ను ఆన్‌లైన్‌లో క్విజ్‌గా, టైమ్డ్ టెస్ట్‌గా ఉచితంగా రాయవచ్చు; ప్రతి ప్రశ్న, దాని అధికారిక సమాధానం పేపర్ పేజీలలో ఉచితం. '
              'వివరణలు, మాక్ టెస్టులు ₹{price} ఆల్-ఇన్-వన్ పాస్‌తో.'),
    free_rec=('ప్రతి ప్రశ్న, దాని అధికారిక సమాధానం పేపర్ పేజీలలో ఉచితంగా చదవవచ్చు (ప్రతి పేపర్‌లో మొదటి కొన్ని వివరణలు కూడా). '
              'యాప్‌లో ప్రశ్న-సమాధానం కార్డులుగా సాధన, అన్ని వివరణలు ₹{price} ఆల్-ఇన్-వన్ పాస్‌తో.'),
    free_none=('ప్రతి ప్రశ్న, దాని అధికారిక సమాధానం పేపర్ పేజీలలో ఉచితంగా చదవవచ్చు (ప్రతి పేపర్‌లో మొదటి కొన్ని వివరణలు కూడా). '
               'పేపర్లను క్విజ్‌లుగా, టైమ్డ్ టెస్టులుగా రాయడం, అన్ని వివరణలు, మాక్ టెస్టులు ₹{price} ఆల్-ఇన్-వన్ పాస్‌తో.'),
    by='రచన: <a href="/about.html">జూపూడి అనిల్ కుమార్</a>, Learn with Anil · అప్‌డేట్: {upd} · ప్రశ్నలు, సమాధానాలు {board} అధికారిక ప్రశ్నపత్రాలు, కీల నుండి. ',
    all_h='{name} అన్ని {n} పాత ప్రశ్నపత్రాలు సమాధానాలతో',
    all_p='పేపర్‌పై నొక్కితే ప్రతి ప్రశ్న అధికారిక సమాధానంతో కనిపిస్తుంది. తెలుగు, ఇంగ్లీష్ రెండూ ఉన్న పేపర్లలో పేజీ పైన "తెలుగు" ఎంచుకుంటే ప్రశ్నలు తెలుగులో వస్తాయి.',
    th=('సంవత్సరం', 'పేపర్', 'పరీక్ష తేదీ', 'ప్రశ్నలు'),
    subj_h='సబ్జెక్టుల వారీగా ప్రశ్నలు',
    subj_p='ఈ {n} పేపర్లలో ఏ సబ్జెక్టు నుండి ఎన్ని ప్రశ్నలు వచ్చాయో (Learn with Anil సబ్జెక్టు ట్యాగుల ప్రకారం). సబ్జెక్టుపై నొక్కితే ఆ సబ్జెక్టు పాత ప్రశ్నలన్నీ ఒకే చోట.',
    sth=('సబ్జెక్టు', 'ప్రశ్నలు', 'శాతం', 'మొత్తం'),
    q_ref='{paper}, ప్రశ్న {n}',
    latest_h='తాజా పేపర్ల నుండి కొన్ని ప్రశ్నలు, అధికారిక సమాధానాలతో',
    latest_p='{m} ప్రశ్నలు {board} అధికారిక తెలుగు పాఠంలో; సరైన సమాధానం (✓) {board} కీ ప్రకారం. వివరణలు యాప్‌లో, ₹{price} ఆల్-ఇన్-వన్ పాస్‌తో.',
    mock='{seo} మాక్ టెస్టులు', more_h='ఇంకా చూడండి',
    faq_n_q='{name} పాత ప్రశ్నపత్రాలు ఎన్ని ఉన్నాయి?', faq_n_a='Learn with Anil లో {n} అధికారిక పేపర్లు ఉన్నాయి{yrs}, మొత్తం {Q} ప్రశ్నలు.',
    yrs2=' ({a} నుండి {b} వరకు)', yrs1=' ({a})',
    faq_off_q='{name} పాత పేపర్ల సమాధానాలు అధికారికమైనవేనా?', faq_off_a='అవును. సరైన సమాధానాలు {board} విడుదల చేసిన అధికారిక ఆన్సర్ కీ ప్రకారం ఇచ్చాం.',
    faq_lang_q='{name} ప్రశ్నలు తెలుగులో ఉన్నాయా?',
    faq_lang_a='అవును. మొత్తం {Q} ప్రశ్నల్లో {k} ప్రశ్నలు {board} ఇచ్చిన అధికారిక తెలుగు పాఠంతో ఉన్నాయి; తెలుగు, ఇంగ్లీష్ రెండూ ఉన్న పేపర్లలో పేజీ పైన "తెలుగు" ఎంచుకుంటే అవి తెలుగులో కనిపిస్తాయి.',
    faq_free_q='{name} పాత ప్రశ్నపత్రాలు ఉచితమా?',
    faq_top_q='{name} పేపర్లలో ఏ సబ్జెక్టు నుండి ఎక్కువ ప్రశ్నలు వచ్చాయి?', faq_top_a='{s}: మొత్తం {Q} ప్రశ్నల్లో {c} ({pct}), Learn with Anil లోని {n} పేపర్లలో.',
    faq_h='విద్యార్థులు అడిగే ప్రశ్నలు', crumb='తెలుగు PYQs', eyebrow='తెలుగు · అప్‌డేట్ {upd}'),
  'kn': dict(
    lang_name='Kannada', native='ಕನ್ನಡ', in_='ಕನ್ನಡದಲ್ಲಿ:', months=MONTHS_KN, suffix=' ಪ್ರಶ್ನೆಪತ್ರಿಕೆ ಉತ್ತರಗಳೊಂದಿಗೆ', upd='ಅಪ್‌ಡೇಟ್',
    lede='Learn with Anil ನಲ್ಲಿ {name} ಪರೀಕ್ಷೆಯ {n} ಅಧಿಕೃತ ಹಳೆಯ ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳಿವೆ ({span}, ಒಟ್ಟು {Q} ಪ್ರಶ್ನೆಗಳು), {board} ಅಧಿಕೃತ ಕೀ ಪ್ರಕಾರ ಸರಿಯಾದ ಉತ್ತರಗಳೊಂದಿಗೆ; '
         'ಇವುಗಳಲ್ಲಿ {k} ಪ್ರಶ್ನೆಗಳು {board} ನೀಡಿದ ಅಧಿಕೃತ ಕನ್ನಡ ಪಠ್ಯದಲ್ಲಿವೆ. ',
    free_part=('ಪ್ರತಿ ಪ್ರಶ್ನೆ ಮತ್ತು ಅದರ ಅಧಿಕೃತ ಉತ್ತರವನ್ನು ಪೇಪರ್ ಪುಟಗಳಲ್ಲಿ ಉಚಿತವಾಗಿ ಓದಬಹುದು; ಕೆಲವು ಪೇಪರ್‌ಗಳನ್ನು ಆನ್‌ಲೈನ್ ಟೆಸ್ಟ್ ಆಗಿಯೂ ಉಚಿತವಾಗಿ ಬರೆಯಬಹುದು. '
               'ಉಳಿದ ಪೇಪರ್‌ಗಳನ್ನು ಟೆಸ್ಟ್ ಆಗಿ ಬರೆಯುವುದು, ಎಲ್ಲಾ ವಿವರಣೆಗಳು ಮತ್ತು ಮಾಕ್ ಟೆಸ್ಟ್‌ಗಳು ₹{price} ಆಲ್-ಇನ್-ಒನ್ ಪಾಸ್‌ನೊಂದಿಗೆ.'),
    free_all=('ಪ್ರತಿ ಪೇಪರ್ ಅನ್ನು ಆನ್‌ಲೈನ್‌ನಲ್ಲಿ ಕ್ವಿಜ್ ಆಗಿ ಮತ್ತು ಸಮಯಮಿತಿಯ ಟೆಸ್ಟ್ ಆಗಿ ಉಚಿತವಾಗಿ ಬರೆಯಬಹುದು; ಪ್ರತಿ ಪ್ರಶ್ನೆ ಮತ್ತು ಅದರ ಅಧಿಕೃತ ಉತ್ತರ ಪೇಪರ್ ಪುಟಗಳಲ್ಲಿ ಉಚಿತ. '
              'ವಿವರಣೆಗಳು ಮತ್ತು ಮಾಕ್ ಟೆಸ್ಟ್‌ಗಳು ₹{price} ಆಲ್-ಇನ್-ಒನ್ ಪಾಸ್‌ನೊಂದಿಗೆ.'),
    free_none=('ಪ್ರತಿ ಪ್ರಶ್ನೆ ಮತ್ತು ಅದರ ಅಧಿಕೃತ ಉತ್ತರವನ್ನು ಪೇಪರ್ ಪುಟಗಳಲ್ಲಿ ಉಚಿತವಾಗಿ ಓದಬಹುದು (ಪ್ರತಿ ಪೇಪರ್‌ನ ಮೊದಲ ಕೆಲವು ವಿವರಣೆಗಳೂ ಉಚಿತ). '
               'ಪೇಪರ್‌ಗಳನ್ನು ಕ್ವಿಜ್ ಮತ್ತು ಸಮಯಮಿತಿಯ ಟೆಸ್ಟ್ ಆಗಿ ಬರೆಯುವುದು, ಎಲ್ಲಾ ವಿವರಣೆಗಳು ಮತ್ತು ಮಾಕ್ ಟೆಸ್ಟ್‌ಗಳು ₹{price} ಆಲ್-ಇನ್-ಒನ್ ಪಾಸ್‌ನೊಂದಿಗೆ.'),
    by='ಲೇಖಕರು: <a href="/about.html">ಜೂಪೂಡಿ ಅನಿಲ್ ಕುಮಾರ್</a>, Learn with Anil · ಅಪ್‌ಡೇಟ್: {upd} · ಪ್ರಶ್ನೆಗಳು ಮತ್ತು ಉತ್ತರಗಳು {board} ಅಧಿಕೃತ ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳು ಮತ್ತು ಕೀಗಳಿಂದ. ',
    all_h='{name}: ಎಲ್ಲಾ {n} ಹಳೆಯ ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳು ಉತ್ತರಗಳೊಂದಿಗೆ',
    all_p='ಪೇಪರ್ ಮೇಲೆ ಒತ್ತಿದರೆ ಪ್ರತಿ ಪ್ರಶ್ನೆ ಅದರ ಅಧಿಕೃತ ಉತ್ತರದೊಂದಿಗೆ ಕಾಣುತ್ತದೆ. ಕನ್ನಡ ಮತ್ತು ಇಂಗ್ಲಿಷ್ ಎರಡೂ ಇರುವ ಪೇಪರ್‌ಗಳಲ್ಲಿ ಪುಟದ ಮೇಲ್ಭಾಗದಲ್ಲಿ "ಕನ್ನಡ" ಆಯ್ಕೆ ಮಾಡಿದರೆ ಪ್ರಶ್ನೆಗಳು ಕನ್ನಡದಲ್ಲಿ ಬರುತ್ತವೆ.',
    th=('ವರ್ಷ', 'ಪೇಪರ್', 'ಪರೀಕ್ಷೆಯ ದಿನಾಂಕ', 'ಪ್ರಶ್ನೆಗಳು'),
    subj_h='ವಿಷಯವಾರು ಪ್ರಶ್ನೆಗಳು',
    subj_p='ಈ {n} ಪೇಪರ್‌ಗಳಲ್ಲಿ ಯಾವ ವಿಷಯದಿಂದ ಎಷ್ಟು ಪ್ರಶ್ನೆಗಳು ಬಂದಿವೆ (Learn with Anil ವಿಷಯ ಟ್ಯಾಗ್‌ಗಳ ಪ್ರಕಾರ). ವಿಷಯದ ಮೇಲೆ ಒತ್ತಿದರೆ ಆ ವಿಷಯದ ಎಲ್ಲಾ ಹಳೆಯ ಪ್ರಶ್ನೆಗಳು ಒಂದೇ ಕಡೆ.',
    sth=('ವಿಷಯ', 'ಪ್ರಶ್ನೆಗಳು', 'ಶೇಕಡಾ', 'ಒಟ್ಟು'),
    q_ref='{paper}, ಪ್ರಶ್ನೆ {n}',
    latest_h='ಇತ್ತೀಚಿನ ಪೇಪರ್‌ಗಳಿಂದ ಕೆಲವು ಪ್ರಶ್ನೆಗಳು, ಅಧಿಕೃತ ಉತ್ತರಗಳೊಂದಿಗೆ',
    latest_p='{m} ಪ್ರಶ್ನೆಗಳು {board} ಅಧಿಕೃತ ಕನ್ನಡ ಪಠ್ಯದಲ್ಲಿ; ಸರಿಯಾದ ಉತ್ತರ (✓) {board} ಕೀ ಪ್ರಕಾರ. ವಿವರಣೆಗಳು ಆ್ಯಪ್‌ನಲ್ಲಿ, ₹{price} ಆಲ್-ಇನ್-ಒನ್ ಪಾಸ್‌ನೊಂದಿಗೆ.',
    mock='{seo} ಮಾಕ್ ಟೆಸ್ಟ್‌ಗಳು', more_h='ಇನ್ನಷ್ಟು ನೋಡಿ',
    faq_n_q='{name} ಹಳೆಯ ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳು ಎಷ್ಟಿವೆ?', faq_n_a='Learn with Anil ನಲ್ಲಿ {n} ಅಧಿಕೃತ ಪೇಪರ್‌ಗಳಿವೆ{yrs}, ಒಟ್ಟು {Q} ಪ್ರಶ್ನೆಗಳು.',
    yrs2=' ({a} ರಿಂದ {b} ರವರೆಗೆ)', yrs1=' ({a})',
    faq_off_q='{name} ಹಳೆಯ ಪೇಪರ್‌ಗಳ ಉತ್ತರಗಳು ಅಧಿಕೃತವೇ?', faq_off_a='ಹೌದು. ಸರಿಯಾದ ಉತ್ತರಗಳನ್ನು {board} ಬಿಡುಗಡೆ ಮಾಡಿದ ಅಧಿಕೃತ ಉತ್ತರ ಕೀ ಪ್ರಕಾರ ನೀಡಲಾಗಿದೆ.',
    faq_lang_q='{name} ಪ್ರಶ್ನೆಗಳು ಕನ್ನಡದಲ್ಲಿ ಇವೆಯೇ?',
    faq_lang_a='ಹೌದು. ಒಟ್ಟು {Q} ಪ್ರಶ್ನೆಗಳಲ್ಲಿ {k} ಪ್ರಶ್ನೆಗಳು {board} ನೀಡಿದ ಅಧಿಕೃತ ಕನ್ನಡ ಪಠ್ಯದಲ್ಲಿವೆ; ಕನ್ನಡ ಮತ್ತು ಇಂಗ್ಲಿಷ್ ಎರಡೂ ಇರುವ ಪೇಪರ್‌ಗಳಲ್ಲಿ ಪುಟದ ಮೇಲ್ಭಾಗದಲ್ಲಿ "ಕನ್ನಡ" ಆಯ್ಕೆ ಮಾಡಿದರೆ ಅವು ಕನ್ನಡದಲ್ಲಿ ಕಾಣುತ್ತವೆ.',
    faq_free_q='{name} ಹಳೆಯ ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳು ಉಚಿತವೇ?',
    faq_top_q='{name} ಪೇಪರ್‌ಗಳಲ್ಲಿ ಯಾವ ವಿಷಯದಿಂದ ಹೆಚ್ಚು ಪ್ರಶ್ನೆಗಳು ಬಂದಿವೆ?', faq_top_a='{s}: ಒಟ್ಟು {Q} ಪ್ರಶ್ನೆಗಳಲ್ಲಿ {c} ({pct}), Learn with Anil ನಲ್ಲಿರುವ {n} ಪೇಪರ್‌ಗಳಲ್ಲಿ.',
    faq_h='ವಿದ್ಯಾರ್ಥಿಗಳು ಕೇಳುವ ಪ್ರಶ್ನೆಗಳು', crumb='ಕನ್ನಡ PYQs', eyebrow='ಕನ್ನಡ · ಅಪ್‌ಡೇಟ್ {upd}'),
  # Hindi (W6 batch 7, 15 Dec 2026): /hi/<exam>/pyqs.html for UPSC and the Hindi-belt exams. paper_kw_l2 ends the Hindi paper name in one of two ways.
  'hi': dict(
    lang_name='Hindi', native='हिंदी', in_='हिंदी में:', months=MONTHS_HI, suffix=(' प्रश्न पत्र, उत्तर कुंजी सहित', ' प्रश्न पत्र, उत्तर सहित'), upd='अपडेट',
    lede='Learn with Anil पर {name} के {n} आधिकारिक पिछले प्रश्न पत्र हैं ({span}, कुल {Q} प्रश्न), {board} की आधिकारिक उत्तर कुंजी के अनुसार सही उत्तरों के साथ; '
         'इनमें से {k} प्रश्न {board} द्वारा दिए गए आधिकारिक हिंदी पाठ में हैं। ',
    free_part=('हर प्रश्न और उसका आधिकारिक उत्तर पेपर पेजों पर मुफ़्त पढ़ सकते हैं; कुछ पेपर ऑनलाइन टेस्ट के रूप में भी मुफ़्त दे सकते हैं। '
               'बाकी पेपरों को टेस्ट के रूप में देना, सभी व्याख्याएँ और मॉक टेस्ट ₹{price} के ऑल-इन-वन पास के साथ।'),
    free_all=('हर पेपर को ऑनलाइन क्विज़ और समयबद्ध टेस्ट के रूप में मुफ़्त दे सकते हैं; हर प्रश्न और उसका आधिकारिक उत्तर पेपर पेजों पर मुफ़्त है। '
              'व्याख्याएँ और मॉक टेस्ट ₹{price} के ऑल-इन-वन पास के साथ।'),
    free_none=('हर प्रश्न और उसका आधिकारिक उत्तर पेपर पेजों पर मुफ़्त पढ़ सकते हैं (हर पेपर की पहली कुछ व्याख्याएँ भी)। '
               'पेपरों को क्विज़ और समयबद्ध टेस्ट के रूप में देना, सभी व्याख्याएँ और मॉक टेस्ट ₹{price} के ऑल-इन-वन पास के साथ।'),
    by='लेखक: <a href="/about.html">जुपुडी अनिल कुमार</a>, Learn with Anil · अपडेट: {upd} · प्रश्न और उत्तर {board} के आधिकारिक प्रश्न पत्रों और उत्तर कुंजियों से। ',
    all_h='{name} के सभी {n} पिछले प्रश्न पत्र उत्तर सहित',
    all_p='पेपर पर क्लिक करें, हर प्रश्न अपने आधिकारिक उत्तर के साथ दिखेगा। जिन पेपरों में हिंदी और अंग्रेज़ी दोनों हैं, उनमें पेज के ऊपर "हिंदी" चुनें तो प्रश्न हिंदी में दिखेंगे।',
    th=('वर्ष', 'पेपर', 'परीक्षा तिथि', 'प्रश्न'),
    subj_h='विषयवार प्रश्न',
    subj_p='इन {n} पेपरों में किस विषय से कितने प्रश्न आए (Learn with Anil के विषय टैग के अनुसार)। विषय पर क्लिक करें, उस विषय के सभी पिछले प्रश्न एक ही जगह।',
    sth=('विषय', 'प्रश्न', 'प्रतिशत', 'कुल'),
    q_ref='{paper}, प्रश्न {n}',
    latest_h='हाल के पेपरों से कुछ प्रश्न, आधिकारिक उत्तरों के साथ',
    latest_p='{m} प्रश्न {board} के आधिकारिक हिंदी पाठ में; सही उत्तर (✓) {board} की उत्तर कुंजी के अनुसार। व्याख्याएँ ऐप में, ₹{price} के ऑल-इन-वन पास के साथ।',
    mock='{seo} मॉक टेस्ट', more_h='और देखें',
    faq_n_q='{name} के कितने पिछले प्रश्न पत्र हैं?', faq_n_a='Learn with Anil पर {n} आधिकारिक पेपर हैं{yrs}, कुल {Q} प्रश्न।',
    yrs2=' ({a} से {b} तक)', yrs1=' ({a})',
    faq_off_q='क्या {name} के पिछले पेपरों के उत्तर आधिकारिक हैं?', faq_off_a='हाँ। सही उत्तर {board} द्वारा जारी आधिकारिक उत्तर कुंजी के अनुसार दिए गए हैं।',
    faq_lang_q='क्या {name} के प्रश्न हिंदी में हैं?',
    faq_lang_a='हाँ। कुल {Q} प्रश्नों में से {k} प्रश्न {board} द्वारा दिए गए आधिकारिक हिंदी पाठ में हैं; जिन पेपरों में हिंदी और अंग्रेज़ी दोनों हैं, उनमें पेज के ऊपर "हिंदी" चुनें तो वे हिंदी में दिखेंगे।',
    faq_free_q='क्या {name} के पिछले प्रश्न पत्र मुफ़्त हैं?',
    faq_top_q='{name} के पेपरों में किस विषय से सबसे ज़्यादा प्रश्न आए?', faq_top_a='{s}: कुल {Q} प्रश्नों में से {c} ({pct}), Learn with Anil के {n} पेपरों में।',
    faq_h='छात्रों के सवाल', crumb='हिंदी PYQs', eyebrow='हिंदी · अपडेट {upd}'),
}
CSS = ('<style>.lp-by{font-size:15px;color:var(--muted,#55627C);margin:0 0 12px}.lp-w{overflow-x:auto;margin:8px 0 14px}'
       '.lp-w td.n,.lp-w th.n{text-align:right;white-space:nowrap}.lp-en{display:block;font-size:13px;color:var(--muted,#55627C)}'
       '.lp-q{border:1px solid var(--line);border-radius:12px;padding:10px 14px;margin:10px 0;background:var(--surface)}.lp-q p{margin:0 0 6px}'
       '.lp-q ol{margin:4px 0 6px;padding-left:22px}.lp-q .ok{font-weight:700}.lp-q small{color:var(--muted,#55627C)}'
       '.qa{border:1px solid var(--line);border-radius:12px;padding:10px 14px;margin:8px 0;background:var(--surface)}.qa summary{font-weight:700;cursor:pointer}'
       '.qa p{margin:8px 0 2px}</style>')
PAGES = {}           # exam id -> entry, read by pyq_page (hreflang + link) and the exam home
GUIDES = {}          # exam id -> Telugu guide entry (/te/<exam>/syllabus-exam-pattern.html), read by the English guide (hreflang + link)


def load(src):
    p = os.path.join(src, 'lang-pages.json')
    if not os.path.exists(p): return {}
    cfg = json.load(open(p, encoding='utf-8'))
    PAGES.clear(); GUIDES.clear()
    for e in cfg['pages']:
        e.setdefault('updated', cfg['updated'])
        PAGES[e['exam']] = e
    for e in cfg.get('guides', []):   # Telugu versions of the W2 exam guides (14 Dec 2026)
        e.setdefault('updated', cfg['updated'])
        GUIDES[e['exam']] = e
    return PAGES


def rel_of(conf, lang='te'):
    return f'{lang}/' + conf['pb'].strip('/') + '/pyqs.html'


def en_rel(conf):
    return conf['pb'].strip('/') + '/pyqs.html'


def date_te(d, lang='te'):
    """'14 December 2026' -> '14 డిసెంబర్ 2026' (or the Kannada month with lang='kn')."""
    for en, te in zip(MONTHS_EN, WORDS[lang]['months']): d = d.replace(en, te)
    return d


def _span(papers):
    ys = sorted({p['year'] for p in papers})
    return f'{ys[0]}–{ys[-1]}' if len(ys) > 1 else str(ys[0])


def alternates(B, conf):
    """hreflang links for both pages (English and the regional page), or '' when the exam has none."""
    e = PAGES.get(conf['id'])
    if not e: return ''
    en, te = f'{B.SITE_URL}/{en_rel(conf)}', f'{B.SITE_URL}/{rel_of(conf, e["lang"])}'
    return (f'<link rel="alternate" hreflang="en" href="{en}"><link rel="alternate" hreflang="{e["lang"]}" href="{te}">'
            f'<link rel="alternate" hreflang="x-default" href="{en}">\n')


def add_alternates(B, conf, html):
    alt = alternates(B, conf)
    return html.replace('<link rel="canonical"', alt + '<link rel="canonical"', 1) if alt else html


def en_link_html(B, conf):
    """The note on the English PYQs page (and the exam home) that links the Telugu page(s): PYQs and, where there is one, the guide."""
    e, g = PAGES.get(conf['id']), GUIDES.get(conf['id'])
    gk = B.kannada_pages.link_html(conf)   # General Kannada by topic, for KEA FDA & SDA and GPSTR (21 Dec 2026)
    if not e and not g: return gk
    lang = (e or g)['lang']
    links = ([f'<a href="/{rel_of(conf, e["lang"])}" hreflang="{e["lang"]}">{B.esc(e["h1"])}</a>'] if e else []) + \
            ([f'<a href="/{guide_rel(B, conf, g["lang"])}" hreflang="{g["lang"]}">{B.esc(g["h1"])}</a>'] if g else [])
    return f'<p class="note" lang="{lang}"><b>{WORDS[lang]["in_"]}</b> ' + ' · '.join(links) + '</p>' + gk


def guide_rel(B, conf, lang='te'):
    return f'{lang}/' + B.exam_guides.rel_of(conf)


def guide_alternates(B, conf):
    """hreflang links for the English guide and its Telugu version, or '' when the exam has no Telugu guide."""
    g = GUIDES.get(conf['id'])
    if not g: return ''
    en, te = f'{B.SITE_URL}/{B.exam_guides.rel_of(conf)}', f'{B.SITE_URL}/{guide_rel(B, conf, g["lang"])}'
    return (f'<link rel="alternate" hreflang="en" href="{en}"><link rel="alternate" hreflang="{g["lang"]}" href="{te}">'
            f'<link rel="alternate" hreflang="x-default" href="{en}">\n')


def add_guide_alternates(B, conf, html):
    alt = guide_alternates(B, conf)
    return html.replace('<link rel="canonical"', alt + '<link rel="canonical"', 1) if alt else html


def guide_en_note(B, conf):
    """The line on the English guide that links its Telugu version."""
    g = GUIDES.get(conf['id'])
    if not g: return ''
    return f'<p class="note" lang="{g["lang"]}"><b>{WORDS[g["lang"]]["in_"]}</b> <a href="/{guide_rel(B, conf, g["lang"])}" hreflang="{g["lang"]}">{B.esc(g["h1"])}</a></p>'


def te_paper(B, conf, p, lang='te'):
    if lang == 'hi' and p.get('hi_paper'):   # Hindi: the paper's own name (the exam's name is in the heading; some names already hold the year)
        y = str(p['year'])
        return date_te(p['hi_paper'] if y in p['hi_paper'] else f'{p["hi_paper"]} {y}', 'hi')   # RRB / SSC names carry English months
    s = B.paper_kw_l2(conf, p) or ''
    suf = WORDS[lang]['suffix']
    for x in ((suf,) if isinstance(suf, str) else suf): s = s.replace(x, '')   # Hindi has two endings (with the official key / with answers)
    s = s.strip()
    return s or p['title']


def _has(lang, t):
    return bool(t) and re.search(SCRIPT[lang], t) is not None


def _plain(t):
    return re.sub(r'\s+', ' ', str(t).replace('```', ' ')).strip()


def sample(conf, papers, questions, lang, recall=False):
    """A few of the latest questions that carry the official text in the page's language, at most PER_PAPER per paper.
    recall=True (entry "recall": an exam whose official keys print only the answer, e.g. APPSC Panchayat Secretary, 15 Dec 2026): answer-only
    questions count too, shown with the official answer (idx None) instead of options."""
    out = []
    ours = {p['id'] for p in conf['papers'] if p.get('hi_own')}
    some = any(p['id'] not in ours for p in papers)   # the board's own Hindi first; only an exam with none of it (SSC GD) shows ours, and says so
    for p in sorted(papers, key=lambda p: (-p['year'], p['id'])):
        if p.get('own') or (some and p['id'] in ours): continue
        if p['fmt'] != 'mcq' and not (recall and p['fmt'] == 'recall'): continue
        took, subj = 0, set()
        for q in sorted((q for q in questions if q['p'] == p['id']), key=lambda q: q['n']):
            if took >= PER_PAPER or len(out) >= SAMPLE: break
            if any('img' in k or 'fig' in k for k in q) or q['s'] in subj: continue
            if p['fmt'] == 'recall':
                if _has(lang, q.get('qt')) and q.get('at') and len(_plain(q['qt'])) <= 420:
                    out.append((p, q, None)); took += 1; subj.add(q['s'])
                continue
            ot, a = q.get('ot'), q.get('a')
            idx = a if isinstance(a, list) else ([a] if isinstance(a, int) else [])
            if not (_has(lang, q.get('qt')) and isinstance(ot, list) and len(ot) >= 2 and idx and all(isinstance(i, int) and 0 <= i < len(ot) for i in idx)): continue
            if len(_plain(q['qt'])) > 420: continue   # long passages stay on the paper pages
            out.append((p, q, idx)); took += 1; subj.add(q['s'])
        if len(out) >= SAMPLE: break
    return out


def free_te(free, part, price, lang='te', rec=False):
    w = WORDS[lang]
    if rec and w.get('free_rec'): return w['free_rec'].format(price=price)   # answer-only papers: no quizzes or timed tests (15 Dec 2026)
    return (w['free_part'] if part else w['free_all'] if free else w['free_none']).format(price=price)


def own_words(w, k, ko, board):
    """Hindi pages of exams with hi_own papers (SSC MTS, CGL and GD, 21 Dec 2026): say how many questions have the board's own Hindi and how many ours."""
    ours = f'{ko:,} प्रश्नों का हिंदी अनुवाद Learn with Anil का है, क्योंकि उन पेपरों की शीट अंग्रेज़ी में थी। '
    if k: return dict(lede=w['lede'] + ours, faq_lang_a=w['faq_lang_a'] + ' ' + ours.strip())
    ours = f'{ko:,} प्रश्न हिंदी में भी हैं; यह हिंदी अनुवाद Learn with Anil का है ({board} के हिंदी पेपर के शब्द अलग हो सकते हैं)। '
    a, b = '; इनमें से {k} प्रश्न {board} द्वारा दिए गए आधिकारिक हिंदी पाठ में हैं। ', '{k} प्रश्न {board} द्वारा दिए गए आधिकारिक हिंदी पाठ में हैं; '
    c = '{m} प्रश्न {board} के आधिकारिक हिंदी पाठ में; '
    lede, faq, lat = w['lede'].replace('के साथ; इनमें', 'के साथ' + '; इनमें'), w['faq_lang_a'], w['latest_p']
    assert a in lede and 'कुल {Q} प्रश्नों में से ' + b in faq and c in lat
    return dict(lede=lede.replace(a, '। ' + ours), faq_lang_a=faq.replace('कुल {Q} प्रश्नों में से ' + b, ours), latest_p=lat.replace(c, '{m} प्रश्न हिंदी में (अनुवाद: Learn with Anil); '))


def page(B, conf, papers, questions, E):
    esc, SITE_URL, price = B.esc, B.SITE_URL, B.PAY['pyq_price']
    lang = E['lang']
    w = WORDS[lang]   # the page's sentences in its language (Telugu or Kannada)
    rel = rel_of(conf, lang)
    can = f'{SITE_URL}/{rel}'
    base = '/' + (conf['dir'] + '/' if conf['dir'] else '')
    name, board = E['name'], E.get('board') or conf['board']   # 'board': whose papers and keys, when it is not one board (Karnataka PSI: KEA for 2024, KSP before)
    free = conf['id'] in B.FREE_PYQ
    part = free and conf['id'] in B.FREE_PAPERS
    rec = bool(E.get('recall')) and not any(p['fmt'] == 'mcq' for p in papers)   # every paper is answer-only (APPSC Panchayat Secretary)
    n, Q, span = len(papers), len(questions), _span(papers)
    own_ = {p['id'] for p in conf['papers'] if p.get('hi_own')}   # papers whose sheet had no Hindi: the Hindi is Learn with Anil's translation, not the board's (21 Dec 2026)
    k = sum(1 for q in questions if _has(lang, q.get('qt')) and q['p'] not in own_)
    ko = sum(1 for q in questions if _has(lang, q.get('qt')) and q['p'] in own_)
    if ko: w = dict(w, **own_words(w, k, ko, board))
    upd = date_te(E['updated'], lang)
    kn_ = E.get('key_note', '')   # e.g. UPSC Prelims 2026: answers from the provisional key (as on the English page)
    lede = (E.get('lede') or w['lede']).format(name=name, n=n, span=span, Q=f'{Q:,}', board=board, k=f'{k:,}') + (kn_ + ' ' if kn_ else '') + (E['first'] + ' ' if E.get('first') else '') + free_te(free, part, price, lang, rec)   # 'first': which papers these are (KEA AO & AAO, 21 Dec 2026)
    body = [CSS, '<p class="lp-by">' + w['by'].format(upd=esc(upd), board=esc(board)) +
                 f'<a href="/{en_rel(conf)}" hreflang="en" lang="en">Read this page in English</a></p>']
    # 1. every paper
    rows = ''
    for p in sorted(papers, key=lambda p: (-p['year'], p['id'])):
        rows += (f'<tr><td>{p["year"]}</td><td><a href="{base}papers/{p["slug"]}.html">{esc(te_paper(B, conf, p, lang))}</a>'
                 f'<span class="lp-en" lang="en">{esc(p["title"])}</span></td><td lang="en">{esc(p.get("held", ""))}</td><td class="n">{p["count"]}</td></tr>')
    th = w['th']
    body.append(f'<h2 id="all-papers">{esc(w["all_h"].format(name=name, n=n))}</h2>'
                f'<p>{w["all_p"]}</p>'
                f'<div class="lp-w"><table class="facts"><tr><th>{th[0]}</th><th>{th[1]}</th><th>{th[2]}</th><th class="n">{th[3]}</th></tr>{rows}</table></div>')
    # 2. questions per subject
    tot = Counter(q['s'] for q in questions)
    ste = conf.get('subj_te') or {}   # the exam's subject names in its second language (Telugu or Kannada)
    srows, top = '', None
    for s in sorted((s for s in conf['subjects'] if tot.get(s[0])), key=lambda s: -tot[s[0]]):
        nm = ste.get(s[0]) if isinstance(ste, dict) else None
        top = top or (nm or s[1], tot[s[0]])
        srows += (f'<tr><th scope="row"><a href="{base}subjects/{conf["slugp"]}-{s[2]}-pyqs.html">{esc(nm or s[1])}</a>' + (f'<span class="lp-en" lang="en">{esc(s[1])}</span>' if nm else '')
                  + f'</th><td class="n">{tot[s[0]]}</td><td class="n">{100.0 * tot[s[0]] / Q:.1f}%</td></tr>')
    if srows:
        st = w['sth']
        body.append(f'<h2 id="subjects">{w["subj_h"]}</h2><p>{esc(w["subj_p"].format(n=n))}</p>'
                    f'<div class="lp-w"><table class="facts"><tr><th>{st[0]}</th><th class="n">{st[1]}</th><th class="n">{st[2]}</th></tr>{srows}'
                    f'<tr><th scope="row">{st[3]}</th><td class="n"><b>{Q:,}</b></td><td class="n">100%</td></tr></table></div>')
    # 3. latest questions in the page's language with the official answer
    S = sample(conf, papers, questions, lang, recall=bool(E.get('recall')))
    if S:
        items = ''
        for p, q, idx in S:
            if idx is None:   # answer-only key: the question and the official answer
                items += (f'<div class="lp-q"><p>{esc(_plain(q["qt"]))}</p><p class="ok">✓ {esc(_plain(q["at"]))}</p>'
                          f'<small><a href="{conf["pb"]}q/{q["id"]}.html">{esc(w["q_ref"].format(paper=te_paper(B, conf, p, lang), n=q["n"]))}</a></small></div>')
                continue
            opts = ''.join(f'<li{" class=ok" if i in idx else ""}>{esc(_plain(o))}{" ✓" if i in idx else ""}</li>' for i, o in enumerate(q['ot']))
            items += (f'<div class="lp-q"><p>{esc(_plain(q["qt"]))}</p><ol>{opts}</ol>'
                      f'<small><a href="{conf["pb"]}q/{q["id"]}.html">{esc(w["q_ref"].format(paper=te_paper(B, conf, p, lang), n=q["n"]))}</a></small></div>')
        body.append(f'<h2 id="latest">{w["latest_h"]}</h2>'
                    f'<p>{esc(w["latest_p"].format(m=len(S), board=board, price=price))}</p>' + items)
    # 4. more
    more = [(f'/{en_rel(conf)}', f'{conf["seo"]} PYQs with answers (English)')]
    if conf['id'] in GUIDES: more.insert(0, (f'/{guide_rel(B, conf, GUIDES[conf["id"]]["lang"])}', GUIDES[conf['id']]['h1']))
    if conf['id'] in B.GUIDES: more.append((f'/{B.exam_guides.rel_of(conf)}', f'{B.GUIDES[conf["id"]]["name"]} syllabus & exam pattern, topic weightage (English)'))
    if any(p['fmt'] == 'mcq' for p in papers): more.append((f'{conf["pb"]}mock-test.html', w['mock'].format(seo=conf['seo'])))   # answer-only exams have no mock-test page
    more += [(u, t) for t, u, _ in B.topic_pages.lang_links(conf, lang)]   # topic pages in this language with ≥5 questions of this exam (15 Dec 2026)
    if lang == 'kn' and conf['id'] == 'karnataka-fda-sda': more.insert(0, (f'/{B.kannada_pages.REL}', B.kannada_pages.H1))   # General Kannada by grammar topic (21 Dec 2026)
    others = [(c, x) for c, x in getattr(build, 'made', []) if c['id'] != conf['id'] and x['lang'] == lang]   # the other pages in the same language
    body.append(f'<h2 id="more">{w["more_h"]}</h2><ul>' + ''.join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for u, t in more)
                + ''.join(f'<li><a href="/{rel_of(c, x["lang"])}">{esc(x["h1"])}</a></li>' for c, x in others) + '</ul>')
    # FAQ
    ys = sorted({p['year'] for p in papers})
    yrs = w['yrs2'].format(a=ys[0], b=ys[-1]) if len(ys) > 1 else w['yrs1'].format(a=ys[0])
    faqs = [(w['faq_n_q'].format(name=name), w['faq_n_a'].format(n=n, yrs=yrs, Q=f'{Q:,}')),
            (w['faq_off_q'].format(name=name), w['faq_off_a'].format(board=board) + (' ' + kn_ if kn_ else '')),
            (w['faq_lang_q'].format(name=name), w['faq_lang_a'].format(Q=f'{Q:,}', k=f'{k:,}', board=board)),
            (w['faq_free_q'].format(name=name), free_te(free, part, price, lang, rec))]
    if top: faqs.append((w['faq_top_q'].format(name=name), w['faq_top_a'].format(s=top[0], Q=f'{Q:,}', c=top[1], pct=f'{100.0 * top[1] / Q:.1f}%', n=n)))
    faqs += [tuple(x) for x in E.get('faqs', [])]
    body.append(f'<h2 id="faq">{w["faq_h"]}</h2>'
                + ''.join(f'<details class="qa"{" open" if i < 3 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for i, (q, a) in enumerate(faqs))
                + '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lang, 'mainEntity': [
                    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}, ensure_ascii=False) + '</script>')
    title = E['title'].replace('{n}', str(n)).replace('{years}', span)
    desc = E['desc'].replace('{n}', str(n)).replace('{years}', span).replace('{q}', f'{Q:,}')
    crumbs = [('Home', SITE_URL + '/'), (conf['name'], SITE_URL + conf['pb']), (w['crumb'], can)]
    html = B.static_page(1 if conf['dir'] else 2, title, desc, can, E['h1'], esc(lede), ''.join(body), crumbs, conf, eyebrow=w['eyebrow'].format(upd=esc(upd)))
    html = html.replace('<html lang="en">', f'<html lang="{lang}">', 1)
    return rel, add_alternates(B, conf, html), title


def build(B, loaded, dist):
    """Write every regional-language page whose exam is loaded; returns {rel: None} for the sitemap."""
    out, made = {}, []
    todo = [(c, ps, qs) for c, ps, qs in loaded if c['id'] in PAGES]
    build.made = [(c, PAGES[c['id']]) for c, _, _ in todo]   # every page links the others
    build.titles = {}
    for conf, papers, questions in todo:
        rel, html, title = page(B, conf, papers, questions, PAGES[conf['id']])
        fp = os.path.join(dist, 'site', rel)
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        open(fp, 'w', encoding='utf-8').write(html)
        out[rel] = None
        build.titles[conf['id']] = title
        made.append(rel)
    if out: print(f'  regional-language PYQs pages: {len(out)} pages (' + ', '.join(f'{lg}: {sum(1 for _, x in build.made if x["lang"] == lg)}' for lg in WORDS) + ')')
    gtodo = [(c, ps, qs) for c, ps, qs in loaded if c['id'] in GUIDES and c['id'] in B.GUIDES]   # Telugu guides need the English guide's groups and sources
    build.gmade = [(c, GUIDES[c['id']]) for c, _, _ in gtodo]
    for conf, papers, questions in gtodo:
        rel, html, title = guide_page(B, conf, papers, questions, GUIDES[conf['id']], B.GUIDES[conf['id']])
        fp = os.path.join(dist, 'site', rel)
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        open(fp, 'w', encoding='utf-8').write(html)
        out[rel] = None
    if gtodo: print(f'  regional-language exam guides: {len(gtodo)} pages (' + ', '.join(f'{lg}: {sum(1 for _, x in build.gmade if x["lang"] == lg)}' for lg in GW) + ')')
    return out


# ---------- Telugu exam guides: /te/<exam>/syllabus-exam-pattern.html (W6 batch 3, 14 Dec 2026) ----------
# The official rules (pattern, syllabus, eligibility, pay, selection, FAQ) are written in Telugu in the 'guides' entries of src/lang-pages.json,
# translated only from the English guide's entry in src/exam-guides.json (whose sources are shown on both pages). The topic weightage is counted
# here from the same paper groups as the English guide, with Telugu subject names ('subj' in the entry, else the exam's subj_te).

def _pct(a, b):
    return f'{(100.0 * a / b):.1f}%' if b else '–'


def _yrs(ps):
    ys = sorted({p['year'] for p in ps})
    return f'{ys[0]}–{ys[-1]}' if len(ys) > 1 else (str(ys[0]) if ys else '')


Z = '‌'
GW = {   # the sentences of the regional exam guide (W6: Telugu since 14 Dec 2026; Kannada and Hindi since 15 Dec 2026)
  'te': dict(
    pp_one='ఒకే ఒక్క {label} పేపర్', pp_one_loc='ఒకే ఒక్క {label} పేపర్' + Z + 'లో', pp_many='{n} {label} పేపర్లు', pp_many_loc='{n} {label} పేపర్లలో',
    pp_one_gen='ఒకే ఒక్క {label} పేపర్' + Z + 'లో', pp_many_gen='{n} {label} పేపర్లలో',
    by=('రచన: <a href="/about.html">జూపూడి అనిల్ కుమార్</a>, Learn with Anil · అప్' + Z + 'డేట్: {upd} · '
        'నియమాలు {src} నుండి; ప్రశ్నల లెక్కలు ఈ సైట్' + Z + 'లోని {papers} నుండి. '),
    papers_one='ఒకే ఒక్క అధికారిక పేపర్', papers_many='{n} అధికారిక {board} పేపర్ల',
    sum=('<b>పాత పేపర్ల నుండి:</b> ఈ సైట్' + Z + 'లోని {pp} ({yrs}, {total} ప్రశ్నలు) '
         'ఎక్కువ ప్రశ్నలు వచ్చిన సబ్జెక్టులు: {top}. పూర్తి పట్టికలు కింద ఉన్నాయి.'),
    pattern_h='{name} పరీక్ష విధానం', syll_h='{name} సిలబస్', elig_h='అర్హత, వయోపరిమితి', pay_h='జీతం (పే స్కేల్)',
    pay_head=['పోస్టు', 'పే స్కేల్ (నెలకు)'], sel_h='ఎంపిక విధానం', wt_h='{name} పాత పేపర్ల నుండి టాపిక్ వెయిటేజ్',
    wt_one='ఒకే ఒక్క అధికారిక పేపర్' + Z + 'లో', wt_many='{n} అధికారిక పేపర్లలో',
    wt_p=('ఈ సైట్' + Z + 'లోని {np} ప్రతి ప్రశ్నకు సబ్జెక్టు, టాపిక్ ట్యాగ్ ఉంది. '
          'ఏ సబ్జెక్టు నుండి ఎన్ని ప్రశ్నలు వచ్చాయి, మొత్తంలో ఎంత శాతం, ఎక్కువగా అడిగిన టాపిక్' + Z + 'లు ఏవో ఈ పట్టికలు చూపిస్తాయి. '
          'చదువుకునే సమయాన్ని ఎక్కడ పెట్టాలో నిర్ణయించుకోవడానికి వీటిని వాడండి. సబ్జెక్టుపై నొక్కితే ఆ సబ్జెక్టు పాత ప్రశ్నలు ఒకే చోట.'),
    subj_h='{lb}: సబ్జెక్టుల వారీగా ప్రశ్నలు', subj_note='{pp} ({yrs}), మొత్తం {total} ప్రశ్నలు.',
    th_subj='సబ్జెక్టు', th_total='మొత్తం', th_q='ప్రశ్నలు', th_pct='శాతం', all_subj='అన్ని సబ్జెక్టులు',
    top_h='{lb}: ఎక్కువగా అడిగిన 10 టాపిక్' + Z + 'లు', th_topic='టాపిక్', th_np='ఎన్ని పేపర్లలో',
    count_note=('లెక్కలు Learn with Anil లోని అధికారిక ప్రశ్నపత్రాల నుండి; సబ్జెక్టు, టాపిక్ ట్యాగులు జూపూడి అనిల్ కుమార్ ఇచ్చినవి. '
                'తర్వాతి పేపర్' + Z + 'లో సబ్జెక్టుల వాటా మారవచ్చు; బోర్డు సిలబస్సే అసలు నియమం.'),
    mock='{seo} మాక్ టెస్టులు', prac_h='{name} పాత పేపర్లు ప్రాక్టీస్ చేయండి',
    prac_p='ప్రతి పేపర్ పేజీలో ప్రతి ప్రశ్న అధికారిక సమాధానంతో ఉచితంగా ఉంటుంది. ఉచిత నమూనా తర్వాతి వివరణలు, టైమ్డ్ టెస్టులు ₹{price} ఆల్-ఇన్-వన్ పాస్' + Z + 'తో.',
    faq_q='{name} {lb}లో ఏ సబ్జెక్టు నుండి ఎక్కువ ప్రశ్నలు వస్తాయి?',
    faq_a='{s}: Learn with Anil లోని {pp} ({yrs}) మొత్తం {total} ప్రశ్నల్లో {n} ({pct}).', faq_t=' ఎక్కువగా అడిగిన ఒక్క టాపిక్: {t} ({c} ప్రశ్నలు).',
    faq_h='విద్యార్థులు అడిగే ప్రశ్నలు',
    src=('ఆధారం: {src}{more}. కొరిజెండం లేదా కొత్త నోటిఫికేషన్' + Z + 'తో నియమాలు మారవచ్చు; '
         'అధికారిక వెబ్' + Z + 'సైట్ {site} లో ఎప్పుడూ సరిచూసుకోండి. Learn with Anil కు {board} తో ఎలాంటి సంబంధం లేదు.'),
    crumb='తెలుగు: సిలబస్, పరీక్ష విధానం', eyebrow='తెలుగు గైడ్ · అప్' + Z + 'డేట్ {upd}'),
  'kn': dict(
    pp_one='ಒಂದೇ ಒಂದು {label} ಪೇಪರ್', pp_one_loc='ಒಂದೇ ಒಂದು {label} ಪೇಪರ್' + Z + 'ನಲ್ಲಿ', pp_many='{n} {label} ಪೇಪರ್' + Z + 'ಗಳು', pp_many_loc='{n} {label} ಪೇಪರ್' + Z + 'ಗಳಲ್ಲಿ',
    pp_one_gen='ಒಂದೇ ಒಂದು {label} ಪೇಪರ್' + Z + 'ನ', pp_many_gen='{n} {label} ಪೇಪರ್' + Z + 'ಗಳ',
    by=('ಲೇಖಕರು: <a href="/about.html">ಜೂಪೂಡಿ ಅನಿಲ್ ಕುಮಾರ್</a>, Learn with Anil · ಅಪ್' + Z + 'ಡೇಟ್: {upd} · '
        'ನಿಯಮಗಳು {src} ಇಂದ; ಪ್ರಶ್ನೆಗಳ ಎಣಿಕೆ ಈ ಸೈಟ್' + Z + 'ನಲ್ಲಿರುವ {papers} ಆಧಾರದಲ್ಲಿ. '),
    papers_one='ಒಂದೇ ಒಂದು ಅಧಿಕೃತ ಪೇಪರ್', papers_many='{n} ಅಧಿಕೃತ {board} ಪೇಪರ್' + Z + 'ಗಳ',
    sum=('<b>ಹಳೆಯ ಪೇಪರ್' + Z + 'ಗಳಿಂದ:</b> ಈ ಸೈಟ್' + Z + 'ನಲ್ಲಿರುವ {pp} ({yrs}, {total} ಪ್ರಶ್ನೆಗಳು) '
         'ಹೆಚ್ಚು ಪ್ರಶ್ನೆಗಳು ಬಂದ ವಿಷಯಗಳು: {top}. ಪೂರ್ಣ ಕೋಷ್ಟಕಗಳು ಕೆಳಗಿವೆ.'),
    pattern_h='{name} ಪರೀಕ್ಷಾ ವಿಧಾನ', syll_h='{name} ಪಠ್ಯಕ್ರಮ (ಸಿಲಬಸ್)', elig_h='ಅರ್ಹತೆ, ವಯೋಮಿತಿ', pay_h='ವೇತನ (ಪೇ ಸ್ಕೇಲ್)',
    pay_head=['ಹುದ್ದೆ', 'ವೇತನ ಶ್ರೇಣಿ (ತಿಂಗಳಿಗೆ)'], sel_h='ಆಯ್ಕೆ ವಿಧಾನ', wt_h='{name} ಹಳೆಯ ಪೇಪರ್' + Z + 'ಗಳಿಂದ ಟಾಪಿಕ್ ವೆಯಿಟೇಜ್',
    wt_one='ಒಂದೇ ಒಂದು ಅಧಿಕೃತ ಪೇಪರ್' + Z + 'ನ', wt_many='{n} ಅಧಿಕೃತ ಪೇಪರ್' + Z + 'ಗಳ',
    wt_p=('ಈ ಸೈಟ್' + Z + 'ನಲ್ಲಿರುವ {np} ಪ್ರತಿಯೊಂದು ಪ್ರಶ್ನೆಗೆ ವಿಷಯ ಮತ್ತು ಟಾಪಿಕ್ ಟ್ಯಾಗ್ ಇದೆ. '
          'ಯಾವ ವಿಷಯದಿಂದ ಎಷ್ಟು ಪ್ರಶ್ನೆಗಳು ಬಂದಿವೆ, ಒಟ್ಟಿನಲ್ಲಿ ಎಷ್ಟು ಶೇಕಡಾ, ಹೆಚ್ಚಾಗಿ ಕೇಳಿದ ಟಾಪಿಕ್' + Z + 'ಗಳು ಯಾವುವು ಎಂಬುದನ್ನು ಈ ಕೋಷ್ಟಕಗಳು ತೋರಿಸುತ್ತವೆ. '
          'ಓದುವ ಸಮಯವನ್ನು ಎಲ್ಲಿ ಹಾಕಬೇಕು ಎಂದು ನಿರ್ಧರಿಸಲು ಇವುಗಳನ್ನು ಬಳಸಿ. ವಿಷಯದ ಮೇಲೆ ಒತ್ತಿದರೆ ಆ ವಿಷಯದ ಹಳೆಯ ಪ್ರಶ್ನೆಗಳು ಒಂದೇ ಕಡೆ.'),
    subj_h='{lb}: ವಿಷಯವಾರು ಪ್ರಶ್ನೆಗಳು', subj_note='{pp} ({yrs}), ಒಟ್ಟು {total} ಪ್ರಶ್ನೆಗಳು.',
    th_subj='ವಿಷಯ', th_total='ಒಟ್ಟು', th_q='ಪ್ರಶ್ನೆಗಳು', th_pct='ಶೇಕಡಾ', all_subj='ಎಲ್ಲಾ ವಿಷಯಗಳು',
    top_h='{lb}: ಹೆಚ್ಚಾಗಿ ಕೇಳಿದ 10 ಟಾಪಿಕ್' + Z + 'ಗಳು', th_topic='ಟಾಪಿಕ್', th_np='ಎಷ್ಟು ಪೇಪರ್' + Z + 'ಗಳಲ್ಲಿ',
    count_note=('ಎಣಿಕೆಗಳು Learn with Anil ನಲ್ಲಿರುವ ಅಧಿಕೃತ ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳಿಂದ; ವಿಷಯ ಮತ್ತು ಟಾಪಿಕ್ ಟ್ಯಾಗ್' + Z + 'ಗಳನ್ನು ಜೂಪೂಡಿ ಅನಿಲ್ ಕುಮಾರ್ ನೀಡಿದ್ದಾರೆ. '
                'ಮುಂದಿನ ಪೇಪರ್' + Z + 'ನಲ್ಲಿ ವಿಷಯಗಳ ಪಾಲು ಬದಲಾಗಬಹುದು; ಮಂಡಳಿಯ ಪಠ್ಯಕ್ರಮವೇ ಅಂತಿಮ ನಿಯಮ.'),
    mock='{seo} ಮಾಕ್ ಟೆಸ್ಟ್' + Z + 'ಗಳು', prac_h='{name} ಹಳೆಯ ಪೇಪರ್' + Z + 'ಗಳನ್ನು ಅಭ್ಯಾಸ ಮಾಡಿ',
    prac_p=('ಪ್ರತಿ ಪೇಪರ್ ಪುಟದಲ್ಲಿ ಪ್ರತಿಯೊಂದು ಪ್ರಶ್ನೆ ಅಧಿಕೃತ ಉತ್ತರದೊಂದಿಗೆ ಉಚಿತ. ಉಚಿತ ಮಾದರಿಯ ನಂತರದ ವಿವರಣೆಗಳು ಮತ್ತು ಸಮಯಮಿತಿಯ ಟೆಸ್ಟ್' + Z + 'ಗಳು '
            '₹{price} ಆಲ್-ಇನ್-ಒನ್ ಪಾಸ್' + Z + 'ನೊಂದಿಗೆ.'),
    faq_q='{name} ({lb}): ಯಾವ ವಿಷಯದಿಂದ ಹೆಚ್ಚು ಪ್ರಶ್ನೆಗಳು ಬರುತ್ತವೆ?',
    faq_a='{s}: Learn with Anil ನಲ್ಲಿರುವ {pp} ({yrs}) ಒಟ್ಟು {total} ಪ್ರಶ್ನೆಗಳಲ್ಲಿ {n} ({pct}).', faq_t=' ಹೆಚ್ಚಾಗಿ ಕೇಳಿದ ಒಂದು ಟಾಪಿಕ್: {t} ({c} ಪ್ರಶ್ನೆಗಳು).',
    faq_h='ವಿದ್ಯಾರ್ಥಿಗಳು ಕೇಳುವ ಪ್ರಶ್ನೆಗಳು',
    src=('ಆಧಾರ: {src}{more}. ತಿದ್ದುಪಡಿ ಅಥವಾ ಹೊಸ ಅಧಿಸೂಚನೆಯಿಂದ ನಿಯಮಗಳು ಬದಲಾಗಬಹುದು; '
         'ಅಧಿಕೃತ ವೆಬ್' + Z + 'ಸೈಟ್ {site} ನಲ್ಲಿ ಯಾವಾಗಲೂ ಪರಿಶೀಲಿಸಿ. Learn with Anil ಗೂ {board} ಗೂ ಯಾವುದೇ ಸಂಬಂಧವಿಲ್ಲ.'),
    crumb='ಕನ್ನಡ: ಪಠ್ಯಕ್ರಮ, ಪರೀಕ್ಷಾ ವಿಧಾನ', eyebrow='ಕನ್ನಡ ಗೈಡ್ · ಅಪ್' + Z + 'ಡೇಟ್ {upd}'),
  'hi': dict(
    pp_one='एकमात्र {label} पेपर', pp_one_loc='एकमात्र {label} पेपर में', pp_many='{n} {label} पेपर', pp_many_loc='{n} {label} पेपरों में',
    pp_one_gen='एकमात्र {label} पेपर के', pp_many_gen='{n} {label} पेपरों के',
    by=('लेखक: <a href="/about.html">जुपुडी अनिल कुमार</a>, Learn with Anil · अपडेट: {upd} · '
        'नियम {src} से; प्रश्नों की गिनती इस साइट के {papers} से। '),
    papers_one='एकमात्र आधिकारिक पेपर', papers_many='{n} आधिकारिक {board} पेपरों',
    sum=('<b>पिछले पेपरों से:</b> इस साइट के {pp} ({yrs}, {total} प्रश्न) '
         'सबसे ज़्यादा प्रश्न इन विषयों से आए: {top}। पूरी तालिकाएँ नीचे हैं।'),
    sum_eq=('<b>पिछले पेपरों से:</b> इस साइट के {pp} ({yrs}, {total} प्रश्न) सभी विषयों को बराबर प्रश्न मिले: '
            '{all}, हर एक को {pct}। पूरी तालिकाएँ नीचे हैं।'),   # every subject the same size by design (SSC CHSL, CTET), 15 Dec 2026
    pattern_h='{name} परीक्षा पैटर्न', syll_h='{name} सिलेबस (पाठ्यक्रम)', elig_h='पात्रता और आयु सीमा', pay_h='वेतन (पे स्केल)',
    pay_head=['पद', 'वेतन (प्रति माह)'], sel_h='चयन प्रक्रिया', wt_h='{name}: पिछले पेपरों से टॉपिक वेटेज',
    wt_one='एकमात्र आधिकारिक पेपर के', wt_many='{n} आधिकारिक पेपरों के',
    wt_p=('इस साइट के {np} हर प्रश्न पर विषय और टॉपिक का टैग है। '
          'ये तालिकाएँ दिखाती हैं कि किस विषय से कितने प्रश्न आए, कुल का कितना प्रतिशत, और कौन-से टॉपिक सबसे ज़्यादा पूछे गए। '
          'पढ़ाई का समय कहाँ लगाना है, यह तय करने में इनका उपयोग करें। किसी विषय पर टैप करें तो उस विषय के सारे पिछले प्रश्न एक जगह मिलेंगे।'),
    subj_h='{lb}: विषयवार प्रश्न', subj_note='{pp} ({yrs}), कुल {total} प्रश्न।',
    th_subj='विषय', th_total='कुल', th_q='प्रश्न', th_pct='प्रतिशत', all_subj='सभी विषय',
    top_h='{lb}: सबसे ज़्यादा पूछे गए 10 टॉपिक', th_topic='टॉपिक', th_np='कितने पेपरों में',
    count_note=('गिनती Learn with Anil पर मौजूद आधिकारिक प्रश्न पत्रों से; विषय और टॉपिक के टैग जुपुडी अनिल कुमार ने लगाए हैं। '
                'अगले पेपर में विषयों का हिस्सा बदल सकता है; बोर्ड का सिलेबस ही अंतिम नियम है।'),
    mock='{seo} मॉक टेस्ट', prac_h='{name} के पिछले पेपरों का अभ्यास करें',
    prac_p='हर पेपर पेज पर हर प्रश्न आधिकारिक उत्तर के साथ मुफ़्त है। मुफ़्त नमूने के बाद की व्याख्याएँ और समयबद्ध टेस्ट ₹{price} के ऑल-इन-वन पास के साथ।',
    faq_q='{name} ({lb}) में किस विषय से सबसे ज़्यादा प्रश्न आते हैं?',
    faq_a='{s}: Learn with Anil पर {pp} ({yrs}) कुल {total} प्रश्नों में से {n} ({pct})।', faq_t=' सबसे ज़्यादा पूछा गया एक टॉपिक: {t} ({c} प्रश्न)।',
    faq_h='छात्र जो प्रश्न पूछते हैं',
    src=('स्रोत: {src}{more}। शुद्धिपत्र या नई अधिसूचना से नियम बदल सकते हैं; '
         'आधिकारिक वेबसाइट {site} पर हमेशा जाँच लें। Learn with Anil का {board} से कोई संबंध नहीं है।'),
    crumb='हिंदी: सिलेबस, परीक्षा पैटर्न', eyebrow='हिंदी गाइड · अपडेट {upd}'),
}


def _papers_te(n, label, loc=False, lang='te', form=None):
    """'3 <label> పేపర్లు' / 'ఒకే ఒక్క <label> పేపర్'; loc=True gives the 'in' form (పేపర్లలో / పేపర్‌లో); form='gen' the 'of' form (Kannada)."""
    w = GW[lang]
    k = ('pp_one' if n == 1 else 'pp_many') + ('_' + form if form else ('_loc' if loc else ''))
    return w[k].format(n=n, label=label)


def guide_page(B, conf, papers, questions, E, G):
    esc, SITE_URL, price = B.esc, B.SITE_URL, B.PAY['pyq_price']
    lang = E['lang']
    w = GW[lang]
    rel = guide_rel(B, conf, lang)
    can = f'{SITE_URL}/{rel}'
    base = '/' + (conf['dir'] + '/' if conf.get('dir') else '')
    name = E['name']
    labels = E.get('labels', {})
    ste = dict(conf.get('subj_te') or {}); ste.update(E.get('subj', {}))
    sname = lambda s: ste.get(s[0]) or s[1]
    Ws = [(labels.get(g['label'], g['label']), g['label'], B.exam_guides.weightage(conf, papers, questions, g)) for g in G['groups']]
    npapers = len({p['id'] for _, _, W in Ws for p in W['papers']})
    upd = date_te(E['updated'], lang)
    src_url, src_name = G['source']
    src_a = f'<a href="{esc(src_url)}" rel="nofollow" lang="en">{esc(src_name)}</a>'
    body = [CSS, B.exam_guides.CSS,
            '<p class="lp-by">' + w['by'].format(upd=esc(upd), src=src_a, papers=(w['papers_one'] if npapers == 1 else w['papers_many'].format(n=npapers, board=esc(G['board']))))
            + f'<a href="/{B.exam_guides.rel_of(conf)}" hreflang="en" lang="en">Read this guide in English</a></p>']
    first = next((x for x in Ws if x[2]['total']), None)
    if first:
        lb, _, W = first
        top = [f'{sname(s)} {_pct(n, W["total"])}' for s, n in W['rows'][:3]]
        if w.get('sum_eq') and len(W['rows']) > 1 and len({c for _, c in W['rows']}) == 1:
            body.append('<div class="gd-sum"><p>' + w['sum_eq'].format(pp=esc(_papers_te(len(W['papers']), lb, True, lang)), yrs=_yrs(W['papers']), total=f'{W["total"]:,}',
                                                                      all=esc(', '.join(sname(s) for s, _ in W['rows'])), pct=_pct(W['rows'][0][1], W['total'])) + '</p></div>')
        else:
            body.append('<div class="gd-sum"><p>' + w['sum'].format(pp=esc(_papers_te(len(W['papers']), lb, True, lang)), yrs=_yrs(W['papers']), total=f'{W["total"]:,}', top=esc(', '.join(top))) + '</p></div>')
    # pattern, syllabus, eligibility, pay, selection: the official rules in the page's language
    body.append(f'<h2 id="pattern">{w["pattern_h"].format(name=esc(name))}</h2><div class="gd-w">' + B.facts_table(E['pattern'], E['pattern_head']) + '</div>')
    if E.get('pattern_note'): body.append(f'<p class="note">{esc(E["pattern_note"])}</p>')
    body.append(f'<h2 id="syllabus">{w["syll_h"].format(name=esc(name))}</h2><p>{esc(E["syllabus_intro"])}</p>' + B.facts_table(E['syllabus']))
    if E.get('syllabus_note'): body.append(f'<p class="note">{esc(E["syllabus_note"])}</p>')
    body.append(f'<h2 id="eligibility">{w["elig_h"]}</h2>' + B.facts_table(E['eligibility']))
    if E.get('pay_table') or E.get('pay'):   # left out when the source gives no pay (never guessed)
        body.append(f'<h2 id="salary">{w["pay_h"]}</h2>')
        if E.get('pay_table'): body.append(B.facts_table(E['pay_table'], E.get('pay_head') or w['pay_head']))
        if E.get('pay'): body.append(f'<p>{esc(E["pay"])}</p>')
    body.append(f'<h2 id="selection">{w["sel_h"]}</h2><ol>' + ''.join(f'<li>{esc(x)}</li>' for x in E['selection']) + '</ol>')
    # topic weightage, counted from the site's own subject tags
    body.append(f'<h2 id="weightage">{w["wt_h"].format(name=esc(name))}</h2>'
                '<p>' + w['wt_p'].format(np=(w['wt_one'] if npapers == 1 else w['wt_many'].format(n=npapers))) + '</p>')
    subjd = {s[0]: s for s in conf['subjects']}
    for lb, _, W in Ws:
        if not W['total']: continue
        many = len(W['papers']) > 1
        head = ''.join(f'<th class="n" title="{esc(p["title"])}" lang="en">{esc(p["short"])}</th>' for p in W['papers']) if many else ''
        mx = max(n for _, n in W['rows'])
        rows = ''
        for s, n in W['rows']:
            nm = sname(s)
            link = f'<a href="{base}subjects/{conf["slugp"]}-{s[2]}-pyqs.html">{esc(nm)}</a>' + (f'<span class="lp-en" lang="en">{esc(s[1])}</span>' if nm != s[1] else '')
            cells = ''.join(f'<td class="n">{W["per"][p["id"]].get(s[0], 0)}</td>' for p in W['papers']) if many else ''
            bar = f'<span class="gd-bar" style="width:{max(4, round(60 * n / mx))}px" aria-hidden="true"></span>'
            rows += f'<tr><th scope="row">{link}</th>{cells}<td class="n">{n}</td><td class="n">{bar}{_pct(n, W["total"])}</td></tr>'
        foot = ''.join(f'<td class="n"><b>{sum(W["per"][p["id"]].values())}</b></td>' for p in W['papers']) if many else ''
        trows, tot = '', f'{W["total"]:,}'
        for (s, t), n in W['topics']:
            trows += (f'<tr><td lang="en">{esc(t)}</td><td>{esc(sname(subjd[s])) if s in subjd else esc(s)}</td><td class="n">{n}</td><td class="n">{_pct(n, W["total"])}</td>'
                      + (f'<td class="n">{len(W["tpapers"][(s, t)])} / {len(W["papers"])}</td>' if many else '') + '</tr>')
        body.append(f'<h3>{w["subj_h"].format(lb=esc(lb))}</h3><p class="note">{w["subj_note"].format(pp=esc(_papers_te(len(W["papers"]), lb, lang=lang)), yrs=_yrs(W["papers"]), total=tot)}</p>'
                    f'<div class="gd-w"><table class="facts"><tr><th>{w["th_subj"]}</th>{head}<th class="n">{w["th_total"] if many else w["th_q"]}</th><th class="n">{w["th_pct"]}</th></tr>{rows}'
                    f'<tr><th scope="row">{w["all_subj"]}</th>{foot}<td class="n"><b>{W["total"]}</b></td><td class="n">100%</td></tr></table></div>'
                    f'<h3>{w["top_h"].format(lb=esc(lb))}</h3>'
                    f'<div class="gd-w"><table class="facts"><tr><th>{w["th_topic"]}</th><th>{w["th_subj"]}</th><th class="n">{w["th_q"]}</th><th class="n">{w["th_pct"]}</th>'
                    + (f'<th class="n">{w["th_np"]}</th>' if many else '') + f'</tr>{trows}</table></div>')
    body.append(f'<p class="note">{w["count_note"]}</p>')
    # links
    more = []
    if conf['id'] in PAGES and PAGES[conf['id']]['lang'] == lang: more.append((f'/{rel_of(conf, lang)}', PAGES[conf['id']]['h1']))
    more += [(f'/{B.exam_guides.rel_of(conf)}', f'{G["name"]} syllabus & exam pattern (English)'),
             (f'/{en_rel(conf)}', f'{conf["seo"]} PYQs with answers (English)'), (f'{conf["pb"]}mock-test.html', w['mock'].format(seo=conf['seo']))]
    more += [tuple(x[::-1]) for x in E.get('links', [])]
    others = [(c, x) for c, x in getattr(build, 'gmade', []) if c['id'] != conf['id'] and x['lang'] == lang]   # the other guides in the same language
    body.append(f'<h2 id="practise">{w["prac_h"].format(name=esc(name))}</h2>'
                f'<p>{w["prac_p"].format(price=price)}</p><ul>'
                + ''.join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for u, t in more)
                + ''.join(f'<li><a href="/{guide_rel(B, c, x["lang"])}">{esc(x["h1"])}</a></li>' for c, x in others) + '</ul>')
    # FAQ: the entry's own questions, then one answered from the counts per group (the English guide's auto_faq groups)
    faqs = [tuple(x) for x in E.get('faqs', [])]
    auto = G.get('auto_faq')
    for lb, en_lb, W in Ws:
        if auto is not None and en_lb not in auto: continue
        if W['total'] and W['rows']:
            s, n = W['rows'][0]
            tt = W['topics'][0] if W['topics'] else None
            faqs.append((w['faq_q'].format(name=name, lb=lb),
                         w['faq_a'].format(s=sname(s), pp=_papers_te(len(W['papers']), lb, True, lang, form=('gen' if lang in ('kn', 'hi') else None)), yrs=_yrs(W['papers']),
                                           total=f'{W["total"]:,}', n=n, pct=_pct(n, W['total']))
                         + (w['faq_t'].format(t=tt[0][1], c=tt[1]) if tt else '')))
    body.append(f'<h2 id="faq">{w["faq_h"]}</h2>'
                + ''.join(f'<details class="qa"{" open" if i < 3 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for i, (q, a) in enumerate(faqs))
                + '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lang, 'mainEntity': [
                    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}, ensure_ascii=False) + '</script>')
    srcs = ''.join(f'; <a href="{esc(u)}" rel="nofollow" lang="en">{esc(n)}</a>' for u, n in G.get('more_src', []))
    body.append('<p class="note">' + w['src'].format(src=src_a, more=srcs, site=esc(G['site']), board=esc(G['board']))
                + (f' {esc(E["src_note"])}' if E.get('src_note') else '') + '</p>')
    title, desc = E['title'], E['desc'].replace('{n}', str(npapers))
    crumbs = [('Home', SITE_URL + '/'), (conf['name'], SITE_URL + conf['pb']), (w['crumb'], can)]
    html = B.static_page(1 if conf.get('dir') else 2, title, desc, can, E['h1'], esc(E['lede']), ''.join(body), crumbs, conf, eyebrow=w['eyebrow'].format(upd=esc(upd)))
    html = html.replace('<html lang="en">', f'<html lang="{lang}">', 1)
    return rel, add_guide_alternates(B, conf, html), title

build.made, build.titles, build.gmade = [], {}, []


def llms_lines(B, lang='te'):
    """llms.txt lines of one language's pages (build.py writes one section per language)."""
    ln = WORDS[lang]['lang_name']
    return ([f'- [{build.titles.get(c["id"], e["h1"])}]({B.SITE_URL}/{rel_of(c, e["lang"])}): {c["seo"]} previous papers in {ln}: every paper, questions per subject, '
             f'the latest questions in the official {ln} text with the official answers, and an FAQ.' for c, e in build.made if e['lang'] == lang]
            + [f'- [{e["title"]}]({B.SITE_URL}/{guide_rel(B, c, e["lang"])}): {c["seo"]} syllabus and exam pattern in {ln}: pattern, syllabus, eligibility, selection and the source '
               f'notification, plus questions per subject and the most-asked topics counted from the official papers.' for c, e in build.gmade if e['lang'] == lang])
