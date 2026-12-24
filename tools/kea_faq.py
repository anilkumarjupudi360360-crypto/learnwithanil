"""/karnataka-fda-sda/faq.html: the questions students ask about the KEA FDA & SDA exam, answered in English and Kannada.

Anil, 6 Dec 2026: "what are general questions students ask chatgpt about karnataka FDA/SDA exam", then "pls add all these
answers into our site". Facts were checked on 6 December 2026 against KEA's own notices (in Kannada) on
cetonline.karnataka.gov.in/kea: the notifications ED/KEA/14-17/Recruitment/2026 of 29 October 2026 (RPC FDA-level notice read
in full; the Kalyana Karnataka FDA-level notice's Article 371(J) section), the corrigendum and the four addenda of 1 December 2026
(113 posts added; questions KEA's experts drop are left out of evaluation) and the last-date extensions of 24 and 30 November 2026
(final last date 4 December 2026). Topic counts come from KEA's six 2026 papers on this site. Re-check the "right now" answers when
KEA posts the admit card notice, and update ASOF.
"""
import json, re

REL = 'karnataka-fda-sda/faq.html'
ASOF = '6 December 2026'
ASOF_KN = '6 ಡಿಸೆಂಬರ್ 2026'
KEA = 'https://cetonline.karnataka.gov.in/kea/'
PB = '/karnataka-fda-sda/'


def _sections(total, npapers, nmocks, price):
    """[(heading_en, heading_kn, [(q_en, a_en_html, q_kn, a_kn_html), ...]), ...]"""
    kea = f'<a href="{KEA}" rel="nofollow">cetonline.karnataka.gov.in/kea</a>'
    pyq = f'<a href="{PB}pyqs.html">KEA FDA &amp; SDA previous papers</a>'
    pyq_kn = f'<a href="{PB}pyqs.html">ಕೆಇಎ ಎಫ್‌ಡಿಎ ಮತ್ತು ಎಸ್‌ಡಿಎ ಹಿಂದಿನ ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳು</a>'
    mock = f'<a href="{PB}mock-test.html">Vijaya FDA-SDA mock tests</a>'
    mock_kn = f'<a href="{PB}mock-test.html">ವಿಜಯ ಎಫ್‌ಡಿಎ-ಎಸ್‌ಡಿಎ ಅಣಕು ಪರೀಕ್ಷೆಗಳು</a>'
    notes = f'<a href="{PB}notes/">study material</a>'
    notes_kn = f'<a href="{PB}notes/">ಅಧ್ಯಯನ ಸಾಮಗ್ರಿ</a>'
    notif = '<a href="/kea-fda-sda-notification-2026.html">KEA FDA SDA notification 2026</a>'
    notif_kn = '<a href="/kea-fda-sda-notification-2026.html">ಕೆಇಎ ಎಫ್‌ಡಿಎ ಎಸ್‌ಡಿಎ ಅಧಿಸೂಚನೆ 2026</a>'
    tbl = ('<table class="ftab"><tr><th>{0}</th><th>FDA<br>11 Jan</th><th>SDA<br>25 Jan</th><th>SDA (KK)<br>22 Feb</th></tr>'
           '<tr><td>{1}</td><td>21</td><td>15</td><td>20</td></tr>'
           '<tr><td>{2}</td><td>14</td><td>15</td><td>21</td></tr>'
           '<tr><td>{3}</td><td>16</td><td>16</td><td>8</td></tr>'
           '<tr><td>{4}</td><td>8</td><td>16</td><td>15</td></tr>'
           '<tr><td>{5}</td><td>15</td><td>11</td><td>10</td></tr>'
           '<tr><td>{6}</td><td>10</td><td>17</td><td>13</td></tr>'
           '<tr><td>{7}</td><td>15</td><td>9</td><td>10</td></tr></table>')
    tbl_en = tbl.format('Paper-1 subject (KEA 2026)', 'History &amp; culture', 'General science', 'Geography &amp; environment',
                        'Constitution &amp; polity', 'Economy &amp; rural development', 'Current affairs', 'Mental ability')
    tbl_kn = tbl.format('ಪತ್ರಿಕೆ-1 ವಿಷಯ (ಕೆಇಎ 2026)', 'ಇತಿಹಾಸ ಮತ್ತು ಸಂಸ್ಕೃತಿ', 'ಸಾಮಾನ್ಯ ವಿಜ್ಞಾನ', 'ಭೂಗೋಳ ಮತ್ತು ಪರಿಸರ',
                        'ಸಂವಿಧಾನ ಮತ್ತು ರಾಜ್ಯಶಾಸ್ತ್ರ', 'ಅರ್ಥಶಾಸ್ತ್ರ ಮತ್ತು ಗ್ರಾಮೀಣಾಭಿವೃದ್ಧಿ', 'ಪ್ರಚಲಿತ ವಿದ್ಯಮಾನಗಳು', 'ಮಾನಸಿಕ ಸಾಮರ್ಥ್ಯ')

    return [
    ('Right now: admit card and the exam days', 'ಈಗ: ಪ್ರವೇಶ ಪತ್ರ ಮತ್ತು ಪರೀಕ್ಷೆಯ ದಿನಗಳು', [
      ('When will the KEA FDA/SDA hall ticket come out, and how do I download it?',
       f'<p>Not yet (as of {ASOF}). KEA will put a notice on {kea} and you download the admit card there with your application details. '
       'KEA does not send it by post. Last round, KEA released the SDA admit card on 20 January 2026 for the exam of 25 January, about five days '
       'before, so expect it in the first days of January 2027. Take two printouts.</p>',
       'ಕೆಇಎ ಎಫ್‌ಡಿಎ/ಎಸ್‌ಡಿಎ ಪ್ರವೇಶ ಪತ್ರ ಯಾವಾಗ ಬರುತ್ತದೆ? ಹೇಗೆ ಡೌನ್‌ಲೋಡ್ ಮಾಡುವುದು?',
       f'<p>ಇನ್ನೂ ಬಂದಿಲ್ಲ ({ASOF_KN}ರಂತೆ). ಕೆಇಎ ತನ್ನ ವೆಬ್‌ಸೈಟ್ {kea} ನಲ್ಲಿ ಪ್ರಕಟಣೆ ಹಾಕುತ್ತದೆ; ಅರ್ಜಿಯ ವಿವರಗಳನ್ನು ಬಳಸಿ ಅಲ್ಲಿಂದಲೇ ಪ್ರವೇಶ ಪತ್ರ '
       'ಡೌನ್‌ಲೋಡ್ ಮಾಡಬೇಕು. ಅಂಚೆ ಮೂಲಕ ಕಳುಹಿಸುವುದಿಲ್ಲ. ಕಳೆದ ಬಾರಿ 25 ಜನವರಿ 2026ರ ಎಸ್‌ಡಿಎ ಪರೀಕ್ಷೆಗೆ 20 ಜನವರಿಯಂದು, ಅಂದರೆ ಸುಮಾರು ಐದು ದಿನ ಮೊದಲು, '
       'ಪ್ರವೇಶ ಪತ್ರ ಬಿಡುಗಡೆಯಾಗಿತ್ತು. ಈ ಬಾರಿ ಜನವರಿ 2027ರ ಮೊದಲ ದಿನಗಳಲ್ಲಿ ನಿರೀಕ್ಷಿಸಿ. ಎರಡು ಪ್ರತಿ ಪ್ರಿಂಟ್ ತೆಗೆದಿಟ್ಟುಕೊಳ್ಳಿ.</p>'),
      ('What are the exact exam dates and timings? Can I write both FDA and SDA?',
       '<ul><li><b>Kannada language test:</b> Saturday 2 January 2027, 3 to 5 pm (moved from 8 January by KEA\'s notice of 11 December; only if you are not exempt).</li>'
       '<li><b>FDA-level papers:</b> Saturday 9 January (Kalyana Karnataka) and Sunday 10 January 2027 (rest of Karnataka).</li>'
       '<li><b>SDA-level papers:</b> Saturday 16 January (Kalyana Karnataka) and Sunday 17 January 2027 (rest of Karnataka).</li>'
       '<li>Each day: Paper-1 from 10.30 am to 12.30 pm, Paper-2 from 2.30 to 4.30 pm.</li></ul>'
       '<p>The days are different, so you can write every exam you applied for. A graduate who applied for both FDA-level and SDA-level posts '
       'writes both. In the end one candidate gets only one post, through KEA\'s online counselling across all four notifications.</p>',
       'ಪರೀಕ್ಷೆಯ ನಿಖರ ದಿನಾಂಕ ಮತ್ತು ಸಮಯ ಯಾವುದು? ಎಫ್‌ಡಿಎ ಮತ್ತು ಎಸ್‌ಡಿಎ ಎರಡನ್ನೂ ಬರೆಯಬಹುದೇ?',
       '<ul><li><b>ಕನ್ನಡ ಭಾಷಾ ಪರೀಕ್ಷೆ:</b> ಶನಿವಾರ 2 ಜನವರಿ 2027, ಮಧ್ಯಾಹ್ನ 3ರಿಂದ 5 (11 ಡಿಸೆಂಬರ್‌ನ KEA ಪ್ರಕಟಣೆಯಂತೆ 8 ಜನವರಿಯಿಂದ ಬದಲಾಗಿದೆ; ವಿನಾಯಿತಿ ಇಲ್ಲದವರಿಗೆ ಮಾತ್ರ).</li>'
       '<li><b>ಎಫ್‌ಡಿಎ ಮಟ್ಟದ ಪತ್ರಿಕೆಗಳು:</b> ಶನಿವಾರ 9 ಜನವರಿ (ಕಲ್ಯಾಣ ಕರ್ನಾಟಕ), ಭಾನುವಾರ 10 ಜನವರಿ 2027 (ಉಳಿಕೆ ಕರ್ನಾಟಕ).</li>'
       '<li><b>ಎಸ್‌ಡಿಎ ಮಟ್ಟದ ಪತ್ರಿಕೆಗಳು:</b> ಶನಿವಾರ 16 ಜನವರಿ (ಕಲ್ಯಾಣ ಕರ್ನಾಟಕ), ಭಾನುವಾರ 17 ಜನವರಿ 2027 (ಉಳಿಕೆ ಕರ್ನಾಟಕ).</li>'
       '<li>ಪ್ರತಿ ದಿನ: ಪತ್ರಿಕೆ-1 ಬೆಳಿಗ್ಗೆ 10.30ರಿಂದ 12.30, ಪತ್ರಿಕೆ-2 ಮಧ್ಯಾಹ್ನ 2.30ರಿಂದ 4.30.</li></ul>'
       '<p>ದಿನಗಳು ಬೇರೆ ಬೇರೆ ಇರುವುದರಿಂದ ನೀವು ಅರ್ಜಿ ಹಾಕಿದ ಎಲ್ಲ ಪರೀಕ್ಷೆಗಳನ್ನೂ ಬರೆಯಬಹುದು. ಎಫ್‌ಡಿಎ ಮತ್ತು ಎಸ್‌ಡಿಎ ಎರಡೂ ಮಟ್ಟಕ್ಕೆ ಅರ್ಜಿ ಹಾಕಿದ ಪದವೀಧರರು ಎರಡನ್ನೂ '
       'ಬರೆಯುತ್ತಾರೆ. ಕೊನೆಗೆ ನಾಲ್ಕೂ ಅಧಿಸೂಚನೆಗಳ ಆನ್‌ಲೈನ್ ಕೌನ್ಸೆಲಿಂಗ್ ಮೂಲಕ ಒಬ್ಬ ಅಭ್ಯರ್ಥಿಗೆ ಒಂದೇ ಹುದ್ದೆ ಸಿಗುತ್ತದೆ.</p>'),
      ('Can I still apply? What was the last date?',
       '<p>No, applications are closed. KEA first set 25 November 2026 (fee by 26 November), extended it on 24 November and again on '
       '30 November; the final last date to apply and pay was <b>4 December 2026</b>. Nothing else in the notifications changed. '
       'A submitted application cannot be edited.</p>',
       'ಈಗ ಅರ್ಜಿ ಸಲ್ಲಿಸಬಹುದೇ? ಕೊನೆಯ ದಿನಾಂಕ ಯಾವುದು?',
       '<p>ಇಲ್ಲ, ಅರ್ಜಿ ಸಲ್ಲಿಕೆ ಮುಗಿದಿದೆ. ಮೊದಲು 25 ನವೆಂಬರ್ 2026 (ಶುಲ್ಕ 26 ನವೆಂಬರ್) ಕೊನೆಯ ದಿನಾಂಕವಾಗಿತ್ತು; 24 ನವೆಂಬರ್ ಮತ್ತು 30 ನವೆಂಬರ್‌ನಂದು '
       'ಎರಡು ಬಾರಿ ವಿಸ್ತರಿಸಲಾಯಿತು. ಅರ್ಜಿ ಮತ್ತು ಶುಲ್ಕದ ಅಂತಿಮ ಕೊನೆಯ ದಿನಾಂಕ <b>4 ಡಿಸೆಂಬರ್ 2026</b>. ಅಧಿಸೂಚನೆಯ ಬೇರೆ ಯಾವುದೇ ಅಂಶ ಬದಲಾಗಿಲ್ಲ. '
       'ಸಲ್ಲಿಸಿದ ಅರ್ಜಿಯನ್ನು ತಿದ್ದುಪಡಿ ಮಾಡಲು ಅವಕಾಶವಿಲ್ಲ.</p>'),
      ('How many vacancies are there now?',
       '<p><b>5,544.</b> The four notifications of 29 October 2026 had 5,431 posts, and KEA added 113 more on 1 December 2026:</p>'
       '<ul><li>FDA level, rest of Karnataka (No. 14): 2,163 + 34 = 2,197</li>'
       '<li>FDA level, Kalyana Karnataka (No. 15): 563 + 21 = 584</li>'
       '<li>SDA level, rest of Karnataka (No. 16): 2,070 + 8 = 2,078</li>'
       '<li>SDA level, Kalyana Karnataka (No. 17): 635 + 50 = 685</li></ul>'
       '<p>KEA says the post-wise numbers are provisional and can change before the exam.</p>',
       'ಈಗ ಒಟ್ಟು ಎಷ್ಟು ಹುದ್ದೆಗಳಿವೆ?',
       '<p><b>5,544.</b> 29 ಅಕ್ಟೋಬರ್ 2026ರ ನಾಲ್ಕು ಅಧಿಸೂಚನೆಗಳಲ್ಲಿ 5,431 ಹುದ್ದೆಗಳಿದ್ದವು; 1 ಡಿಸೆಂಬರ್ 2026ರ ಸೇರ್ಪಡೆ ಅಧಿಸೂಚನೆಗಳ ಮೂಲಕ ಕೆಇಎ ಇನ್ನೂ 113 ಹುದ್ದೆ ಸೇರಿಸಿದೆ:</p>'
       '<ul><li>ಎಫ್‌ಡಿಎ ಮಟ್ಟ, ಉಳಿಕೆ ಕರ್ನಾಟಕ (ಸಂ. 14): 2,163 + 34 = 2,197</li>'
       '<li>ಎಫ್‌ಡಿಎ ಮಟ್ಟ, ಕಲ್ಯಾಣ ಕರ್ನಾಟಕ (ಸಂ. 15): 563 + 21 = 584</li>'
       '<li>ಎಸ್‌ಡಿಎ ಮಟ್ಟ, ಉಳಿಕೆ ಕರ್ನಾಟಕ (ಸಂ. 16): 2,070 + 8 = 2,078</li>'
       '<li>ಎಸ್‌ಡಿಎ ಮಟ್ಟ, ಕಲ್ಯಾಣ ಕರ್ನಾಟಕ (ಸಂ. 17): 635 + 50 = 685</li></ul>'
       '<p>ಹುದ್ದೆವಾರು ಸಂಖ್ಯೆಗಳು ತಾತ್ಕಾಲಿಕ, ಪರೀಕ್ಷೆಗೆ ಮೊದಲು ಬದಲಾಗಬಹುದು ಎಂದು ಕೆಇಎ ಹೇಳಿದೆ.</p>'),
      ('Is the FDA/SDA exam conducted by KPSC or KEA?',
       '<p>By <b>KEA</b>, the Karnataka Examinations Authority. Many students still call it "KPSC FDA SDA" because KPSC used to hold it, '
       'but these Group-C posts (and the previous round, held in January–February 2026) are filled by KEA.</p>',
       'ಎಫ್‌ಡಿಎ/ಎಸ್‌ಡಿಎ ಪರೀಕ್ಷೆ ನಡೆಸುವುದು ಕೆಪಿಎಸ್‌ಸಿಯೇ ಅಥವಾ ಕೆಇಎಯೇ?',
       '<p><b>ಕರ್ನಾಟಕ ಪರೀಕ್ಷಾ ಪ್ರಾಧಿಕಾರ (ಕೆಇಎ)</b>. ಹಿಂದೆ ಕೆಪಿಎಸ್‌ಸಿ ನಡೆಸುತ್ತಿದ್ದರಿಂದ ಅನೇಕರು ಇನ್ನೂ "ಕೆಪಿಎಸ್‌ಸಿ ಎಫ್‌ಡಿಎ ಎಸ್‌ಡಿಎ" ಎನ್ನುತ್ತಾರೆ. '
       'ಆದರೆ ಈ ಗ್ರೂಪ್-ಸಿ ಹುದ್ದೆಗಳನ್ನು (ಜನವರಿ–ಫೆಬ್ರವರಿ 2026ರ ಹಿಂದಿನ ಸುತ್ತನ್ನೂ) ಕೆಇಎ ಭರ್ತಿ ಮಾಡುತ್ತಿದೆ.</p>'),
      ('Do I have to take the Kannada language test? Am I exempt if I studied Kannada in SSLC?',
       '<p>You are <b>exempt</b> if you passed SSLC or a higher exam with Kannada as first or second language or as an optional subject, or '
       'studied in Kannada medium, or already passed the compulsory Kannada test held by KPSC or another recruiting authority.</p>'
       '<p>Everyone else takes it: 150 marks, SSLC first-language Kannada standard, at least 50 marks to pass. The marks do not count for your rank, '
       'but if you are absent or score below 50 you cannot be selected.</p>',
       'ಕನ್ನಡ ಭಾಷಾ ಪರೀಕ್ಷೆ ಬರೆಯಲೇಬೇಕೇ? ಎಸ್‌ಎಸ್‌ಎಲ್‌ಸಿಯಲ್ಲಿ ಕನ್ನಡ ಓದಿದ್ದರೆ ವಿನಾಯಿತಿ ಇದೆಯೇ?',
       '<p>ಎಸ್‌ಎಸ್‌ಎಲ್‌ಸಿ ಅಥವಾ ಅದಕ್ಕಿಂತ ಮೇಲಿನ ಪರೀಕ್ಷೆಯಲ್ಲಿ ಕನ್ನಡವನ್ನು ಪ್ರಥಮ ಅಥವಾ ದ್ವಿತೀಯ ಭಾಷೆಯಾಗಿ ಅಥವಾ ಐಚ್ಛಿಕ ವಿಷಯವಾಗಿ ಓದಿ ಉತ್ತೀರ್ಣರಾಗಿದ್ದರೆ, '
       'ಕನ್ನಡ ಮಾಧ್ಯಮದಲ್ಲಿ ಓದಿದ್ದರೆ, ಅಥವಾ ಕೆಪಿಎಸ್‌ಸಿ/ಬೇರೆ ನೇಮಕಾತಿ ಪ್ರಾಧಿಕಾರ ಹಿಂದೆ ನಡೆಸಿದ ಕಡ್ಡಾಯ ಕನ್ನಡ ಪರೀಕ್ಷೆಯಲ್ಲಿ ಉತ್ತೀರ್ಣರಾಗಿದ್ದರೆ <b>ವಿನಾಯಿತಿ</b> ಇದೆ.</p>'
       '<p>ಉಳಿದವರು ಬರೆಯಬೇಕು: 150 ಅಂಕ, ಎಸ್‌ಎಸ್‌ಎಲ್‌ಸಿ ಪ್ರಥಮ ಭಾಷೆ ಕನ್ನಡದ ಮಟ್ಟ, ಕನಿಷ್ಠ 50 ಅಂಕ ಬೇಕು. ಈ ಅಂಕಗಳನ್ನು ರ‍್ಯಾಂಕ್‌ಗೆ ಪರಿಗಣಿಸುವುದಿಲ್ಲ; ಆದರೆ '
       'ಗೈರುಹಾಜರಾದರೆ ಅಥವಾ 50ಕ್ಕಿಂತ ಕಡಿಮೆ ಬಂದರೆ ಆಯ್ಕೆಗೆ ಅರ್ಹರಾಗುವುದಿಲ್ಲ.</p>'),
      ('How does negative marking work? What is the 5th circle rule?',
       '<p>Every question has four options. A <b>wrong answer costs a quarter mark</b> (0.25).</p>'
       '<p>On the OMR sheet every question also has a <b>fifth circle</b>. If you do not want to answer a question, shade circle 5. '
       'A question left fully blank (no circle shaded) also loses 0.25. KEA gives five extra minutes at the end for shading the fifth circles.</p>'
       '<p>So never leave a row empty: answer it or shade circle 5. Example: 70 right, 20 wrong and 10 with circle 5 = 70 − 5 = <b>65 marks</b>.</p>',
       'ಋಣಾತ್ಮಕ ಅಂಕ ಹೇಗೆ? 5ನೇ ವೃತ್ತದ ನಿಯಮ ಏನು?',
       '<p>ಪ್ರತಿ ಪ್ರಶ್ನೆಗೆ ನಾಲ್ಕು ಆಯ್ಕೆಗಳು. <b>ತಪ್ಪು ಉತ್ತರಕ್ಕೆ ಕಾಲು ಅಂಕ</b> (0.25) ಕಡಿತ.</p>'
       '<p>ಒಎಂಆರ್ ಹಾಳೆಯಲ್ಲಿ ಪ್ರತಿ ಪ್ರಶ್ನೆಗೆ <b>5ನೇ ವೃತ್ತ</b> ಕೂಡ ಇರುತ್ತದೆ. ಉತ್ತರಿಸಲು ಇಷ್ಟವಿಲ್ಲದಿದ್ದರೆ 5ನೇ ವೃತ್ತವನ್ನು ಶೇಡ್ ಮಾಡಿ. ಯಾವ ವೃತ್ತವನ್ನೂ ಶೇಡ್ ಮಾಡದೆ '
       'ಖಾಲಿ ಬಿಟ್ಟರೂ 0.25 ಅಂಕ ಕಡಿತವಾಗುತ್ತದೆ. 5ನೇ ವೃತ್ತ ಶೇಡ್ ಮಾಡಲು ಕೊನೆಯಲ್ಲಿ ಐದು ನಿಮಿಷ ಹೆಚ್ಚುವರಿ ಸಮಯ ಕೊಡಲಾಗುತ್ತದೆ.</p>'
       '<p>ಆದ್ದರಿಂದ ಯಾವ ಸಾಲನ್ನೂ ಖಾಲಿ ಬಿಡಬೇಡಿ: ಉತ್ತರಿಸಿ, ಇಲ್ಲವೇ 5ನೇ ವೃತ್ತ ಶೇಡ್ ಮಾಡಿ. ಉದಾಹರಣೆ: 70 ಸರಿ, 20 ತಪ್ಪು, 10 ಪ್ರಶ್ನೆಗಳಿಗೆ 5ನೇ ವೃತ್ತ = 70 − 5 = <b>65 ಅಂಕ</b>.</p>'),
      ('What should I carry to the exam hall?',
       '<p>The downloaded admit card and <b>one original photo ID</b>: PAN card, driving licence, Aadhaar, passport, voter ID or a government '
       'employee ID. Without them you are not allowed in.</p>',
       'ಪರೀಕ್ಷಾ ಕೇಂದ್ರಕ್ಕೆ ಏನು ತೆಗೆದುಕೊಂಡು ಹೋಗಬೇಕು?',
       '<p>ಡೌನ್‌ಲೋಡ್ ಮಾಡಿದ ಪ್ರವೇಶ ಪತ್ರ ಮತ್ತು <b>ಒಂದು ಮೂಲ ಗುರುತಿನ ಚೀಟಿ</b>: ಪ್ಯಾನ್ ಕಾರ್ಡ್, ಚಾಲನಾ ಪರವಾನಗಿ, ಆಧಾರ್, ಪಾಸ್‌ಪೋರ್ಟ್, ಮತದಾರರ ಗುರುತಿನ ಚೀಟಿ '
       'ಅಥವಾ ಸರ್ಕಾರಿ ನೌಕರರ ಗುರುತಿನ ಚೀಟಿ. ಇವಿಲ್ಲದೆ ಒಳಗೆ ಬಿಡುವುದಿಲ್ಲ.</p>'),
      ('Can I change my exam centre?',
       '<p>No. KEA\'s notification says the exam centre will not be changed for any reason. Your centre will be printed on the admit card.</p>',
       'ಪರೀಕ್ಷಾ ಕೇಂದ್ರ ಬದಲಾಯಿಸಬಹುದೇ?',
       '<p>ಇಲ್ಲ. ಯಾವುದೇ ಕಾರಣಕ್ಕೂ ಪರೀಕ್ಷಾ ಕೇಂದ್ರ ಬದಲಾಯಿಸುವುದಿಲ್ಲ ಎಂದು ಕೆಇಎ ಅಧಿಸೂಚನೆ ಹೇಳುತ್ತದೆ. ನಿಮ್ಮ ಕೇಂದ್ರ ಪ್ರವೇಶ ಪತ್ರದಲ್ಲಿ ಇರುತ್ತದೆ.</p>'),
      ('How should I prepare in the last 30 days?',
       '<ul><li><b>Days 1–10:</b> write KEA\'s own 2026 papers (FDA, SDA and Kalyana Karnataka SDA, both papers each) with the 2-hour timer. '
       'Note your weak subjects.</li>'
       '<li><b>Days 11–25:</b> one full mock (Paper-1 + Paper-2) every two days. On the other days revise one weak subject, General Kannada '
       'grammar, and current affairs of the last 12 months.</li>'
       '<li><b>Days 26–30:</b> no new topics. Revise your notes and your mistakes, and practise the OMR rule (answer or shade circle 5).</li>'
       '<li>Write the mocks at the real times, 10.30 am and 2.30 pm, so your mind is fresh at those hours on exam day.</li></ul>',
       'ಕೊನೆಯ 30 ದಿನಗಳಲ್ಲಿ ಹೇಗೆ ತಯಾರಿ ಮಾಡಬೇಕು?',
       '<ul><li><b>1–10ನೇ ದಿನ:</b> ಕೆಇಎಯ 2026ರ ಪತ್ರಿಕೆಗಳನ್ನು (ಎಫ್‌ಡಿಎ, ಎಸ್‌ಡಿಎ, ಕಲ್ಯಾಣ ಕರ್ನಾಟಕ ಎಸ್‌ಡಿಎ — ಪ್ರತಿಯೊಂದರ ಎರಡೂ ಪತ್ರಿಕೆ) 2 ಗಂಟೆಯ ಟೈಮರ್‌ನೊಂದಿಗೆ '
       'ಬರೆಯಿರಿ. ದುರ್ಬಲ ವಿಷಯಗಳನ್ನು ಗುರುತಿಸಿ.</li>'
       '<li><b>11–25ನೇ ದಿನ:</b> ಎರಡು ದಿನಕ್ಕೊಮ್ಮೆ ಒಂದು ಪೂರ್ಣ ಅಣಕು ಪರೀಕ್ಷೆ (ಪತ್ರಿಕೆ-1 + ಪತ್ರಿಕೆ-2). ಉಳಿದ ದಿನ ಒಂದು ದುರ್ಬಲ ವಿಷಯ, ಸಾಮಾನ್ಯ ಕನ್ನಡ ವ್ಯಾಕರಣ, '
       'ಕಳೆದ 12 ತಿಂಗಳ ಪ್ರಚಲಿತ ವಿದ್ಯಮಾನಗಳ ಪುನರಾವರ್ತನೆ.</li>'
       '<li><b>26–30ನೇ ದಿನ:</b> ಹೊಸ ವಿಷಯ ಬೇಡ. ನೋಟ್ಸ್ ಮತ್ತು ತಪ್ಪುಗಳ ಪುನರಾವರ್ತನೆ; ಒಎಂಆರ್ ನಿಯಮದ (ಉತ್ತರಿಸಿ ಅಥವಾ 5ನೇ ವೃತ್ತ ಶೇಡ್ ಮಾಡಿ) ಅಭ್ಯಾಸ.</li>'
       '<li>ಅಣಕು ಪರೀಕ್ಷೆಗಳನ್ನು ನಿಜವಾದ ಸಮಯಕ್ಕೇ (ಬೆಳಿಗ್ಗೆ 10.30, ಮಧ್ಯಾಹ್ನ 2.30) ಬರೆಯಿರಿ; ಪರೀಕ್ಷೆಯ ದಿನ ಆ ಹೊತ್ತಿಗೆ ಮನಸ್ಸು ಚುರುಕಾಗಿರುತ್ತದೆ.</li></ul>'),
    ]),
    ('Exam pattern and syllabus', 'ಪರೀಕ್ಷಾ ವಿಧಾನ ಮತ್ತು ಪಠ್ಯಕ್ರಮ', [
      ('What is in Paper-1 and Paper-2? How many questions, marks and hours?',
       '<ul><li><b>Paper-1 General Knowledge:</b> 100 questions, 100 marks, 2 hours. Current events, general science, geography, Indian and '
       'Karnataka history, Indian Constitution and public administration, Karnataka economy, rural development and Panchayat Raj, land reforms '
       'and social change in Karnataka, IT in governance, environment, mental ability.</li>'
       '<li><b>Paper-2:</b> General Kannada, General English and Computer Knowledge, 100 questions, 100 marks, 2 hours. In all three 2026 papers '
       'the split was 35 Kannada, 35 English and 30 Computer.</li></ul>'
       '<p>Total 200 marks, objective OMR. No interview.</p>',
       'ಪತ್ರಿಕೆ-1 ಮತ್ತು ಪತ್ರಿಕೆ-2ರಲ್ಲಿ ಏನಿದೆ? ಎಷ್ಟು ಪ್ರಶ್ನೆ, ಅಂಕ, ಸಮಯ?',
       '<ul><li><b>ಪತ್ರಿಕೆ-1 ಸಾಮಾನ್ಯ ಜ್ಞಾನ:</b> 100 ಪ್ರಶ್ನೆ, 100 ಅಂಕ, 2 ಗಂಟೆ. ಪ್ರಚಲಿತ ಘಟನೆಗಳು, ಸಾಮಾನ್ಯ ವಿಜ್ಞಾನ, ಭೂಗೋಳ, ಭಾರತ ಮತ್ತು ಕರ್ನಾಟಕದ ಇತಿಹಾಸ, '
       'ಭಾರತದ ಸಂವಿಧಾನ ಮತ್ತು ಸಾರ್ವಜನಿಕ ಆಡಳಿತ, ಕರ್ನಾಟಕದ ಅರ್ಥವ್ಯವಸ್ಥೆ, ಗ್ರಾಮೀಣಾಭಿವೃದ್ಧಿ ಮತ್ತು ಪಂಚಾಯತ್ ರಾಜ್, ಕರ್ನಾಟಕದ ಭೂ ಸುಧಾರಣೆ ಮತ್ತು ಸಾಮಾಜಿಕ ಬದಲಾವಣೆ, '
       'ಆಡಳಿತದಲ್ಲಿ ಮಾಹಿತಿ ತಂತ್ರಜ್ಞಾನ, ಪರಿಸರ, ಮಾನಸಿಕ ಸಾಮರ್ಥ್ಯ.</li>'
       '<li><b>ಪತ್ರಿಕೆ-2:</b> ಸಾಮಾನ್ಯ ಕನ್ನಡ, ಸಾಮಾನ್ಯ ಇಂಗ್ಲಿಷ್, ಕಂಪ್ಯೂಟರ್ ಜ್ಞಾನ; 100 ಪ್ರಶ್ನೆ, 100 ಅಂಕ, 2 ಗಂಟೆ. 2026ರ ಮೂರೂ ಪತ್ರಿಕೆಗಳಲ್ಲಿ ಕನ್ನಡ 35, '
       'ಇಂಗ್ಲಿಷ್ 35, ಕಂಪ್ಯೂಟರ್ 30 ಪ್ರಶ್ನೆಗಳಿದ್ದವು.</li></ul>'
       '<p>ಒಟ್ಟು 200 ಅಂಕ, ಬಹು ಆಯ್ಕೆ ಒಎಂಆರ್. ಸಂದರ್ಶನ ಇಲ್ಲ.</p>'),
      ('Are the FDA and SDA papers the same?',
       '<p>Same pattern, syllabus and marking, but <b>separate question papers on separate days</b>. The FDA level (for graduates) and the '
       'SDA level (for II PUC holders) each get their own papers, and so do Kalyana Karnataka and the rest of Karnataka. Compare KEA\'s 2026 '
       f'FDA and SDA papers yourself on our {pyq} page.</p>',
       'ಎಫ್‌ಡಿಎ ಮತ್ತು ಎಸ್‌ಡಿಎ ಪ್ರಶ್ನೆಪತ್ರಿಕೆ ಒಂದೇನಾ?',
       '<p>ವಿಧಾನ, ಪಠ್ಯಕ್ರಮ, ಅಂಕ ನೀಡಿಕೆ ಒಂದೇ; ಆದರೆ <b>ಬೇರೆ ಬೇರೆ ದಿನ, ಬೇರೆ ಬೇರೆ ಪ್ರಶ್ನೆಪತ್ರಿಕೆ</b>. ಎಫ್‌ಡಿಎ ಮಟ್ಟಕ್ಕೆ (ಪದವೀಧರರು) ಮತ್ತು ಎಸ್‌ಡಿಎ ಮಟ್ಟಕ್ಕೆ '
       '(ದ್ವಿತೀಯ ಪಿಯುಸಿ) ಪ್ರತ್ಯೇಕ ಪತ್ರಿಕೆಗಳು; ಕಲ್ಯಾಣ ಕರ್ನಾಟಕ ಮತ್ತು ಉಳಿಕೆ ಕರ್ನಾಟಕಕ್ಕೂ ಪ್ರತ್ಯೇಕ. 2026ರ ಎಫ್‌ಡಿಎ ಮತ್ತು ಎಸ್‌ಡಿಎ ಪತ್ರಿಕೆಗಳನ್ನು ನಮ್ಮ '
       f'{pyq_kn} ಪುಟದಲ್ಲಿ ನೀವೇ ಹೋಲಿಸಿ ನೋಡಿ.</p>'),
      ('Is the question paper in Kannada or English? Can I choose the medium?',
       '<p>You do not choose. Paper-1 and the Computer Knowledge part of Paper-2 are printed in <b>both Kannada and English</b> in the same '
       'booklet. General Kannada is only in Kannada and General English only in English. This is how KEA printed all its 2026 papers.</p>',
       'ಪ್ರಶ್ನೆಪತ್ರಿಕೆ ಕನ್ನಡದಲ್ಲೋ ಇಂಗ್ಲಿಷ್‌ನಲ್ಲೋ? ಮಾಧ್ಯಮ ಆಯ್ಕೆ ಮಾಡಬಹುದೇ?',
       '<p>ಆಯ್ಕೆ ಮಾಡುವ ಅಗತ್ಯವಿಲ್ಲ. ಪತ್ರಿಕೆ-1 ಮತ್ತು ಪತ್ರಿಕೆ-2ರ ಕಂಪ್ಯೂಟರ್ ಜ್ಞಾನ ಭಾಗ ಒಂದೇ ಪುಸ್ತಿಕೆಯಲ್ಲಿ <b>ಕನ್ನಡ ಮತ್ತು ಇಂಗ್ಲಿಷ್ ಎರಡರಲ್ಲೂ</b> ಇರುತ್ತದೆ. '
       'ಸಾಮಾನ್ಯ ಕನ್ನಡ ಕನ್ನಡದಲ್ಲಿ ಮಾತ್ರ, ಸಾಮಾನ್ಯ ಇಂಗ್ಲಿಷ್ ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ ಮಾತ್ರ. ಕೆಇಎಯ 2026ರ ಎಲ್ಲ ಪತ್ರಿಕೆಗಳೂ ಹೀಗೆಯೇ ಇದ್ದವು.</p>'),
      ('What is the minimum qualifying mark?',
       '<p>At least <b>35% in the competitive exam</b> (70 of 200). Below that you are not on the merit list, whatever your category. '
       'Those who must take the Kannada language test also need 50 of 150 there. Qualifying is not selection: posts are given by rank, '
       'category and the options you choose in counselling.</p>',
       'ಕನಿಷ್ಠ ಅರ್ಹತಾ ಅಂಕ ಎಷ್ಟು?',
       '<p><b>ಸ್ಪರ್ಧಾತ್ಮಕ ಪರೀಕ್ಷೆಯಲ್ಲಿ ಕನಿಷ್ಠ ಶೇ 35</b> (200ರಲ್ಲಿ 70). ಅದಕ್ಕಿಂತ ಕಡಿಮೆ ಬಂದರೆ ಯಾವುದೇ ಪ್ರವರ್ಗವಾದರೂ ಮೆರಿಟ್ ಪಟ್ಟಿಗೆ ಸೇರುವುದಿಲ್ಲ. '
       'ಕನ್ನಡ ಭಾಷಾ ಪರೀಕ್ಷೆ ಬರೆಯಬೇಕಾದವರಿಗೆ ಅಲ್ಲಿ 150ರಲ್ಲಿ 50 ಕೂಡ ಬೇಕು. ಅರ್ಹತೆ ಎಂದರೆ ಆಯ್ಕೆ ಅಲ್ಲ: ರ‍್ಯಾಂಕ್, ಪ್ರವರ್ಗ ಮತ್ತು ಕೌನ್ಸೆಲಿಂಗ್‌ನಲ್ಲಿ ನೀವು '
       'ಕೊಡುವ ಆದ್ಯತೆಗಳ ಮೇಲೆ ಹುದ್ದೆ ಸಿಗುತ್ತದೆ.</p>'),
      ('How many questions come from Karnataka GK, current affairs and computer knowledge?',
       '<p>This is how KEA\'s three 2026 Paper-1s split, by subject (questions KEA deleted are left out):</p>' + tbl_en +
       '<p>Questions directly on Karnataka (its history, geography, economy and co-operation, Panchayat Raj, rural schemes and Karnataka news) '
       'came to about 14 to 27 per paper. Paper-2 was 35 General Kannada, 35 General English and 30 Computer Knowledge every time.</p>',
       'ಕರ್ನಾಟಕ ಸಾಮಾನ್ಯ ಜ್ಞಾನ, ಪ್ರಚಲಿತ ವಿದ್ಯಮಾನ, ಕಂಪ್ಯೂಟರ್‌ನಿಂದ ಎಷ್ಟು ಪ್ರಶ್ನೆ ಬರುತ್ತವೆ?',
       '<p>ಕೆಇಎಯ 2026ರ ಮೂರು ಪತ್ರಿಕೆ-1ರಲ್ಲಿ ವಿಷಯವಾರು ಪ್ರಶ್ನೆಗಳು (ಕೆಇಎ ಕೈಬಿಟ್ಟ ಪ್ರಶ್ನೆಗಳನ್ನು ಬಿಟ್ಟು):</p>' + tbl_kn +
       '<p>ನೇರವಾಗಿ ಕರ್ನಾಟಕದ ಬಗ್ಗೆ (ಇತಿಹಾಸ, ಭೂಗೋಳ, ಅರ್ಥವ್ಯವಸ್ಥೆ ಮತ್ತು ಸಹಕಾರ, ಪಂಚಾಯತ್ ರಾಜ್, ಗ್ರಾಮೀಣ ಯೋಜನೆಗಳು, ಕರ್ನಾಟಕದ ಸುದ್ದಿ) ಪ್ರತಿ ಪತ್ರಿಕೆಯಲ್ಲಿ '
       'ಸುಮಾರು 14ರಿಂದ 27 ಪ್ರಶ್ನೆಗಳಿದ್ದವು. ಪತ್ರಿಕೆ-2ರಲ್ಲಿ ಪ್ರತಿ ಬಾರಿಯೂ ಕನ್ನಡ 35, ಇಂಗ್ಲಿಷ್ 35, ಕಂಪ್ಯೂಟರ್ 30.</p>'),
    ]),
    ('Who can apply', 'ಯಾರು ಅರ್ಜಿ ಸಲ್ಲಿಸಬಹುದು', [
      ('FDA needs a degree and SDA needs PUC. Could final-year students apply?',
       '<p>Only if they already had the degree (or II PUC) on the last date for applications. KEA\'s notification says the qualification must be '
       'in hand on that date, and candidates waiting for results are not eligible. A graduate can apply for both the FDA and SDA levels. '
       'For this round the last date was 4 December 2026.</p>',
       'ಎಫ್‌ಡಿಎಗೆ ಪದವಿ, ಎಸ್‌ಡಿಎಗೆ ಪಿಯುಸಿ. ಅಂತಿಮ ವರ್ಷದ ವಿದ್ಯಾರ್ಥಿಗಳು ಅರ್ಜಿ ಹಾಕಬಹುದೇ?',
       '<p>ಅರ್ಜಿ ಸಲ್ಲಿಸುವ ಕೊನೆಯ ದಿನಾಂಕದಂದು ಪದವಿ (ಅಥವಾ ದ್ವಿತೀಯ ಪಿಯುಸಿ) ಪಾಸಾಗಿದ್ದರೆ ಮಾತ್ರ. ಆ ದಿನಾಂಕಕ್ಕೆ ವಿದ್ಯಾರ್ಹತೆ ಹೊಂದಿರಬೇಕು, ಫಲಿತಾಂಶಕ್ಕಾಗಿ ಕಾಯುತ್ತಿರುವವರು '
       'ಅರ್ಹರಲ್ಲ ಎಂದು ಕೆಇಎ ಅಧಿಸೂಚನೆ ಹೇಳುತ್ತದೆ. ಪದವೀಧರರು ಎಫ್‌ಡಿಎ ಮತ್ತು ಎಸ್‌ಡಿಎ ಎರಡೂ ಮಟ್ಟಕ್ಕೆ ಅರ್ಜಿ ಹಾಕಬಹುದು. ಈ ಸುತ್ತಿನ ಕೊನೆಯ ದಿನಾಂಕ 4 ಡಿಸೆಂಬರ್ 2026.</p>'),
      ('What is the age limit for my category?',
       '<p>On the last date fixed for applications: at least 18, and at most <b>40</b> for General Merit, <b>43</b> for Categories 2A, 2B, 3A and 3B, '
       'and <b>45</b> for SC, ST and Category-1. These limits already include the one-time five-year relaxation of the Government order of '
       '29 January 2026.</p><p>Further relaxation: Karnataka government employees by their years of service (up to 10 years), ex-servicemen by '
       'their service plus 3 years, persons with disabilities and widows by 10 years.</p>',
       'ನನ್ನ ಪ್ರವರ್ಗಕ್ಕೆ ವಯೋಮಿತಿ ಎಷ್ಟು?',
       '<p>ಅರ್ಜಿ ಸಲ್ಲಿಸಲು ನಿಗದಿಪಡಿಸಿದ ಕೊನೆಯ ದಿನಾಂಕದಂದು ಕನಿಷ್ಠ 18 ವರ್ಷ; ಗರಿಷ್ಠ ಸಾಮಾನ್ಯ ಅರ್ಹತೆಗೆ <b>40</b>, ಪ್ರವರ್ಗ 2ಎ, 2ಬಿ, 3ಎ, 3ಬಿಗೆ <b>43</b>, '
       'ಪರಿಶಿಷ್ಟ ಜಾತಿ, ಪರಿಶಿಷ್ಟ ಪಂಗಡ ಮತ್ತು ಪ್ರವರ್ಗ-1ಕ್ಕೆ <b>45</b>. 29 ಜನವರಿ 2026ರ ಸರ್ಕಾರಿ ಆದೇಶದ ಒಂದು ಬಾರಿಯ ಐದು ವರ್ಷಗಳ ಸಡಿಲಿಕೆ ಇದರಲ್ಲೇ ಸೇರಿದೆ.</p>'
       '<p>ಹೆಚ್ಚುವರಿ ಸಡಿಲಿಕೆ: ಕರ್ನಾಟಕ ಸರ್ಕಾರಿ ನೌಕರರಿಗೆ ಸೇವಾ ವರ್ಷಗಳಷ್ಟು (ಗರಿಷ್ಠ 10 ವರ್ಷ), ಮಾಜಿ ಸೈನಿಕರಿಗೆ ಸೇವಾವಧಿ + 3 ವರ್ಷ, ವಿಶೇಷ ಚೇತನರು ಮತ್ತು '
       'ವಿಧವೆಯರಿಗೆ 10 ವರ್ಷ.</p>'),
      ('Who counts as Kalyana Karnataka (371J)? Which certificate do I need? Can I apply for both regular and KK posts?',
       '<p>Kalyana Karnataka is the Bidar, Kalaburagi, Yadgir, Raichur, Koppal, Ballari and Vijayanagara districts. Notifications 15 (FDA level) and '
       '17 (SDA level) fill that region\'s local-cadre posts under Article 371(J).</p>'
       '<p>To claim the local-person reservation you need the <b>eligibility certificate in Annexure-A, with an RD number</b>, from the Assistant '
       'Commissioner of your revenue sub-division, and its original at document verification. Without it the claim is cancelled.</p>'
       '<p>Kalyana Karnataka candidates can also apply for the rest-of-Karnataka (RPC) notifications. The KK and RPC papers are on different days, '
       'so you can write both; you still get only one post in the end.</p>',
       'ಕಲ್ಯಾಣ ಕರ್ನಾಟಕ (371ಜೆ) ಅಭ್ಯರ್ಥಿ ಯಾರು? ಯಾವ ಪ್ರಮಾಣಪತ್ರ ಬೇಕು? ಸಾಮಾನ್ಯ ಮತ್ತು ಕೆಕೆ ಎರಡೂ ಹುದ್ದೆಗಳಿಗೆ ಅರ್ಜಿ ಹಾಕಬಹುದೇ?',
       '<p>ಬೀದರ್, ಕಲಬುರಗಿ, ಯಾದಗಿರಿ, ರಾಯಚೂರು, ಕೊಪ್ಪಳ, ಬಳ್ಳಾರಿ ಮತ್ತು ವಿಜಯನಗರ ಜಿಲ್ಲೆಗಳು ಕಲ್ಯಾಣ ಕರ್ನಾಟಕ. ಅಧಿಸೂಚನೆ 15 (ಎಫ್‌ಡಿಎ ಮಟ್ಟ) ಮತ್ತು 17 '
       '(ಎಸ್‌ಡಿಎ ಮಟ್ಟ) ಅನುಚ್ಛೇದ 371(ಜೆ) ಅಡಿ ಈ ಪ್ರದೇಶದ ಸ್ಥಳೀಯ ವೃಂದದ ಹುದ್ದೆಗಳನ್ನು ತುಂಬುತ್ತವೆ.</p>'
       '<p>ಸ್ಥಳೀಯ ವ್ಯಕ್ತಿ ಮೀಸಲಾತಿಗೆ ನಿಮ್ಮ ಕಂದಾಯ ಉಪ ವಿಭಾಗದ ಸಹಾಯಕ ಆಯುಕ್ತರಿಂದ ಪಡೆದ <b>ಅನುಬಂಧ-ಎ ನಮೂನೆಯ, ಆರ್‌ಡಿ ಸಂಖ್ಯೆ ಇರುವ ಅರ್ಹತಾ ಪ್ರಮಾಣಪತ್ರ</b> ಬೇಕು; '
       'ದಾಖಲಾತಿ ಪರಿಶೀಲನೆಯಲ್ಲಿ ಮೂಲ ಪ್ರತಿ ತೋರಿಸಬೇಕು. ಇಲ್ಲದಿದ್ದರೆ ಮೀಸಲಾತಿ ರದ್ದಾಗುತ್ತದೆ.</p>'
       '<p>ಕಲ್ಯಾಣ ಕರ್ನಾಟಕದ ಅಭ್ಯರ್ಥಿಗಳು ಉಳಿಕೆ ಕರ್ನಾಟಕದ (ಆರ್‌ಪಿಸಿ) ಅಧಿಸೂಚನೆಗಳಿಗೂ ಅರ್ಜಿ ಹಾಕಬಹುದು. ಕೆಕೆ ಮತ್ತು ಆರ್‌ಪಿಸಿ ಪತ್ರಿಕೆಗಳು ಬೇರೆ ದಿನಗಳಲ್ಲಿರುವುದರಿಂದ '
       'ಎರಡನ್ನೂ ಬರೆಯಬಹುದು; ಕೊನೆಗೆ ಸಿಗುವುದು ಒಂದೇ ಹುದ್ದೆ.</p>'),
      ('Can someone from outside Karnataka apply?',
       '<p>Yes. The notification asks for Indian citizenship, not Karnataka domicile. But the caste, rural, Kannada-medium and 371(J) reservations '
       'need Karnataka certificates, so candidates from other states compete in General Merit. You must also pass the Kannada language test '
       '(SSLC first-language standard) unless you are exempt, and the office work is in Kannada.</p>',
       'ಕರ್ನಾಟಕದ ಹೊರಗಿನವರು ಅರ್ಜಿ ಹಾಕಬಹುದೇ?',
       '<p>ಹೌದು. ಅಧಿಸೂಚನೆ ಭಾರತೀಯ ಪೌರತ್ವ ಕೇಳುತ್ತದೆ, ಕರ್ನಾಟಕದ ವಾಸಸ್ಥಳವನ್ನಲ್ಲ. ಆದರೆ ಜಾತಿ, ಗ್ರಾಮೀಣ, ಕನ್ನಡ ಮಾಧ್ಯಮ ಮತ್ತು 371(ಜೆ) ಮೀಸಲಾತಿಗಳಿಗೆ ಕರ್ನಾಟಕದ '
       'ಪ್ರಮಾಣಪತ್ರ ಬೇಕು; ಹಾಗಾಗಿ ಹೊರರಾಜ್ಯದವರು ಸಾಮಾನ್ಯ ಅರ್ಹತೆಯಲ್ಲಿ ಸ್ಪರ್ಧಿಸುತ್ತಾರೆ. ವಿನಾಯಿತಿ ಇಲ್ಲದಿದ್ದರೆ ಕನ್ನಡ ಭಾಷಾ ಪರೀಕ್ಷೆ (ಎಸ್‌ಎಸ್‌ಎಲ್‌ಸಿ ಪ್ರಥಮ ಭಾಷೆ '
       'ಮಟ್ಟ) ಪಾಸಾಗಬೇಕು; ಕಚೇರಿ ಕೆಲಸ ಕನ್ನಡದಲ್ಲೇ ನಡೆಯುತ್ತದೆ.</p>'),
      ('Is there a limit on attempts? Can government employees apply?',
       '<p>The notification sets no limit on attempts: only the age limit counts. People already in government service can apply, with the '
       'age relaxation above, but they must inform their appointing authority and show its no-objection certificate (or permission) when asked. '
       'Without it they are not eligible.</p>',
       'ಪ್ರಯತ್ನಗಳಿಗೆ ಮಿತಿ ಇದೆಯೇ? ಸರ್ಕಾರಿ ನೌಕರರು ಅರ್ಜಿ ಹಾಕಬಹುದೇ?',
       '<p>ಅಧಿಸೂಚನೆಯಲ್ಲಿ ಪ್ರಯತ್ನಗಳ ಮಿತಿ ಇಲ್ಲ; ವಯೋಮಿತಿ ಮಾತ್ರ. ಈಗಾಗಲೇ ಸರ್ಕಾರಿ ಸೇವೆಯಲ್ಲಿರುವವರು ಮೇಲಿನ ವಯೋಮಿತಿ ಸಡಿಲಿಕೆಯೊಂದಿಗೆ ಅರ್ಜಿ ಹಾಕಬಹುದು; ಆದರೆ '
       'ತಮ್ಮ ನೇಮಕಾತಿ ಪ್ರಾಧಿಕಾರಕ್ಕೆ ತಿಳಿಸಿ, ಕೇಳಿದಾಗ ನಿರಾಕ್ಷೇಪಣಾ ಪ್ರಮಾಣಪತ್ರ (ಅಥವಾ ಅನುಮತಿ) ತೋರಿಸಬೇಕು. ಇಲ್ಲದಿದ್ದರೆ ಅನರ್ಹರಾಗುತ್ತಾರೆ.</p>'),
    ]),
    ('Preparation', 'ತಯಾರಿ', [
      ('What are the best books, especially for Kannada medium?',
       '<ul><li><b>The exam itself first:</b> KEA\'s own 2026 papers, with explanations in Kannada and English.</li>'
       '<li><b>Basics:</b> Karnataka state syllabus textbooks of Social Science and Science (classes 6 to 10), available in Kannada and English '
       'medium, and the SSLC first-language Kannada grammar for General Kannada.</li>'
       f'<li><b>For the parts textbooks miss:</b> Learn with Anil\'s three KEA books, all in the ₹{price} All-in-One Pass: Karnataka Economy, '
       'Co-operation, Panchayat Raj &amp; Rural Development (70 pages); Karnataka History, Culture &amp; Geography (97 pages); Computer Knowledge '
       f'for Paper-2 (236 pages). See {notes}.</li>'
       '<li>One monthly current-affairs source that covers Karnataka news.</li></ul>',
       'ಉತ್ತಮ ಪುಸ್ತಕಗಳು ಯಾವುವು, ಅದರಲ್ಲೂ ಕನ್ನಡ ಮಾಧ್ಯಮದವರಿಗೆ?',
       '<ul><li><b>ಮೊದಲು ಪರೀಕ್ಷೆಯೇ:</b> ಕನ್ನಡ ಮತ್ತು ಇಂಗ್ಲಿಷ್ ವಿವರಣೆಗಳೊಂದಿಗೆ ಕೆಇಎಯ 2026ರ ಪತ್ರಿಕೆಗಳು.</li>'
       '<li><b>ಮೂಲಭೂತ:</b> ಕರ್ನಾಟಕ ರಾಜ್ಯ ಪಠ್ಯಕ್ರಮದ 6ರಿಂದ 10ನೇ ತರಗತಿಯ ಸಮಾಜ ವಿಜ್ಞಾನ ಮತ್ತು ವಿಜ್ಞಾನ ಪಠ್ಯಪುಸ್ತಕಗಳು (ಕನ್ನಡ ಮತ್ತು ಇಂಗ್ಲಿಷ್ ಮಾಧ್ಯಮದಲ್ಲಿ ಲಭ್ಯ); '
       'ಸಾಮಾನ್ಯ ಕನ್ನಡಕ್ಕೆ ಎಸ್‌ಎಸ್‌ಎಲ್‌ಸಿ ಪ್ರಥಮ ಭಾಷೆ ಕನ್ನಡ ವ್ಯಾಕರಣ.</li>'
       f'<li><b>ಪಠ್ಯಪುಸ್ತಕದಲ್ಲಿ ಇಲ್ಲದ ಭಾಗಗಳಿಗೆ:</b> ಲರ್ನ್ ವಿತ್ ಅನಿಲ್‌ನ ಮೂರು ಕೆಇಎ ಪುಸ್ತಕಗಳು (₹{price} ಆಲ್-ಇನ್-ಒನ್ ಪಾಸ್‌ನಲ್ಲಿ): ಕರ್ನಾಟಕ ಅರ್ಥವ್ಯವಸ್ಥೆ, '
       'ಸಹಕಾರ, ಪಂಚಾಯತ್ ರಾಜ್ ಮತ್ತು ಗ್ರಾಮೀಣಾಭಿವೃದ್ಧಿ (70 ಪುಟ); ಕರ್ನಾಟಕದ ಇತಿಹಾಸ, ಸಂಸ್ಕೃತಿ ಮತ್ತು ಭೂಗೋಳ (97 ಪುಟ); ಪತ್ರಿಕೆ-2ರ ಕಂಪ್ಯೂಟರ್ ಜ್ಞಾನ (236 ಪುಟ). '
       f'ಈ ಪುಸ್ತಕಗಳು ಸದ್ಯ ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿವೆ. ನೋಡಿ: {notes_kn}.</li>'
       '<li>ಕರ್ನಾಟಕದ ಸುದ್ದಿಯನ್ನೂ ಒಳಗೊಂಡ ಒಂದು ಮಾಸಿಕ ಪ್ರಚಲಿತ ವಿದ್ಯಮಾನ ಮೂಲ.</li></ul>'),
      ('Where can I get previous papers with answers and explanations?',
       f'<p>On our {pyq} page: {npapers} papers of KEA\'s FDA/SDA-grade exams from October 2023 to October 2026, Paper-1 and Paper-2 each: '
       f'KEA\'s own SDA posts (26–27 October 2026), the Kalyana Karnataka SDA level (22 February 2026), the SDA level (25 January 2026), the FDA level '
       f'(11 January 2026), the Kalyana Karnataka FDA level (21 December 2025), the Legislative Council Assistant / Junior Assistant posts (23 March 2025) '
       f'and the SDA / Junior Assistant posts of KEA\'s 2023 recruitment for boards and corporations (29 October 2023). '
       f'That is {total} questions, with answers from KEA\'s revised or final keys and explanations in Kannada and English. KEA\'s own scanned booklets '
       f'(2024 onwards) and keys are on {kea} under previous question papers.</p>',
       'ಉತ್ತರ ಮತ್ತು ವಿವರಣೆ ಸಹಿತ ಹಿಂದಿನ ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳು ಎಲ್ಲಿ ಸಿಗುತ್ತವೆ?',
       f'<p>ನಮ್ಮ {pyq_kn} ಪುಟದಲ್ಲಿ: ಅಕ್ಟೋಬರ್ 2023ರಿಂದ ಅಕ್ಟೋಬರ್ 2026ರವರೆಗಿನ ಕೆಇಎಯ ಎಫ್‌ಡಿಎ/ಎಸ್‌ಡಿಎ ದರ್ಜೆಯ ಪರೀಕ್ಷೆಗಳ {npapers} ಪತ್ರಿಕೆಗಳು — ಕೆಇಎಯ ಸ್ವಂತ ಎಸ್‌ಡಿಎ ಹುದ್ದೆಗಳು (26–27 ಅಕ್ಟೋಬರ್ 2026), '
       f'ಕಲ್ಯಾಣ ಕರ್ನಾಟಕ ಎಸ್‌ಡಿಎ ಮಟ್ಟ (22 ಫೆಬ್ರವರಿ 2026), ಎಸ್‌ಡಿಎ ಮಟ್ಟ (25 ಜನವರಿ 2026), ಎಫ್‌ಡಿಎ ಮಟ್ಟ (11 ಜನವರಿ 2026), ಕಲ್ಯಾಣ ಕರ್ನಾಟಕ ಎಫ್‌ಡಿಎ ಮಟ್ಟ (21 ಡಿಸೆಂಬರ್ 2025) '
       f'ವಿಧಾನ ಪರಿಷತ್ತಿನ ಸಹಾಯಕ / ಕಿರಿಯ ಸಹಾಯಕ ಹುದ್ದೆಗಳು (23 ಮಾರ್ಚ್ 2025) ಮತ್ತು ಕೆಇಎಯ 2023ರ ನಿಗಮ-ಮಂಡಳಿಗಳ ನೇಮಕಾತಿಯ ಎಸ್‌ಡಿಎ / ಕಿರಿಯ ಸಹಾಯಕ ಹುದ್ದೆಗಳು (29 ಅಕ್ಟೋಬರ್ 2023), ಪ್ರತಿಯೊಂದರ ಪತ್ರಿಕೆ-1 ಮತ್ತು ಪತ್ರಿಕೆ-2. ಒಟ್ಟು {total} ಪ್ರಶ್ನೆಗಳು, ಕೆಇಎಯ ಪರಿಷ್ಕೃತ/ಅಂತಿಮ ಕೀ ಉತ್ತರ ಮತ್ತು '
       f'ಕನ್ನಡ-ಇಂಗ್ಲಿಷ್ ವಿವರಣೆಗಳೊಂದಿಗೆ. ಕೆಇಎಯ ಮೂಲ ಪ್ರಶ್ನೆಪುಸ್ತಿಕೆಗಳು ಮತ್ತು ಕೀ ಉತ್ತರಗಳು {kea} ನಲ್ಲಿ ಹಿಂದಿನ ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳ ವಿಭಾಗದಲ್ಲಿವೆ.</p>'),
      ('Are there good mock tests, free or paid?',
       f'<p>{mock}: {nmocks} full mocks, each with Paper-1 and Paper-2 (100 questions and 2 hours each) in KEA\'s 2026 pattern, in Kannada and '
       'English, with an explanation for every answer. From Mock 3 on, every question is built on a topic KEA actually asked. Every section also '
       f'opens as a sectional test, and KEA\'s real 2026 papers can be taken as timed tests too. All of it is in the ₹{price} All-in-One Pass '
       '(12 months, every exam on the site).</p>',
       'ಒಳ್ಳೆಯ ಅಣಕು ಪರೀಕ್ಷೆಗಳು ಇವೆಯೇ?',
       f'<p>{mock_kn}: {nmocks} ಪೂರ್ಣ ಅಣಕು ಪರೀಕ್ಷೆಗಳು, ಪ್ರತಿಯೊಂದರಲ್ಲಿ ಪತ್ರಿಕೆ-1 ಮತ್ತು ಪತ್ರಿಕೆ-2 (ತಲಾ 100 ಪ್ರಶ್ನೆ, 2 ಗಂಟೆ), ಕೆಇಎಯ 2026ರ ವಿಧಾನದಲ್ಲಿ, '
       'ಕನ್ನಡ ಮತ್ತು ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ, ಪ್ರತಿ ಉತ್ತರಕ್ಕೆ ವಿವರಣೆಯೊಂದಿಗೆ. 3ನೇ ಅಣಕು ಪರೀಕ್ಷೆಯಿಂದ ಪ್ರತಿ ಪ್ರಶ್ನೆಯೂ ಕೆಇಎ ನಿಜವಾಗಿ ಕೇಳಿದ ವಿಷಯದ ಮೇಲೆ ರೂಪಿತ. '
       f'ಪ್ರತಿ ವಿಭಾಗವನ್ನು ಪ್ರತ್ಯೇಕ ಪರೀಕ್ಷೆಯಾಗಿಯೂ ಬರೆಯಬಹುದು; ಕೆಇಎಯ 2026ರ ನಿಜವಾದ ಪತ್ರಿಕೆಗಳನ್ನೂ ಸಮಯಬದ್ಧವಾಗಿ ಬರೆಯಬಹುದು. ಎಲ್ಲವೂ ₹{price} ಆಲ್-ಇನ್-ಒನ್ ಪಾಸ್‌ನಲ್ಲಿ '
       '(12 ತಿಂಗಳು, ಸೈಟ್‌ನ ಎಲ್ಲ ಪರೀಕ್ಷೆಗಳು).</p>'),
      ('How should I prepare for General Kannada, General English and Computer Knowledge?',
       '<p>These 100 marks are the most scoring part, and they count exactly like Paper-1. What KEA asked in 2026:</p>'
       '<ul><li><b>General Kannada (35):</b> mostly grammar and usage: sandhi, linga, vachana, kaala, kriyapada, pratyaya, vibhakti, samasa, '
       'alankara, dvirukti, tatsama-tadbhava, punctuation, synonyms, opposites, proverbs and idioms, and choosing the correct sentence. '
       'Literature: only 1 or 2 questions.</li>'
       '<li><b>General English (35):</b> grammar 13 to 18 (tenses, articles, prepositions, voice, reported speech, question tags), vocabulary '
       '8 to 12 (synonyms, antonyms, idioms), error spotting and sentence correction 4 to 7, and one short passage with 3 to 5 questions.</li>'
       '<li><b>Computer Knowledge (30):</b> computer basics and memory (CPU, RAM, ROM, storage, number systems), MS Word, Excel and PowerPoint '
       '(including shortcut keys), internet, e-mail and networks (LAN, IP, protocols, browsers), viruses and security, operating systems.</li></ul>'
       '<p>Practise 20 to 30 questions of one of these every day; they repeat in type more than any other part.</p>',
       'ಸಾಮಾನ್ಯ ಕನ್ನಡ, ಸಾಮಾನ್ಯ ಇಂಗ್ಲಿಷ್, ಕಂಪ್ಯೂಟರ್ ಜ್ಞಾನಕ್ಕೆ ಹೇಗೆ ತಯಾರಿ?',
       '<p>ಈ 100 ಅಂಕಗಳು ಅತ್ಯಂತ ಸುಲಭವಾಗಿ ಅಂಕ ತರುವ ಭಾಗ; ಪತ್ರಿಕೆ-1ರಷ್ಟೇ ಮುಖ್ಯ. 2026ರಲ್ಲಿ ಕೆಇಎ ಕೇಳಿದ್ದು:</p>'
       '<ul><li><b>ಸಾಮಾನ್ಯ ಕನ್ನಡ (35):</b> ಹೆಚ್ಚಾಗಿ ವ್ಯಾಕರಣ ಮತ್ತು ಬಳಕೆ: ಸಂಧಿ, ಲಿಂಗ, ವಚನ, ಕಾಲ, ಕ್ರಿಯಾಪದ, ಪ್ರತ್ಯಯ, ವಿಭಕ್ತಿ, ಸಮಾಸ, ಅಲಂಕಾರ, ದ್ವಿರುಕ್ತಿ, '
       'ತತ್ಸಮ-ತದ್ಭವ, ಲೇಖನ ಚಿಹ್ನೆ, ಸಮಾನಾರ್ಥಕ, ವಿರುದ್ಧಾರ್ಥಕ, ಗಾದೆ ಮತ್ತು ನುಡಿಗಟ್ಟು, ಸರಿಯಾದ ವಾಕ್ಯ ಆರಿಸುವುದು. ಸಾಹಿತ್ಯದಿಂದ 1–2 ಪ್ರಶ್ನೆ ಮಾತ್ರ.</li>'
       '<li><b>ಸಾಮಾನ್ಯ ಇಂಗ್ಲಿಷ್ (35):</b> ವ್ಯಾಕರಣ 13–18 (tenses, articles, prepositions, voice, reported speech, question tags), ಶಬ್ದಸಂಪತ್ತು 8–12 '
       '(synonyms, antonyms, idioms), ತಪ್ಪು ಹುಡುಕುವುದು ಮತ್ತು ವಾಕ್ಯ ತಿದ್ದುವುದು 4–7, ಒಂದು ಸಣ್ಣ ಗದ್ಯಭಾಗದ ಮೇಲೆ 3–5 ಪ್ರಶ್ನೆ.</li>'
       '<li><b>ಕಂಪ್ಯೂಟರ್ ಜ್ಞಾನ (30):</b> ಕಂಪ್ಯೂಟರ್ ಮೂಲಭೂತ ಮತ್ತು ಸ್ಮರಣೆ (CPU, RAM, ROM, ಸಂಗ್ರಹಣೆ, ಸಂಖ್ಯಾ ಪದ್ಧತಿ), MS Word, Excel, PowerPoint (ಶಾರ್ಟ್‌ಕಟ್ ಕೀಗಳು '
       'ಸೇರಿ), ಇಂಟರ್ನೆಟ್, ಇ-ಮೇಲ್ ಮತ್ತು ನೆಟ್‌ವರ್ಕ್ (LAN, IP, ಪ್ರೋಟೋಕಾಲ್, ಬ್ರೌಸರ್), ವೈರಸ್ ಮತ್ತು ಸುರಕ್ಷತೆ, ಆಪರೇಟಿಂಗ್ ಸಿಸ್ಟಂ.</li></ul>'
       '<p>ಪ್ರತಿದಿನ ಇವುಗಳಲ್ಲಿ ಒಂದರ 20–30 ಪ್ರಶ್ನೆ ಅಭ್ಯಾಸ ಮಾಡಿ; ಉಳಿದೆಲ್ಲ ಭಾಗಗಳಿಗಿಂತ ಇಲ್ಲಿ ಪ್ರಶ್ನೆಯ ಮಾದರಿ ಹೆಚ್ಚು ಪುನರಾವರ್ತನೆಯಾಗುತ್ತದೆ.</p>'),
      ('Can I clear it without coaching, or while working?',
       '<p>Yes. The syllabus is general knowledge of SSLC to degree level, and everything you need is in the textbooks, KEA\'s past papers and good '
       'mocks. With 2 to 3 hours a day: on weekdays one subject plus 20 to 30 practice questions, on weekends one full mock and its review. What '
       'decides the result is solving KEA\'s own papers, writing mocks against the clock and revising your mistakes. Coaching helps mainly if you '
       'need someone to fix your timetable.</p>',
       'ಕೋಚಿಂಗ್ ಇಲ್ಲದೆ, ಅಥವಾ ಕೆಲಸ ಮಾಡುತ್ತಾ ಪಾಸಾಗಬಹುದೇ?',
       '<p>ಹೌದು. ಪಠ್ಯಕ್ರಮ ಎಸ್‌ಎಸ್‌ಎಲ್‌ಸಿಯಿಂದ ಪದವಿ ಮಟ್ಟದ ಸಾಮಾನ್ಯ ಜ್ಞಾನ; ಬೇಕಾದ್ದೆಲ್ಲ ಪಠ್ಯಪುಸ್ತಕ, ಕೆಇಎಯ ಹಿಂದಿನ ಪತ್ರಿಕೆಗಳು ಮತ್ತು ಒಳ್ಳೆಯ ಅಣಕು ಪರೀಕ್ಷೆಗಳಲ್ಲಿದೆ. '
       'ದಿನಕ್ಕೆ 2–3 ಗಂಟೆ ಇದ್ದರೆ: ವಾರದ ದಿನಗಳಲ್ಲಿ ಒಂದು ವಿಷಯ + 20–30 ಪ್ರಶ್ನೆ ಅಭ್ಯಾಸ, ವಾರಾಂತ್ಯದಲ್ಲಿ ಒಂದು ಪೂರ್ಣ ಅಣಕು ಪರೀಕ್ಷೆ ಮತ್ತು ಅದರ ವಿಮರ್ಶೆ. '
       'ಕೆಇಎಯ ಪತ್ರಿಕೆಗಳನ್ನು ಬಿಡಿಸುವುದು, ಸಮಯಕ್ಕೆ ಸರಿಯಾಗಿ ಅಣಕು ಪರೀಕ್ಷೆ ಬರೆಯುವುದು, ತಪ್ಪುಗಳನ್ನು ತಿದ್ದಿಕೊಳ್ಳುವುದು — ಇವೇ ಫಲಿತಾಂಶ ನಿರ್ಧರಿಸುತ್ತವೆ. '
       'ವೇಳಾಪಟ್ಟಿ ಹಾಕಿಕೊಡಲು ಯಾರಾದರೂ ಬೇಕು ಎನ್ನುವವರಿಗೆ ಕೋಚಿಂಗ್ ಹೆಚ್ಚು ಉಪಯುಕ್ತ.</p>'),
      ('Which topics repeat most, and from which month should I study current affairs?',
       '<p>In KEA\'s 2026 papers the steady scorers were Karnataka history (dynasties, rebellions against the British, unification), Panchayat Raj '
       '(12 questions across the three papers: the 73rd Amendment, committees, the Karnataka Act), the Karnataka economy and co-operation '
       '(14 questions), Constitution basics, school-level physics, chemistry and biology, and simple arithmetic.</p>'
       '<p>Current affairs ran right up to the exam: the 25 January 2026 SDA paper asked about events of 6 January 2026, and the 22 February KK '
       'paper about Republic Day 2026. Most questions were from the previous 12 months. So cover <b>roughly the last 12 to 14 months, up to the '
       'week of the exam</b>, with Karnataka news.</p>',
       'ಯಾವ ವಿಷಯಗಳು ಹೆಚ್ಚು ಪುನರಾವರ್ತನೆಯಾಗುತ್ತವೆ? ಪ್ರಚಲಿತ ವಿದ್ಯಮಾನ ಯಾವ ತಿಂಗಳಿಂದ ಓದಬೇಕು?',
       '<p>ಕೆಇಎಯ 2026ರ ಪತ್ರಿಕೆಗಳಲ್ಲಿ ನಿರಂತರವಾಗಿ ಬಂದವು: ಕರ್ನಾಟಕದ ಇತಿಹಾಸ (ರಾಜವಂಶಗಳು, ಬ್ರಿಟಿಷರ ವಿರುದ್ಧದ ದಂಗೆಗಳು, ಏಕೀಕರಣ), ಪಂಚಾಯತ್ ರಾಜ್ (ಮೂರು '
       'ಪತ್ರಿಕೆಗಳಲ್ಲಿ 12 ಪ್ರಶ್ನೆ: 73ನೇ ತಿದ್ದುಪಡಿ, ಸಮಿತಿಗಳು, ಕರ್ನಾಟಕ ಅಧಿನಿಯಮ), ಕರ್ನಾಟಕದ ಅರ್ಥವ್ಯವಸ್ಥೆ ಮತ್ತು ಸಹಕಾರ (14 ಪ್ರಶ್ನೆ), ಸಂವಿಧಾನದ ಮೂಲಾಂಶಗಳು, '
       'ಶಾಲಾ ಮಟ್ಟದ ಭೌತ, ರಸಾಯನ, ಜೀವಶಾಸ್ತ್ರ ಮತ್ತು ಸರಳ ಅಂಕಗಣಿತ.</p>'
       '<p>ಪ್ರಚಲಿತ ವಿದ್ಯಮಾನಗಳು ಪರೀಕ್ಷೆಯ ವಾರದವರೆಗೂ ಬಂದವು: 25 ಜನವರಿ 2026ರ ಎಸ್‌ಡಿಎ ಪತ್ರಿಕೆಯಲ್ಲಿ 6 ಜನವರಿ 2026ರ ಘಟನೆ, 22 ಫೆಬ್ರವರಿಯ ಕೆಕೆ ಪತ್ರಿಕೆಯಲ್ಲಿ '
       '2026ರ ಗಣರಾಜ್ಯೋತ್ಸವ. ಹೆಚ್ಚಿನವು ಹಿಂದಿನ 12 ತಿಂಗಳದ್ದು. ಆದ್ದರಿಂದ <b>ಸುಮಾರು ಕೊನೆಯ 12–14 ತಿಂಗಳು, ಪರೀಕ್ಷೆಯ ವಾರದವರೆಗೆ</b>, ಕರ್ನಾಟಕದ ಸುದ್ದಿಯೊಂದಿಗೆ ಓದಿ.</p>'),
    ]),
    ('After the exam', 'ಪರೀಕ್ಷೆಯ ನಂತರ', [
      ('When does the key answer come out, and how do I raise an objection?',
       '<p>KEA posts the provisional key on its website, usually within a day or two of each exam, and takes objections online for a short '
       'window (about two days), with proof for each claim. Experts review them and KEA publishes a revised key. In 2026 the revised keys came '
       '5 to 8 days after each exam: 17 January for the 11 January FDA paper, 30 January for the 25 January SDA paper and 2 March for the '
       '22 February KK paper.</p><p>New this time (KEA addendum of 1 December 2026): if the experts find a question faulty and recommend grace, '
       'that question is <b>left out of the evaluation</b>.</p>',
       'ಕೀ ಉತ್ತರ ಯಾವಾಗ ಬರುತ್ತದೆ? ಆಕ್ಷೇಪಣೆ ಹೇಗೆ ಸಲ್ಲಿಸುವುದು?',
       '<p>ಕೆಇಎ ಸಾಮಾನ್ಯವಾಗಿ ಪರೀಕ್ಷೆಯ ಒಂದೆರಡು ದಿನಗಳಲ್ಲಿ ತಾತ್ಕಾಲಿಕ ಕೀ ಉತ್ತರಗಳನ್ನು ವೆಬ್‌ಸೈಟ್‌ನಲ್ಲಿ ಪ್ರಕಟಿಸಿ, ಸುಮಾರು ಎರಡು ದಿನಗಳ ಕಾಲ ಪುರಾವೆ ಸಹಿತ ಆನ್‌ಲೈನ್ '
       'ಆಕ್ಷೇಪಣೆ ಸ್ವೀಕರಿಸುತ್ತದೆ. ತಜ್ಞರ ಪರಿಶೀಲನೆಯ ನಂತರ ಪರಿಷ್ಕೃತ ಕೀ ಉತ್ತರ ಬರುತ್ತದೆ. 2026ರಲ್ಲಿ ಪ್ರತಿ ಪರೀಕ್ಷೆಯ 5–8 ದಿನಗಳಲ್ಲಿ ಬಂದಿತ್ತು: 11 ಜನವರಿಯ '
       'ಎಫ್‌ಡಿಎ ಪತ್ರಿಕೆಗೆ 17 ಜನವರಿ, 25 ಜನವರಿಯ ಎಸ್‌ಡಿಎ ಪತ್ರಿಕೆಗೆ 30 ಜನವರಿ, 22 ಫೆಬ್ರವರಿಯ ಕೆಕೆ ಪತ್ರಿಕೆಗೆ 2 ಮಾರ್ಚ್.</p>'
       '<p>ಈ ಬಾರಿ ಹೊಸದು (1 ಡಿಸೆಂಬರ್ 2026ರ ಕೆಇಎ ಸೇರ್ಪಡೆ ಅಧಿಸೂಚನೆ): ತಜ್ಞರು ಯಾವುದಾದರೂ ಪ್ರಶ್ನೆಗೆ ಕೃಪಾಂಕ ನೀಡಲು ಶಿಫಾರಸು ಮಾಡಿದರೆ, ಆ ಪ್ರಶ್ನೆಯನ್ನು '
       '<b>ಹೊರತುಪಡಿಸಿ ಮೌಲ್ಯಮಾಪನ</b> ಮಾಡಲಾಗುತ್ತದೆ.</p>'),
      ('What is the expected cut-off for my category? What were the cut-offs last time?',
       '<p>There is no single cut-off to quote. The only fixed mark is 35% (70 of 200). After that, each post is filled by rank, category '
       '(including rural, Kannada-medium and women\'s reservation) and the options candidates choose in counselling, so the last selected mark '
       'differs from post to post and category to category. Do not trust "expected cut-off" lists: aim well above 35%, and remember that every '
       'mark in Paper-2 counts as much as one in Paper-1.</p>',
       'ನನ್ನ ಪ್ರವರ್ಗದ ಕಟ್-ಆಫ್ ಎಷ್ಟಾಗಬಹುದು? ಹಿಂದಿನ ಬಾರಿ ಎಷ್ಟಿತ್ತು?',
       '<p>ಒಂದೇ ಕಟ್-ಆಫ್ ಸಂಖ್ಯೆ ಇಲ್ಲ. ನಿಗದಿತವಾದ ಅಂಕ ಶೇ 35 (200ರಲ್ಲಿ 70) ಮಾತ್ರ. ನಂತರ ಪ್ರತಿ ಹುದ್ದೆಯೂ ರ‍್ಯಾಂಕ್, ಪ್ರವರ್ಗ (ಗ್ರಾಮೀಣ, ಕನ್ನಡ ಮಾಧ್ಯಮ, ಮಹಿಳಾ '
       'ಮೀಸಲಾತಿ ಸೇರಿ) ಮತ್ತು ಕೌನ್ಸೆಲಿಂಗ್‌ನಲ್ಲಿ ಅಭ್ಯರ್ಥಿಗಳ ಆದ್ಯತೆಗಳ ಮೇಲೆ ತುಂಬುತ್ತದೆ; ಹಾಗಾಗಿ ಕೊನೆಯ ಆಯ್ಕೆಯ ಅಂಕ ಹುದ್ದೆಯಿಂದ ಹುದ್ದೆಗೆ, ಪ್ರವರ್ಗದಿಂದ ಪ್ರವರ್ಗಕ್ಕೆ '
       'ಬೇರೆ. "ನಿರೀಕ್ಷಿತ ಕಟ್-ಆಫ್" ಪಟ್ಟಿಗಳನ್ನು ನಂಬಬೇಡಿ: ಶೇ 35ಕ್ಕಿಂತ ಸಾಕಷ್ಟು ಮೇಲೆ ಗುರಿ ಇಡಿ; ಪತ್ರಿಕೆ-2ರ ಪ್ರತಿ ಅಂಕವೂ ಪತ್ರಿಕೆ-1ರ ಅಂಕದಷ್ಟೇ ಮುಖ್ಯ.</p>'),
      ('How is the merit list made, and what happens at document verification?',
       '<ol><li>Results: candidates with 35% or more are ranked by total marks (on a tie, the older candidate first).</li>'
       '<li>You download a <b>Candidate Verification Slip</b> showing your reservation claims. You can only delete a wrong claim, never add a new one.</li>'
       '<li><b>Online counselling:</b> you list the posts and departments you want, in order of preference. KEA publishes a mock allotment, '
       'and you can change your options after it.</li>'
       '<li>Final allotment, then a provisional select list (1:1 to the vacancies), then the final select list, which goes to the departments; '
       'they issue the appointment orders.</li></ol>'
       '<p><b>Document verification:</b> the originals of every certificate you claimed (qualification, caste and income, 371(J), rural, Kannada '
       'medium and so on), valid on the last date for applications. A claim without its original is cancelled. There is no interview.</p>',
       'ಮೆರಿಟ್ ಪಟ್ಟಿ ಹೇಗೆ ತಯಾರಾಗುತ್ತದೆ? ದಾಖಲಾತಿ ಪರಿಶೀಲನೆಯಲ್ಲಿ ಏನಾಗುತ್ತದೆ?',
       '<ol><li>ಫಲಿತಾಂಶ: ಶೇ 35 ಮತ್ತು ಹೆಚ್ಚು ಪಡೆದವರಿಗೆ ಒಟ್ಟು ಅಂಕದ ಮೇಲೆ ರ‍್ಯಾಂಕ್ (ಸಮಾನ ಅಂಕವಾದರೆ ವಯಸ್ಸಿನಲ್ಲಿ ಹಿರಿಯರಿಗೆ ಮೇಲಿನ ಸ್ಥಾನ).</li>'
       '<li>ನಿಮ್ಮ ಮೀಸಲಾತಿ ಕ್ಲೇಮ್‌ಗಳಿರುವ <b>ಅಭ್ಯರ್ಥಿ ಪರಿಶೀಲನಾ ಚೀಟಿ</b> ಡೌನ್‌ಲೋಡ್ ಮಾಡಬೇಕು. ತಪ್ಪಾದ ಕ್ಲೇಮ್ ಅನ್ನು ಅಳಿಸಬಹುದು ಮಾತ್ರ, ಹೊಸದನ್ನು ಸೇರಿಸಲಾಗದು.</li>'
       '<li><b>ಆನ್‌ಲೈನ್ ಕೌನ್ಸೆಲಿಂಗ್:</b> ನಿಮಗೆ ಬೇಕಾದ ಹುದ್ದೆ ಮತ್ತು ಇಲಾಖೆಗಳನ್ನು ಆದ್ಯತೆಯ ಕ್ರಮದಲ್ಲಿ ನಮೂದಿಸಬೇಕು. ಕೆಇಎ ಅಣಕು ಹುದ್ದೆ ಹಂಚಿಕೆ ಪ್ರಕಟಿಸುತ್ತದೆ; '
       'ಅದರ ನಂತರ ಆದ್ಯತೆಗಳನ್ನು ಬದಲಾಯಿಸಬಹುದು.</li>'
       '<li>ಅಂತಿಮ ಹಂಚಿಕೆ, ನಂತರ ಖಾಲಿ ಹುದ್ದೆಗಳಿಗೆ 1:1 ಅನುಪಾತದ ತಾತ್ಕಾಲಿಕ ಆಯ್ಕೆ ಪಟ್ಟಿ, ನಂತರ ಅಂತಿಮ ಆಯ್ಕೆ ಪಟ್ಟಿ ಇಲಾಖೆಗಳಿಗೆ; ಇಲಾಖೆಗಳು ನೇಮಕಾತಿ ಆದೇಶ ನೀಡುತ್ತವೆ.</li></ol>'
       '<p><b>ದಾಖಲಾತಿ ಪರಿಶೀಲನೆ:</b> ನೀವು ಕ್ಲೇಮ್ ಮಾಡಿದ ಎಲ್ಲ ಪ್ರಮಾಣಪತ್ರಗಳ ಮೂಲ ಪ್ರತಿಗಳು (ವಿದ್ಯಾರ್ಹತೆ, ಜಾತಿ ಮತ್ತು ಆದಾಯ, 371(ಜೆ), ಗ್ರಾಮೀಣ, ಕನ್ನಡ ಮಾಧ್ಯಮ '
       'ಇತ್ಯಾದಿ), ಅರ್ಜಿಯ ಕೊನೆಯ ದಿನಾಂಕಕ್ಕೆ ಚಾಲ್ತಿಯಲ್ಲಿರುವಂತೆ. ಮೂಲ ಪ್ರತಿ ಇಲ್ಲದ ಕ್ಲೇಮ್ ರದ್ದಾಗುತ್ತದೆ. ಸಂದರ್ಶನ ಇಲ್ಲ.</p>'),
      ('When will the results come out?',
       f'<p>KEA has not given a date. It works in steps: provisional key, revised key, provisional score list with a short objection window, then '
       f'the verification slip and counselling. Each step is announced on {kea}, and we post the main ones on the {notif} page.</p>',
       'ಫಲಿತಾಂಶ ಯಾವಾಗ?',
       f'<p>ಕೆಇಎ ಇನ್ನೂ ದಿನಾಂಕ ಕೊಟ್ಟಿಲ್ಲ. ಹಂತಗಳು: ತಾತ್ಕಾಲಿಕ ಕೀ ಉತ್ತರ, ಪರಿಷ್ಕೃತ ಕೀ ಉತ್ತರ, ಸಣ್ಣ ಆಕ್ಷೇಪಣಾ ಅವಧಿಯೊಂದಿಗೆ ತಾತ್ಕಾಲಿಕ ಅಂಕ ಪಟ್ಟಿ, ನಂತರ ಪರಿಶೀಲನಾ '
       f'ಚೀಟಿ ಮತ್ತು ಕೌನ್ಸೆಲಿಂಗ್. ಪ್ರತಿ ಹಂತವನ್ನು {kea} ನಲ್ಲಿ ಪ್ರಕಟಿಸಲಾಗುತ್ತದೆ; ಮುಖ್ಯವಾದವನ್ನು ನಾವು {notif_kn} ಪುಟದಲ್ಲಿ ಹಾಕುತ್ತೇವೆ.</p>'),
    ]),
    ('The job', 'ಉದ್ಯೋಗ', [
      ('What is the salary of FDA and SDA? What is the in-hand pay?',
       '<ul><li><b>SDA, Junior Assistant and equal posts:</b> pay scale ₹34,100 – 67,600.</li>'
       '<li><b>FDA, Accounts Assistant, Warden, Hostel Superintendent, GP Secretary Grade-1 and equal posts:</b> ₹44,425 – 83,700.</li>'
       '<li>A few FDA-level posts pay more: Assistant ₹49,050 – 92,500; Commercial Tax Inspector and Sub-Registrar ₹54,175 – 99,400; '
       'up to ₹61,300 – 1,12,900 for posts like Tourism Publicity Officer.</li></ul>'
       '<p>In hand = basic pay + dearness allowance + house rent allowance (which depends on the city), minus deductions. New recruits are in the '
       'National Pension System (NPS), which takes 10% of basic pay plus DA every month.</p>',
       'ಎಫ್‌ಡಿಎ ಮತ್ತು ಎಸ್‌ಡಿಎ ವೇತನ ಎಷ್ಟು? ಕೈಗೆ ಎಷ್ಟು ಸಿಗುತ್ತದೆ?',
       '<ul><li><b>ಎಸ್‌ಡಿಎ, ಕಿರಿಯ ಸಹಾಯಕ ಮತ್ತು ತತ್ಸಮಾನ ಹುದ್ದೆಗಳು:</b> ವೇತನ ಶ್ರೇಣಿ ₹34,100 – 67,600.</li>'
       '<li><b>ಎಫ್‌ಡಿಎ, ಲೆಕ್ಕ ಸಹಾಯಕ, ವಾರ್ಡನ್, ನಿಲಯ ಮೇಲ್ವಿಚಾರಕ, ಗ್ರಾಮ ಪಂಚಾಯಿತಿ ಕಾರ್ಯದರ್ಶಿ ಗ್ರೇಡ್-1 ಮತ್ತು ತತ್ಸಮಾನ:</b> ₹44,425 – 83,700.</li>'
       '<li>ಕೆಲವು ಎಫ್‌ಡಿಎ ಮಟ್ಟದ ಹುದ್ದೆಗಳಿಗೆ ಹೆಚ್ಚು: ಸಹಾಯಕ ₹49,050 – 92,500; ವಾಣಿಜ್ಯ ತೆರಿಗೆ ಪರಿವೀಕ್ಷಕ ಮತ್ತು ಉಪ ನೋಂದಣಾಧಿಕಾರಿ ₹54,175 – 99,400; '
       'ಪ್ರವಾಸೋದ್ಯಮ ಪ್ರಚಾರ ಅಧಿಕಾರಿಯಂತಹ ಹುದ್ದೆಗಳಿಗೆ ₹61,300 – 1,12,900 ವರೆಗೆ.</li></ul>'
       '<p>ಕೈಗೆ ಸಿಗುವುದು = ಮೂಲ ವೇತನ + ತುಟ್ಟಿಭತ್ಯೆ + ಮನೆ ಬಾಡಿಗೆ ಭತ್ಯೆ (ನಗರದ ಮೇಲೆ ಅವಲಂಬಿತ) − ಕಡಿತಗಳು. ಹೊಸ ನೌಕರರು ರಾಷ್ಟ್ರೀಯ ಪಿಂಚಣಿ ಯೋಜನೆಯಲ್ಲಿ (ಎನ್‌ಪಿಎಸ್) '
       'ಇರುತ್ತಾರೆ; ಪ್ರತಿ ತಿಂಗಳು ಮೂಲ ವೇತನ + ತುಟ್ಟಿಭತ್ಯೆಯ ಶೇ 10 ಕಡಿತವಾಗುತ್ತದೆ.</p>'),
      ('What does the work involve? Can I choose my department or district?',
       '<p>FDAs and SDAs are the office staff of the government: files, letters, records, accounts, computer entry and dealing with the public. '
       'FDA-level posts carry more responsibility, such as handling a section or the accounts. Some posts are specialised: Warden and Hostel '
       'Superintendent (hostels), Gram Panchayat Secretary, Accounts Assistant, Commercial Tax Inspector.</p>'
       '<p><b>Choice:</b> yes, in KEA\'s online counselling you list the posts and departments you want, in order, and you get the best one your '
       'rank and category allow. Some posts are district cadre (Gram Panchayat Secretary, FDA and SDA in Zilla and Taluk Panchayats, posts in '
       'the courts): you serve in the district you are allotted.</p>',
       'ಕೆಲಸ ಏನು? ಇಲಾಖೆ ಅಥವಾ ಜಿಲ್ಲೆ ಆಯ್ಕೆ ಮಾಡಬಹುದೇ?',
       '<p>ಎಫ್‌ಡಿಎ ಮತ್ತು ಎಸ್‌ಡಿಎ ಸರ್ಕಾರಿ ಕಚೇರಿಯ ಸಿಬ್ಬಂದಿ: ಕಡತ, ಪತ್ರ ವ್ಯವಹಾರ, ದಾಖಲೆಗಳು, ಲೆಕ್ಕಪತ್ರ, ಕಂಪ್ಯೂಟರ್‌ನಲ್ಲಿ ದಾಖಲೀಕರಣ, ಸಾರ್ವಜನಿಕರೊಂದಿಗೆ ವ್ಯವಹಾರ. '
       'ಎಫ್‌ಡಿಎ ಮಟ್ಟದ ಹುದ್ದೆಗಳಿಗೆ ಒಂದು ವಿಭಾಗ ಅಥವಾ ಲೆಕ್ಕ ನಿರ್ವಹಣೆಯಂತಹ ಹೆಚ್ಚಿನ ಜವಾಬ್ದಾರಿ. ಕೆಲವು ವಿಶೇಷ ಹುದ್ದೆಗಳು: ವಾರ್ಡನ್ ಮತ್ತು ನಿಲಯ ಮೇಲ್ವಿಚಾರಕ '
       '(ವಿದ್ಯಾರ್ಥಿನಿಲಯ), ಗ್ರಾಮ ಪಂಚಾಯಿತಿ ಕಾರ್ಯದರ್ಶಿ, ಲೆಕ್ಕ ಸಹಾಯಕ, ವಾಣಿಜ್ಯ ತೆರಿಗೆ ಪರಿವೀಕ್ಷಕ.</p>'
       '<p><b>ಆಯ್ಕೆ:</b> ಹೌದು, ಕೆಇಎಯ ಆನ್‌ಲೈನ್ ಕೌನ್ಸೆಲಿಂಗ್‌ನಲ್ಲಿ ಬೇಕಾದ ಹುದ್ದೆ, ಇಲಾಖೆಗಳನ್ನು ಆದ್ಯತೆಯ ಕ್ರಮದಲ್ಲಿ ನಮೂದಿಸುತ್ತೀರಿ; ನಿಮ್ಮ ರ‍್ಯಾಂಕ್ ಮತ್ತು ಪ್ರವರ್ಗಕ್ಕೆ '
       'ಸಾಧ್ಯವಿರುವ ಅತ್ಯುತ್ತಮ ಹುದ್ದೆ ಸಿಗುತ್ತದೆ. ಕೆಲವು ಹುದ್ದೆಗಳು ಜಿಲ್ಲಾ ವೃಂದದವು (ಗ್ರಾಮ ಪಂಚಾಯಿತಿ ಕಾರ್ಯದರ್ಶಿ, ಜಿಲ್ಲಾ ಮತ್ತು ತಾಲ್ಲೂಕು ಪಂಚಾಯಿತಿಗಳ ಎಫ್‌ಡಿಎ, ಎಸ್‌ಡಿಎ, '
       'ನ್ಯಾಯಾಲಯಗಳ ಹುದ್ದೆಗಳು): ಹಂಚಿಕೆಯಾದ ಜಿಲ್ಲೆಯಲ್ಲೇ ಕೆಲಸ ಮಾಡಬೇಕು.</p>'),
      ('How do promotions work?',
       '<p>By each department\'s cadre and recruitment rules, mostly by seniority and eligibility, with departmental exams where the rules ask '
       'for them. The usual ladder is SDA → FDA → Superintendent or Office Manager, and in many departments on to gazetted posts. How many years '
       'each step takes depends on the department and its vacancies; there is no fixed number.</p>',
       'ಬಡ್ತಿ ಹೇಗೆ?',
       '<p>ಪ್ರತಿ ಇಲಾಖೆಯ ವೃಂದ ಮತ್ತು ನೇಮಕಾತಿ ನಿಯಮಗಳಂತೆ, ಹೆಚ್ಚಾಗಿ ಜ್ಯೇಷ್ಠತೆ ಮತ್ತು ಅರ್ಹತೆಯ ಮೇಲೆ; ನಿಯಮ ಕೇಳಿದಲ್ಲಿ ಇಲಾಖಾ ಪರೀಕ್ಷೆಗಳೂ ಬೇಕು. ಸಾಮಾನ್ಯ ಏಣಿ: '
       'ಎಸ್‌ಡಿಎ → ಎಫ್‌ಡಿಎ → ಅಧೀಕ್ಷಕ ಅಥವಾ ಕಚೇರಿ ವ್ಯವಸ್ಥಾಪಕ, ಹಲವು ಇಲಾಖೆಗಳಲ್ಲಿ ಮುಂದೆ ಪತ್ರಾಂಕಿತ ಹುದ್ದೆಗಳವರೆಗೆ. ಪ್ರತಿ ಹಂತಕ್ಕೆ ಎಷ್ಟು ವರ್ಷ ಎಂಬುದು ಇಲಾಖೆ ಮತ್ತು '
       'ಖಾಲಿ ಹುದ್ದೆಗಳ ಮೇಲೆ ಅವಲಂಬಿತ; ನಿಗದಿತ ಸಂಖ್ಯೆ ಇಲ್ಲ.</p>'),
      ('How long is the probation period?',
       '<p><b>Two years</b>, as KEA\'s notification says for everyone selected by direct recruitment. You are confirmed after it if your work is '
       'satisfactory and you have met your department\'s conditions, such as the departmental exams the rules require.</p>',
       'ಪರೀಕ್ಷಾರ್ಥ ಅವಧಿ ಎಷ್ಟು?',
       '<p>ನೇರ ನೇಮಕಾತಿಯ ಮೂಲಕ ಆಯ್ಕೆಯಾದವರಿಗೆ <b>ಎರಡು ವರ್ಷ</b> ಎಂದು ಕೆಇಎ ಅಧಿಸೂಚನೆ ಹೇಳುತ್ತದೆ. ಕೆಲಸ ತೃಪ್ತಿಕರವಾಗಿದ್ದು, ನಿಯಮಗಳು ಕೇಳುವ ಇಲಾಖಾ ಪರೀಕ್ಷೆಗಳಂತಹ '
       'ಷರತ್ತುಗಳನ್ನು ಪೂರೈಸಿದರೆ ನಂತರ ಸ್ಥಿರೀಕರಣ.</p>'),
    ]),
    ]


def _text(html):
    """Plain text of an answer for the FAQPage data."""
    t = re.sub(r'<(?:br|/p|/li|/tr)>', ' ', html)
    t = re.sub(r'<[^>]+>', '', t).replace('&amp;', '&').replace('&nbsp;', ' ')
    return re.sub(r'\s+', ' ', t).strip()


CSS = """<style>
.lswitch{display:flex;gap:8px;margin:6px 0 14px}.lswitch button{font:inherit;font-weight:600;padding:7px 14px;border-radius:999px;border:1.5px solid #1846C7;background:#fff;color:#1846C7;cursor:pointer}
.lswitch button[aria-pressed="true"]{background:#1846C7;color:#fff}
#kfaq .kn{display:none}#kfaq.lkn .kn{display:revert}#kfaq.lkn .en{display:none}#kfaq .kn,#kfaq .kn *{font-family:'Noto Sans Kannada','Source Sans 3',sans-serif}
#kfaq details{border:1px solid #DCE3F2;border-radius:12px;padding:10px 14px;margin:8px 0;background:#fff}
#kfaq summary{font-weight:700;cursor:pointer;line-height:1.4}#kfaq details[open] summary{margin-bottom:6px}
#kfaq .ftab{border-collapse:collapse;margin:8px 0;font-size:15px}#kfaq .ftab th,#kfaq .ftab td{border:1px solid #DCE3F2;padding:5px 8px;text-align:center}
#kfaq .ftab td:first-child,#kfaq .ftab th:first-child{text-align:left}
#kfaq .toc{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 6px}#kfaq .toc a{font-size:14px;padding:4px 10px;border-radius:999px;background:#EEF2FB;text-decoration:none}
.fsrc{font-size:14px;color:#4A5670}
</style>"""


def page(B, loaded):
    """(rel, html) of /karnataka-fda-sda/faq.html. B is the build module."""
    hit = next((x for x in loaded if x[0]['id'] == 'karnataka-fda-sda'), None)
    if not hit: return None, None
    conf, papers, questions = hit
    total, npapers = len(questions), len(papers)
    mk = B.MOCK_PACKS.get('karnataka-fda-sda') or {}
    nmocks = len({m['group'] for m in mk.get('mocks', []) if m.get('live')}) or 10
    price = B.PAY['pyq_price']
    secs = _sections(total, npapers, nmocks, price)
    nq = sum(len(s[2]) for s in secs)
    can = B.SITE_URL + '/' + REL
    toc = ('<nav class="toc" aria-label="Sections">' + ''.join(
        f'<a href="#s{i}"><span class="en">{B.esc(h)}</span><span class="kn" lang="kn">{B.esc(hk)}</span></a>'
        for i, (h, hk, _) in enumerate(secs, 1)) + '</nav>')
    out = []
    for i, (h, hk, items) in enumerate(secs, 1):
        out.append(f'<h2 id="s{i}"><span class="en">{B.esc(h)}</span><span class="kn" lang="kn">{B.esc(hk)}</span></h2>')
        for q, a, qk, ak in items:
            out.append(f'<details><summary><span class="en">{B.esc(q)}</span><span class="kn" lang="kn">{B.esc(qk)}</span></summary>'
                       f'<div class="en">{a}</div><div class="kn" lang="kn">{ak}</div></details>')
    faqld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "en",
             "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": _text(a)}}
                            for _, _, items in secs for q, a, _, _ in items]}
    src = (f'<p class="fsrc"><span class="en">Checked on {ASOF} against KEA\'s own notices on <a href="{KEA}" rel="nofollow">cetonline.karnataka.gov.in/kea</a>: '
           'the four notifications of 29 October 2026, the corrigendum and addenda of 1 December 2026 and the last-date extensions of 24 and '
           '30 November 2026. Topic counts are from KEA\'s six 2026 papers on this site. If anything here differs from a later KEA notice, follow KEA. '
           'Learn with Anil is not connected with KEA.</span>'
           f'<span class="kn" lang="kn">{ASOF_KN}ರಂದು ಕೆಇಎಯ ವೆಬ್‌ಸೈಟ್‌ನ ಅಧಿಕೃತ ಪ್ರಕಟಣೆಗಳೊಂದಿಗೆ ಪರಿಶೀಲಿಸಲಾಗಿದೆ: 29 ಅಕ್ಟೋಬರ್ 2026ರ ನಾಲ್ಕು ಅಧಿಸೂಚನೆಗಳು, '
           '1 ಡಿಸೆಂಬರ್ 2026ರ ತಿದ್ದುಪಡಿ ಮತ್ತು ಸೇರ್ಪಡೆ ಅಧಿಸೂಚನೆಗಳು, 24 ಮತ್ತು 30 ನವೆಂಬರ್ 2026ರ ದಿನಾಂಕ ವಿಸ್ತರಣೆ ಪ್ರಕಟಣೆಗಳು. ವಿಷಯವಾರು ಸಂಖ್ಯೆಗಳು ಈ ಸೈಟ್‌ನಲ್ಲಿರುವ '
           'ಕೆಇಎಯ 2026ರ ಆರು ಪತ್ರಿಕೆಗಳಿಂದ. ಕೆಇಎಯ ಮುಂದಿನ ಪ್ರಕಟಣೆ ಬೇರೆ ಹೇಳಿದರೆ ಅದನ್ನೇ ಅನುಸರಿಸಿ. ಲರ್ನ್ ವಿತ್ ಅನಿಲ್‌ಗೂ ಕೆಇಎಗೂ ಸಂಬಂಧವಿಲ್ಲ.</span></p>')
    more = (f'<h2><span class="en">Practise next</span><span class="kn" lang="kn">ಮುಂದೆ ಅಭ್ಯಾಸ</span></h2>'
            f'<p><a class="cta" href="{PB}pyqs.html"><span class="en">KEA 2026 previous papers</span><span class="kn" lang="kn">ಕೆಇಎ 2026 ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳು</span></a>'
            f'<a class="cta alt" href="{PB}mock-test.html"><span class="en">Vijaya FDA-SDA mocks</span><span class="kn" lang="kn">ವಿಜಯ ಅಣಕು ಪರೀಕ್ಷೆಗಳು</span></a>'
            f'<a class="cta alt" href="{PB}sectional-tests.html"><span class="en">Sectional tests</span><span class="kn" lang="kn">ವಿಭಾಗವಾರು ಪರೀಕ್ಷೆಗಳು</span></a>'
            f'<a class="cta alt" href="/kea-fda-sda-notification-2026.html"><span class="en">Notification 2026</span><span class="kn" lang="kn">ಅಧಿಸೂಚನೆ 2026</span></a></p>')
    switch = ('<div class="lswitch" role="group" aria-label="Language"><button type="button" data-l="en" aria-pressed="true">English</button>'
              '<button type="button" data-l="kn" aria-pressed="false" lang="kn">ಕನ್ನಡ</button></div>')
    js = """<script>(function(){var w=document.getElementById('kfaq'),bs=document.querySelectorAll('.lswitch button');
function set(l,save){w.className=l==='kn'?'lkn':'';bs.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-l')===l?'true':'false')});
if(save)try{localStorage.setItem('lwa-lang',l)}catch(e){}}
bs.forEach(function(b){b.addEventListener('click',function(){set(b.getAttribute('data-l'),true)})});
var l='en';try{l=new URLSearchParams(location.search).get('lang')||localStorage.getItem('lwa-lang')||'en'}catch(e){}set(l==='kn'?'kn':'en',false);
if(location.hash){var t=document.querySelector(location.hash);if(t&&t.tagName==='DETAILS')t.open=true}})();</script>"""
    title = 'KEA FDA SDA Exam 2027 FAQ: Hall Ticket, Kannada Test, Negative Marking, Cut-off, Salary (English & Kannada) | Learn with Anil'
    desc = (f'Karnataka FDA and SDA exam (KEA, January 2027) explained in English and Kannada: hall ticket, exam dates 8–17 January, Kannada '
            'language test exemption, the 5th circle negative-marking rule, syllabus and topic counts from KEA\'s 2026 papers, 371(J), age limit, '
            'cut-off, counselling, salary and probation. Checked against KEA\'s notices.')
    lede = (f'<span class="en">{nq} questions Karnataka FDA and SDA aspirants ask most, from the admit card to the salary, answered from KEA\'s '
            'own notifications and its 2026 papers. Tap a question to open the answer.</span>'
            f'<span class="kn" lang="kn">ಪ್ರವೇಶ ಪತ್ರದಿಂದ ವೇತನದವರೆಗೆ ಎಫ್‌ಡಿಎ, ಎಸ್‌ಡಿಎ ಆಕಾಂಕ್ಷಿಗಳು ಹೆಚ್ಚಾಗಿ ಕೇಳುವ {nq} ಪ್ರಶ್ನೆಗಳಿಗೆ ಕೆಇಎಯ ಅಧಿಸೂಚನೆ ಮತ್ತು 2026ರ '
            'ಪತ್ರಿಕೆಗಳ ಆಧಾರದ ಉತ್ತರಗಳು. ಉತ್ತರ ನೋಡಲು ಪ್ರಶ್ನೆಯ ಮೇಲೆ ಒತ್ತಿ.</span>')
    body = (CSS + f'<div id="kfaq"><p class="lede">{lede}</p>{switch}{toc}' + ''.join(out) + src + more + '</div>'
            + '<script type="application/ld+json">' + json.dumps(faqld, ensure_ascii=False).replace('</', '<\\/') + '</script>' + js)
    hero = '<h1>KEA FDA &amp; SDA exam: questions students ask, answered</h1>'
    html = B.static_page(0, title, desc, can, 'KEA FDA & SDA exam: questions students ask, answered', lede, body,
                         [('Home', B.SITE_URL + '/'), (conf['name'], B.SITE_URL + conf['pb']), ('FAQ', can)], conf, hero=hero)
    return REL, html
