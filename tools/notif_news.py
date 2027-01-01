"""Quick answers on the notification pages, and notification pages for the live exams that had none (Anil, 4 Nov 2026:
"upload the notifications on site on respective exams ... also masala questions like ... is the APPSC group-1 date extended?
... for all other exams").

apply(NOTIFS) adds 'faqs' (question, answer) lists to the existing pages and adds the new pages. notif_page() in build.py shows
them as "Quick answers" (FAQPage data too). Facts as of 4 November 2026; research notes with every source are in the project
doc claude/exam-news-pages.md. Where only news or coaching sites report something, the answer says so.

Update these answers when a board announces something (hall tickets, keys, extensions, exam dates).
"""
import os

ASOF = '4 November 2026'
UPSC_CAL = 'https://upsc.gov.in/sites/default/files/Calendar-Year-2027-Engl-200526.pdf'
TG_HM = ('https://websitenew.tgpsc.gov.in/preview/UFJFU1NOT1RFL05PVElGTi5fMDQtT0ctSE0tMjAyNi1NQU5BR0VSSE1XU1NCMjAyNjA5MTgxNzQ4MDEucGRm'
         'YWNjZXNzdGltZT0yMDI2LTEyLTE4r95v17a0y2d8i13v')
TG_AMVI = 'https://websitenew.tgpsc.gov.in/preview/RElSRUNUUkVDUlVJVE1FTlROT1RJLzMxLTIwMjItQU1WSS1OT1RJRk4yMDIyMTIzMTIwNTAzMi5wZGY=r95v17a0y2d8i13v'

# ---------------------------------------------------------------- Quick answers on the existing pages
FAQS = {
  'appsc-group-2-notification-2026.html': [
    ('Is the APPSC Group 2 notification 2026 out?', 'Yes. The brief notification No. 37/2026 came on 13 October 2026 (686 posts) and the detailed notification on 10 November 2026, with 720 posts: 471 executive and 249 non-executive.'),
    ('What is the last date for APPSC Group 2 2026?', '21 December 2026, 11:59 pm (extended from 11 December). Applications opened on 10 November on psc.ap.gov.in; you need your One Time Profile Registration (OTPR) first.'),
    ('Has the APPSC Group 2 last date been extended?', 'Yes. On 12 December 2026 APPSC extended it from 11 December to 21 December 2026 (11:59 pm) at candidates\' requests (Namasthe Telangana, Vaartha, 12 December). The screening test date, 21 February 2027, has not changed.'),
    ('When is the APPSC Group 2 screening test 2026?', 'Sunday 21 February 2027, offline on an OMR sheet. The Mains will be online; APPSC will announce its date separately.'),
    ('How many Deputy Tahsildar posts are there in Group 2 2026?', '203 Deputy Tahsildar posts and 176 Deputy MPDO posts, out of 720 in all.'),
    ('Why did Group 2 posts go up from 686 to 720?', 'Departments reported more vacancies before the detailed notification: 31 Junior Office Assistant posts were added, and a few counts changed (Deputy Tahsildar 200 → 203, Senior Accountant 90 → 91, Junior Accountant 48 → 47).'),
    ('Is the Group 2 exam pattern changed?', 'No. It is still a 150-mark screening test, then two 150-mark Mains papers, then a qualifying Computer Proficiency Test. Selection is on the Mains marks.'),
    ('Is there negative marking in APPSC Group 2?', 'Yes. One-third of a mark is deducted for each wrong answer.'),
    ('What is the APPSC Group 2 fee?', '₹250 application processing fee + ₹80 examination fee. The ₹80 is waived for SC, ST, BC, PwBD, ex-service, white-card and unemployed AP candidates (detailed notification, 10 November 2026).'),
    ('What is the age limit for APPSC Group 2 2026?', '18 to 44 years as on 1 July 2026, with 5 years of relaxation for SC, ST, BC and EWS and 10 years for persons with benchmark disabilities. Excise Sub-Inspector is 18 to 30, Municipal Commissioner from 21 and Sub-Registrar from 20.'),
    ('Can I correct my APPSC Group 2 application?', 'Yes, up to 7 days after the last date for applications, at ₹100 for each correction. Name, fee and age-relaxation details cannot be corrected.'),
  ],
  'appsc-group-1-notification-2026.html': [
    ('Can I still apply for APPSC Group 1 2026?', 'No. Applications for Group-I Services (Notification 07/2026) closed on 9 November 2026 at 11:59 pm. The last date had been extended once, from 27 October, and APPSC\'s web note said there would be no further extension.'),
    ('When is the APPSC Group 1 screening test 2026?', 'Tentatively on 24 January 2027 (Paper I and Paper II). The extension of the last date did not change it.'),
    ('When will the APPSC Group 1 hall ticket come?', 'Not announced yet. APPSC usually releases hall tickets on psc.ap.gov.in about one to two weeks before the exam, so expect them in January 2027. You need your OTPR ID and password to download it.'),
    ('How many posts are there in APPSC Group 1 2026?', '166. The brief notification (15 September 2026) said 163; the detailed notification of 6 October 2026 added one Deputy Collector, one Deputy Registrar and one Assistant Audit Officer post.'),
    ('What is the APPSC Group 1 application fee?', '₹250 application processing fee plus ₹120 examination fee (the exam fee is waived for the categories listed in the notification).'),
    ('Is there negative marking in the Group 1 screening test?', 'Yes. One-third of a mark is deducted for each wrong answer in both screening papers.'),
    ('Do Group 1 prelims marks count in the final merit?', 'No. The screening test only shortlists about 50 candidates per post for the Mains. The final merit is the Mains (750 marks) plus the interview (75 marks).'),
    ('I did OTPR but have no password. What do I do?', 'APPSC does not send one. Create it once on the candidate New User page with your OTPR ID (AP followed by 10 digits) and mobile number: 8 to 12 characters with a capital letter, a number and a special character. You will need it for the hall ticket.'),
  ],
  'appsc-analyst-grade-2-notification-2026.html': [
    ('Can I still apply for APPSC Analyst Grade-II?', 'The notification gave 13 October to 2 November 2026 (11:59 pm). A coaching website (Adda247) lists Analyst Grade-II among the APPSC posts whose last date was extended to 12 November 2026, but we could not confirm it from APPSC; check the candidate login on psc.ap.gov.in.'),
    ('When is the APPSC Analyst Grade-II exam?', 'Not announced yet. It will be a computer-based test (CBRT); APPSC will publish the date in a web note and the hall ticket.'),
    ('How many Analyst Grade-II posts are there?', '18, in the A.P. Pollution Control Board, under Notification 21/2026 of 13 October 2026.'),
    ('Who can apply for APPSC Analyst Grade-II?', 'Graduates in Chemistry, Biochemistry, Biology or Environmental Sciences, aged 18 to 44 on 1 July 2026 (with the usual relaxations).'),
    ('Is there negative marking in the Analyst Grade-II exam?', 'Yes. One-third of a mark is deducted for each wrong answer.'),
    ('What is the Analyst Grade-II salary?', 'Pay scale ₹48,440 – ₹1,37,220 a month.'),
  ],
  'appsc-assistant-environmental-engineer-notification-2026.html': [   # added 8 Nov 2026 (ASOF_PAGE)
    ('Can I still apply for APPSC Assistant Environmental Engineer?', 'No. APPSC\'s web note of 27 October 2026 extended the last date from 27 October to 9 November 2026 (11:59 pm), and applications closed then. No further extension was reported as of 11 November 2026.'),
    ('Was the APPSC AEE last date extended?', 'Yes, once: from 27 October to 9 November 2026, in the same web note that extended Group-I (Sakshi Education, 29 October; Andhra Jyothy, 28 October).'),
    ('When is the APPSC Assistant Environmental Engineer exam?', 'Not announced as of 11 November 2026. It will be a computer-based test (CBRT); APPSC will publish the date in a web note and the hall ticket.'),
    ('How many Assistant Environmental Engineer posts are there?', '41, including 1 carried forward, in the A.P. Pollution Control Board, under Notification 08/2026 of 6 October 2026.'),
    ('Who can apply for APPSC Assistant Environmental Engineer?', 'B.E./B.Tech. graduates in Civil, Mechanical, Chemical or Environmental Engineering (or AMIE Civil, Sections A and B), aged 18 to 44 on 1 July 2026 (with the usual relaxations).'),
    ('Is there negative marking in the Assistant Environmental Engineer exam?', 'Yes. One-third of a mark is deducted for each wrong answer.'),
    ('What is the Assistant Environmental Engineer salary?', 'Pay scale ₹57,100 – ₹1,47,760 a month.'),
  ],
  'appsc-fro-notification-2026.html': [
    ('Is the APPSC FRO last date extended?', 'Yes, as reported: from 5 November to 12 November 2026, 11:59 pm (Adda247 and Career Power). The EO Grade-III last date moved to the same day (Sakshi Education). We could not read APPSC\'s own web note, so apply well before 12 November.'),
    ('How many Forest Range Officer posts are there in 2026?', '5, including 1 carried forward (Notification 16/2026, 16 October 2026).'),
    ('What is the age limit for APPSC FRO?', '18 to 30 years on 1 July 2026, with the usual relaxations for reserved categories.'),
    ('When is the APPSC FRO exam 2026?', 'Not announced yet. It will be computer-based (CBRT); APPSC will announce the date later.'),
    ('Is there negative marking in APPSC FRO?', 'Yes. One-third of a mark is deducted for each wrong answer.'),
    ('Is there a walking test for FRO?', 'Yes. Candidates picked in the ratio 1:3 after the written test take a walking test and a medical test, and a qualifying Computer Proficiency Test.'),
  ],
  'appsc-eo-grade-3-notification-2026.html': [
    ('What is the last date for APPSC EO Grade-III?', '12 November 2026. The last date for Notification 23/2026 was first 5 November and has been extended to 12 November 2026 (Sakshi Education, 10 November 2026). Apply early: the website slows down on the last day.'),
    ('Is the APPSC EO last date extended again?', 'Only once, from 5 to 12 November 2026, as reported on 10 November 2026. Do not count on another extension.'),
    ('How many EO Grade-III posts are there?', '104, district-wise, in the A.P. Endowments Subordinate Service.'),
    ('Can a non-Hindu apply for APPSC EO Grade-III?', 'No. Under Section 29(3) of the A.P. Endowments Act, 1987, the Executive Officer must be a person professing the Hindu religion.'),
    ('When is the APPSC EO Grade-III exam?', 'Not announced yet. It will be computer-based (CBRT): Paper I General Studies & Mental Ability and Paper II Hindu Philosophy & Temple System, 150 marks each.'),
    ('Is there negative marking in the EO exam?', 'Yes. One-third of a mark is deducted for each wrong answer.'),
    ('What is the EO Grade-III salary?', 'Pay scale ₹25,220 – ₹80,910 a month.'),
  ],
  'ap-police-si-notification-2026.html': [
    ('Has the AP Police SI 2026 online application started?', 'Not yet, as far as we could find on 11 November 2026. SLPRB says it will announce the application dates in a press note on slprb.ap.gov.in.'),
    ('When is the AP Police SI exam 2026?', 'The Preliminary Written Test date has not been announced yet.'),
    ('How many SI posts are there in AP Police 2026?', '378: 253 SCT SI (Civil), 116 SCT Reserve SI (AR) and 9 SI in the Special Protection Force. SI (Communications) and SI (PTO) have a separate notification.'),
    ('Why do some websites say 2,050 AP Police posts?', 'That counts all six SLPRB notifications of 16 September 2026, not just this one: 378 SI + 60 SI Communications/PTO + 43 Scientific Assistants + 1,156 PC/Firemen/Warders + 200 PC Communications + 213 constable mechanics and drivers (as listed by Adda247 and FreeJobAlert).'),
    ('What is the age limit for AP SI 2026?', '21 to 29 years on 1 July 2026 (born between 2 July 1997 and 1 July 2005; the upper limit was raised by 2 years on 16 December 2026), relaxed by up to 5 years for SC, ST, BC and EWS candidates.'),
    ('Is there negative marking in the AP SI prelims?', 'No. No marks are deducted for wrong answers in the AP Police SI written tests.'),
    ('What are the qualifying marks for AP SI?', '40% for OC (and EWS), 35% for BC and 30% for SC and ST, in each paper.'),
  ],
  'ap-police-constable-notification-2026.html': [
    ('Has the AP Police Constable 2026 application started?', 'Not yet, as far as we could find on 11 November 2026. SLPRB will announce the online application dates in a press note on slprb.ap.gov.in.'),
    ('When is the AP Constable exam 2026?', 'The Preliminary Written Test date has not been announced yet.'),
    ('How many AP Police Constable posts are there in 2026?', '1,156 in this notification: 542 SCT PC (Civil), 285 SCT PC (AR), 158 Firemen, 150 Warders (Men) and 21 Warders (Women).'),
    ('What is the age limit for AP Constable 2026?', '18 to 26 years on 1 July 2026 for PC (Civil) and (AR), with the usual relaxations.'),
    ('Is there negative marking in the AP Constable exam?', 'No. No marks are deducted for wrong answers.'),
    ('Do the prelims marks count for selection?', 'No. The Preliminary Written Test is only qualifying (40% OC, 35% BC, 30% SC/ST). Selection is on the Final Written Examination.'),
  ],
  'ts-police-si-exam-date-hall-ticket-2026.html': [
    ('Is the TS SI 2026 preliminary key out?', 'Yes. TGPRB released it on 9 December 2026 on www.tgprb.in; objections (₹500 per question, in the candidate login) ran from 8 am on 10 December to 5 pm on 12 December 2026 and are now closed. The final key date is not announced yet.'),
    ('Was the TS Police SI exam held on 29 November?', 'Yes. The Preliminary Written Test was held on Sunday, 29 November 2026, at nearly 335 centres; 1,45,342 of 1,60,712 candidates wrote it (90.44%).'),
    ('When was the TS SI hall ticket 2026 released?', 'From 8 am on 22 November to 12 midnight on 28 November 2026, in the candidate login on www.tgprb.in (help: support@tslprb.in, 040-41895151).'),
    ('What is the TS SI exam timing?', '10 am to 1 pm. Candidates are let in one hour before the start; no one is admitted even one minute after 10 am.'),
    ('Is there negative marking in the TS SI prelims?', 'Yes. 0.2 of a mark is deducted for each wrong answer; an unanswered question gets zero.'),
    ('What are the qualifying marks for TS SI prelims?', '60 out of 200 for OC/EWS (30%), 50 for BC (25%), 40 for SC, ST and Ex-Servicemen (20%).'),
    ('How many candidates are writing TS SI 2026?', '1,60,712 candidates for 275 posts (TGPRB, 20 November 2026).'),
    ('Do the prelims marks count in the final selection?', 'No. The prelims only qualifies you for the physical tests; selection is on the Final Written Examination.'),
  ],
  'ts-police-si-answer-key-2026.html': [
    ('Is the TS SI answer key 2026 out?', 'Yes. TGPRB released its preliminary key on 9 December 2026 on www.tgprb.in. The Learn with Anil key for booklet D, with all 200 answers and a reason for each, is on this page; candidates with booklets A, B or C can match the questions by their first words.'),
    ('What is the last date for TS SI key objections?', 'It was 5 pm on Saturday, 12 December 2026; the window (opened 8 am on 10 December) has closed. No extension had been reported as of 13 December 2026.'),
    ('What is the objection fee for the TS SI key?', '₹500 per question, paid online. It is refunded if the expert committee accepts the objection. Upload supporting evidence as PDF or JPEG; one objection per question.'),
    ('How many candidates wrote the TS SI prelims 2026?', '1,45,342 of the 1,60,712 candidates (90.44%) wrote the test on 29 November 2026 at about 335 centres, as reported from the board\'s exam-day press release; it passed off peacefully.'),
    ('Which TS SI 2026 questions are doubtful?', 'In the Learn with Anil key, booklet D questions 91, 95, 155, 174 and 180 are marked as debatable; TGPRB may accept another answer or delete them after objections.'),
    ('How do I raise an objection to the TS SI key?', 'Log in on www.tgprb.in, open the objection web template, choose the question, give your reason, upload the evidence (PDF or JPEG) and pay ₹500 online. Manual or offline objections are not accepted.'),
    ('Is there a cut-off in the TS SI prelims?', 'No. Everyone who gets the qualifying mark of their category (60/50/40 out of 200) goes on to the physical tests.'),
    ('How many marks are needed to pass the TS SI prelims?', '60 for OC/EWS, 50 for BC, 40 for SC, ST and Ex-Servicemen, after the 0.2 negative mark.'),
    ('What was the highest score in the 2022 TS SI prelims?', '133 out of 200; the average was 47.25 and 46.8% of candidates qualified.'),
  ],
  'ts-police-si-key-2026-marks-checker.html': [
    ('How do I check my TS SI 2026 marks?', 'Register once on this page, mark the options you gave in the 29 November paper (tap them or type them as digits), and tap Show my marks. You see your score in every answer key on the page, with the 0.2 negative mark.'),
    ('Which answer keys are compared?', 'The Learn with Anil key for booklet D, and the keys of other institutes as they publish them, each with a link to its source. The official TGPRB preliminary key will be added when it comes out.'),
    ('I wrote booklet A, B or C. Can I use it?', 'Yes. The questions are the same in every booklet, in a different order. Until your booklet\'s order is added, each question is shown by its first words, so you find it in your booklet and tap the option you marked.'),
    ('Is my score final?', 'No. The final score depends on TGPRB\'s final key, which may delete questions or accept two answers. These keys give a close estimate.'),
  ],
  'upsc-epfo-apfc-answer-key-2026.html': [
    ('Is the UPSC EPFO APFC 2026 answer key out?', 'The Learn with Anil provisional key for Series B is on this page: all 120 answers of the 20 December 2026 paper, each with a reason, and as a free PDF. UPSC\'s official key is not out; UPSC usually publishes it only after the final result.'),
    ('How are marks counted in the UPSC EPFO APFC test?', 'Each of the 120 questions carries 2.5 marks (300 in all). One-third of that, about 0.83, is cut for each wrong answer; a question left blank loses nothing.'),
    ('Which EPFO APFC 2026 questions are doubtful?', 'In the Learn with Anil key, Series B questions 12, 15, 20, 29, 56, 85, 96, 115 and 119 are marked as debatable; the note under each gives the other possible answer.'),
    ('What is the expected cut-off for UPSC EPFO APFC 2026?', 'Our estimate is about 180–195 out of 300 for UR, 175–190 for EWS and OBC, 155–170 for SC and 150–165 for ST. In 2023, with 159 posts, UPSC\'s cut-off was 178.33 for UR; 2026 has only 80 posts. This is our estimate, not UPSC\'s.'),
    ('I wrote Series A, C or D. Can I use this key?', 'Yes. The questions are the same in every series, in a different order. Find each question by its first words and check the answer text, not only the option letter.'),
  ],
  'ts-police-constable-key-2026-marks-checker.html': [
    ('How do I check my TS Constable 2026 marks?', 'Register once on this page, mark the options you gave in the 20 December paper (tap them or type them as digits), and tap Show my marks. You see your score in every answer key on the page, with the 0.2 negative mark.'),
    ('Which answer keys are compared?', 'The Learn with Anil key for booklet B, and the keys of other institutes as they publish them, each with a link to its source. The official TGPRB preliminary key will be added when it comes out.'),
    ('I wrote booklet A, C or D. Can I use it?', 'Yes. The questions are the same in every booklet, in a different order. Until your booklet\'s order is added, each question is shown by its first words, so you find it in your booklet and tap the option you marked.'),
    ('Is my score final?', 'No. The final score depends on TGPRB\'s final key, which may delete questions or accept two answers. These keys give a close estimate.'),
  ],
  'ts-police-constable-exam-date-hall-ticket-2026.html': [
    ('Is the TS Police Constable prelims 2026 over?', 'Yes. TGPRB held it on Sunday, 20 December 2026, from 10 am to 1 pm, at about 920 centres.'),
    ('When will the TS Constable key 2026 come?', 'TGPRB said in a few days, on www.tgprb.in; no date is announced. Our own key for booklet B is on the TS Police Constable answer key page (linked on this page).'),
    ('Do I still need the TS Constable hall ticket?', 'Yes, keep it safe until the recruitment is over. The download window closed at midnight on 19 December 2026.'),
    ('How many posts are there in TS Police Constable 2026?', '7,112, including 3,697 PC (Civil), 1,052 PC (AR), 1,380 TGSP constables and 751 Fire Fighters.'),
    ('Is there negative marking in the TS Constable exam?', 'Yes. 0.2 of a mark is deducted for each wrong answer.'),
    ('What are the qualifying marks for TS Constable prelims?', '60 out of 200 for OC/EWS, 50 for BC, 40 for SC, ST, Ex-Servicemen and Home Guards.'),
    ('How many candidates wrote TS Constable 2026?', '3,56,201 of 3,89,246 candidates (91.51%), at about 920 centres across Telangana.'),
  ],
  'ts-police-constable-answer-key-2026.html': [
    ('Is the TS Constable answer key 2026 out?', 'The Learn with Anil key for booklet B is on this page: all 200 answers of the 20 December 2026 paper, each with a reason, and as a free PDF. TGPRB\'s official preliminary key is not out yet.'),
    ('When will the official TS Constable key come?', 'TGPRB has not announced a date; on the exam day (20 December 2026) the board said it will be on www.tgprb.in in a few days. For the SI exam of 29 November 2026 the preliminary key came on 9 December, ten days later; in 2022 the constable key came two days after the exam.'),
    ('How many candidates wrote the TS Constable prelims 2026?', '3,56,201 of 3,89,246 registered candidates (91.51%) on 20 December 2026, as reported by NTV Telugu and Disha Daily; Vikarabad had the highest attendance (94.77%) and Rangareddy the lowest (88.34%).'),
    ('Which TS Constable 2026 questions are doubtful?', 'In the Learn with Anil key, booklet B questions 19, 26, 33, 55, 79, 81, 87, 158, 170, 176, 193 and 198 are marked as debatable; TGPRB may accept another answer or delete some of them after objections.'),
    ('I wrote booklet A, C or D. Can I use this key?', 'Yes. The questions are the same in every booklet, in a different order. Find each question by its first words in the list and check the answer text, not only the option number.'),
    ('Is there a cut-off in the TS Constable prelims?', 'No. Everyone who reaches the qualifying mark (60/50/40 out of 200) goes on to the physical tests.'),
    ('What was the highest score in the 2022 TS Constable prelims?', '141 out of 200; the average was 41.16 and 31.4% qualified.'),
    ('What is the expected cut-off for the TS Police Constable prelims 2026?', 'The prelims cut-off is the qualifying mark: 60 of 200 for OC and EWS, 50 for BC and 40 for SC, ST, Ex-Servicemen and Home Guards. There is no merit cut-off. By our key, 15 marks more than your minimum (75, 65 or 55) is safe even if all 12 debatable questions go against you.'),
  ],
}

# ---------------------------------------------------------------- new notification pages
NEW = {
  'upsc-cse-2027-notification.html': dict(
    exam='upsc-prelims', board='UPSC', site='upsc.gov.in', crumb='CSE 2027 Notification',
    title='UPSC CSE 2027 Notification (13 January), Prelims Date 23 May 2027, Eligibility, Attempts, Pattern & PYQs | Learn with Anil',
    desc='UPSC Civil Services 2027: notification scheduled for 13 January 2027, apply by 2 February, Prelims on Sunday 23 May 2027 and Mains from 20 August 2027 '
         '(UPSC Calendar 2027). Age 21–32, attempts, fee, the Prelims and Mains pattern, CSE 2026 vacancies, and previous year papers with answers.',
    h1='UPSC CSE 2027: Prelims on Sunday, 23 May 2027',
    lede='UPSC\'s Calendar of Examinations 2027 schedules the Civil Services (Preliminary) Examination 2027 for Sunday, 23 May 2027. The notification is due on '
         '13 January 2027 with applications until 2 February 2027, and the Mains begin on 20 August 2027. Vacancies come with the notification. Below: the dates, '
         'eligibility and attempts, the pattern, and the Prelims and Mains previous papers.',
    hi='UPSC सिविल सेवा (प्रारंभिक) परीक्षा 2027: रविवार, 23 मई 2027। अधिसूचना 13 जनवरी 2027 को, आवेदन 2 फरवरी 2027 तक, मुख्य परीक्षा 20 अगस्त 2027 से (UPSC कैलेंडर 2027)।',
    pdf=UPSC_CAL, pdfname='UPSC Calendar of Examinations / Recruitment Tests 2027 (issued May 2026)',
    more_src=[('https://www.freepressjournal.in/education/upsc-releases-2027-examination-calendar-civil-services-prelims-on-may-23-mains-from-august-20-download-pdf-now', 'Free Press Journal, UPSC 2027 calendar'),
              ('https://www.deccanchronicle.com/education/upsc-issues-civil-services-examination-2026-notification-933-vacancies-announced-1934923', 'Deccan Chronicle, CSE 2026 notification (933 vacancies)'),
              ('https://www.upsc.gov.in/sites/default/files/WR-CSM-2026-Engl-RollList-05112026.pdf', 'UPSC, CSE Mains 2026 result (roll-number list, 5 November 2026)')],
    related=['upsc-capf-2027-notification.html', 'upsc-epfo-apfc-2026-notification.html'],
    no_practice=True,
    sections=[
      ('Important dates (UPSC Calendar 2027)', 'table', [
        ('Notification', '13 January 2027 (scheduled)'), ('Last date to apply', '2 February 2027'),
        ('Preliminary Examination', 'Sunday, 23 May 2027 (one day; also the IFoS screening)'), ('Main Examination', 'From 20 August 2027 (5 days)'),
        ('Vacancies', 'Announced with the notification'), ('Apply at', 'upsconline.gov.in')]),
      ('', 'note', 'UPSC\'s calendar says the dates can change. In 2026 the notification came out on 4 February 2026, about three weeks after its calendar date, '
                   'while the Prelims stayed on the calendar date (24 May 2026). So plan for 23 May 2027, but watch upsc.gov.in for the notification.'),
      ('CSE 2026 for reference', 'table', [
        ('Notification', '4 February 2026'), ('Vacancies', 'About 933 (including 33 for persons with benchmark disabilities)'),
        ('Prelims', '24 May 2026'), ('Qualified for the Mains', '13,343 (result of June 2026)'), ('Mains', 'Began 21 August 2026'), ('Mains result', '5 November 2026: 2,526 candidates qualified for the interview (personality test)'), ('DAF-II (online)', '11 to 25 November 2026, till 6 pm (as reported)'), ('Interviews', 'Schedule not announced as of 11 November 2026')]),
      ('Who can apply (CSE 2026 rules; the 2027 notification will confirm)', 'list', [
        'A bachelor\'s degree from a recognised university. Final-year students may apply for the Prelims but must pass before the Mains application.',
        'Age 21 to 32 years on 1 August of the exam year, with 5 more years for SC/ST, 3 for OBC (non-creamy layer) and 10 for persons with benchmark disabilities.',
        'Attempts: 6 for General/EWS, 9 for OBC and PwBD, no limit for SC/ST up to the upper age limit.',
        'Fee ₹100; women, SC, ST and PwBD candidates pay nothing.']),
      ('Exam pattern', 'table+', (['Stage', 'Papers', 'Marks'], [
        ('Prelims Paper I', 'General Studies: 100 questions, 2 hours', '200 (counts for the Prelims cut-off)'),
        ('Prelims Paper II (CSAT)', '80 questions, 2 hours', '200 (qualifying: 33%)'),
        ('Mains', 'Essay, GS I–IV, Optional Papers I–II (250 each) + two qualifying language papers', '1,750'),
        ('Interview (Personality Test)', '', '275'), ('Final merit', 'Mains + Interview', '2,025')])),
      ('', 'note', 'One-third of the marks of a question is deducted for each wrong answer in both Prelims papers, including CSAT.'),
      ('Start with the previous papers', 'html',
       '<p>Practise the real UPSC papers with UPSC\'s answer keys and explanations in English and Hindi: '
       '<a href="/upsc-prelims/pyqs.html">UPSC Prelims GS and CSAT previous papers</a> · <a href="/upsc-cse/mains-pyqs/">UPSC Mains GS 1–4 PYQs with model answers</a> · '
       '<a href="/upsc-cse/">UPSC CSE hub</a></p>'),
    ],
    faqs=[
      ('Is the UPSC CSE 2027 notification out?', 'No, not as of 11 November 2026. UPSC\'s Calendar 2027 schedules it for 13 January 2027. In 2026 the notification came about three weeks after its calendar date, so a short delay is possible.'),
      ('When is UPSC Prelims 2027?', 'Sunday, 23 May 2027, as per UPSC\'s Calendar 2027.'),
      ('Has the UPSC 2027 exam date changed?', 'No change has been announced as of 11 November 2026. UPSC says calendar dates can change if circumstances require, so check upsc.gov.in.'),
      ('When does UPSC Mains 2027 start?', '20 August 2027, over 5 days.'),
      ('What is the last date to apply for UPSC CSE 2027?', '2 February 2027 as per the calendar; the notification will give the final date.'),
      ('How many vacancies are there in UPSC CSE 2027?', 'Not announced yet; they come with the notification. CSE 2026 had about 933 (CSE 2025: 979).'),
      ('Is the UPSC Mains 2026 result out?', 'Yes. UPSC declared the CSE Mains 2026 result on 5 November 2026: 2,526 candidates qualified for the personality test (interview). Qualified candidates fill the Detailed Application Form (DAF-II) online from 11 to 25 November 2026, till 6 pm (as reported by Indian Masterminds and Dainik Jagran). UPSC will announce the interview schedule and e-summon letters on upsc.gov.in.'),
      ('How many attempts are allowed in UPSC CSE?', '6 for General and EWS, 9 for OBC and PwBD, and no limit for SC/ST up to the upper age limit (37).'),
      ('Is there negative marking in CSAT?', 'Yes. One-third of the question\'s marks is deducted for a wrong answer in both GS Paper I and CSAT. CSAT is only qualifying (33%), but wrong answers can still make you fail it.'),
    ]),
  'upsc-capf-2027-notification.html': dict(
    exam='upsc-capf', board='UPSC', site='upsc.gov.in', crumb='CAPF AC 2027 Notification',
    title='UPSC CAPF AC 2027 Notification (17 February), Exam Date 4 July 2027, Age Limit, Pattern & Previous Papers | Learn with Anil',
    desc='UPSC CAPF (Assistant Commandants) 2027: notification scheduled for 17 February 2027, apply by 9 March, exam on Sunday 4 July 2027 (UPSC Calendar 2027). '
         'Age 20–25, fee, Paper I and Paper II pattern with negative marking, 2026 vacancies (349) and CAPF previous year papers with answers in English and Hindi.',
    h1='UPSC CAPF AC 2027: exam on Sunday, 4 July 2027',
    lede='UPSC\'s Calendar 2027 schedules the Central Armed Police Forces (Assistant Commandants) Examination 2027 for Sunday, 4 July 2027, earlier than in 2026 '
         '(19 July). The notification is due on 17 February 2027, with applications until 9 March 2027. Below: the dates, eligibility, the pattern, the 2026 vacancies '
         'and the CAPF previous papers.',
    hi='UPSC CAPF (असिस्टेंट कमांडेंट) परीक्षा 2027: रविवार, 4 जुलाई 2027। अधिसूचना 17 फरवरी 2027 को, आवेदन 9 मार्च 2027 तक (UPSC कैलेंडर 2027)।',
    pdf=UPSC_CAL, pdfname='UPSC Calendar of Examinations / Recruitment Tests 2027 (issued May 2026)',
    more_src=[('https://news.careers360.com/upsc-exam-calendar-2027-out-upsc-gov-in-cse-ifs-prelims-on-may-23-recruitment-exam-nda-na-cds-ii/amp', 'Careers360, UPSC 2027 calendar'),
              ('https://www.freepressjournal.in/education/want-to-apply-for-upsc-capf-2026-registration-begins-for-349-assistant-commandant-post-now-at-upsconlinenicin-check-details-here', 'Free Press Journal, CAPF 2026 (349 posts)')],
    related=['upsc-cse-2027-notification.html', 'upsc-epfo-apfc-2026-notification.html'],
    sections=[
      ('Important dates (UPSC Calendar 2027)', 'table', [
        ('Notification', '17 February 2027 (scheduled)'), ('Last date to apply', '9 March 2027'), ('Written examination', 'Sunday, 4 July 2027'),
        ('Vacancies', 'Announced with the notification'), ('Apply at', 'upsconline.gov.in')]),
      ('CAPF 2026 for reference', 'table', [
        ('Notification', '20 February 2026'), ('Written examination', '19 July 2026'),
        ('Vacancies', '349: BSF 108, CRPF 106, CISF 70, SSB 53, ITBP 12')]),
      ('Who can apply (2026 rules; the 2027 notification will confirm)', 'list', [
        'A bachelor\'s degree from a recognised university; final-year students may apply.',
        'Age 20 to 25 years on 1 August of the exam year; 5 more years for SC/ST, 3 for OBC, and relaxations for ex-servicemen and central government servants.',
        'Men and women can apply. Physical standards (2026): men 165 cm, chest 81 cm with 5 cm expansion, 50 kg; women 157 cm, 46 kg.',
        'Fee ₹200; women, SC and ST candidates pay nothing.']),
      ('Exam pattern', 'table+', (['Paper', 'Type', 'Marks · time'], [
        ('Paper I: General Ability and Intelligence', 'Objective (MCQ)', '250 · 2 hours, 10 am – 12 noon'),
        ('Paper II: General Studies, Essay and Comprehension', 'Descriptive', '200 · 3 hours, 2 – 5 pm'),
        ('Physical tests and medical', 'Qualifying', '—'), ('Interview / Personality Test', '', '150')])),
      ('', 'note', 'Negative marking: one-third of the marks of a question for each wrong answer, in Paper I only. Paper II is evaluated only for candidates who reach the Paper I minimum.'),
    ],
    faqs=[
      ('Is the UPSC CAPF 2027 notification out?', 'No, not as of 11 November 2026. It is scheduled for 17 February 2027 in UPSC\'s Calendar 2027.'),
      ('When is the UPSC CAPF AC 2027 exam?', 'Sunday, 4 July 2027.'),
      ('Has the CAPF 2027 exam date changed?', 'No change has been announced as of 11 November 2026. Note it is two weeks earlier than the 2026 exam (19 July 2026).'),
      ('What is the last date to apply for CAPF 2027?', '9 March 2027 as per the calendar.'),
      ('How many vacancies are there in CAPF 2027?', 'Not announced yet. CAPF 2026 had 349 (BSF 108, CRPF 106, CISF 70, SSB 53, ITBP 12).'),
      ('What is the age limit for UPSC CAPF AC?', '20 to 25 years on 1 August of the exam year, plus 5 years for SC/ST and 3 for OBC.'),
      ('Is there negative marking in UPSC CAPF?', 'Yes, one-third of the question\'s marks in Paper I (objective). Paper II is descriptive.'),
      ('Can women apply for UPSC CAPF AC?', 'Yes. Women are eligible and pay no fee.'),
    ]),
  'upsc-cds-2027-notification.html': dict(
    exam='upsc-cds', board='UPSC', site='upsc.gov.in', crumb='CDS (I) 2027 Notification',
    title='UPSC CDS (I) 2027 Notification (2 December 2026), Exam Date 11 April 2027, Age Limit, Pattern & Previous Papers | Learn with Anil',
    desc='UPSC CDS (I) 2027: notification scheduled for 2 December 2026, apply by 22 December, exam on Sunday 11 April 2027 with NDA & NA (I) (UPSC Calendar 2027). '
         'Academies, age limits, fee, the three-paper pattern with negative marking, CDS (I) 2026 vacancies (451) and CDS previous year papers with answers.',
    h1='UPSC CDS (I) 2027: exam on Sunday, 11 April 2027',
    lede='UPSC\'s Calendar 2027 schedules the Combined Defence Services Examination (I) 2027 for Sunday, 11 April 2027, the same day as NDA & NA (I) 2027. '
         'The notification is due on 2 December 2026, with applications until 22 December 2026. CDS (II) 2027 follows on 19 September 2027. Below: the dates, '
         'eligibility, the pattern, the 2026 vacancies and the CDS previous papers.',
    hi='UPSC CDS (I) 2027 परीक्षा: रविवार, 11 अप्रैल 2027। अधिसूचना 2 दिसंबर 2026 को, आवेदन 22 दिसंबर 2026 तक (UPSC कैलेंडर 2027)।',
    pdf=UPSC_CAL, pdfname='UPSC Calendar of Examinations / Recruitment Tests 2027 (issued May 2026)',
    more_src=[('https://www.businesstoday.in/education/exams/story/upsc-cse-2027-schedule-out-commission-releases-full-calendar-for-the-year-check-here-532625-2026-05-21', 'Business Today, UPSC 2027 calendar'),
              ('https://www.outlookindia.com/education/upsc-cds-1-2026-notification-released-451-vacancies-deadline-december-30-2025', 'Outlook, CDS (I) 2026 (451 vacancies)')],
    related=['upsc-capf-2027-notification.html', 'upsc-cse-2027-notification.html'],
    sections=[
      ('Important dates (UPSC Calendar 2027)', 'table', [
        ('Notification', '2 December 2026 (scheduled)'), ('Last date to apply', '22 December 2026'), ('Written examination', 'Sunday, 11 April 2027'),
        ('CDS (II) 2027', 'Notification 12 May 2027; exam 19 September 2027'), ('Apply at', 'upsconline.gov.in')]),
      ('CDS (I) 2026 for reference', 'table', [
        ('Notification', '10 December 2025'), ('Written examination', '12 April 2026'),
        ('Vacancies', '451: IMA 100, INA 26, AFA 32, OTA 275 (men) and 18 (women)')]),
      ('Who can apply (2026 rules; the 2027 notification will confirm)', 'list', [
        'IMA and OTA: a bachelor\'s degree. INA: a degree in engineering. AFA: a degree with Physics and Mathematics at 10+2, or a bachelor\'s in engineering. Final-year students may apply.',
        'Age: IMA and INA 19 to 24 years; AFA 20 to 24 years; OTA 19 to 25 years (exact birth-date windows are given in the notification).',
        'IMA, INA and AFA: men only (unmarried for IMA and INA). OTA: unmarried men and women.',
        'Fee ₹200; women, SC and ST candidates pay nothing.']),
      ('Exam pattern', 'table+', (['Paper', 'Questions · marks', 'Time'], [
        ('English', '120 · 100', '2 hours'), ('General Knowledge', '120 · 100', '2 hours'),
        ('Elementary Mathematics (IMA, INA, AFA only)', '100 · 100', '2 hours'), ('SSB interview', 'IMA, INA, AFA 300 · OTA 200', '—')])),
      ('', 'note', 'Negative marking: one-third of the marks of a question for each wrong answer. OTA candidates take only English and General Knowledge (200 marks).'),
    ],
    faqs=[
      ('Is the UPSC CDS (I) 2027 notification out?', 'Not as of 27 November 2026. It is scheduled for 2 December 2026 in UPSC\'s Calendar 2027.'),
      ('When is the UPSC CDS (I) 2027 exam?', 'Sunday, 11 April 2027, the same day as NDA & NA (I) 2027.'),
      ('What is the last date to apply for CDS (I) 2027?', '22 December 2026 as per the calendar.'),
      ('How many vacancies are there in CDS (I) 2027?', 'Not announced yet. CDS (I) 2026 had 451: IMA 100, INA 26, AFA 32, OTA 275 men and 18 women.'),
      ('What is the age limit for UPSC CDS?', 'IMA and INA 19 to 24 years, AFA 20 to 24, OTA 19 to 25, counted from the birth-date window in each notification.'),
      ('Is there negative marking in UPSC CDS?', 'Yes, one-third of the question\'s marks for each wrong answer, in all three papers.'),
      ('Can women apply for UPSC CDS?', 'Yes, for the Officers\' Training Academy (OTA), and they pay no fee.'),
    ]),
  'upsc-ese-2027-notification.html': dict(
    exam='upsc-ese', board='UPSC', site='upsc.gov.in', crumb='ESE 2027 Notification',
    title='UPSC ESE 2027 Notification (480 Vacancies), Prelims on 31 January 2027, Eligibility, Pattern & Previous Papers | Learn with Anil',
    desc='UPSC Engineering Services (ESE/IES) 2027: Exam Notice 02/2027-ENGG of 16 September 2026, about 480 vacancies, applications closed 6 October 2026, '
         'Prelims on Sunday 31 January 2027 and Mains on 18 June 2027. Eligibility, age limit, fee, the Prelims and Mains pattern and ESE Paper I previous papers with answers.',
    h1='UPSC ESE 2027: Prelims on Sunday, 31 January 2027',
    lede='UPSC issued the Engineering Services Examination 2027 notification (Exam Notice No. 02/2027-ENGG) on 16 September 2026 for about 480 vacancies in '
         'Civil, Mechanical, Electrical, and Electronics & Telecommunication Engineering. Applications closed on 6 October 2026. The Preliminary (Stage-I) '
         'examination is on Sunday, 31 January 2027, and the Mains (Stage-II) on 18 June 2027. Below: the dates, eligibility, the pattern and the ESE previous papers.',
    hi='UPSC इंजीनियरिंग सेवा (ESE) 2027: प्रारंभिक परीक्षा रविवार, 31 जनवरी 2027 को; अधिसूचना 16 सितंबर 2026 (परीक्षा सूचना 02/2027-ENGG), लगभग 480 रिक्तियाँ।',
    pdf='https://www.upsc.gov.in/uploads/2026/09/Notif-ESEP-2027-Engl-160926.pdf', pdfname='UPSC Exam Notice No. 02/2027-ENGG, Engineering Services (Preliminary) Examination 2027 (16 September 2026)',
    more_src=[('https://www.upsc.gov.in/active-examinations/engineering-services-preliminary-examination-2027/', 'UPSC, ESE (Preliminary) 2027 page and time table'),
              ('https://news.careers360.com/upsc-ese-notification-2027-out-application-closes-october-6-480-vacancy-eligibility-syllabus-exam-date-upsconline-nic-in', 'Careers360, ESE 2027 notification (480 vacancies)')],
    related=['upsc-cse-2027-notification.html', 'upsc-capf-2027-notification.html'],
    sections=[
      ('Important dates', 'table', [
        ('Notification (Exam Notice 02/2027-ENGG)', '16 September 2026'), ('Last date to apply', '6 October 2026, 6 PM (closed)'),
        ('Preliminary (Stage-I) examination', 'Sunday, 31 January 2027 (time table issued 10 November 2026)'), ('Main (Stage-II) examination', '18 June 2027'),
        ('Vacancies', 'About 480, including PwBD vacancies'), ('Official site', 'upsc.gov.in')]),
      ('Who can apply (check the notification for the full rules)', 'list', [
        'A degree in engineering from a recognised university, or an equivalent qualification listed in the notification; final-year students may apply.',
        'Age: 21 to 30 years on 1 January 2027, with the usual relaxations (for example 5 years for SC/ST and 3 years for OBC).',
        'Fee ₹200; women, SC, ST and PwBD candidates pay nothing.']),
      ('Exam pattern', 'table+', (['Stage · paper', 'Questions · marks', 'Time'], [
        ('Prelims Paper I: General Studies and Engineering Aptitude (all branches)', '100 · 200', '2 hours'),
        ('Prelims Paper II: Civil, Mechanical, Electrical or E&T Engineering', '150 · 300', '3 hours'),
        ('Mains Papers I and II: the branch subject (conventional)', '300 + 300', '3 hours each'),
        ('Personality test', '200', '—')])),
      ('', 'note', 'Negative marking in Prelims: one-third of the marks of a question for each wrong answer. Prelims marks count in the final merit along with Mains and the personality test.'),
    ],
    faqs=[
      ('When is the UPSC ESE Prelims 2027 exam?', 'Sunday, 31 January 2027, as per UPSC\'s notification and time table.'),
      ('How many vacancies are there in ESE 2027?', 'About 480, across Civil, Mechanical, Electrical, and Electronics & Telecommunication Engineering.'),
      ('Can I still apply for ESE 2027?', 'No. Applications closed on 6 October 2026.'),
      ('What is the age limit for UPSC ESE 2027?', '21 to 30 years on 1 January 2027, with relaxations for reserved categories.'),
      ('Is there negative marking in UPSC ESE Prelims?', 'Yes, one-third of the question\'s marks for each wrong answer, in both papers.'),
      ('Where can I practise ESE previous papers?', 'Learn with Anil has ESE Prelims Paper I (General Studies and Engineering Aptitude) from 2022 to 2026 with answers and explanations.'),
    ]),
  'upsc-nda-2027-notification.html': dict(
    exam='upsc-nda', board='UPSC', site='upsc.gov.in', crumb='NDA & NA (I) 2027 Notification',
    title='UPSC NDA & NA (I) 2027 Notification (2 December 2026), Exam Date 11 April 2027, Age Limit, Pattern & Previous Papers | Learn with Anil',
    desc='UPSC NDA & NA (I) 2027: notification scheduled for 2 December 2026, apply by 22 December, exam on Sunday 11 April 2027 with CDS (I) (UPSC Calendar 2027). '
         'Eligibility, fee, the Maths and GAT pattern with negative marking, NDA (I) 2026 vacancies (394) and NDA previous year papers with answers.',
    h1='UPSC NDA & NA (I) 2027: exam on Sunday, 11 April 2027',
    lede='UPSC\'s Calendar 2027 schedules the National Defence Academy and Naval Academy Examination (I) 2027 for Sunday, 11 April 2027, the same day as CDS (I) 2027. '
         'The notification is due on 2 December 2026, with applications until 22 December 2026. NDA & NA (II) 2027 follows on 19 September 2027. Below: the dates, '
         'eligibility, the pattern, the 2026 vacancies and the NDA previous papers.',
    hi='UPSC NDA और NA (I) 2027 परीक्षा: रविवार, 11 अप्रैल 2027। अधिसूचना 2 दिसंबर 2026 को, आवेदन 22 दिसंबर 2026 तक (UPSC कैलेंडर 2027)।',
    pdf=UPSC_CAL, pdfname='UPSC Calendar of Examinations / Recruitment Tests 2027 (issued May 2026)',
    more_src=[('https://www.businesstoday.in/education/exams/story/upsc-cse-2027-schedule-out-commission-releases-full-calendar-for-the-year-check-here-532625-2026-05-21', 'Business Today, UPSC 2027 calendar'),
              ('https://www.freepressjournal.in/education/upsc-releases-nda-na-i-2026-notification-for-394-posts-at-upsconlinenicin-check-details-here', 'Free Press Journal, NDA & NA (I) 2026 (394 vacancies)')],
    related=['upsc-cds-2027-notification.html', 'upsc-capf-2027-notification.html'],
    sections=[
      ('Important dates (UPSC Calendar 2027)', 'table', [
        ('Notification', '2 December 2026 (scheduled)'), ('Last date to apply', '22 December 2026'), ('Written examination', 'Sunday, 11 April 2027'),
        ('NDA & NA (II) 2027', 'Notification 12 May 2027; exam 19 September 2027'), ('Apply at', 'upsconline.gov.in')]),
      ('NDA & NA (I) 2026 for reference', 'table', [
        ('Notification', '10 December 2025'), ('Written examination', '12 April 2026'),
        ('Vacancies', '394: Army 208, Navy 42, Air Force 120 (Flying 92, Ground Duties Tech 18, Non-Tech 10), Naval Academy 10+2 Cadet Entry 24')]),
      ('Who can apply (2026 rules; the 2027 notification will confirm)', 'list', [
        'Unmarried men and women, aged about 16½ to 19½ (the exact birth-date window is given in each notification).',
        'Army wing: Class 12 pass or appearing. Navy, Air Force and the Naval Academy 10+2 Cadet Entry: Class 12 with Physics, Chemistry and Mathematics.',
        'Fee ₹100; women, SC and ST candidates and wards of JCOs/NCOs/ORs pay nothing.']),
      ('Exam pattern', 'table+', (['Paper', 'Questions · marks', 'Time'], [
        ('Mathematics', '120 · 300', '2½ hours'), ('General Ability Test (Part A English 50 Q, Part B General Knowledge 100 Q)', '150 · 600', '2½ hours'),
        ('SSB interview', '900', '—')])),
      ('', 'note', 'Negative marking: one-third of the marks of a question for each wrong answer, in both papers.'),
    ],
    faqs=[
      ('Is the UPSC NDA (I) 2027 notification out?', 'Not as of 27 November 2026. It is scheduled for 2 December 2026 in UPSC\'s Calendar 2027.'),
      ('When is the UPSC NDA (I) 2027 exam?', 'Sunday, 11 April 2027, the same day as CDS (I) 2027.'),
      ('What is the last date to apply for NDA (I) 2027?', '22 December 2026 as per the calendar.'),
      ('How many vacancies are there in NDA (I) 2027?', 'Not announced yet. NDA & NA (I) 2026 had 394: Army 208, Navy 42, Air Force 120 and Naval Academy 24.'),
      ('Is there negative marking in UPSC NDA?', 'Yes, one-third of the question\'s marks for each wrong answer, in Mathematics and the General Ability Test.'),
      ('Can girls apply for UPSC NDA?', 'Yes. Unmarried women are eligible for all wings, and they pay no fee.'),
    ]),
  'upsc-epfo-apfc-2026-notification.html': dict(
    exam='upsc-epfo', board='UPSC', site='upsc.gov.in', crumb='EPFO APFC 2026',
    title='UPSC EPFO APFC 2026: Exam on 20 December, 80 Posts, Admit Card, Pattern – and Is the EO/AO Notification Out? | Learn with Anil',
    desc='UPSC EPFO 2026: Assistant Provident Fund Commissioner (APFC), 80 posts (Special Advt. 52/2026), Recruitment Test on Sunday 20 December 2026. Admit card, '
         'pattern (120 Q, 300 marks, 1/3 negative), age, interview weightage 75:25, the EO/AO and PA status, and EPFO previous papers with answers.',
    h1='UPSC EPFO APFC 2026: Recruitment Test on Sunday, 20 December',
    lede='UPSC\'s EPFO notification for 2026 is for Assistant Provident Fund Commissioner only: 80 posts under Special Advertisement No. 52/2026 (August 2026). '
         'Applications closed on 14 September 2026 and the pen-and-paper Recruitment Test is on Sunday, 20 December 2026. There is no EO/AO or PA advertisement this year. '
         'Below: the dates, the pattern, eligibility and the EPFO previous papers.',
    hi='UPSC EPFO APFC 2026: 80 पद (विशेष विज्ञापन 52/2026), भर्ती परीक्षा रविवार, 20 दिसंबर 2026। इस वर्ष EO/AO या PA का कोई विज्ञापन नहीं।',
    pdf='https://upsc.gov.in/sites/default/files/AdvtNo-52-2026-Special-Engl-210826.pdf', pdfname='UPSC Special Advertisement No. 52/2026 (APFC, EPFO), August 2026',
    more_src=[('https://www.freepressjournal.in/education/upsc-epfo-apfc-recruitment-2026-notification-out-for-80-posts-at-upscgovin-apply-from-august-22', 'Free Press Journal, APFC 2026 (80 posts)'),
              ('https://prepp.in/upsc-epfo-exam', 'Prepp, EPFO 2026 dates and the EO/AO status')],
    related=['upsc-epfo-apfc-answer-key-2026.html', 'upsc-cse-2027-notification.html', 'upsc-capf-2027-notification.html'],
    sections=[
      ('Important dates', 'table', [
        ('Advertisement', 'Special Advt. No. 52/2026, August 2026'), ('Online applications', '22 August to 14 September 2026 (extended from 11 September; closed)'),
        ('Recruitment Test', 'Sunday, 20 December 2026, pen and paper (OMR)'), ('Admit card', 'On upsc.gov.in before the test (usually 1–3 weeks before); not sent by post'),
        ('Interview', 'After the test result')]),
      ('Posts', 'table', [
        ('Post', 'Assistant Provident Fund Commissioner, EPFO (Ministry of Labour & Employment)'), ('Vacancies', '80: UR 29, EWS 8, OBC 18, SC 15, ST 10'),
        ('Pay', 'Level 10 of the pay matrix (₹56,100 basic)')]),
      ('Who could apply', 'list', [
        'A bachelor\'s degree from a recognised university (a diploma in Company Law, Labour Laws or Public Administration is desirable).',
        'Maximum age 35 for UR/EWS, 38 for OBC and 40 for SC/ST, with further relaxations in the advertisement.',
        'Fee ₹25; women, SC, ST and PwBD candidates paid nothing.']),
      ('Exam pattern', 'table+', (['Stage', 'Details', 'Marks'], [
        ('Recruitment Test', '120 objective questions, 2 hours, Hindi and English (General English in English only)', '300 (2.5 per question)'),
        ('Interview', '', '100'), ('Final merit', 'Test 75% : Interview 25%', '—')])),
      ('', 'note', 'Negative marking: one-third of a question\'s marks is deducted for each wrong answer; a blank answer loses nothing.'),
      ('EO/AO and PA', 'list', [
        'Enforcement Officer / Accounts Officer: no advertisement in 2026. The last EO/AO recruitment was Advt. 52/2025 (test 30 November 2025, common with APFC).',
        'Personal Assistant: the latest is still Advt. 51/2024 (323 posts, test 7 July 2024). UPSC published its answer key in September 2026.',
        'The EO/AO and APFC papers test the same syllabus, so every EPFO paper on this site is useful practice for 20 December.']),
    ],
    faqs=[
      ('Is the UPSC EPFO notification 2026 out?', 'Yes, but only for APFC: 80 posts under Special Advertisement No. 52/2026 (August 2026). Applications closed on 14 September 2026.'),
      ('When is the UPSC EPFO APFC exam 2026?', 'Sunday, 20 December 2026, pen and paper.'),
      ('Is the EPFO APFC admit card out?', 'Not as of 11 November 2026. UPSC puts the e-admit card on upsc.gov.in a little before the test, usually 1–3 weeks before.'),
      ('Is the EPFO EO/AO notification 2026 out?', 'No. UPSC has not advertised EO/AO posts in 2026. Coaching sites report that EPFO withdrew its request for 311 EO/AO posts in June 2026; we have not seen an official notice on it.'),
      ('Can I still apply for UPSC APFC 2026?', 'No. Applications closed on 14 September 2026 after an extension from 11 September.'),
      ('Is there negative marking in the UPSC EPFO exam?', 'Yes. One-third of the question\'s marks is deducted for each wrong answer.'),
      ('What is the UPSC EPFO APFC exam pattern?', '120 objective questions for 300 marks in 2 hours, then a 100-mark interview; the final merit weighs the test 75% and the interview 25%.'),
      ('Is the UPSC EPFO 2025 answer key out?', 'Not as of 25 October 2026. UPSC usually publishes keys only after the whole recruitment is over (the PA 2024 key came in September 2026).'),
    ]),
  'ssc-cgl-2026-notification.html': dict(
    exam='ssc-cgl', board='SSC', site='ssc.gov.in', crumb='SSC CGL 2026 Status',
    title='SSC CGL 2026: Tier 1 Answer Key Out (4 November), Result Status, Tier 2 Date, 10,731 Vacancies, Pattern & Previous Papers | Learn with Anil',
    desc='SSC CGL 2026: notified 21 May 2026, about 10,731 vacancies (revised), Tier-I held 30 September – 30 October 2026. Answer key and result status, Tier-II '
         '(tentatively December 2026), negative marking, age limits by post, and SSC CGL previous year papers with answers.',
    h1='SSC CGL 2026: Tier 1 is over. Answer key, result and Tier 2',
    lede='The SSC CGL 2026 Tier-I computer-based exam ran from 30 September to 30 October 2026. Next come the Tier-I answer key with objections, then the result, '
         'then Tier-II, which is tentatively in December 2026. The Tier-I answer key came out on 4 November 2026. Below: the status as of 10 November 2026, the vacancies, the pattern and the CGL previous papers.',
    hi='SSC CGL 2026: टियर-I परीक्षा 30 सितंबर – 30 अक्टूबर 2026 तक हुई। अब उत्तर कुंजी, परिणाम और फिर टियर-II (संभावित दिसंबर 2026)।',
    pdf='https://ssc.gov.in/', pdfname='Staff Selection Commission notices, ssc.gov.in (CGL 2026 notice of 21 May 2026 and the Tier-I schedule notice of 12 September 2026)',
    more_src=[('https://www.business-standard.com/amp/education/news/ssc-cgl-exam-date-2026-out-tier-1-from-sept-30-to-oct-30-check-notice-nc-126091400526_1.html', 'Business Standard, Tier-I schedule'),
              ('https://testbook.com/news/ssc-cgl-vacancy-2026-27-out/', 'Testbook, revised vacancies'),
              ('https://testbook.com/news/ssc-cgl-2026-answer-key-out/', 'Testbook, 5 November 2026: Tier-I answer key out 4 November, objections till 7 November'),
              ('https://www.freejobalert.com/articles/ssc-cgl-answer-key-2026-3078244', 'FreeJobAlert, 4 November 2026: Tier-I answer key released')],
    sections=[
      ('Where SSC CGL 2026 stands', 'table', [
        ('Notification', '21 May 2026'), ('Applications', '21 May to 25 June 2026 (closed); correction window 1–3 July'),
        ('Tier-I (CBT)', '30 September to 30 October 2026 (over)'), ('Tier-I answer key', 'Released 4 November 2026 with the response sheets; objections closed 7 November 2026 (as reported)'),
        ('Tier-I result', 'Not out yet; expected in December 2026 (coaching-site estimate, not an SSC date)'), ('Tier-II', 'Tentatively December 2026; exact date not announced'),
        ('Vacancies', 'About 10,731 (tentative; 12,256 at notification)')]),
      ('Exam pattern', 'table+', (['Stage', 'Details', 'Negative marking'], [
        ('Tier-I (qualifying)', 'Reasoning, General Awareness, Quantitative Aptitude, English: 25 questions each, 100 questions, 200 marks, 60 minutes', '0.5 per wrong answer'),
        ('Tier-II Paper I (all posts)', 'Maths 30 + Reasoning 30; English 45 + General Awareness 25; Computer 20 (qualifying); 3 marks a question', '1 per wrong answer'),
        ('Tier-II Session II', 'Data Entry Speed Test, 15 minutes', 'qualifying'),
        ('Tier-II Paper II / III', 'Statistics (JSO) / General Studies – Finance & Economics (AAO)', '0.5 per wrong answer')])),
      ('Who could apply', 'list', [
        'A bachelor\'s degree; JSO needs 60% in Class 12 Maths or Statistics in the degree, and SI (Statistics) needs Statistics as a subject.',
        'Age on 1 August 2026 by post: 18–27, 18–30, 20–30 or 18–32 years; relaxation OBC 3, SC/ST 5, PwBD 10 years.',
        'Fee ₹100; women, SC, ST, PwBD and ex-servicemen paid nothing.']),
    ],
    faqs=[
      ('Is the SSC CGL 2026 Tier 1 answer key out?', 'Yes. SSC released the Tier-I answer key with candidates\' response sheets on 4 November 2026 on ssc.gov.in. The objection window closed on 7 November 2026 (as reported).'),
      ('Is the SSC CGL 2026 Tier 1 result out?', 'Not as of 11 November 2026. It comes after SSC checks the objections; reports expect it in December 2026, but SSC has not given a date.'),
      ('When is SSC CGL Tier 2 2026?', 'SSC has not given an exact date. It is tentatively in December 2026.'),
      ('How many vacancies are there in SSC CGL 2026?', 'About 10,731 (tentative), revised from 12,256 at the notification.'),
      ('Is there negative marking in SSC CGL?', 'Yes. Tier-I: 0.5 mark per wrong answer. Tier-II Paper I: 1 mark per wrong answer (each question carries 3).'),
      ('Do Tier-I marks count in the final merit?', 'No. Tier-I only qualifies you for Tier-II; the final merit is on Tier-II.'),
      ('What is the SSC CGL age limit?', 'It depends on the post: 18–27, 18–30, 20–30 or 18–32 years on 1 August 2026.'),
      ('When will the SSC CGL 2027 notification come?', 'Not announced. It will appear in SSC\'s 2027-28 exam calendar, which is not out yet.'),
    ]),
  'rrb-ntpc-2026-notification.html': dict(
    exam='rrb-ntpc', board='RRB', site='rrbapply.gov.in and the regional RRB websites', crumb='RRB NTPC 2026 Notification',
    title='RRB NTPC 2026 Notification (CEN 06/2026 & 07/2026): 5,236 Posts, Applications Closed, Exam Date, Age, Fee, Pattern & Previous Papers | Learn with Anil',
    desc='RRB NTPC 2026: CEN 06/2026 (Graduate, 3,548 posts) and CEN 07/2026 (Undergraduate, 1,688 posts). Application dates (closed), correction window, exam date status, '
         'age limit, fee, post-wise vacancies and pay, CBT-1 and CBT-2 pattern, and RRB NTPC previous year papers with RRB\'s answer key.',
    h1='RRB NTPC 2026: 5,236 posts, applications closed, CBT date awaited',
    lede='The Railway Recruitment Boards notified 5,236 NTPC posts in 2026: 3,548 for graduates (CEN 06/2026) and 1,688 for Class 12 pass candidates (CEN 07/2026). '
         'Both application windows have closed; the correction windows run in November 2026 and the CBT-1 date is still to be announced. Below: dates, posts, eligibility, pattern and the NTPC previous papers.',
    hi='RRB NTPC 2026: स्नातक (CEN 06/2026) के 3,548 और 12वीं स्तर (CEN 07/2026) के 1,688 पद। आवेदन बंद; CBT-1 की तिथि अभी घोषित नहीं।',
    pdf='https://www.rrbapply.gov.in/', pdfname='RRB application portal, rrbapply.gov.in (CEN 06/2026 and CEN 07/2026 are also on every regional RRB website)',
    more_src=[('https://www.pw.live/railway/exams/rrb-ntpc-2026-notification', 'Physics Wallah: post-wise vacancies, dates, fee and pay of CEN 06/2026 and 07/2026'),
              ('https://www.careerindia.com/news/rrb-ntpc-2026-recruitment-apply-online-ug-graduate-posts-dates-eligibility-011-67119.html', 'CareerIndia: dates, correction windows and age limits'),
              ('https://www.manabadi.co.in/ManabadiV2/updates/206600/rrb-ntpc-graduate-recruitment-2026-last-date-extension-notice', 'Manabadi: graduate last date extended to 8 November 2026'),
              ('https://rrbsecunderabad.gov.in/advertisement_category/cen-no-06-2025-ntpc-graduate/', 'RRB Secunderabad: CEN 06/2025 notices (CBT-1 key 6 April 2026, CBT-2 held 10 July 2026)')],
    sections=[
      ('Where RRB NTPC 2026 stands', 'table', [
        ('Notifications', 'CEN 06/2026 (Graduate) and CEN 07/2026 (Undergraduate, Class 12 level)'),
        ('Graduate applications', '8 October to 6 November 2026, reported extended to 8 November 2026 (closed); correction window 9–18 November 2026'),
        ('Undergraduate applications', '15 October to 13 November 2026 (closed); fee till 15 November; correction window 16–25 November 2026'),
        ('CBT-1', 'Graduate (CEN 06/2026): 23, 24, 28, 29, 30 and 31 December 2026. Undergraduate (CEN 07/2026): 2, 4, 5, 6, 7, 8, 9 and 11 January 2027 (RRB tentative schedules of 1 and 8 December 2026)'),
        ('Admit card', 'City slip about 10 days and e-call letter about 4 days before your exam date (as in earlier cycles)'),
        ('Vacancies', '5,236 in all: 3,548 graduate + 1,688 undergraduate (tentative; the early indicative notice said 3,477 graduate)')]),
      ('Posts and pay', 'table+', (['Post', 'Level', 'Vacancies', 'Starting basic pay'], [
        ('Goods Train Manager', 'Graduate', '2,750', '₹29,200 (Level 5)'),
        ('Chief Commercial cum Ticket Supervisor', 'Graduate', '127', '₹35,400 (Level 6)'),
        ('Junior Accounts Assistant cum Typist', 'Graduate', '300', '₹29,200 (Level 5)'),
        ('Senior Clerk cum Typist', 'Graduate', '371', '₹29,200 (Level 5)'),
        ('Commercial cum Ticket Clerk', 'Undergraduate', '700', '₹21,700 (Level 3)'),
        ('Accounts Clerk cum Typist', 'Undergraduate', '200', '₹19,900 (Level 2)'),
        ('Junior Clerk cum Typist', 'Undergraduate', '600', '₹19,900 (Level 2)'),
        ('Trains Clerk', 'Undergraduate', '188', '₹19,900 (Level 2)')])),
      ('Exam pattern', 'table+', (['Stage', 'Subjects', 'Questions / time', 'Negative marking'], [
        ('CBT-1 (screening)', 'General Awareness 40, Mathematics 30, General Intelligence & Reasoning 30', '100 questions, 100 marks, 90 minutes', '1/3 mark per wrong answer'),
        ('CBT-2 (merit)', 'General Awareness 50, Mathematics 35, General Intelligence & Reasoning 35', '120 questions, 120 marks, 90 minutes', '1/3 mark per wrong answer'),
        ('After CBT-2', 'Document verification and medical examination; for typist posts the typing test is done after joining (as reported)', '', '')])),
      ('Who could apply', 'list', [
        'Graduate posts: a degree; age 18–33 years on 1 January 2027. Undergraduate posts: Class 12 (10+2); age 18–30 years on 1 January 2027.',
        'Age relaxation as in earlier cycles: OBC (NCL) 3 years, SC/ST 5 years, PwBD 10 years and more, ex-servicemen by service.',
        'Fee ₹500 (₹400 refunded after you sit CBT-1); SC, ST, ex-servicemen, PwBD, women, transgender, minority and EBC candidates pay ₹250 (fully refunded after CBT-1).']),
      ('The previous cycle (CEN 06/2025 and 07/2025)', 'list', [
        'Graduate (5,810 posts): CBT-1 held 16–27 March 2026, answer key 6 April 2026, CBT-1 result 12 June 2026, CBT-2 held 10 July 2026 (answer key 15 July 2026).',
        'Undergraduate (3,058 posts): CBT-1 held on 7–9 May and 13–21 June 2026; answer key and response sheets 27 June 2026.',
        'The 2024 cycle (CEN 05/2024 and 06/2024): graduate CBT-1 5–24 June 2025 and CBT-2 13 October 2025; undergraduate CBT-1 7 August – 8 September 2025.']),
    ],
    faqs=[
      ('Is the RRB NTPC 2026 last date extended?', 'For graduates (CEN 06/2026), the last date of 6 November 2026 was reported extended to 8 November 2026. The undergraduate window (CEN 07/2026) closed on 13 November 2026. Both are closed now; only the correction windows remain (graduate 9–18 November, undergraduate 16–25 November 2026).'),
      ('When is the RRB NTPC 2026 exam date?', 'RRB\'s tentative schedules (notices of 1 and 8 December 2026) put the graduate CBT-1 on 23, 24 and 28 to 31 December 2026, and the undergraduate CBT-1 on 2, 4 to 9 and 11 January 2027. The exam city slip comes about 10 days before the exam.'),
      ('How many vacancies are there in RRB NTPC 2026?', '5,236: 3,548 graduate-level posts (CEN 06/2026) and 1,688 undergraduate posts (CEN 07/2026). Goods Train Manager has the most, 2,750.'),
      ('What is the RRB NTPC age limit for 2026?', '18–33 years for graduate posts and 18–30 years for undergraduate posts, on 1 January 2027, with the usual relaxations (OBC 3, SC/ST 5 years).'),
      ('Is there negative marking in RRB NTPC?', 'Yes. One-third of a mark is cut for every wrong answer in both CBT-1 and CBT-2. Unanswered questions get zero.'),
      ('Do CBT-1 marks count in the final merit?', 'No. CBT-1 only shortlists candidates for CBT-2; the merit list is drawn from CBT-2 marks (and the typing or aptitude test where a post needs it).'),
      ('Can a Class 12 pass candidate apply for graduate posts?', 'No. Graduate posts (CEN 06/2026) need a degree. Class 12 pass candidates apply under CEN 07/2026 for Commercial cum Ticket Clerk, Accounts Clerk cum Typist, Junior Clerk cum Typist and Trains Clerk.'),
      ('Where can I practise RRB NTPC previous year papers?', 'On learnwithanil.in/rrb-ntpc/: real RRB NTPC CBT-1 and CBT-2 shift papers from 2025 and 2026 with RRB\'s answer key and explanations, in English and Hindi, as timed tests or subject-wise.'),
    ]),
  # Anil, 15 Nov 2026 ("SSC MTS...add pyqs and other required details like other sites"). Checked 15 Nov 2026: no MTS 2026 notice on SSC's site as reported
  # by vocab24 (13 Nov) and mockli (6 Nov); MTS 2025 dates from Careers360, Shiksha and Free Press Journal.
  'ssc-mts-2026-notification.html': dict(
    exam='ssc-mts', board='SSC', site='ssc.gov.in', crumb='SSC MTS 2026 Status',
    title='SSC MTS 2026 Notification: Not Out Yet (Postponed from 30 June), Eligibility, Age, Exam Pattern, MTS 2025 Result & Previous Papers | Learn with Anil',
    desc='SSC MTS & Havaldar 2026: the notice due on 30 June 2026 was postponed and is not out as of 15 November 2026. Eligibility (Class 10), age 18–25 / 18–27, '
         'fee ₹100, the 90-question CBE pattern, where MTS 2025 stands, and SSC MTS previous year papers with answers in English and Hindi.',
    h1='SSC MTS 2026 notification: not out yet',
    lede='SSC\'s exam calendar for 2026-27 listed the Multi-Tasking (Non-Technical) Staff and Havaldar (CBIC & CBN) Examination 2026 notice for 30 June 2026. '
         'It was postponed, and SSC had not published it as of 15 November 2026. The last cycle, MTS 2025, was notified on 26 June 2025 and its computer-based exam '
         'was held in February 2026. Below: where things stand, the rules of the last notice (they rarely change), the exam pattern and the MTS previous papers.',
    hi='एसएससी एमटीएस 2026: 30 जून 2026 को आने वाला नोटिस स्थगित हुआ और 15 नवंबर 2026 तक जारी नहीं हुआ है। पात्रता: 10वीं पास; आयु 18–25 / 18–27 वर्ष।',
    pdf='https://ssc.gov.in/', pdfname='Staff Selection Commission notices, ssc.gov.in (MTS and Havaldar Examination 2025 notice of 26 June 2025; the MTS 2026 notice is awaited)',
    more_src=[('https://vocab24.com/ssc-mts/2026', 'Vocab24, 13 November 2026: MTS 2026 notice not published yet'),
              ('https://news.careers360.com/ssc-mts-notification-2025-registration-begins-multi-tasking-staff-havaldar-recruitment-vacancy-age-limit-salary-syllabus-cut-off/amp', 'Careers360: MTS 2025 notice, age, fee and pattern'),
              ('https://competition.careers360.com/exams/ssc-mts', 'Careers360: MTS 2025 exam held 4–20 February 2026, answer key 3 March 2026'),
              ('https://www.freepressjournal.in/education/ssc-mts-havaldar-result-2026-out-at-sscgovin-8274-shortlisted-for-petpst-727-candidates-flagged-for-malpractice', 'Free Press Journal, 4 August 2026: MTS 2025 CBE result for the Havaldar PET/PST')],
    sections=[
      ('Where SSC MTS 2026 stands', 'table', [
        ('Notice (SSC calendar date)', '30 June 2026 — postponed'), ('Notice published?', 'No, as of 15 November 2026'),
        ('Applications', 'Will open with the notice, online at ssc.gov.in (about four weeks in past cycles)'),
        ('Computer-based exam', 'Date to be announced with the notice'), ('Vacancies', 'Will be given in the notice (MTS 2025: 7,948 after revision)')]),
      ('Where MTS 2025 stands (the last cycle)', 'table', [
        ('Notice', '26 June 2025; applications 26 June to 24 July 2025'), ('Computer-based exam', '4 to about 20 February 2026 (rescheduled at some centres)'),
        ('Answer key', '3 March 2026 (as reported)'), ('CBE result', '3 August 2026: list for the Havaldar PET/PST; a further list on 7 October 2026 (as reported)'),
        ('Havaldar PET/PST', '24 to 31 August 2026'), ('Final result (MTS and Havaldar)', 'Reports differ; check ssc.gov.in')]),
      ('Exam pattern (last notice)', 'table+', (['Session', 'Subjects (questions)', 'Marks · time · negative marking'], [
        ('Session I', 'Numerical & Mathematical Ability (20), Reasoning Ability & Problem Solving (20)', '120 marks · 45 minutes · no negative marking'),
        ('Session II', 'General Awareness (25), English Language & Comprehension (25)', '150 marks · 45 minutes · 1 mark cut per wrong answer'),
        ('Havaldar only', 'Physical Efficiency Test and Physical Standard Test', 'qualifying')])),
      ('Who could apply (last notice)', 'list', [
        'Class 10 (matriculation) or equivalent, passed on or before the cut-off date in the notice.',
        'Age on 1 August of the notice year: 18–25 years for MTS, 18–27 years for Havaldar (CBIC & CBN) and some MTS posts; relaxation OBC 3, SC/ST 5, PwBD 10 years.',
        'Fee ₹100; women, SC, ST, PwBD and ex-servicemen pay nothing.',
        'The paper is set in English, Hindi and 13 regional languages; you choose the language when you apply.']),
    ],
    faqs=[
      ('Is the SSC MTS 2026 notification out?', 'No, not as of 15 November 2026. SSC\'s calendar had it on 30 June 2026, but it was postponed and SSC has not given a new date.'),
      ('When will the SSC MTS 2026 notification come?', 'SSC has not announced a date. Coaching sites have guessed several months (October, November); none of these is an SSC date. Watch ssc.gov.in.'),
      ('What is the SSC MTS age limit?', 'In the last notice: 18–25 years for MTS and 18–27 years for Havaldar and some MTS posts, on 1 August of the notice year, with the usual relaxations (OBC 3, SC/ST 5, PwBD 10 years).'),
      ('What qualification do I need for SSC MTS?', 'Class 10 (matriculation) or equivalent from a recognised board.'),
      ('Is there negative marking in SSC MTS?', 'Only in Session II (General Awareness and English): 1 mark is cut for each wrong answer. Session I (Maths and Reasoning) has no negative marking. Every question carries 3 marks.'),
      ('Is the SSC MTS 2025 result out?', 'The computer-based exam result for the Havaldar PET/PST came on 3 August 2026, and the PET/PST was held from 24 to 31 August 2026. Check ssc.gov.in for the final result of MTS and Havaldar.'),
      ('Where can I practise SSC MTS previous papers?', 'On the SSC MTS page of this site: whole shifts of 2022, 2023 and 2024 with SSC\'s answer key and an explanation for every question, in English and Hindi, as timed mock tests or by subject.'),
    ]),
  'appsc-amvi-notification-2026.html': dict(
    exam='appsc-amvi', board='APPSC', site='psc.ap.gov.in', crumb='AMVI Notification 2026',
    title='APPSC AMVI Notification 2026 – 50 Posts, Apply Online 6–26 November, Eligibility, Licence, Pattern & Previous Papers | Learn with Anil',
    desc='APPSC Assistant Motor Vehicle Inspector Notification 36/2026: 50 posts, online applications 6 to 26 November 2026, Mechanical/Automobile degree or '
         'Automobile diploma with a heavy licence, age 21–36, pay ₹48,440–1,37,220, CBRT pattern (450 marks, 1/3 negative) and APPSC AMVI previous papers.',
    h1='APPSC AMVI Notification 2026: 50 posts',
    lede='APPSC issued a brief notification (No. 36/2026, 13 October 2026) for 50 posts of Assistant Motor Vehicle Inspector in the A.P. Transport Service. '
         'Online applications run from 6 to 26 November 2026; the detailed notification gives the fee and relaxations. This is a new recruitment, separate from '
         'Notification 21/2025, whose exam was held in January 2026. Below: the dates, eligibility, the pattern and the AMVI previous papers.',
    te='APPSC అసిస్టెంట్ మోటార్ వెహికల్ ఇన్‌స్పెక్టర్ నోటిఫికేషన్ 36/2026: 50 పోస్టులు. ఆన్‌లైన్ దరఖాస్తులు నవంబర్ 6 నుంచి 26 వరకు.',
    pdf='https://psc.ap.gov.in/', pdfname='APPSC brief notification No. 36/2026 (Assistant Motor Vehicle Inspector), 13 October 2026, psc.ap.gov.in',
    more_src=[('https://cdn.testbook.com/1791965106384-APPSC%20Assistant%20Motor%20Vehicle%20Inspector%20Notification%202026.pdf/1791965108.pdf', 'copy of the notification PDF (Testbook)'),
              ('https://portal-psc.ap.gov.in/', 'APPSC portal: Notification 21/2025 result and selection')],
    sections=[
      ('Important dates', 'table', [
        ('Brief notification (No. 36/2026)', '13 October 2026'), ('Detailed notification', 'Due on or before 6 November 2026 (fee, relaxations, physical standards)'),
        ('Online applications', '6 November to 26 November 2026 (till 11:59 pm)'), ('Written examination', 'Computer-based (CBRT); date to be announced'),
        ('Official website', 'psc.ap.gov.in')]),
      ('Posts, pay and age', 'table', [
        ('Post', 'Assistant Motor Vehicle Inspector, A.P. Transport Service'), ('Vacancies', '50 (provisional)'),
        ('Pay scale', '₹48,440 – ₹1,37,220'), ('Age', '21 to 36 years on 1 July 2026, with relaxations in the detailed notification')]),
      ('Who can apply', 'list', [
        'A degree in Mechanical or Automobile Engineering, or a Diploma in Automobile Engineering.',
        'A motor driving licence with at least 3 years\' driving experience and a Heavy Transport Vehicle endorsement. Women holding only an LMV licence must get the HTV endorsement within 2 years of joining.']),
      ('Exam pattern', 'table+', (['Paper', 'Subject', 'Questions · marks · time'], [
        ('Paper I', 'General Studies & Mental Ability (degree standard)', '150 · 150 · 150 min'),
        ('Paper II', 'Automobile Engineering (diploma standard)', '150 · 300 · 150 min'),
        ('Total', 'One written exam, no screening test', '450')])),
      ('', 'note', 'Negative marking: one-third of the question\'s marks for each wrong answer. A Computer Proficiency Test scheme is attached; the detailed notification says whether it applies.'),
      ('The January 2026 AMVI exam (Notification 21/2025)', 'list', [
        'Notification 21/2025 (24 September 2025) was a limited recruitment for one carried-forward post. Its papers were held on 27 and 28 January 2026; these are the 2026 papers on this site.',
        'Final key and result: 23 April 2026. Selection: 20 May 2026. That recruitment is complete.']),
    ],
    faqs=[
      ('Is the APPSC AMVI 2026 notification out?', 'Yes. Brief notification No. 36/2026 of 13 October 2026, 50 posts.'),
      ('When can I apply for APPSC AMVI 2026?', 'From 6 November to 26 November 2026, 11:59 pm, on psc.ap.gov.in after OTPR.'),
      ('Is the APPSC AMVI exam date out?', 'No. The brief notification gives no exam date; APPSC will announce it later.'),
      ('Can diploma holders apply for APPSC AMVI?', 'Yes, with a Diploma in Automobile Engineering. A degree must be in Mechanical or Automobile Engineering.'),
      ('Is a heavy licence compulsory for AMVI?', 'Yes: a driving licence with 3 years\' experience and an HTV endorsement. Women with only an LMV licence get 2 years after joining to add the endorsement.'),
      ('Is there negative marking in APPSC AMVI?', 'Yes, one-third of the question\'s marks for each wrong answer.'),
      ('What was the January 2026 AMVI exam?', 'Notification 21/2025, for one carried-forward post. Its final key and result came on 23 April 2026 and the selection on 20 May 2026.'),
      ('What is the AMVI salary in AP?', '₹48,440 – ₹1,37,220 a month (pay scale).'),
    ]),
  'tgpsc-amvi-notification.html': dict(
    exam='tgpsc-amvi', board='TGPSC', site='websitenew.tgpsc.gov.in', crumb='AMVI Notification',
    title='TGPSC AMVI Notification 2026: Is It Out? Last Notification 31/2022 (113 Posts), Eligibility, Pattern & Previous Papers | Learn with Anil',
    desc='Telangana AMVI notification status: no new TGPSC Assistant Motor Vehicle Inspector notification in 2026 so far. The last one, 31/2022, had 113 posts; '
         'eligibility, heavy licence, physical standards, age 21–39, pay ₹45,960–1,24,150, 450-mark pattern and TG AMVI previous papers.',
    h1='TGPSC AMVI notification: none yet in 2026',
    lede='TGPSC has not issued an Assistant Motor Vehicle Inspector notification in 2026: none of the 11 notifications on its 2026 list is for AMVI (checked on '
         '4 November 2026). The last one was TSPSC Notification 31/2022 for 113 posts, whose exam was held in June 2023. Its rules are below, as the best guide to '
         'the next one, with the TG AMVI previous papers.',
    te='TGPSC అసిస్టెంట్ మోటార్ వెహికల్ ఇన్‌స్పెక్టర్: 2026లో ఇంకా కొత్త నోటిఫికేషన్ రాలేదు. చివరిది 31/2022 (113 పోస్టులు).',
    pdf=TG_AMVI, pdfname='TSPSC Notification No. 31/2022 (Assistant Motor Vehicle Inspector), 31 December 2022',
    more_src=[('https://websitenew.tgpsc.gov.in/notifications', 'TGPSC notifications list (2026)')],
    related=['tgpsc-hmwssb-manager-notification-2026.html'],
    sections=[
      ('Status', 'table', [
        ('New notification in 2026', 'None so far (TGPSC notifications list, 4 November 2026)'), ('Last notification', 'TSPSC No. 31/2022, 31 December 2022: 113 posts (Multi-Zone I 54, Multi-Zone II 59)'),
        ('Applications (31/2022)', '12 January to 1 February 2023'), ('Exam (31/2022)', 'Held 28 June 2023, computer-based'),
        ('Official website', 'websitenew.tgpsc.gov.in')]),
      ('Who could apply (31/2022)', 'list', [
        'A degree in Mechanical or Automobile Engineering, or a 3-year Diploma in Automobile Engineering.',
        'A valid heavy motor vehicle (transport) driving licence; women with only an LMV licence had 2 years after joining to get the heavy endorsement.',
        'Physical standards: men 165 cm and chest 86.3 cm (+5 cm); women 157.5 cm; lower for SC/ST. Eyesight 6/6.',
        'Age 21 to 39 years on 1 July 2022, plus 5 years for SC, ST, BC and EWS. Fee ₹200 + ₹120 exam fee (exam fee waived for the unemployed).']),
      ('Exam pattern (31/2022)', 'table+', (['Paper', 'Subject', 'Questions · marks · time'], [
        ('Paper I', 'General Studies & General Abilities (English and Telugu)', '150 · 150 · 150 min'),
        ('Paper II', 'Automobile Engineering, diploma level (English)', '150 · 300 · 150 min'), ('Total', '', '450')])),
      ('', 'note', 'Pay scale (31/2022): ₹45,960 – ₹1,24,150. The 31/2022 notification does not mention negative marking. Qualifying marks: 40% OC/EWS, 35% BC, 30% SC/ST.'),
    ],
    faqs=[
      ('Is the TGPSC AMVI notification 2026 out?', 'No. TGPSC\'s list of 2026 notifications (checked 11 November 2026) has no AMVI post.'),
      ('When was the last TG AMVI notification?', 'TSPSC Notification 31/2022, dated 31 December 2022, for 113 posts.'),
      ('When was the last TG AMVI exam held?', '28 June 2023, computer-based. Certificate verification followed in June 2024.'),
      ('Can a diploma holder apply for TG AMVI?', 'Yes. Under 31/2022 a 3-year Diploma in Automobile Engineering qualified, as did a Mechanical or Automobile Engineering degree.'),
      ('Is a heavy licence needed for TG AMVI?', 'Yes, a valid heavy motor vehicle (transport) licence.'),
      ('What is the TG AMVI salary?', '₹45,960 – ₹1,24,150 under 31/2022.'),
      ('Is there negative marking in TG AMVI?', 'The 31/2022 notification does not mention negative marking.'),
    ]),
  'tgpsc-hmwssb-manager-notification-2026.html': dict(
    exam='tgpsc-hmwssb-manager', board='TGPSC', site='websitenew.tgpsc.gov.in', crumb='HMWSSB Manager Notification 2026',
    title='TGPSC HMWSSB Manager (Engineering) Notification 2026 – 130 Posts, Exam in December, Hall Ticket, Pattern (450 Marks) & Previous Papers | Learn with Anil',
    desc='TGPSC Notification 04/OG/HM/2026: 130 Manager (Engineering) posts in HMWSSB. Applications closed 17 October 2026; exam tentatively in December 2026. '
         'Hall ticket, branch shares (80% Civil), age 18–44, fee, pay ₹54,220–1,33,630, Paper I 150 + Paper II 300 marks, no interview, and previous papers.',
    h1='TGPSC HMWSSB Manager 2026: 130 posts, exam in December',
    lede='TGPSC notified 130 posts of Manager (Engineering) in the Hyderabad Metropolitan Water Supply & Sewerage Board on 18 September 2026 (Notification '
         '04/OG/HM/2026). Applications closed on 17 October 2026. The written exam is tentatively in December 2026; the exact date has not been announced. '
         'Below: the dates, the posts, the pattern and the previous papers.',
    te='TGPSC HMWSSB మేనేజర్ (ఇంజినీరింగ్) నోటిఫికేషన్ 04/OG/HM/2026: 130 పోస్టులు. రాత పరీక్ష డిసెంబర్ 2026లో (తాత్కాలికం).',
    pdf=TG_HM, pdfname='TGPSC Notification No. 04/OG/HM/2026 (Manager (Engineering), HMWSSB), 18 September 2026',
    more_src=[('https://websitenew.tgpsc.gov.in/', 'TGPSC What\'s New (checked 4 November 2026)')],
    related=['tgpsc-amvi-notification.html'],
    sections=[
      ('Important dates', 'table', [
        ('Notification (04/OG/HM/2026)', '18 September 2026'), ('Online applications', '23 September to 17 October 2026, 5 pm (closed; no extension notice)'),
        ('Written examination', 'Tentatively December 2026; exact date to be announced'), ('Hall ticket', 'From 7 days before the exam until 5 pm the day before'),
        ('Mode', 'OMR or computer-based, as TGPSC decides'), ('Exam centres', 'Hyderabad (including HMDA area), Nalgonda, Sangareddy, Mahabubnagar')]),
      ('Posts, pay and age', 'table', [
        ('Post', 'Manager (Engineering), HMWSSB, Multi Zone-II'), ('Vacancies', '130 (6 unreserved, 124 local)'),
        ('Branches', '80% Civil, 15% Electrical / Mechanical, 5% CSE / IT / ECE (the notification gives shares, not exact numbers)'),
        ('Pay scale', '₹54,220 – ₹1,33,630'), ('Age', '18 to 44 years on 1 July 2026, plus 5 years for SC, ST, BC and EWS and 10 for PH')]),
      ('Exam pattern', 'table+', (['Paper', 'Subject', 'Questions · marks · time'], [
        ('Paper I', 'General Studies & General Abilities (English and Telugu)', '150 · 150 · 150 min'),
        ('Paper II', 'The engineering subject concerned (English)', '150 · 300 · 150 min'), ('Total', '', '450')])),
      ('', 'note', 'Selection is on the written marks only; there is no interview. Qualifying marks: 40% OC/EWS/sports, 35% BC, 30% SC/ST/PH. The notification does not mention negative marking. '
                   'Fee: ₹1,000 (OC/BC) or ₹500 (SC/ST/PwD) plus ₹120 exam fee (unemployed exempt).'),
    ],
    faqs=[
      ('Is the HMWSSB Manager exam date out?', 'No. The notification says the exam is tentatively in December 2026; TGPSC had not announced the exact date as of 11 November 2026 (it is not in TGPSC\'s exam schedule web note of 28 September either).'),
      ('Was the HMWSSB Manager last date extended?', 'No extension notice appeared on TGPSC\'s website. Applications closed on 17 October 2026 at 5 pm.'),
      ('When will the HMWSSB Manager hall ticket come?', 'Not yet. As per the notification, hall tickets open 7 days before the exam.'),
      ('Is there negative marking in the HMWSSB Manager exam?', 'The notification does not mention negative marking.'),
      ('How many HMWSSB Manager posts are for Civil?', 'The notification gives shares only: 80% Civil, 15% Electrical/Mechanical, 5% CSE/IT/ECE of the 130 posts.'),
      ('Is Paper 2 out of 150 marks?', 'No. Paper II has 150 questions carrying 300 marks; Paper I is 150 marks; the total is 450.'),
      ('Is there an interview for HMWSSB Manager?', 'No. Selection is on the written exam marks only.'),
      ('What is the HMWSSB Manager salary and age limit?', 'Pay ₹54,220 – ₹1,33,630; age 18 to 44 on 1 July 2026, with relaxations.'),
    ]),
}


ASOF_PAGE = {'upsc-ese-2027-notification.html': '10 December 2026', 'ssc-mts-2026-notification.html': '15 November 2026', 'rrb-ntpc-2026-notification.html': '15 November 2026', 'upsc-cse-2027-notification.html': '11 November 2026', 'ssc-cgl-2026-notification.html': '11 November 2026', 'tgpsc-hmwssb-manager-notification-2026.html': '11 November 2026', 'appsc-eo-grade-3-notification-2026.html': '11 November 2026', 'appsc-fro-notification-2026.html': '11 November 2026', 'appsc-analyst-grade-2-notification-2026.html': '11 November 2026', 'ap-police-si-notification-2026.html': '11 November 2026', 'ap-police-constable-notification-2026.html': '11 November 2026', 'ts-police-si-exam-date-hall-ticket-2026.html': '13 December 2026', 'ts-police-constable-exam-date-hall-ticket-2026.html': '21 December 2026', 'appsc-assistant-environmental-engineer-notification-2026.html': '11 November 2026', 'appsc-group-1-notification-2026.html': '11 November 2026', 'appsc-group-2-notification-2026.html': '21 December 2026', 'upsc-capf-2027-notification.html': '11 November 2026', 'upsc-epfo-apfc-2026-notification.html': '11 November 2026', 'tgpsc-amvi-notification.html': '11 November 2026', 'appsc-amvi-notification-2026.html': '11 November 2026', 'ts-police-si-answer-key-2026.html': '13 December 2026', 'ts-police-si-key-2026-marks-checker.html': '29 November 2026', 'ts-police-constable-answer-key-2026.html': '20 December 2026', 'tgpsc-mpso-aso-notification-2026.html': '11 November 2026'}   # pages whose answers were re-checked later (scheduled checks, 11 Nov 2026)
# ---------------------------------------------------------------- TGPSC MPSO / ASO (Anil, 8 Nov 2026: link to Notification 07/2026, "pls add pyqs for it in
# telangana section"). The 2018 question booklets were not found online (only TSPSC's final keys), so Anil chose "start with what's available": this page,
# with Paper I practice from TGPSC's General Studies & General Abilities papers already on the site. Add the 2018 papers as an exam when the booklets come.
TG_MPSO = 'https://websitenew.tgpsc.gov.in/preview/RElSRUNUUkVDUlVJVE1FTlROT1RJLzA3LUctMjAyNi1NUFNPLU5PVElGTjIwMjYxMDI4MjI1NDE2LnBkZg==r95v17a0y2d8i13v'
TG_MPSO_2018 = 'https://websitenew.tgpsc.gov.in/preview/RElSRUNUUkVDUlVJVE1FTlROT1RJLzEyMjAxODAyMDYxOC5wZGY=r95v17a0y2d8i13v'
TG_MPSO_KEY1 = 'https://websitenew.tgpsc.gov.in/preview/UFJFU1NOT1RFL2ZpbmFsX0tFWV8xODEyMV9BU08tUEFQRVItSS5wZGY=r95v17a0y2d8i13v'
TG_MPSO_KEY2 = 'https://websitenew.tgpsc.gov.in/preview/UFJFU1NOT1RFL2ZpbmFsX0tFWV8xODEyMl9BU08tUEFQRVItSUkucGRmr95v17a0y2d8i13v'
def _aso_practice():
    """Paper II practice for TGPSC MPSO / ASO: the APPSC Assistant Statistical Officer Paper II papers on the site (added 8 Nov 2026)."""
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'appsc-aso')
    have = [(y, f) for y, f in ((2025, 'appsc-aso-2025-paper2.txt'), (2022, 'appsc-aso-2022-paper2.txt')) if os.path.exists(os.path.join(src, f))]
    if not have:
        return '<p>Paper II (Statistics) previous questions are being added.</p>'
    items = ''.join(f'<li><a href="/appsc-assistant-statistical-officer/papers/appsc-aso-{y}-paper-2-statistics-economics-question-paper-with-answers.html">'
                    f'APPSC Assistant Statistical Officer {y} Paper II: Statistics, Economics, Accountancy &amp; Computers</a></li>' for y, f in have)
    return ('<h2>Practise Paper II with APPSC\'s Statistics papers</h2><p>TSPSC has not put the 2018 question booklets online. The APPSC Assistant Statistical Officer '
            'exam has a Paper II on the same statistics topics (collection of data, central tendency, dispersion and skewness, correlation, time series, index numbers, computers), '
            'with economics and accountancy too. Every question is in English and Telugu with APPSC\'s final key and a short explanation:</p><ul>' + items + '</ul>'
            '<p>All APPSC ASO papers, subject-wise practice and timed tests: <a href="/appsc-assistant-statistical-officer/">APPSC Assistant Statistical Officer previous papers</a>.</p>')


NEW['tgpsc-mpso-aso-notification-2026.html'] = dict(   # exam set 20 Dec 2026: Ganana MPSO-ASO mock series live at /tgpsc-mpso-aso/
    exam='tgpsc-mpso-aso', ename='TGPSC MPSO / ASO', board='TGPSC', site='websitenew.tgpsc.gov.in', crumb='MPSO / ASO Notification 2026', faq_asof='11 November 2026',
    title='TGPSC MPSO / ASO Notification 2026 – 102 Posts, Apply by 27 November, Exam January 2027, Syllabus, Pattern & Previous Papers | Learn with Anil',
    desc='TGPSC Notification 07/G/ES/2026: 102 Mandal Planning and Statistical Officer / Assistant Statistical Officer posts in the Directorate of Economics & '
         'Statistics. Apply online 30 October to 27 November 2026; exam January 2027. Eligibility (degree with Statistics), age 18–44, fee, pay ₹36,750–1,06,990, '
         'zone-wise posts, Paper I General Studies and Paper II Statistics syllabus, and previous papers.',
    h1='TGPSC MPSO / ASO Notification 2026: 102 posts',
    lede='TGPSC Notification 07/G/ES/2026 (28 October 2026) invites online applications for 102 posts of Mandal Planning and Statistical Officer / Assistant '
         'Statistical Officer in the Directorate of Economics & Statistics, Telangana. Apply from 30 October to 27 November 2026, 5 pm; the written exam is '
         'tentatively in January 2027. Below: dates, zone-wise posts, eligibility, the two-paper pattern and syllabus, the 2018 exam, and previous papers to practise.',
    te='టీజీపీఎస్సీ మండల ప్లానింగ్ అండ్ స్టాటిస్టికల్ ఆఫీసర్ / అసిస్టెంట్ స్టాటిస్టికల్ ఆఫీసర్ నోటిఫికేషన్ (నం. 07/2026): 102 పోస్టులు — ఆన్‌లైన్ దరఖాస్తులు '
       'అక్టోబర్ 30 నుంచి నవంబర్ 27, 2026 వరకు. పేపర్-1 జనరల్ స్టడీస్ & జనరల్ ఎబిలిటీస్, పేపర్-2 స్టాటిస్టిక్స్. పరీక్ష జనవరి 2027లో.',
    pdf=TG_MPSO, pdfname='TGPSC Notification No. 07/G/ES/2026 (Mandal Planning and Statistical Officers / Assistant Statistical Officers), 28 October 2026',
    more_src=[(TG_MPSO_2018, 'TSPSC Notification No. 12/2018'), (TG_MPSO_KEY1, 'TSPSC final key, Paper I (18121), 2018'),
              (TG_MPSO_KEY2, 'TSPSC final key, Paper II (18122), 2018')],
    sections=[
      ('Important dates', 'table', [
        ('Notification (07/G/ES/2026)', '28 October 2026'), ('Online applications', '30 October to 27 November 2026, till 5:00 pm'),
        ('Written examination', 'Tentatively January 2027; exact date to be announced'), ('Hall ticket', 'From 7 days before the exam until 5 pm the day before'),
        ('Mode', 'OMR or computer-based (CBRT), as TGPSC decides; scores normalised if held in several sessions'),
        ('Exam centres', 'Hyderabad (including HMDA area), Karimnagar, Khammam, Warangal, Nizamabad'), ('Official website', 'tgpsc.gov.in')]),
      ('Posts, pay and age', 'table', [
        ('Post', 'Mandal Planning and Statistical Officer / Assistant Statistical Officer, Directorate of Economics & Statistics (zonal post)'),
        ('Vacancies', '102 (7 unreserved, 95 local)'), ('Pay scale', '₹36,750 – ₹1,06,990'),
        ('Age', '18 to 44 years on 1 July 2026 (raised from 34 by G.O.Ms.No.86 of 18 May 2026); 5 years more for SC, ST, BC and EWS, 10 for PH, up to 5 for '
                'Telangana government employees')]),
      ('Zone-wise posts', 'table+', (['Zone', 'Districts', 'Posts'], [
        ('I Kaleshwaram', 'Kumrambheem-Asifabad, Mancherial, Peddapalli, Jayashankar-Bhupalapalli, Mulugu', '12'),
        ('II Basara', 'Adilabad, Nirmal, Nizamabad, Jagtial', '14'),
        ('III Rajanna', 'Karimnagar, Rajanna-Sircilla, Siddipet, Medak, Kamareddy', '15'),
        ('IV Bhadradri', 'Bhadradri-Kothagudem, Khammam, Mahabubabad, Hanumakonda, Warangal', '17'),
        ('V Yadadri', 'Suryapet, Nalgonda, Yadadri-Bhuvanagiri, Jangaon', '7'),
        ('VI Charminar', 'Medchal-Malkajgiri, Hyderabad, Ranga Reddy, Sangareddy, Vikarabad', '25'),
        ('VII Jogulamba', 'Mahabubnagar, Narayanpet, Jogulamba-Gadwal, Wanaparthy, Nagarkurnool', '12')])),
      ('', 'note', 'Each zone has 1 unreserved post; the community-wise split is in Annexure-I of the notification.'),
      ('Who can apply', 'list', [
        'A bachelor\'s degree with Statistics as one of the main subjects; or',
        'A bachelor\'s degree with Mathematics, Economics, Commerce or Computer Science as a main subject, with Statistics as a paper in one, two or all three years.',
        'Fee: ₹1,000 application processing fee (₹500 for SC, ST and PwD) plus ₹80 exam fee; unemployed applicants are exempt from the exam fee, employees pay it.']),
      ('Exam pattern', 'table+', (['Paper', 'Subject', 'Questions · marks · time'], [
        ('Paper I', 'General Studies & General Abilities', '150 · 150 · 150 min'),
        ('Paper II', 'Statistics (common for all, degree level)', '150 · 150 · 150 min'), ('Total', '', '300')])),
      ('', 'note', 'Objective type, bilingual (English and Telugu). Selection is on the written marks only; there is no interview. Qualifying marks: 40% OC, EWS and '
                   'sports, 35% BC, 30% SC, ST and PH. The notification does not mention negative marking.'),
      ('Paper I syllabus: General Studies & General Abilities', 'list', [
        'Current affairs (regional, national, international); international relations and events.',
        'General science; India\'s achievements in science and technology; environmental issues and disaster management.',
        'Economy of India and Telangana; geography of India with a focus on Telangana.',
        'Indian Constitution and polity with a focus on local self-government; policies of the Telangana State.',
        'Society, culture, heritage, arts and literature of Telangana; modern Indian history and the national movement; history of Telangana and the statehood movement.',
        'Logical reasoning, analytical ability and data interpretation; basic English.']),
      ('Paper II syllabus: Statistics (degree level)', 'list', [
        'Introduction: meaning and limits of statistics, primary and secondary data, sampling and census, schedules and questionnaires, frequency distributions, tables, diagrams and graphs.',
        'Central tendency, dispersion, skewness and kurtosis: AM, GM, HM, median, mode, deciles, percentiles; range, QD, MD, SD, coefficient of variation; Karl Pearson\'s and Bowley\'s skewness.',
        'Probability: sample space, events, theorems, conditional probability, independence, Bayes\' theorem.',
        'Random variables and distributions: Bernoulli, binomial, Poisson, normal; unbiasedness, consistency, efficiency, sufficiency; large and small sample tests; null and alternative hypotheses.',
        'Correlation and regression: Karl Pearson\'s and Spearman\'s rank correlation, probable error, regression equations and coefficients.',
        'Time series (trend, seasonal variation) and index numbers (price, quantity, tests of adequacy, deflating, cost of living).',
        'Sampling techniques: complete enumeration vs sampling, sample size, simple, stratified and systematic random sampling.',
        'Basics of computers: binary, octal and hexadecimal systems, codes, bits and bytes, memory, logical operators (AND, OR, XOR, NOT, shift), algorithms and flow charts, MS Office.']),
      ('The last MPSO / ASO exam (2018)', 'table', [
        ('Notification', 'TSPSC No. 12/2018, 2 June 2018: 474 posts (pay then ₹24,440 – ₹71,510)'),
        ('Exam', '3 September 2018: Paper I (code 18121) in the forenoon, Paper II Statistics (code 18122) in the afternoon; four booklet series A–D'),
        ('Final keys', 'Released 9 October 2018. Paper I: 3 questions deleted (Series A Q23, Q69, Q86) and two answers accepted for Q70 and Q80. Paper II: '
                       'Series A Q118 deleted; TSPSC later issued a correction to the Paper II final key')]),
      ('', 'html', f'<p>TSPSC\'s official 2018 final keys: <a href="{TG_MPSO_KEY1}" rel="nofollow">Paper I (18121)</a> · '
                   f'<a href="{TG_MPSO_KEY2}" rel="nofollow">Paper II Statistics (18122)</a>.</p>'),
    ],
    faqs=[
      ('What is the last date for TGPSC MPSO / ASO 2026?', '27 November 2026, 5:00 pm. Applications opened on 30 October 2026.'),
      ('How many MPSO / ASO posts are there?', '102 zonal posts: Zone I 12, II 14, III 15, IV 17, V 7, VI 25 and VII 12.'),
      ('When is the TGPSC MPSO / ASO exam?', 'Tentatively in January 2027. TGPSC will announce the exact date; hall tickets come 7 days before.'),
      ('Can B.Sc Maths or B.Com students apply?', 'Yes, if Statistics was a paper in at least one year of the degree. Degrees with Statistics as a main subject, or Maths, '
                                                  'Economics, Commerce or Computer Science with a Statistics paper, qualify.'),
      ('What is the MPSO / ASO age limit?', '18 to 44 years on 1 July 2026, with 5 more years for SC, ST, BC and EWS and 10 for PH.'),
      ('What is the MPSO / ASO salary?', 'Pay scale ₹36,750 – ₹1,06,990.'),
      ('Is there negative marking in MPSO / ASO?', 'The notification does not mention negative marking.'),
      ('Is there an interview?', 'No. Selection is on the 300 marks of the written exam (Paper I and Paper II).'),
      ('When was the last MPSO / ASO exam?', 'On 3 September 2018, under TSPSC Notification 12/2018 for 474 posts.'),
      ('Are there TGPSC MPSO / ASO mock tests?', 'Yes. Learn with Anil\'s Ganana MPSO-ASO mock tests have Paper I (General Studies & General Abilities) and '
                                               'Paper II (Statistics), 150 questions each in TGPSC\'s pattern, in English and Telugu with an explanation for every answer, '
                                               'in the ₹149 All-in-One Pass: see /tgpsc-mpso-aso/.'),
      ('Where can I practise MPSO / ASO Statistics previous questions?', 'TSPSC has not published the 2018 question booklets online. The APPSC Assistant Statistical Officer '
                                                                         'Paper II papers have the same statistics topics (with economics, accountancy and computers), in English and Telugu with APPSC\'s final key: '
                                                                         'see the Paper II practice list on this page.'),
    ],
    tail_html='<h2>Ganana MPSO-ASO mock tests</h2><p>Full-length mock tests in this exam\'s pattern: Paper I General Studies &amp; General Abilities and '
              'Paper II Statistics, 150 questions each, in English and Telugu with an explanation for every answer. '
              '<a href="/tgpsc-mpso-aso/">Open the TGPSC MPSO / ASO mock tests</a>.</p>'
              '<h2>Practise Paper I with TGPSC\'s General Studies papers</h2><p>Paper I (General Studies &amp; General Abilities) follows the same syllabus as '
              'the Paper I of other TGPSC posts. These papers have every question with the official key and a short explanation in English and Telugu:</p><ul>'
              '<li><a href="/tgpsc-amvi/papers/tgpsc-amvi-2023-paper-1-general-studies-question-paper-with-answers.html">TGPSC AMVI 2023 Paper I: General Studies &amp; '
              'General Abilities (150 questions)</a></li>'
              '<li><a href="/tgpsc-hmwssb-manager/papers/tgpsc-hmwssb-manager-2015-paper-1-general-studies-question-paper-with-answers.html">TSPSC HMWSSB Manager 2015 '
              'Paper I: General Studies</a></li></ul>'
              + _aso_practice() +
              '<p>More Telangana papers: <a href="/ts-police-pyqs.html">TS Police SI and Constable</a> · '
              '<a href="/exam-notifications.html">all exam notifications</a>.</p>')


# ---------------------------------------------------------------- RPF SI and Constable (Anil, 15 Nov 2026: "RPF SI + Constable...add the pyqs and
# required details like other exams"). No 2026 notification exists: these are status pages (the next cycle moves to SSC) with the facts of the last
# RRB recruitment (CEN RPF 01/2024 and 02/2024). Sources checked 15 Nov 2026: RRB notices (RRB Bhopal SI notice and CBT cut-off PDFs, RRB Chandigarh
# CEN RPF 02/2024 notices page), the G.S.R. 766(E) text as reproduced by StaffNews, and exam-news sites for dates RRB pages no longer list.
RPF_SI_NOTICE = 'https://rrbbhopal.gov.in/notice%20Sub%20Inspector%20RPF%2001-2024_English.pdf'
RPF_SI_CUTOFF = 'https://rrbbhopal.gov.in/2025/RPF_01-2024_SI_CBT_CUT-OFF.pdf'
RPF_PC_PAGE = 'https://rrbcdg.gov.in/2024-02-rpf.php'
RPF_RULES = 'https://www.staffnews.in/2025/10/railway-protection-force-amendment-rules-2025.html'
RPF_ASOF = '15 November 2026'
_RPF_PATTERN = ('Exam pattern of the last RPF CBT (RRB)', 'table+', (['Section', 'Questions', 'Marks'], [
    ('General Awareness', '50', '50'), ('Arithmetic', '35', '35'), ('General Intelligence & Reasoning', '35', '35'), ('Total (90 minutes)', '120', '120')]))
_RPF_SSC = ('What changes with the SSC', 'list', [
    'The Railway Protection Force (Amendment) Rules, 2025 (G.S.R. 766(E), 17 October 2025) say direct recruitment of Sub-Inspectors and Constables (Executive) will follow the Staff Selection Commission\'s recruitment procedure for the Central Armed Police Forces (CAPFs). Earlier the Railway Recruitment Boards (RRBs) held it.',
    'Constable (Executive): above 18 and below 23 years on the date of the notification, and a pass in the High School (10th) examination or equivalent (new rule 48.3).',
    'Physical standards for the executive cadre: height 170 cm, chest 80 cm unexpanded and 85 cm expanded; women and reserved categories as per the CAPF standards. The medical examination is done by CAPF medical officers or government doctors.',
    'The SSC has not yet issued an RPF notification or announced the new exam pattern (as of 15 November 2026). Until it does, the RRB papers below are the best guide to the level and the topics.'])
NEW['rpf-si-notification-2026.html'] = dict(
    exam='rpf-si', board='RPF', site='ssc.gov.in and rpf.indianrailways.gov.in', crumb='RPF SI 2026: notification status', faq_asof=RPF_ASOF,
    title='RPF SI Notification 2026 – Status (SSC to Conduct), Last Exam CEN RPF 01/2024, Age, Pattern & Previous Papers | Learn with Anil',
    desc='RPF Sub-Inspector recruitment 2026: no notification yet; from the next cycle the SSC conducts it (RPF Amendment Rules, 17 October 2025). Facts of the '
         'last exam (CEN RPF 01/2024: 452 posts, CBT 2–13 December 2024, final result 26 August 2025), eligibility, the 120-question pattern, and shift-wise previous papers with answers.',
    h1='RPF SI 2026: next recruitment through the SSC',
    lede='There is no RPF Sub-Inspector notification for 2026 yet. From the next cycle the Staff Selection Commission (SSC), not the Railway Recruitment Boards, '
         'conducts the recruitment, under the Railway Protection Force (Amendment) Rules, 2025. Below: the status, what changes, the facts of the last RRB exam '
         '(CEN RPF 01/2024), its pattern, and its question papers with answers.',
    hi='आरपीएफ एसआई भर्ती 2026: अगली भर्ती कर्मचारी चयन आयोग (SSC) करेगा; 15 नवंबर 2026 तक अधिसूचना जारी नहीं हुई। पिछली परीक्षा (CEN RPF 01/2024) के शिफ्ट-वार प्रश्न पत्र उत्तर सहित।',
    pdf=RPF_SI_NOTICE, pdfname='RRB notice CEN RPF 01/2024 (Sub-Inspector, Executive)',
    more_src=[(RPF_SI_CUTOFF, 'RRB, CBT cut-off for SI (3 March 2025)'), (RPF_RULES, 'Railway Protection Force (Amendment) Rules, 2025, G.S.R. 766(E) (text as reproduced by StaffNews)')],
    related=['rpf-constable-notification-2026.html'],
    sections=[
      ('Status (as of 15 November 2026)', 'table', [
        ('RPF SI 2026 notification', 'Not issued yet'), ('Who will conduct it', 'Staff Selection Commission (SSC), from the next cycle'),
        ('Rule change', 'RPF (Amendment) Rules, 2025, G.S.R. 766(E) of 17 October 2025'),
        ('Where to watch', 'ssc.gov.in and rpf.indianrailways.gov.in'), ('Last RPF SI exam', 'CEN RPF 01/2024 (RRB), CBT in December 2024')]),
      ('', 'note', 'Vacancy numbers and dates for RPF 2026 seen on some websites are not official. Wait for the SSC notice.'),
      _RPF_SSC,
      ('The last RPF SI recruitment: CEN RPF 01/2024 (RRB)', 'table', [
        ('Notification', '14 April 2024; online applications 15 April to 14 May 2024'),
        ('Posts', '452 Sub-Inspectors (Executive) in the RPF and RPSF'), ('Pay', 'Level 6 of the 7th CPC, initial pay ₹35,400'),
        ('Age', '20 to 28 years on 1 July 2024, with the usual relaxations'), ('Qualification', 'A bachelor\'s degree from a recognised university'),
        ('Computer-based test', '2, 3, 9, 12 and 13 December 2024, three shifts a day'),
        ('Answer key and question papers', '17 December 2024; objections until 22 December 2024'),
        ('CBT result', '3 March 2025 (normalised cut-off marks out of 100)'), ('PET, PMT and document verification', '22 June to 2 July 2025'),
        ('Final result', '26 August 2025')]),
      _RPF_PATTERN,
      ('', 'note', 'One mark a question; one-third of a mark is cut for a wrong answer. The SI paper is set at graduation level. Candidates who qualify in the CBT take the Physical Efficiency Test (PET) and Physical Measurement Test (PMT), and the merit list follows the CBT marks.'),
    ],
    faqs=[
      ('Is the RPF SI 2026 notification out?', 'No, not as of 15 November 2026. From the next cycle the SSC conducts RPF recruitment; neither the SSC nor the RPF has issued a notice yet.'),
      ('Who will conduct the next RPF SI exam?', 'The Staff Selection Commission (SSC). The RPF (Amendment) Rules, 2025, notified on 17 October 2025, say selection of Sub-Inspectors and Constables (Executive) follows the SSC\'s procedure for the Central Armed Police Forces.'),
      ('Will the RPF SI exam pattern change?', 'Probably, because the SSC will follow its CAPF procedure, but the SSC has not published the new scheme yet. The last RPF SI exam (RRB) had 120 questions in 90 minutes: General Awareness 50, Arithmetic 35 and Reasoning 35.'),
      ('How many posts were there in the last RPF SI recruitment?', '452 Sub-Inspector (Executive) posts under CEN RPF 01/2024. The final result came on 26 August 2025.'),
      ('What was the RPF SI age limit?', '20 to 28 years on 1 July 2024 under CEN RPF 01/2024, with the usual relaxations for reserved categories. The next notice will give the new dates.'),
      ('What is the RPF SI salary?', 'Pay Level 6 of the 7th Pay Commission, initial basic pay ₹35,400 a month, plus allowances.'),
      ('Is there negative marking in RPF SI?', 'Yes. In the RRB CBT one-third of a mark was cut for each wrong answer.'),
      ('Where can I practise RPF SI previous papers?', 'On this site: whole shift papers of the RPF SI CBT of December 2024 in English and Hindi, with RRB\'s answer key, explanations and a 90-minute timer.'),
    ])
NEW['rpf-constable-notification-2026.html'] = dict(
    exam='rpf-constable', board='RPF', site='ssc.gov.in and rpf.indianrailways.gov.in', crumb='RPF Constable 2026: notification status', faq_asof=RPF_ASOF,
    title='RPF Constable Notification 2026 – Status (SSC to Conduct), New Age Limit 18–23, Last Exam CEN RPF 02/2024 & Previous Papers | Learn with Anil',
    desc='RPF Constable recruitment 2026: no notification yet; from the next cycle the SSC conducts it, and the new rules set the age at 18–23 years. Facts of the '
         'last exam (CEN RPF 02/2024: 4,208 posts, CBT 2–18 March 2025, 42,143 qualified for PET), the 120-question pattern, and shift-wise previous papers with answers.',
    h1='RPF Constable 2026: next recruitment through the SSC',
    lede='There is no RPF Constable notification for 2026 yet. From the next cycle the Staff Selection Commission (SSC), not the Railway Recruitment Boards, conducts '
         'the recruitment, and the Railway Protection Force (Amendment) Rules, 2025 set a new age limit of 18 to 23 years. Below: the status, what changes, the facts of '
         'the last RRB exam (CEN RPF 02/2024), its pattern, and its question papers with answers.',
    hi='आरपीएफ कांस्टेबल भर्ती 2026: अगली भर्ती कर्मचारी चयन आयोग (SSC) करेगा; नई आयु सीमा 18 से 23 वर्ष; 15 नवंबर 2026 तक अधिसूचना जारी नहीं हुई। पिछली परीक्षा (CEN RPF 02/2024) के शिफ्ट-वार प्रश्न पत्र उत्तर सहित।',
    pdf=RPF_PC_PAGE, pdfname='RRB Chandigarh, all notices of CEN RPF 02/2024 (Constable)',
    more_src=[(RPF_RULES, 'Railway Protection Force (Amendment) Rules, 2025, G.S.R. 766(E) (text as reproduced by StaffNews)')],
    related=['rpf-si-notification-2026.html'],
    sections=[
      ('Status (as of 15 November 2026)', 'table', [
        ('RPF Constable 2026 notification', 'Not issued yet'), ('Who will conduct it', 'Staff Selection Commission (SSC), from the next cycle'),
        ('New age limit', 'Above 18 and below 23 years on the date of the notification (RPF Amendment Rules, 2025)'),
        ('Where to watch', 'ssc.gov.in and rpf.indianrailways.gov.in'), ('Last RPF Constable exam', 'CEN RPF 02/2024 (RRB), CBT in March 2025')]),
      ('', 'note', 'Vacancy numbers and dates for RPF 2026 seen on some websites are not official. Wait for the SSC notice.'),
      _RPF_SSC,
      ('The last RPF Constable recruitment: CEN RPF 02/2024 (RRB)', 'table', [
        ('Notification', '14 April 2024; online applications 15 April to 14 May 2024'),
        ('Posts', '4,208 Constables (Executive) in the RPF and RPSF'), ('Pay', 'Level 3 of the 7th CPC, initial pay ₹21,700'),
        ('Age', '18 to 28 years on 1 July 2024 (the new rules lower it to 18–23 for the next cycle)'), ('Qualification', '10th (matriculation) pass or equivalent'),
        ('Computer-based test', '2 to 18 March 2025, three shifts a day'),
        ('Question papers, responses and answer key', '24 to 29 March 2025 (objections in the same window)'),
        ('CBT result', '19 June 2025: 42,143 candidates shortlisted for PET, PMT and document verification'),
        ('PET, PMT and document verification', '13 November to 6 December 2025'),
        ('Final panel', '16 February 2026; zone allotment and medical examination notice 23 February 2026')]),
      _RPF_PATTERN,
      ('', 'note', 'One mark a question; one-third of a mark is cut for a wrong answer. The Constable paper is set at 10th-class level. Candidates who qualify in the CBT take the Physical Efficiency Test (PET) and Physical Measurement Test (PMT), and the merit list follows the CBT marks.'),
    ],
    faqs=[
      ('Is the RPF Constable 2026 notification out?', 'No, not as of 15 November 2026. From the next cycle the SSC conducts RPF recruitment; neither the SSC nor the RPF has issued a notice yet. Vacancy figures circulating online are unofficial.'),
      ('Who will conduct the next RPF Constable exam?', 'The Staff Selection Commission (SSC). The RPF (Amendment) Rules, 2025, notified on 17 October 2025, say selection of Constables and Sub-Inspectors (Executive) follows the SSC\'s procedure for the Central Armed Police Forces.'),
      ('What is the new RPF Constable age limit?', 'Above 18 and below 23 years on the date of the notification, under the RPF (Amendment) Rules, 2025, with relaxations as per government rules. In the last recruitment (CEN RPF 02/2024) it was 18 to 28 years on 1 July 2024.'),
      ('What is the qualification for RPF Constable?', 'A pass in the 10th (High School) examination or equivalent from a recognised board.'),
      ('How many posts were there in the last RPF Constable recruitment?', '4,208 Constable (Executive) posts under CEN RPF 02/2024. The CBT result of 19 June 2025 shortlisted 42,143 candidates for the physical tests, and the final panel came on 16 February 2026.'),
      ('What is the RPF Constable salary?', 'Pay Level 3 of the 7th Pay Commission, initial basic pay ₹21,700 a month, plus allowances.'),
      ('Is there negative marking in RPF Constable?', 'Yes. In the RRB CBT one-third of a mark was cut for each wrong answer.'),
      ('Where can I practise RPF Constable previous papers?', 'On this site: whole shift papers of the RPF Constable CBT of March 2025 in English and Hindi, with RRB\'s answer key, explanations and a 90-minute timer.'),
    ])
# ---------------------------------------------------------------- RRB Group D (Anil, 15 Nov 2026: "RRB Group D...add pyqs and other details like other exams").
# CEN 09/2025 result came on 12 Nov 2026, so the page leads with the result (what students search this week), then the notification facts.
# Sources: news/coaching sites quoting the RRB notices (RRB websites were not readable from here); two sources for every date and number used.
NEW['rrb-group-d-result-2026.html'] = dict(
    exam='rrb-group-d', board='RRB', site='rrb.indianrailways.gov.in and your regional RRB website', crumb='RRB Group D 2026: Result, Notification',
    faq_asof='15 November 2026',
    title='RRB Group D Result 2026 Out (12 November) – CEN 09/2025 Scorecard from 16 November, PET, Cut Off, 22,195 Posts, Pattern & Previous Papers | Learn with Anil',
    desc='RRB Group D 2026 (CEN 09/2025, 22,195 Level-1 posts): CBT held 3–25 August 2026, answer key 7 September, result declared 12 November 2026 zone-wise '
         'with PET shortlists and cut-offs, scorecards from 16 November. Eligibility, fee, pattern, PET standards, and RRB Group D previous papers with answers.',
    h1='RRB Group D 2026: result out, PET next',
    lede='The Railway Recruitment Boards declared the RRB Group D (CEN 09/2025) CBT result on 12 November 2026: each RRB published a PDF of roll numbers '
         'shortlisted for the Physical Efficiency Test (PET) with zone-wise and category-wise cut-off marks. Scorecards open from 16 November 2026. '
         'Below: where things stand as of 15 November 2026, the notification facts, the exam pattern, PET standards and the previous papers to practise.',
    hi='आरआरबी ग्रुप डी 2026 (CEN 09/2025): सीबीटी का परिणाम 12 नवंबर 2026 को घोषित — पीईटी के लिए चयनित रोल नंबर और कट-ऑफ क्षेत्रवार; स्कोरकार्ड 16 नवंबर से।',
    pdf='https://rrb.indianrailways.gov.in/', pdfname='Railway Recruitment Boards (CEN 09/2025 notices on each regional RRB website, e.g. rrbsecunderabad.gov.in)',
    more_src=[('https://testbook.com/news/railway-rrb-group-d-result-2026-date/', 'Testbook, 14 November 2026: result 12 November, scorecards 16 November'),
              ('https://www.oliveboard.in/rrb-group-d-result/', 'Oliveboard: result 12 November 2026 for 22,195 vacancies'),
              ('https://prepp.in/rrb-group-d-exam/results', 'Prepp, 14 November 2026: zone-wise PET shortlists'),
              ('https://www.freejobalert.com/articles/rrb-group-d-cen-09-2025-result-2026-3068505', 'FreeJobAlert: CBT result 12 November 2026'),
              ('https://www.pw.live/news/rrb-group-d-exam-date-2026-cen-09-2025-cbt-1-schedule-revised', 'PW: revised CBT schedule, 3–25 August 2026'),
              ('https://news.careers360.com/rrb-group-d-answer-key-2026-out-cbt-objections-last-date-september-17-response-sheet-pdf-link/amp', 'Careers360: answer key and objections')],
    sections=[
      ('Where RRB Group D 2026 stands', 'table', [
        ('Notification', 'CEN 09/2025, detailed notice 30 January 2026 (short notice December 2025)'),
        ('Vacancies', '22,195 Level-1 posts across the railway zones'),
        ('Applications', '31 January to 9 March 2026 (extended from 2 March); closed'),
        ('CBT', '3–6, 9–14, 17–21 and 25 August 2026 (over)'),
        ('Answer key', 'Provisional key with response sheets released 7 September 2026; objection window closed in mid-September'),
        ('Result', 'Declared 12 November 2026: PET shortlist and cut-offs, zone-wise, on each RRB website'),
        ('Scorecard', 'From 16 November 2026 (5 pm) on the RRB websites, with your registration number and date of birth'),
        ('Next stage', 'Physical Efficiency Test (PET), conducted zone-wise by the RRCs; dates are announced by each RRC'),
        ('RRB Secunderabad (Telangana, Andhra Pradesh)', '1,705 candidates shortlisted for PET against 1,012 vacancies (as reported by Testbook and qmaths)')]),
      ('Who could apply', 'list', [
        'Class 10 pass, or ITI, or the National Apprenticeship Certificate (NAC) granted by NCVT (post-wise details in the notification).',
        'Age 18 to 33 years on 1 January 2026; relaxation OBC-NCL 3 years, SC/ST 5 years, more for PwBD and ex-servicemen.',
        'Fee ₹500 (₹400 refunded after the candidate takes the CBT). SC, ST, ex-servicemen, PwBD, women, transgender, minorities and Economically Backward Class paid a fee of ₹250, refunded in full after the CBT.',
        'Pay: Level 1 of the 7th CPC Pay Matrix, starting basic pay ₹18,000 a month plus allowances.']),
      ('Exam pattern (CBT)', 'table+', (['Section', 'Questions'], [
        ('General Science', '25'), ('Mathematics', '25'), ('General Intelligence & Reasoning', '30'), ('General Awareness & Current Affairs', '20'),
        ('Total', '100 questions, 100 marks, 90 minutes (120 for eligible PwBD with a scribe); one-third mark cut for a wrong answer')])),
      ('Physical Efficiency Test (PET)', 'table+', (['', 'Men', 'Women'], [
        ('Lift and carry', '35 kg for 100 metres in 2 minutes, in one chance, without putting it down', '20 kg for 100 metres in 2 minutes, in one chance, without putting it down'),
        ('Run', '1,000 metres in 4 minutes 15 seconds, in one chance', '1,000 metres in 5 minutes 40 seconds, in one chance')])),
      ('The previous cycle (CEN 08/2024)', 'list', [
        '32,438 Level-1 posts; CBT from 27 November 2025, with the last shifts in January and February 2026.',
        'Result declared 1 July 2026; PET in July and August 2026.',
        'The papers on this website are from this cycle: RRB\'s own question papers with its answer key, shift by shift, in English and Hindi.']),
    ],
    faqs=[
      ('Is the RRB Group D result 2026 out?', 'Yes. The RRBs declared the CEN 09/2025 CBT result on 12 November 2026 as zone-wise PDFs of roll numbers shortlisted for the PET, with category-wise cut-off marks. Check your own RRB\'s website.'),
      ('When will the RRB Group D scorecard 2026 come?', 'From 16 November 2026 (5 pm) on the RRB websites. Log in with your registration number and date of birth to see your raw and normalised marks.'),
      ('When is the RRB Group D PET 2026?', 'Each zone\'s Railway Recruitment Cell (RRC) announces its own PET dates and issues PET admit cards. As of 15 November 2026 the dates were not out for all zones.'),
      ('How many candidates qualified for PET in RRB Secunderabad?', '1,705 roll numbers were shortlisted for PET against 1,012 vacancies of RRB Secunderabad (as reported by Testbook and qmaths). Check the official PDF on rrbsecunderabad.gov.in.'),
      ('What is the RRB Group D cut off 2026?', 'Cut-offs are given zone-wise and category-wise in normalised marks in each RRB\'s result PDF. They differ from zone to zone, so compare your normalised score with your own RRB\'s cut-off.'),
      ('How many posts are there in RRB Group D 2026?', '22,195 Level-1 posts (CEN 09/2025): Track Maintainer Grade-IV, Pointsman-B, Assistants in various departments and other posts.'),
      ('Is there negative marking in RRB Group D?', 'Yes. One-third of a mark is cut for each wrong answer. Each question carries 1 mark.'),
      ('When will the next RRB Group D notification come?', 'Not announced as of 15 November 2026. The last two notices were CEN 08/2024 (32,438 posts) and CEN 09/2025 (22,195 posts).'),
    ])
# ---------------------------------------------------------------- SSC GD Constable (Anil, 15 Nov 2026: "SSC GD Constable...add pyqs and other details like
# other exams"). Facts as of 15 November 2026; result and PET/PST facts from news and coaching sites that quote SSC's notices (SSC's own site blocks fetches).
NEW['ssc-gd-constable-2027-notification.html'] = dict(
    exam='ssc-gd', board='SSC', site='ssc.gov.in', crumb='SSC GD 2027 Notification', faq_asof='15 November 2026',
    title='SSC GD Constable 2027 Notification: Expected Date, Exam Jan–Mar 2027, GD 2026 Result & PET/PST, Pattern & Previous Papers | Learn with Anil',
    desc='SSC GD Constable 2027: the notification listed in SSC\'s calendar for 30 September 2026 is not out yet (15 November 2026); exam tentatively January–March 2027. '
         'GD 2026 result (12 October 2026, 1,97,408 shortlisted), PET/PST, pattern, eligibility, salary and SSC GD previous year papers with answers.',
    h1='SSC GD Constable 2027 notification: when it comes, and where GD 2026 stands',
    lede='SSC\'s exam calendar listed the Constable (GD) 2027 notification for 30 September 2026, with the computer-based exam in January–March 2027. '
         'As of 15 November 2026 it has not been issued. The 2026 recruitment (25,487 posts) is at the physical-test stage: the CBE result came on 12 October 2026. '
         'Below: the status of both, the exam pattern, who can apply and the SSC GD previous papers to practise.',
    hi='एसएससी जीडी कांस्टेबल 2027: नोटिफिकेशन (कैलेंडर में 30 सितंबर 2026) अभी जारी नहीं हुआ है; परीक्षा जनवरी–मार्च 2027 (संभावित)। जीडी 2026 का परिणाम 12 अक्टूबर 2026 को आया।',
    pdf='https://ssc.gov.in/', pdfname='Staff Selection Commission notices, ssc.gov.in (exam calendar 2026-27; Constable (GD) 2026 notice of 1 December 2025 and result notice of 12 October 2026)',
    more_src=[('https://www.indiajobalerts.com/?p=12521', 'India Job Alerts, quoting SSC\'s result notice of 12 October 2026'),
              ('https://www.careerpower.in/blog/ssc-gd-constable-result-and-cut-off-2026-out', 'Career Power, GD 2026 result numbers'),
              ('https://news.kollegeapply.com/news/ssc-gd-physical-exam-date-2026', 'KollegeApply, 11 November 2026: PET/PST from 26 November (tentative)'),
              ('https://www.pw.live/ssc/exams/ssc-gd-2027-form-kab-aayega', 'Physics Wallah: GD 2027 notification delayed beyond 30 September')],
    sections=[
      ('SSC GD 2027: where it stands', 'table', [
        ('Notification', 'Listed in SSC\'s calendar for 30 September 2026; not issued as of 15 November 2026'),
        ('Computer-based exam', 'January–March 2027 (tentative, as per the calendar)'),
        ('Vacancies', 'Will come with the notification (2026 had 25,487)'), ('Official website', 'ssc.gov.in')]),
      ('SSC GD 2026: where it stands', 'table', [
        ('Notification', '1 December 2025; applications 1–31 December 2025'), ('Vacancies', '25,487'),
        ('Computer-based exam', '27 April to 30 May 2026 (over)'),
        ('CBE result', '12 October 2026: 1,97,408 of 21,56,776 who appeared shortlisted for PET/PST (1,81,251 men, 15,782 women, 375 more men for the SSF); re-issued with category corrections on 23 October'),
        ('Final answer key and marks', 'Out in November 2026 on ssc.gov.in; reports say they can be downloaded till 17 November'),
        ('PET / PST', 'Conducted by the CAPFs with the CRPF as the nodal force; reported from 26 November to about 11 December 2026 (tentative). Call letters on rect.crpf.gov.in')]),
      ('Exam pattern (computer-based exam)', 'table+', (['Part', 'Subject', 'Questions · marks'], [
        ('A', 'General Intelligence & Reasoning', '20 · 40'), ('B', 'General Knowledge & General Awareness', '20 · 40'),
        ('C', 'Elementary Mathematics', '20 · 40'), ('D', 'English or Hindi', '20 · 40'), ('Total', '60 minutes', '80 · 160')])),
      ('', 'note', '0.25 mark is cut for each wrong answer. The paper is set in English, Hindi and 13 regional languages (Telugu included). Those who qualify go on to the '
                   'Physical Efficiency Test and Physical Standard Test, then a detailed medical examination and document verification.'),
      ('Who can apply (as in the 2026 notification)', 'list', [
        'Class 10 (matriculation) pass from a recognised board.',
        'Age 18 to 23 years on the cut-off date (1 January 2026 for GD 2026); 3 years more for OBC and 5 for SC and ST.',
        'Posts: Constable (GD) in the BSF, CISF, CRPF, ITBP, SSB and SSF, Rifleman (GD) in the Assam Rifles, Sepoy in the NCB. Pay Level 3: ₹21,700 – ₹69,100.',
        'Fee ₹100; women, SC, ST and ex-servicemen pay nothing.']),
    ],
    faqs=[
      ('Is the SSC GD 2027 notification out?', 'Not as of 15 November 2026. SSC\'s calendar listed it for 30 September 2026; coaching sites now expect it later in 2026.'),
      ('When is the SSC GD 2027 exam?', 'Tentatively January to March 2027, as per SSC\'s calendar. The exact dates will come after the notification.'),
      ('Is the SSC GD 2026 result out?', 'Yes. SSC declared the computer-based exam result on 12 October 2026, shortlisting 1,97,408 candidates for the PET/PST.'),
      ('When is the SSC GD 2026 PET/PST?', 'News reports give 26 November to about 11 December 2026 (tentative). The CRPF issues the call letters on rect.crpf.gov.in; go by the date on yours.'),
      ('Is there negative marking in SSC GD?', 'Yes. 0.25 mark is cut for each wrong answer; a right answer earns 2 marks.'),
      ('What is the SSC GD age limit?', '18 to 23 years on the cut-off date, with 3 more years for OBC and 5 for SC and ST.'),
      ('What is the SSC GD Constable salary?', 'Pay Level 3: ₹21,700 – ₹69,100 a month in basic pay, plus allowances.'),
      ('Where can I practise SSC GD previous papers?', 'On Learn with Anil: SSC GD Constable 2025 shift papers with SSC\'s answers and explanations, as 60-minute timed tests or subject-wise practice.'),
    ])
ASOF_PAGE['ssc-gd-constable-2027-notification.html'] = '15 November 2026'

NEW['tnpsc-group-4-notification-2026.html'] = dict(   # Anil, 15 Nov 2026: TNPSC Group 4 (exam 10 January 2027); facts from TNPSC's own PDFs read on 15 Nov 2026
    exam='tnpsc-group-4', board='TNPSC', site='tnpsc.gov.in', crumb='TNPSC Group 4 Notification 2026', faq_asof='15 November 2026',
    title='TNPSC Group 4 Notification 2026 (No. 11/2026): 6,574 Posts, Exam on 10 January 2027, Age Limit Raised, Pattern & Previous Papers | Learn with Anil',
    desc='TNPSC Group 4 (CCSE-IV) 2026: Notification No. 11/2026 of 6 October 2026, 6,574 vacancies (VAO 291, Junior Assistant, Typist, Steno-Typist and more), '
         'applications closed 8 November 2026 (extended from 5 November), written exam on 10 January 2027. Age limit raised by five years, exam pattern, fee and '
         'TNPSC Group 4 previous year papers with answers in Tamil and English.',
    h1='TNPSC Group 4 notification 2026: 6,574 posts, exam on 10 January 2027',
    lede='TNPSC issued Notification No. 11/2026 for the Combined Civil Services Examination-IV (Group-IV Services) on 6 October 2026: 6,574 vacancies, '
         'including 291 Village Administrative Officers. Applications closed on 8 November 2026 after an extension, and the written exam is on Sunday, 10 January 2027. '
         'Below: the key dates, the posts, who can apply, the exam pattern and the TNPSC Group 4 previous papers to practise.',
    ta='டிஎன்பிஎஸ்சி குரூப் 4 (ஒருங்கிணைந்த குடிமைப் பணிகள் தேர்வு–IV) அறிவிக்கை எண் 11/2026: 6,574 பணியிடங்கள்; எழுத்துத் தேர்வு 10.01.2027; '
       'விண்ணப்பிக்க கடைசி நாள் 08.11.2026 வரை நீட்டிக்கப்பட்டது; வயது உச்ச வரம்பு ஐந்து ஆண்டுகள் உயர்த்தப்பட்டது.',
    pdf='https://www.tnpsc.gov.in/Document/english/group_english.pdf', pdfname='TNPSC Notification No. 11/2026 (Advertisement No. 747), 6 October 2026, tnpsc.gov.in',
    more_src=[('https://www.tnpsc.gov.in/Document/english/Addendum%20%2011B.pdf', 'TNPSC Addendum 11B/2026 (4 November 2026): last date extended to 8 November 2026'),
              ('https://www.tnpsc.gov.in/Document/english/Amendment%20to%20the%20notification.pdf', 'TNPSC amendment to para 4.1 (age limit), 4 November 2026, G.O.(Ms) No.68 of 30 October 2026'),
              ('https://www.tnpsc.gov.in/Document/english/Group%20IV%20Addendum%2011A_English.pdf', 'TNPSC Addendum 11A/2026 (29 October 2026)'),
              ('https://www.tnpsc.gov.in/english/press_releases.aspx', 'TNPSC press release 127/2026 (4 November 2026)')],
    sections=[
      ('Key dates', 'table', [
        ('Notification', 'No. 11/2026, dated 6 October 2026 (Advertisement No. 747)'),
        ('Online application', '6 October to 8 November 2026, 11.59 pm (extended from 5 November by Addendum 11B/2026); apply at tnpscexams.in after One Time Registration'),
        ('Written exam', 'Sunday, 10 January 2027, 9.30 am to 12.30 pm (OMR)'),
        ('Hall ticket', 'On tnpscexams.in before the exam (TNPSC announces the date in a press release); it is not sent by post'),
        ('Official website', 'tnpsc.gov.in and tnpscexams.in')]),
      ('Posts and vacancies (6,574)', 'table+', (['Post', 'Vacancies'], [
        ('Village Administrative Officer (VAO)', '291'),
        ('Junior Assistant (all departments and boards, including Junior Assistant (Accounts) 422 and Junior Assistant cum Typist 6)', '3,743'),
        ('Typist', '1,572'),
        ('Steno-Typist (Grade III) 376, Personal Clerk 60, Shorthand Typist 28', '464'),
        ('Revenue Assistant 96, Tax Collector 107, Bill Collector 97, Junior Administrative Assistant 55', '355'),
        ('Executive Officer Grade IV (HR&CE) 46, Junior Inspector of Co-operative Societies 8, Record Clerk 19, Laboratory Assistant 23, Senior Laboratory Assistant 1, '
         'Sales Assistant 10, Telephone Operator 1', '108'),
        ('Forest Watcher 40, Forest Guard with Driving Licence 1', '41'),
        ('Total', '6,574')])),
      ('', 'note', 'Vacancy figures are from TNPSC\'s notification table (6 October 2026). TNPSC often adds posts through addenda before counselling; check tnpsc.gov.in for the latest list.'),
      ('Exam pattern (single paper, SSLC standard)', 'table+', (['Part', 'Subject', 'Questions · marks'], [
        ('A', 'Tamil Eligibility-cum-Scoring Test (in Tamil only)', '100 · 150'),
        ('B', 'General Studies (Tamil and English)', '75 · 150 (with Part C)'),
        ('C', 'Aptitude and Mental Ability (Tamil and English)', '25'),
        ('Total', '3 hours, OMR, objective', '200 · 300')])),
      ('', 'note', 'Parts B and C are valued only if the candidate scores at least 40% (60 marks) in Part A; the marks of all three parts together decide the rank. '
                   'The minimum qualifying mark is 90 out of 300 for all communities. There is no interview. Each question has a fifth option, (E) "Answer not known"; '
                   'leaving a question blank costs 0.5 mark. Differently abled candidates who studied only English may take General English (SSLC standard) instead of Part A.'),
      ('Who can apply', 'list', [
        'Minimum qualification: a pass in SSLC (10th standard); Typist, Steno-Typist and some other posts also need the technical qualifications listed in the notification.',
        'Age as on 1 July 2026 (as amended on 4 November 2026 under G.O.(Ms) No.68 of 30 October 2026, which raised the upper limit by five years): for most posts 18 to 35 years '
        'for "Others", 37 for BC(OBCM), BCM and MBC/DC, and 40 for SC, SC(A) and ST; VAO from 21. For many posts there is no upper limit for BC, MBC, SC and ST candidates '
        'who hold a qualification higher than the minimum. See the amendment for each post and the concessions for persons with benchmark disability, ex-servicemen and destitute widows.',
        'Fee: TNPSC One Time Registration fee of Rs. 150 (valid five years) and an exam fee of Rs. 100, unless exempted (see the notification for the categories).']),
    ],
    faqs=[
      ('When is the TNPSC Group 4 exam 2027?', 'Sunday, 10 January 2027, from 9.30 am to 12.30 pm, as fixed in Notification No. 11/2026.'),
      ('Was the TNPSC Group 4 last date extended?', 'Yes. Addendum 11B/2026 of 4 November 2026 extended the last date from 5 November to 8 November 2026, 11.59 pm, after the age limit was raised. Applications are now closed.'),
      ('How many vacancies are there in TNPSC Group 4 2026?', '6,574 in Notification No. 11/2026, including 291 VAO posts, about 3,743 Junior Assistant posts and 1,572 Typist posts.'),
      ('Was the TNPSC Group 4 age limit increased?', 'Yes. G.O.(Ms) No.68 of 30 October 2026 raised the upper age limit by five years for all categories, and TNPSC amended the notification on 4 November 2026 (for most posts: 35 for "Others", 37 for BC/BCM/MBC, 40 for SC/ST, as on 1 July 2026).'),
      ('What is the TNPSC Group 4 exam pattern?', 'One OMR paper of 200 questions for 300 marks in 3 hours: Part A Tamil (100 questions, 150 marks, at least 40% needed), Part B General Studies (75) and Part C Aptitude & Mental Ability (25) for 150 marks. No interview.'),
      ('What is the minimum qualifying mark for TNPSC Group 4?', '90 out of 300 for all communities, and at least 60 of 150 in Part A Tamil.'),
      ('When will the TNPSC Group 4 hall ticket be released?', 'Not announced as of 15 November 2026. TNPSC releases it on tnpscexams.in before the exam and announces it in a press release; it is not sent by post.'),
      ('Where can I practise TNPSC Group 4 previous papers?', 'On Learn with Anil: the TNPSC Group 4 papers of 2025, 2024 and 2022, Part A Tamil and Part B GS & Aptitude, with TNPSC\'s final answers and explanations in Tamil and English, as 3-hour timed tests or subject-wise practice.'),
    ])
ASOF_PAGE['tnpsc-group-4-notification-2026.html'] = '15 November 2026'


NEW['kea-fda-sda-notification-2026.html'] = dict(   # Anil, 15 Nov 2026: Karnataka FDA/SDA (exams 8-17 January 2027); facts from KEA's own notification PDFs (in Kannada), read on 16 Nov 2026
    exam='karnataka-fda-sda', board='KEA', site='cetonline.karnataka.gov.in/kea', crumb='KEA FDA SDA Notification 2026', faq_asof='6 December 2026',
    title='KEA FDA SDA Notification 2026: 5,544 Group-C Posts in Karnataka, Exams 8–17 January 2027, Pattern & Previous Papers | Learn with Anil',
    desc='KEA FDA and SDA recruitment 2026: four Karnataka Examinations Authority notifications of 29 October 2026 for 5,431 Group-C posts, 113 more added on '
         '1 December (5,544 in all), applications closed on 4 December 2026, Kannada language test 2 January (moved from 8 January on 11 December) and papers 9, 10, 16 and 17 January 2027. '
         'Age limit, fee, exam pattern and KEA FDA/SDA previous year papers with answers in Kannada and English.',
    h1='KEA FDA and SDA notification 2026: 5,544 posts, exams in January 2027',
    lede='The Karnataka Examinations Authority (KEA) issued four notifications on 29 October 2026 to fill 5,431 Group-C posts in Karnataka government departments, '
         'boards and corporations: First Division Assistant (FDA) and equivalent posts for graduates, and Second Division Assistant (SDA) and equivalent posts for II PUC '
         'holders, each for the rest of Karnataka (RPC) and for Kalyana Karnataka (KK). On 1 December 2026 KEA added 113 posts (5,544 in all), and applications '
         'closed on 4 December 2026 after two extensions. '
         'Below: the key dates, the posts, who can apply, the exam pattern and the KEA FDA/SDA previous papers to practise.',
    kn='ಕರ್ನಾಟಕ ಪರೀಕ್ಷಾ ಪ್ರಾಧಿಕಾರ (ಕೆಇಎ): ವಿವಿಧ ಇಲಾಖೆಗಳ ಗ್ರೂಪ್-ಸಿ ಎಫ್‌ಡಿಎ, ಎಸ್‌ಡಿಎ ಮತ್ತು ಸಮಾನ ಹುದ್ದೆಗಳ ನೇಮಕಾತಿ 2026 — 5,544 ಹುದ್ದೆಗಳು (1.12.2026ರ 113 ಸೇರ್ಪಡೆ ಸೇರಿ); '
       'ಆನ್‌ಲೈನ್ ಅರ್ಜಿಗೆ ಕೊನೆಯ ದಿನಾಂಕ 04.12.2026 (ವಿಸ್ತರಿತ); ಕನ್ನಡ ಭಾಷಾ ಪರೀಕ್ಷೆ 02.01.2027 (08.01.2027ರಿಂದ ಬದಲಾಗಿದೆ); ಸ್ಪರ್ಧಾತ್ಮಕ ಪರೀಕ್ಷೆ 09, 10, 16, 17 ಜನವರಿ 2027.',
    pdf='https://cetonline.karnataka.gov.in/kea/gpcfdasdarpc2026', pdfname='KEA notifications ED/KEA/14 and 16/Recruitment/2026 (RPC), 29 October 2026, cetonline.karnataka.gov.in/kea',
    more_src=[('https://cetonline.karnataka.gov.in/kea/gpcfdasdakk2026', 'KEA notifications ED/KEA/15 and 17/Recruitment/2026 (Kalyana Karnataka), 29 October 2026'),
              ('https://cetonline.karnataka.gov.in/kearecruitment2026app/login', 'KEA online application (Group-C 2026)')],
    sections=[
      ('Key dates', 'table', [
        ('Notifications', 'ED/KEA/14, 15, 16 and 17/Recruitment/2026, all dated 29 October 2026'),
        ('Online application', '30 October to 4 December 2026 on cetonline.karnataka.gov.in/kea (closed). The first last date, 25 November (fee 26 November), was extended on 24 November and again on 30 November 2026'),
        ('Kannada language test', 'Saturday, 2 January 2027, 3.00 to 5.00 pm (moved from 8 January by KEA\'s notice of 11 December; only for candidates who are not exempt)'),
        ('FDA-level papers', 'Kalyana Karnataka: Saturday, 9 January 2027 · Rest of Karnataka: Sunday, 10 January 2027'),
        ('SDA-level papers', 'Kalyana Karnataka: Saturday, 16 January 2027 · Rest of Karnataka: Sunday, 17 January 2027'),
        ('Timings', 'Paper-1 10.30 am to 12.30 pm; Paper-2 2.30 to 4.30 pm (offline, OMR)'),
        ('Admit card', 'To be downloaded from the KEA website; KEA will announce the date (not out as of 6 December 2026)')]),
      ('Posts and vacancies (5,431 notified, 5,544 after 1 December)', 'table+', (['Notification', 'Level (qualification)', 'Posts'], [
        ('No. 14 (RPC)', 'FDA and equivalent (degree)', '2,163'),
        ('No. 15 (Kalyana Karnataka)', 'FDA and equivalent (degree)', '563'),
        ('No. 16 (RPC)', 'SDA and equivalent (II PUC)', '2,070'),
        ('No. 17 (Kalyana Karnataka)', 'SDA and equivalent (II PUC)', '635'),
        ('Total', '', '5,431')])),
      ('', 'note', 'Added on 1 December 2026 (four addenda): 34 FDA-level posts in No. 14, 21 in No. 15, 8 SDA-level posts in No. 16 and 50 in No. 17, 113 in all, making 5,544 posts (No. 14: 2,197; No. 15: 584; No. 16: 2,078; No. 17: 685). The addenda also say a question that KEA\'s experts find faulty is left out of the evaluation. A corrigendum of the same day changed the qualification for FDA (Computer Operator) to a degree with a one-year computer course.'),
      ('', 'note', 'Largest posts in No. 14 (RPC, FDA level): Accounts Assistant, Audit and Accounts Department 490; Warden (Men), Social Welfare 294; FDA, Judiciary 249; '
                   'Hostel Superintendent (Men), Backward Classes Welfare 180; Gram Panchayat Secretary & Rural Development Assistant Grade-1 135; FDA in Zilla and Taluk Panchayats 100; '
                   'Commercial Tax Inspector 48. Largest posts in No. 16 (RPC, SDA level): SDA, Judiciary 522; SDA, Commercial Taxes 500; Gram Panchayat Secretary & Rural Development '
                   'Assistant Grade-2 284; SDA in Zilla and Taluk Panchayats 200; Junior Accounts Assistant 130. KEA says the post-wise figures are provisional.'),
      ('Exam pattern', 'table+', (['Paper', 'Subjects', 'Questions · marks · time'], [
        ('Paper-1', 'General Knowledge: current events, general science, geography, Indian and Karnataka history, Indian Constitution and public administration, '
                    'Karnataka economy, rural development and Panchayat Raj, land reforms and social change in Karnataka, IT in governance, environment, mental ability', '100 · 100 · 2 hours'),
        ('Paper-2', 'General Kannada, General English, Computer Knowledge', '100 · 100 · 2 hours'),
        ('Kannada language test', 'Qualifying only (SSLC first-language Kannada standard); at least 50 of 150 marks', '150 marks')])),
      ('', 'note', 'Objective (OMR) questions with four options. A quarter mark is deducted for each wrong answer; a question left blank also loses a quarter mark unless its fifth '
                   '("not attempted") circle is shaded, for which five extra minutes are given. A candidate must score at least 35% in the competitive exam. Selection is on the total '
                   'marks of the competitive exam, by merit and reservation, through KEA\'s online counselling (options) and document verification. Candidates who studied Kannada as a '
                   'first or second language at SSLC or above, studied in Kannada medium, or passed the compulsory Kannada test earlier are exempt from the Kannada language test.'),
      ('Who can apply', 'list', [
        'FDA level (Nos. 14 and 15): a degree; some posts need a specific degree (Accounts Assistant: B.Com, BBM or BBA; Warden and Hostel Superintendent: degree with B.Ed; '
        'Commercial Tax Inspector: degree with Economics or Mathematics, or B.Com). SDA level (Nos. 16 and 17): II PUC or an equivalent; a few posts need Commerce or a computer course.',
        'Age on the last date fixed for applications: at least 18; at most 40 years for General Merit, 43 for Categories 2A, 2B, 3A and 3B, and 45 for SC, ST and Category-1. These limits already '
        'include the one-time five-year relaxation of the Government order of 29 January 2026. Persons with disabilities, widows and Karnataka government employees get further relaxation.',
        'Fee (online only, not refundable): Rs. 750 for General Merit and Categories 2A, 2B, 3A, 3B; Rs. 500 for SC, ST, Category-1, ex-servicemen and transgender candidates; '
        'Rs. 250 for persons with disabilities.']),
      ('More questions', 'html', '<p>Hall ticket, the 5th circle rule, Kannada test exemption, 371(J), cut-off, counselling, salary and more: '
                                 '<a href="/karnataka-fda-sda/faq.html">KEA FDA SDA exam: questions students ask, answered</a> (English and Kannada).</p>'),
    ],
    faqs=[
      ('What is the last date to apply for KEA FDA SDA 2026?', 'Applications are closed. The last date to apply and pay the fee was 4 December 2026, after two extensions (from 25 November, and then from 30 November).'),
      ('When is the KEA FDA SDA exam 2027?', 'The Kannada language test is on 2 January 2027 (moved from 8 January). FDA-level papers: 9 January (Kalyana Karnataka) and 10 January 2027 (rest of Karnataka). SDA-level papers: 16 January (Kalyana Karnataka) and 17 January 2027 (rest of Karnataka). Paper-1 is from 10.30 am and Paper-2 from 2.30 pm.'),
      ('How many vacancies are there in KEA FDA SDA 2026?', '5,544: 5,431 in the four notifications of 29 October 2026 (2,163 FDA-level and 2,070 SDA-level posts for the rest of Karnataka, 563 FDA-level and 635 SDA-level posts for Kalyana Karnataka) and 113 added on 1 December 2026.'),
      ('Is the KEA FDA SDA exam conducted by KPSC?', 'No. These 2026 Group-C posts are being filled by the Karnataka Examinations Authority (KEA), which also conducted the Group-C exams of its 2025 recruitment.'),
      ('What is the KEA FDA SDA exam pattern?', 'Two OMR papers of 100 questions and 100 marks each, 2 hours each: Paper-1 General Knowledge and Paper-2 General Kannada, General English and Computer Knowledge, with a quarter mark deducted for each wrong answer. At least 35% is needed.'),
      ('What is the age limit for KEA FDA SDA 2026?', '18 to 40 years for General Merit, 43 for 2A/2B/3A/3B and 45 for SC/ST/Category-1, on the last date fixed for applications (including the one-time five-year relaxation).'),
      ('What is the KEA FDA SDA application fee?', 'Rs. 750 for General Merit and 2A/2B/3A/3B, Rs. 500 for SC/ST/Category-1, ex-servicemen and transgender candidates, and Rs. 250 for persons with disabilities.'),
      ('Where can I practise KEA FDA SDA previous papers?', 'On Learn with Anil: KEA\'s 2026 FDA-level, SDA-level and Kalyana Karnataka Group-C papers, Paper-1 General Knowledge and Paper-2 Kannada, English & Computer Knowledge, with KEA\'s revised key and explanations in Kannada and English, as 2-hour timed tests or subject-wise practice.'),
    ])
ASOF_PAGE['kea-fda-sda-notification-2026.html'] = '6 December 2026'


NEW['karnataka-teacher-recruitment-notification-2026.html'] = dict(   # Anil, 16 Nov 2026: Karnataka Teacher Recruitment (GPSTR); facts from the department's candidate guidelines of 17 Aug 2026 (in Kannada) and news of the date extensions, read on 16 Nov 2026
    exam='karnataka-gpstr', board='the School Education Department, Karnataka', site='schooleducation.karnataka.gov.in', crumb='Karnataka Teacher Recruitment 2026', faq_asof='27 December 2026',
    title='Karnataka Teacher Recruitment 2026: 15,000 Posts (GPT 9,000, AM 4,950, PST 1,050), Exam on 15 Feb 2027, HSTR Mysuru 748 Posts, Pattern & GPSTR Previous Papers | Learn with Anil',
    desc='Karnataka teacher recruitment 2026 (GPSTR): 15,000 posts in government primary and high schools, Graduate Primary Teacher and Computer Science Teacher 9,000, '
         'Assistant Master and PE Grade-1 4,950, Primary School Teacher and PE Grade-2 1,050. Exam postponed to 15 February 2027 (notice of 23 December 2026), fresh applications under the amended rules till 31 December 2026, HSTR Mysuru Division 748 posts, exam pattern (two 100-mark papers, '
         '35% in each), merit weightage and GPSTR previous year papers with answers in Kannada and English.',
    h1='Karnataka teacher recruitment 2026: exam postponed to 15 February 2027',
    lede='The School Education Department of Karnataka is filling 15,000 teacher posts in government primary and high schools for 2026-27: Graduate Primary Teachers (GPT) '
         'and Computer Science Teachers for classes 6–8, Assistant Masters and PE teachers for high schools, and Primary School Teachers for classes 1–5. Its Centralised '
         'Admission Cell (K.G. Road, Bengaluru) conducts the competitive exam. On 23 December 2026 the department put the exam off to 15 February 2027. Below: the dates, the posts, the Mysuru Division high school (HSTR) notification, the exam pattern and the GPSTR previous papers to practise.',
    kn='ಶಾಲಾ ಶಿಕ್ಷಣ ಇಲಾಖೆ: ಸರ್ಕಾರಿ ಪ್ರಾಥಮಿಕ ಮತ್ತು ಪ್ರೌಢ ಶಾಲೆಗಳಲ್ಲಿ 15,000 ಶಿಕ್ಷಕರ ಹುದ್ದೆಗಳ ನೇಮಕಾತಿ 2026 (ಜಿಪಿಟಿ/ಸಿಎಸ್‌ಟಿ 9,000; ಪ್ರೌಢ ಶಾಲಾ ಸಹಶಿಕ್ಷಕರು/ದೈ.ಶಿ.ಶಿ ಗ್ರೇಡ್-1 4,950; '
       'ಪ್ರಾಥಮಿಕ ಶಾಲಾ ಶಿಕ್ಷಕರು/ದೈ.ಶಿ.ಶಿ ಗ್ರೇಡ್-2 1,050). ಪತ್ರಿಕೆ-1 ಮತ್ತು ಪತ್ರಿಕೆ-2 ಕಡ್ಡಾಯ, ಪ್ರತಿ ಪತ್ರಿಕೆಯಲ್ಲಿ ಕನಿಷ್ಠ ಶೇ.35 ಅಂಕಗಳು.',
    pdf='https://schooleducation.karnataka.gov.in/uploads/media_to_upload1786967745.pdf',
    pdfname='Candidate guidelines No. DPI-CPIOCAC(ODEX)/1/2026, 17 August 2026, Centralised Admission Cell, School Education Department (in Kannada)',
    more_src=[('https://schooleducation.karnataka.gov.in/cacell/en', 'Online application: Recruitment of Teachers 2026 (Centralised Admission Cell)')],
    sections=[
      ('Key dates', 'table', [
        ('Government notification', 'No. EP 80 DPB 2026, 10 August 2026 (district-wise notifications by the appointing authorities)'),
        ('Candidate guidelines', 'No. DPI-CPIOCAC(ODEX)/1/2026, 17 August 2026'),
        ('Online application', 'Opened 18 August 2026; the last date (first 7 September) was extended several times, finally to 16 November 2026. Corrections till 18 November; fee till 28 November 2026 (as reported)'),
        ('Applications under the amended rules', 'After the second amendment to the 2026 recruitment rules, applications are invited till 31 December 2026 (notice of 23 December 2026)'),
        ('Exam date', 'From 15 February 2027 (notice No. DPI-CPIOCAC(GPST)/81/2026-CAC/2026-27, 23 December 2026). The detailed timetable will come in the corrigendum notifications of the appointing authorities. The HSTR notifications had printed 12–13 October 2026 and the August guidelines 5–22 October 2026; both were dropped'),
        ('Admit card', 'On the department website about 10 days before the exam')]),
      ('Posts (15,000)', 'table+', (['Cadre', 'Classes', 'Posts'], [
        ('Graduate Primary Teacher (GPT) and Computer Science Teacher (CST)', '6–8 (CST 1–8)', '9,000'),
        ('Assistant Master (high school) and PE Teacher Grade-1', '8–10', '4,950'),
        ('Primary School Teacher (PST) and PE Teacher Grade-2', '1–5 (PE 1–8)', '1,050'),
        ('Total', '', '15,000')])),
      ('', 'note', 'GPT/CST posts by subject: Maths & Science 3,109; Kannada 2,557; Social Science 1,415; Biological Science 776; English 643; Computer Science 500 '
                   '(5,472 in the rest of Karnataka and 3,528 in Kalyana Karnataka). One online application covers every post a candidate is eligible for.'),
      ('Exam pattern', 'table+', (['Paper', 'What it covers', 'Questions · marks · time'], [
        ('Paper-1 General', 'Common general paper for each cadre group (PST & PE Grade-2; GPT & CST; AM & PE Grade-1)', '100 · 100 · 2 hours'),
        ('Paper-2 Subject', 'PST: Mathematics, EVS & Social Science; PE: Physical Education; GPT: the subject applied for (Maths & Science, Biological Science, Social Science, '
                            'Kannada, English); CST: Computer Science; AM: Science, Arts, Kannada or English', '100 · 100 · 2 hours')])),
      ('', 'note', 'Objective multiple-choice questions on OMR sheets, printed in Kannada and English. Both papers are compulsory, and a candidate must score at least 35% in each '
                   'paper to be considered. Merit (2026 rules): the exam carries 70% weightage, the TET score 20% and academic and teacher-education marks the rest.'),
      ('HSTR 2026: Mysuru Division (748 posts)', 'table+', (['Post', 'Medium', 'Posts'], [
        ('Assistant Master, Kannada language', 'Kannada', '169'),
        ('Assistant Master, English language', 'English', '170'),
        ('Assistant Master, Arts', 'Kannada medium', '83'),
        ('Assistant Master, Arts', 'English medium', '126'),
        ('Assistant Master, Science (CBZ)', 'Kannada medium', '76'),
        ('Assistant Master, Science (CBZ)', 'English medium', '90'),
        ('Physical Education Teacher Grade-1', '', '34'),
        ('Total (8 districts)', '', '748')])),
      ('', 'note', 'From the notification No. 12/…001/2026-27 of the Joint Director, School Education, Mysuru Division (Karnataka Gazette Part V, No. 643, 12 August 2026; its date was corrected from 11 to 12 August by an amendment of 11 December 2026). '
                   'HSTR Paper-1 (100 marks): general knowledge and current affairs 20, Kannada 10, English 10, educational psychology 15, mental ability 15, computer literacy 15, health education 15. Paper-2: 100 questions in the subject. '
                   'Merit for Assistant Masters: the exam 85%, the degree 13% and B.Ed 2%. Fee Rs. 750 (Rs. 500 for reserved categories); upper age 40, 43 or 45 by category. '
                   'No HSTR 2026 question paper or key exists yet, because the exam has not been held; the papers will be added here with the official key after the exam.'),
    ],
    faqs=[
      ('What is the last date to apply for Karnataka teacher recruitment 2026?', 'The first round closed on 16 November 2026. After the second amendment to the recruitment rules, the department\'s notice of 23 December 2026 says applications are invited till 31 December 2026.'),
      ('When is the Karnataka GPSTR / HSTR exam 2026?', 'From 15 February 2027, by the department\'s notice of 23 December 2026. The detailed timetable will be in the appointing authorities\' corrigendum notifications. The earlier October 2026 dates were dropped.'),
      ('How many HSTR posts are there in Mysuru Division?', '748: 714 Assistant Master posts (Kannada 169, English 170, Arts 209, Science CBZ 166) and 34 PE Teacher Grade-1 posts, across 8 districts.'),
      ('Is the HSTR 2026 question paper or key available?', 'Not yet. The exam is due from 15 February 2027, so no paper or key has been released. Learn with Anil will add the papers with the official key after the exam.'),
      ('How many teacher posts are there in Karnataka 2026?', '15,000: 9,000 GPT and Computer Science teacher posts, 4,950 Assistant Master and PE Grade-1 posts and 1,050 Primary School Teacher and PE Grade-2 posts.'),
      ('What is the GPSTR exam pattern in 2026?', 'Two compulsory OMR papers of 100 questions and 100 marks each, 2 hours each: Paper-1 General and Paper-2 in the subject, in Kannada and English. You need at least 35% in each paper.'),
      ('Is TET compulsory for Karnataka teacher recruitment?', 'For PST (TET Paper-1), GPT and Computer Science teacher posts (TET Paper-2), yes, and the TET score carries 20% weightage in the merit list. The guidelines say Assistant Masters and PE teachers (Grade-1 and Grade-2) do not need a TET certificate.'),
      ('Where can I practise GPSTR previous papers?', 'On Learn with Anil: the GPSTR 2022 Paper-1 General Studies with the department\'s key answers and explanations in Kannada and English, as a timed test or subject-wise practice.'),
    ])
ASOF_PAGE['karnataka-teacher-recruitment-notification-2026.html'] = '27 December 2026'


KP_ASOF = '22 November 2026'
NEW['karnataka-psi-notification-2026.html'] = dict(   # Anil, 22 Nov 2026: Karnataka Police SI PYQs; status page. Facts from KEA's PSI pages (PSIREC2024.aspx, PSI2023.aspx), read 22 Nov 2026
    exam='karnataka-police-si', board='KEA', site='ksp.karnataka.gov.in and cetonline.karnataka.gov.in/kea', crumb='Karnataka PSI 2026: notification status', faq_asof=KP_ASOF,
    title='Karnataka PSI Notification 2026 – Status, Last KSP PSI Exams (402 & 545 Posts), Pattern & Previous Papers | Learn with Anil',
    desc='Karnataka State Police Sub-Inspector (KSP PSI Civil) recruitment 2026: no new notification as of 22 November 2026. Facts of the last two written exams '
         'conducted by KEA (402 posts on 3 October 2024; the 545-post re-examination on 23 January 2024), the Paper-1 and Paper-2 pattern, and the PSI Paper-2 '
         'previous papers (2024 with KEA\'s final keys, plus KSP\'s 2017–2021 papers with their official keys) in Kannada and English, and the Rakshaka PSI mock tests.',
    h1='Karnataka PSI 2026: no new notification yet',
    lede='There is no new Karnataka State Police Sub-Inspector (Civil) notification as of 22 November 2026. The last two PSI written exams were conducted for KSP by the '
         'Karnataka Examinations Authority (KEA): the 402-post exam on 3 October 2024 and the 545-post re-examination on 23 January 2024. Below: the status, the facts '
         'of those two exams, the pattern, and the Paper-2 question papers of 2024, 2021, 2020, 2019 and 2017 with their official keys.',
    kn='ಕರ್ನಾಟಕ ಪೊಲೀಸ್ ಪಿಎಸ್‌ಐ (ಸಿವಿಲ್) ನೇಮಕಾತಿ 2026: 22 ನವೆಂಬರ್ 2026ರವರೆಗೆ ಹೊಸ ಅಧಿಸೂಚನೆ ಪ್ರಕಟವಾಗಿಲ್ಲ. ಕೆಇಎ ನಡೆಸಿದ 402 ಹುದ್ದೆಗಳ ಪರೀಕ್ಷೆ (3 ಅಕ್ಟೋಬರ್ 2024) ಮತ್ತು '
       '545 ಹುದ್ದೆಗಳ ಮರು ಪರೀಕ್ಷೆ (23 ಜನವರಿ 2024)ಯ ಪತ್ರಿಕೆ-2 ಕೀ ಉತ್ತರಗಳೊಂದಿಗೆ ಇಲ್ಲಿ ಅಭ್ಯಾಸಕ್ಕೆ ಲಭ್ಯ.',
    pdf='https://cetonline.karnataka.gov.in/keawebentry456/PSIREC2024/PSI_KEY_2024_kannada.pdf', pdfname='KEA, PSI 2024 (402 posts) Paper-2 final key answers (6 November 2024)',
    more_src=[('https://cetonline.karnataka.gov.in/kea/PSIREC2024.aspx', 'KEA: PSI recruitment 2024 (402 posts)'),
              ('https://cetonline.karnataka.gov.in/kea/PSI2023.aspx', 'KEA: PSI recruitment re-examination (545 posts)')],
    related=['ksp-constable-recruitment-2026.html'],
    sections=[
      ('Status (as of 22 November 2026)', 'table', [
        ('New KSP PSI notification', 'Not issued yet'),
        ('Who conducts the written exam', 'The Karnataka Examinations Authority (KEA), for the Karnataka State Police (as in 2024)'),
        ('Where to watch', 'ksp.karnataka.gov.in and cetonline.karnataka.gov.in/kea'),
        ('Last PSI written exam', '3 October 2024 (402 posts)')]),
      ('', 'note', 'Post numbers or dates for a 2026 PSI recruitment seen on some websites are not official until KSP or KEA publishes the notification.'),
      ('PSI (Civil) 402 posts, 2024 (KEA)', 'table', [
        ('Written exam', 'Thursday, 3 October 2024: Paper-1 (descriptive) and Paper-2 (objective)'),
        ('Paper-2 key answers', '4 October 2024, with an online objection window'),
        ('Final key and provisional results', '6 November 2024'),
        ('Final score list', '14 November 2024')]),
      ('PSI (Civil) 545 posts, re-examination (KEA)', 'table', [
        ('Why a re-examination', 'The original written exam of this recruitment was cancelled after irregularities came to light, and KEA held it afresh'),
        ('Written exam', 'Tuesday, 23 January 2024, in two sessions'),
        ('Provisional key', 'Published with a notice of 29 January 2024; the objection date was extended to 5 February 2024'),
        ('Final key answers', '1 March 2024'),
        ('Final score list', '28 March 2024')]),
      ('Written exam pattern', 'table+', (['Paper', 'What it has', 'Marks · time'], [
        ('Paper-1 (descriptive)', 'Essay, précis writing and translation (Kannada ↔ English)', '50 marks · 90 minutes'),
        ('Paper-2 (objective)', '100 multiple-choice questions on general knowledge, current affairs and mental ability, printed in Kannada and English', '150 marks (1.5 a question) · 90 minutes')])),
    ],
    faqs=[
      ('Is the Karnataka PSI notification 2026 out?', 'No, not as of 22 November 2026. The last KSP PSI written exam was held on 3 October 2024 for 402 posts.'),
      ('Who conducts the Karnataka PSI exam?', 'The Karnataka Examinations Authority (KEA) conducted both 2024 written exams (the 545-post re-examination and the 402-post exam) for the Karnataka State Police and published their keys and results.'),
      ('What is the Karnataka PSI exam pattern?', 'Paper-1 is descriptive (essay, précis and translation, 50 marks). Paper-2 has 100 objective questions in Kannada and English; in 2024 it carried 150 marks, 1.5 marks a question, with 90 minutes to answer.'),
      ('When was the Karnataka PSI re-exam held?', 'On 23 January 2024, for the 545 PSI (Civil) posts. KEA published the final key on 1 March 2024 and the final score list on 28 March 2024.'),
      ('Where can I practise Karnataka PSI previous papers?', 'On Learn with Anil: Paper-2 of the 3 October 2024 exam and of the 23 January 2024 re-examination, with KEA\'s final keys and explanations in Kannada and English, as 90-minute timed tests or subject-wise practice.'),
    ])
ASOF_PAGE['karnataka-psi-notification-2026.html'] = KP_ASOF

KAO_ASOF = '18 December 2026'
NEW['kea-ao-aao-notification-2026.html'] = dict(   # Anil, 18 Dec 2026: KEA AO & AAO PYQs + Annadata AO-AAO mocks. Facts from KEA's revised notifications of 17 Dec 2026 (RPC ED/KEA/08/NV/2026, KK ED/KEA/09/NV/2026) and its time table, read 18 Dec 2026
    exam='kea-ao-aao', board='KEA', site='cetonline.karnataka.gov.in/kea', crumb='KEA AO & AAO 2026 notification', faq_asof=KAO_ASOF,
    title='KEA AO & AAO Notification 2026 (Revised) – 1,386 Agriculture Officer Posts, Exam on 24 January 2027, Pattern & Previous Papers | Learn with Anil',
    desc='KEA\'s revised notification of 17 December 2026 for Agriculture Officer (AO) and Assistant Agriculture Officer (AAO) posts of the Karnataka Department of '
         'Agriculture: 1,082 posts for the rest of Karnataka and 304 for Kalyana Karnataka, online applications till 31 December 2026, written exam on 24 January '
         '2027, the pattern, eligibility, age limits, and previous papers with answers to practise.',
    h1='KEA AO & AAO 2026: revised notification out, exam on 24 January 2027',
    lede='The Karnataka Examinations Authority (KEA) re-issued the Agriculture Officer (AO) and Assistant Agriculture Officer (AAO) recruitment on 17 December 2026, '
         'after withdrawing the notifications of 30 May 2026 on 7 August 2026, just before their written tests. There are 1,386 Group-B posts in all: 1,082 for the '
         'rest of Karnataka (RPC) and 304 for Kalyana Karnataka (KK). Below: the posts, dates, pattern, eligibility, and the closest real papers to practise.',
    kn='ಕೆಇಎ ಕೃಷಿ ಅಧಿಕಾರಿ (AO) ಮತ್ತು ಸಹಾಯಕ ಕೃಷಿ ಅಧಿಕಾರಿ (AAO) ನೇಮಕಾತಿ: 17.12.2026ರ ಪರಿಷ್ಕೃತ ಅಧಿಸೂಚನೆ — ಉಳಿಕೆ ಮೂಲ ವೃಂದ 1,082 ಮತ್ತು ಕಲ್ಯಾಣ-ಕರ್ನಾಟಕ 304 ಹುದ್ದೆಗಳು; '
       'ಆನ್‌ಲೈನ್ ಅರ್ಜಿ 31.12.2026ರವರೆಗೆ; ಲಿಖಿತ ಪರೀಕ್ಷೆ 24.01.2027. ಹಿಂದಿನ ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳು ಕೀ ಉತ್ತರಗಳೊಂದಿಗೆ ಇಲ್ಲಿ ಅಭ್ಯಾಸಕ್ಕೆ ಲಭ್ಯ.',
    pdf='https://cetonline.karnataka.gov.in/kea/', pdfname='KEA (Karnataka Examinations Authority): recruitment notifications and time tables',
    more_src=[],
    related=['kea-fda-sda-notification-2026.html'],
    sections=[
      ('Status (as of 18 December 2026)', 'table', [
        ('Revised notifications', '17 December 2026: ED/KEA/08/NV/2026 for the rest of Karnataka (RPC) and ED/KEA/09/NV/2026 for Kalyana Karnataka (KK)'),
        ('Online application', '17 to 31 December 2026; fee payable till 1 January 2027'),
        ('Written exam', 'Sunday, 24 January 2027: Paper-1 General Paper 10.30 am to 12.30 pm, Paper-2 Specific Paper 2.30 to 4.30 pm'),
        ('Kannada language test', '25 January 2027, 3 to 5 pm (only for those who need it)'),
        ('Earlier notification', 'Of 30 May 2026; withdrawn on 7 August 2026 on the Agriculture Department\'s letter of 6 August 2026, and the written tests of 8 and 9 August 2026 were postponed')]),
      ('Posts', 'table+', (['Post (pay scale ₹)', 'Rest of Karnataka (RPC)', 'Kalyana Karnataka (KK)'], [
        ('Agriculture Officer, 85% (B.Sc Agriculture) · 69,250–1,34,200', '71 + 2 backlog', '32 + 8 backlog'),
        ('Agriculture Officer, 15% (other agri degrees) · 69,250–1,34,200', '13', '6'),
        ('Assistant Agriculture Officer, 85% · 65,950–1,24,900', '847', '213 + 8 backlog'),
        ('Assistant Agriculture Officer, 15% · 65,950–1,24,900', '149', '37'),
        ('Total', '1,082', '304')])),
      ('Exam pattern', 'table+', (['Paper', 'What it has', 'Marks · time'], [
        ('Paper-1 General Paper', 'General knowledge, in Kannada and English', '300 marks · 2 hours'),
        ('Paper-2 Specific Paper', 'The degree subjects: the B.Sc Agriculture syllabus for the 85% posts, a separate syllabus for the 15% posts', '300 marks · 2 hours')])),
      ('', 'note', 'OMR answer sheets: 0.75 mark is deducted for every wrong answer and for every question where neither an answer nor the fifth ("not attempted") circle is shaded. You need at least 35% to qualify.'),
      ('Eligibility', 'table', [
        ('85% posts', 'B.Sc Agriculture or B.Sc (Hons.) Agriculture from an agricultural university recognised by the ICAR, or an affiliated college'),
        ('15% posts', 'B.Tech (Food Science and Technology / Food Technology), B.Sc (Agri Marketing and Co-operation), B.Sc (Hons.) Agri Business Management, B.Sc (Agri Biotechnology) / B.Tech (Biotechnology), or B.Sc / B.Tech (Agricultural Engineering)'),
        ('Age', 'At least 18 on the last date. Upper limit, with the one-time 5-year relaxation of the order of 29 January 2026: 40 (general merit), 43 (Categories 2A, 2B, 3A, 3B), 45 (SC, ST, Category-1)')]),
    ],
    faqs=[
      ('Is the KEA AO & AAO notification 2026 out?', 'Yes. KEA issued revised notifications on 17 December 2026 for 1,386 posts (1,082 RPC and 304 Kalyana Karnataka). Online applications are open till 31 December 2026.'),
      ('When is the KEA AO & AAO exam?', 'On Sunday, 24 January 2027: Paper-1 General Paper from 10.30 am to 12.30 pm and Paper-2 Specific Paper from 2.30 to 4.30 pm. The Kannada language test is on 25 January 2027.'),
      ('What is the KEA AO & AAO exam pattern?', 'Two OMR papers of 300 marks and 2 hours each: Paper-1 General Paper and Paper-2 Specific Paper. 0.75 mark is cut for a wrong answer and for a question left without shading the "not attempted" circle; 35% is the minimum.'),
      ('Why was the earlier AO & AAO notification withdrawn?', 'The Agriculture Department asked KEA on 6 August 2026 to withdraw the 30 May 2026 notifications; KEA did so on 7 August 2026 and postponed the written tests. The posts were re-notified on 17 December 2026 under the amended Karnataka Agriculture Services recruitment rules.'),
      ('Where can I practise KEA AO & AAO previous papers?', 'On Learn with Anil: the Agricultural Officer 2017 Specific Paper and KEA\'s 2026 Horticulture Department General Knowledge and Specific papers, with official keys and explanations, and the Annadata AO-AAO mock tests.'),
    ])
ASOF_PAGE['kea-ao-aao-notification-2026.html'] = KAO_ASOF

NEW['ksp-constable-recruitment-2026.html'] = dict(   # Anil, 22 Nov 2026: Karnataka Police Constable PYQs; status page. Facts from KEA's CPC/CAR-DAR pages (cpcrpc2026, cpckk2026, apcrpc, apckk) and news reports, 22 Nov 2026
    exam='karnataka-police-constable', board='KEA', site='ksp.karnataka.gov.in and cetonline.karnataka.gov.in/kea', crumb='KSP Constable 2026: status', faq_asof=KP_ASOF,
    title='KSP Police Constable 2026 – Civil (3,991 Posts) & CAR/DAR: Exam Dates, Keys, PET Stage, Pattern & Previous Papers | Learn with Anil',
    desc='Karnataka State Police constable recruitment 2026: Civil Police Constable (3,991 posts, written exam 2 August 2026) and Armed Police Constable CAR/DAR '
         '(written exam 6 September 2026), both conducted by KEA. Key dates, keys, the PET/ET and document verification stage, the exam pattern and both papers '
         'with answers in Kannada and English.',
    h1='KSP Police Constable 2026: written exams over, physical and document stage',
    lede='The Karnataka Examinations Authority (KEA) held the written exams of the Karnataka State Police\'s 2026 constable recruitments: Civil Police Constable on '
         '2 August 2026 and Armed Police Constable (CAR/DAR) on 6 September 2026, separately for the rest of Karnataka (RPC) and Kalyana Karnataka (KK). Below: '
         'the dates, the keys, the stage reached, the pattern, and the four question papers with answers.',
    kn='ಕರ್ನಾಟಕ ರಾಜ್ಯ ಪೊಲೀಸ್ ಕಾನ್ಸ್‌ಟೇಬಲ್ ನೇಮಕಾತಿ 2026: ಸಿವಿಲ್ ಪೊಲೀಸ್ ಕಾನ್ಸ್‌ಟೇಬಲ್ ಲಿಖಿತ ಪರೀಕ್ಷೆ 02.08.2026, ಸಶಸ್ತ್ರ ಪೊಲೀಸ್ ಕಾನ್ಸ್‌ಟೇಬಲ್ (ಸಿಎಆರ್/ಡಿಎಆರ್) 06.09.2026 — '
       'ಕೆಇಎ ಕೀ ಉತ್ತರಗಳೊಂದಿಗೆ ನಾಲ್ಕೂ ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳು ಇಲ್ಲಿ ಅಭ್ಯಾಸಕ್ಕೆ ಲಭ್ಯ.',
    pdf='https://cetonline.karnataka.gov.in/kea/cpcrpc2026.aspx', pdfname='KEA: Civil Police Constable recruitment 2026 (RPC) page',
    more_src=[('https://cetonline.karnataka.gov.in/kea/cpckk2026.aspx', 'KEA: Civil Police Constable recruitment 2026 (Kalyana Karnataka)'),
              ('https://cetonline.karnataka.gov.in/kea/apcrpc.aspx', 'KEA: Armed Police Constable CAR/DAR 2026 (RPC)'),
              ('https://cetonline.karnataka.gov.in/kea/apckk.aspx', 'KEA: Armed Police Constable CAR/DAR 2026 (Kalyana Karnataka)')],
    related=['karnataka-psi-notification-2026.html'],
    sections=[
      ('Civil Police Constable 2026', 'table', [
        ('Posts', '3,991: 3,395 for the rest of Karnataka (RPC) and 596 for Kalyana Karnataka (KK), as reported'),
        ('Online application', '8 June to 3 July 2026, as reported'),
        ('Compulsory Kannada test', '19 July 2026'),
        ('Written exam', 'Sunday, 2 August 2026: RPC 10.30 am to 12 noon; KK 4.00 to 5.30 pm (time revised by KEA from 2.30 to 4.00 pm)'),
        ('Key answers', '3 August 2026; revised key 7 August 2026 after objections'),
        ('Provisional score lists', 'August 2026, district-wise'),
        ('PET and endurance test', 'Schedule published on 16 September 2026'),
        ('Document verification and medical test', 'Call letters from 20 November 2026')]),
      ('Armed Police Constable (CAR/DAR) 2026', 'table', [
        ('Notification', 'June 2026 (KEA notices of 19 and 22 June 2026)'),
        ('Written exam', 'Sunday, 6 September 2026: RPC 10.30 am to 12 noon; KK 3.00 to 4.30 pm'),
        ('Key answers', '7 September 2026; revised key 10 September 2026'),
        ('Final key and provisional score lists', '17 September 2026')]),
      ('KSRP / KSISF / IRB Constable 2026 (Kalyana Karnataka)', 'table', [
        ('Notification', 'KSP No. 07/Recruitment-3(B)/KK/2026-27 of 10 July 2026: KSRP Special Reserve Police Constable 334, KSISF Constable 364 and IRB Constable 161 posts'),
        ('Written exam', 'Sunday, 20 September 2026, 3.00 to 4.30 pm (one common General Knowledge paper)'),
        ('Key answers', '21 September 2026; revised key 25 September 2026 (one question given full marks)')]),
      ('Written exam pattern', 'table+', (['Paper', 'Questions · marks', 'Time'], [
        ('General Knowledge (Civil PC and CAR/DAR)', '100 questions · 100 marks, in Kannada and English', '90 minutes')])),
      ('', 'note', 'A quarter mark is deducted for each wrong answer. Candidates are shortlisted from the written exam for the physical tests (PST and endurance test); the '
                   'KSRP, IRB and KSISF constable recruitment is a separate exam.'),
    ],
    faqs=[
      ('When was the KSP civil police constable exam 2026?', 'On Sunday, 2 August 2026: 10.30 am to 12 noon for the rest of Karnataka (RPC) and 4.00 to 5.30 pm for Kalyana Karnataka, conducted by KEA.'),
      ('Is the KSP constable answer key out?', 'Yes. KEA published the Civil PC key on 3 August 2026 and a revised key on 7 August 2026; the CAR/DAR final key came on 17 September 2026.'),
      ('How many posts are in KSP civil police constable 2026?', '3,991, as reported: 3,395 for the rest of Karnataka and 596 for Kalyana Karnataka.'),
      ('What is the KSP constable exam pattern?', 'One General Knowledge paper of 100 questions and 100 marks in 90 minutes, printed in Kannada and English, with a quarter mark cut for each wrong answer.'),
      ('What stage is KSP constable 2026 at?', 'For Civil PC, KEA published the PET/ET schedule on 16 September 2026 and document verification and medical test call letters from 20 November 2026.'),
      ('Where can I practise KSP constable previous papers?', 'On Learn with Anil: the 2026 Civil PC (RPC and KK), CAR/DAR (RPC and KK) and KSRP/KSISF/IRB (KK) papers with KEA\'s keys and explanations in Kannada and English, as 90-minute timed tests or subject-wise practice.'),
    ])
ASOF_PAGE['ksp-constable-recruitment-2026.html'] = KP_ASOF

KAS_ASOF = '6 December 2026'
NEW['kpsc-kas-notification-2026.html'] = dict(   # Anil, 6 Dec 2026: KPSC KAS PYQs; status page. Facts from KPSC's answer-keys page (key charts 671/672, revised key, final key notice of 26-11-2026) and job-site reports (notification, dates, result)
    exam='kpsc-kas', board='KPSC', site='kpsc.karnataka.gov.in', crumb='KPSC KAS 2026: notification and status', faq_asof=KAS_ASOF,
    title='KPSC KAS Notification 2026 – 319 Gazetted Probationer Posts, Prelims 15 Nov, Key, Result, Pattern & Previous Papers | Learn with Anil',
    desc='KPSC Gazetted Probationers (Group A & B) 2026-27, the KAS exam: 319 posts notified on 31 July 2026, prelims held on 15 November 2026, KPSC\'s provisional, '
         'revised and final key answers, the provisional result, the exam pattern, and the prelims papers of 2026 and the December 2024 re-exam with answers in '
         'Kannada and English.',
    h1='KPSC KAS 2026: prelims over, Main examination next',
    lede='The Karnataka Public Service Commission notified 319 Gazetted Probationer posts (Group A and B, the KAS exam) on 31 July 2026. The preliminary examination '
         'was held on 15 November 2026 and KPSC published its final key answers on 26 November 2026. Below: the dates, the keys, the pattern, and the prelims papers '
         'with answers.',
    kn='ಕೆಪಿಎಸ್‌ಸಿ 2026-27ನೇ ಸಾಲಿನ ಗೆಜೆಟೆಡ್ ಪ್ರೊಬೇಷನರ್ಸ್ (ಗ್ರೂಪ್ ಎ ಮತ್ತು ಬಿ) 319 ಹುದ್ದೆಗಳು: ಪೂರ್ವಭಾವಿ ಪರೀಕ್ಷೆ 15.11.2026ರಂದು ನಡೆಯಿತು; ಅಂತಿಮ ಕೀ ಉತ್ತರಗಳು 26.11.2026ರಂದು ಪ್ರಕಟ. '
       '2026 ಮತ್ತು 2024ರ ಮರು ಪರೀಕ್ಷೆಯ ಪತ್ರಿಕೆಗಳು ಕೀ ಉತ್ತರಗಳೊಂದಿಗೆ ಇಲ್ಲಿ ಅಭ್ಯಾಸಕ್ಕೆ ಲಭ್ಯ.',
    pdf='https://kpsc.karnataka.gov.in/186/answer-keys/kn', pdfname='KPSC: key answers (Gazetted Probationers 2026-27, provisional, revised and final)',
    more_src=[('https://kpsc.karnataka.gov.in/', 'Karnataka Public Service Commission')],
    related=[],
    sections=[
      ('KAS 2026-27 at a glance', 'table', [
        ('Notification', 'KPSCKA/EXA1/EXMF/9/2026-EXAM-1/I/251710/2026, dated 31 July 2026'),
        ('Posts', '319 Gazetted Probationers: 297 for the rest of Karnataka and 22 Hyderabad-Karnataka (Kalyana Karnataka) posts; 117 Group A and 202 Group B, as reported'),
        ('Online application', '1 August to 7 September 2026 (extended from 31 August), as reported'),
        ('Preliminary examination', 'Sunday, 15 November 2026: Paper-I (subject code 671) 10 am to 12 noon, Paper-II (672) 2 to 4 pm'),
        ('Provisional key answers', '16 November 2026; objections till 19 November, 10.30 am'),
        ('Revised key answers', '21 November 2026'),
        ('Provisional prelims result', '21 November 2026, as reported'),
        ('Final key answers', '26 November 2026'),
        ('Next stage', 'The Main examination; dates as announced by KPSC')]),
      ('Prelims pattern', 'table+', (['Paper', 'What it has', 'Marks · time'], [
        ('Paper-I General Studies', '40 questions of national and international importance and 60 on the humanities', '200 marks (100 questions) · 2 hours'),
        ('Paper-II General Studies', '40 questions of state importance, 30 on general science & technology and environment & ecology, 30 on general mental ability (SSLC level)', '200 marks (100 questions) · 2 hours')])),
      ('', 'note', 'Both papers are printed in Kannada and English. A quarter of the marks of a question is deducted for a wrong answer. The prelims only screens '
                   'candidates for the Main examination; its marks do not count in the final merit, which is made from the Main examination (essay and four '
                   'General Studies papers) and the personality test.'),
      ('The 2023-24 recruitment (384 posts)', 'table', [
        ('First prelims', '27 August 2024; held again after complaints about errors in the Kannada translation of the question paper'),
        ('Prelims re-examination', '29 December 2024 (Paper-I code 589, Paper-II code 590)'),
        ('Key answers', '15 January 2025; revised on 30 January 2025 after objections (notice of 3 February 2025)')]),
    ],
    faqs=[
      ('How many posts are in KPSC KAS 2026?', '319 Gazetted Probationer posts (117 Group A and 202 Group B, as reported), notified on 31 July 2026.'),
      ('When was the KAS prelims 2026 held?', 'On Sunday, 15 November 2026: Paper-I from 10 am to 12 noon and Paper-II from 2 to 4 pm.'),
      ('Is the KPSC KAS 2026 final key out?', 'Yes. KPSC published the final key answers of Paper-I and Paper-II on 26 November 2026, after a provisional key (16 November) and a revised key (21 November).'),
      ('What is the KAS prelims exam pattern?', 'Two objective papers of 100 questions and 200 marks each, 2 hours each, in Kannada and English, with a quarter of the marks deducted for a wrong answer.'),
      ('Where can I practise KPSC KAS previous papers?', 'On Learn with Anil: Paper-I and Paper-II of the 2026 prelims and of the 29 December 2024 re-examination, with KPSC\'s key answers and explanations in Kannada and English, as 2-hour timed tests or subject-wise practice.'),
    ])
ASOF_PAGE['kpsc-kas-notification-2026.html'] = KAS_ASOF

NEW['tg-tet-notification-2027.html'] = dict(   # Anil, 6 Dec 2026: TG TET PYQs; facts from the School Education Department's notification Rc.No.555/TGTET-January-2027/2026 (13 Nov 2026, tgtet.aptonline.in)
    exam='tg-tet', board='TG TET', site='tgtet.aptonline.in', crumb='TG TET January 2027 Notification', faq_asof='6 December 2026',
    title='TG TET January 2027 Notification – CBT 3 to 15 January 2027, Fee, Pass Marks, Pattern & Previous Papers | Learn with Anil',
    desc='TGTET-January-2027 (Rc.No.555, 13 November 2026): the Telangana Teacher Eligibility Test will be held online between 3 and 15 January 2027; applications '
         '16 November to 10 December 2026; fee ₹750 for one paper and ₹1,000 for both (SC/ST/PwD ₹700 and ₹950); pass marks 60%, 50% and 40%; Paper I and Paper II '
         'pattern; and the January 2026 TG TET papers with answers in Telugu and English.',
    h1='TG TET January 2027: computer-based test from 3 to 15 January',
    lede='The School Education Department, Government of Telangana, has notified TGTET-January-2027 (Rc.No.555/TGTET-January-2027/2026, 13 November 2026). The '
         'Teacher Eligibility Test will be held online as a computer-based test between 3 and 15 January 2027, in two sessions a day; the detailed schedule will '
         'be published later. Below: the dates, fee, who can write it, pass marks, the pattern, and the January 2026 papers with answers.',
    te='టీజీ టెట్ జనవరి 2027 (నోటిఫికేషన్ Rc.No.555, 13 నవంబర్ 2026): కంప్యూటర్ ఆధారిత పరీక్ష 2027 జనవరి 3 నుండి 15 వరకు; దరఖాస్తులు 16 నవంబర్ నుండి 10 డిసెంబర్ 2026 వరకు; '
       'ఫీజు ఒక పేపర్‌కు ₹750, రెండు పేపర్లకు ₹1,000 (ఎస్సీ/ఎస్టీ/దివ్యాంగులకు ₹700, ₹950). జనవరి 2026 టెట్ పేపర్-I, పేపర్-II ప్రశ్నాపత్రాలు సమాధానాలు, వివరణలతో ఇక్కడ సాధన చేయండి.',
    pdf='https://tgtet.aptonline.in/Documents/TGTET-Janury-2027-Notificaiton.pdf', pdfname='TGTET-January-2027 notification (School Education Department, Telangana), tgtet.aptonline.in',
    more_src=[('https://tgtet.aptonline.in/', 'TG TET official website'), ('https://schooledu.telangana.gov.in/', 'School Education Department, Telangana')],
    related=[],
    sections=[
      ('TG TET January 2027 at a glance', 'table', [
        ('Notification', 'Rc.No.555/TGTET-January-2027/2026, dated 13 November 2026 (TGTET Cell, O/o the Director, SCERT, Hyderabad)'),
        ('Exam', 'Online, computer-based test between 3 and 15 January 2027; morning session 9.00 to 11.30 am, afternoon session 2.00 to 4.30 pm; detailed schedule to be published'),
        ('Applications', '16 November to 10 December 2026, online at schooledu.telangana.gov.in'),
        ('Exam fee', 'General and BC: ₹750 for one paper, ₹1,000 for both papers. SC, ST and PwD: ₹700 for one paper, ₹950 for both'),
        ('Who can write', 'Candidates with D.El.Ed. / D.Ed. / B.Ed. / Language Pandit or equivalent qualifications, and those in the final year of these courses, with the percentage of marks given in the Information Bulletin; candidates who passed an earlier TET may write it again to improve their score'),
        ('In-service teachers', 'Teachers in government, local body, residential, model and private schools may write TGTET (or CTET); SGTs and LFL Head Masters with both D.El.Ed. and B.Ed. may write Paper I; School Assistants, Language Pandits and High School Head Masters may write Paper II'),
        ('Keys', 'An initial key with online objections after the test; then the final key')]),
      ('Pattern of each paper', 'table+', (['Paper', 'Sections', 'Questions · time'], [
        ('Paper I (Classes I–V)', 'Child Development & Pedagogy 30, Language I 30, Language II (English) 30, Mathematics 30, Environmental Studies 30', '150 questions, 150 marks · 2 hours 30 minutes'),
        ('Paper II (Classes VI–VIII)', 'Child Development & Pedagogy 30, Language I 30, Language II (English) 30, and Mathematics & Science 60 or Social Studies 60', '150 questions, 150 marks · 2 hours 30 minutes')])),
      ('', 'note', 'Each question carries one mark and there is no negative marking. Candidates who want to teach Classes I to VIII write both papers. The pattern is '
                   'the one followed in the January 2026 test (see the papers below); the Information Bulletin gives the full structure.'),
      ('Pass marks', 'table', [
        ('General / EWS', '60% and above'),
        ('BC', '50% and above'),
        ('SC / ST / Differently abled', '40% and above'),
        ('Validity of the TET certificate', 'For life, unless the Government of Telangana notifies otherwise')]),
    ],
    faqs=[
      ('When is TG TET January 2027?', 'Between 3 and 15 January 2027, as an online computer-based test in two sessions a day. The detailed schedule will be published by the department.'),
      ('What is the last date to apply for TG TET January 2027?', '10 December 2026. Applications and fee payment opened on 16 November 2026 at schooledu.telangana.gov.in.'),
      ('What is the TG TET fee?', '₹750 for one paper and ₹1,000 for both papers for General and BC candidates; ₹700 and ₹950 for SC, ST and PwD candidates.'),
      ('What are the TG TET pass marks?', '60% for General and EWS candidates, 50% for BC candidates and 40% for SC, ST and differently abled candidates.'),
      ('Where can I practise TG TET previous papers?', 'On Learn with Anil: the January 2026 Paper I, Paper II Mathematics & Science and Paper II Social Studies (Telugu medium), with the department\'s answers and explanations in Telugu and English, as 150-minute timed tests or subject-wise practice.'),
    ])
ASOF_PAGE['tg-tet-notification-2027.html'] = '6 December 2026'

NEW['appsc-hwo-notification-2026.html'] = dict(   # Anil, 6 Dec 2026: APPSC HWO PYQs; facts from APPSC's detailed Notification 25/2026 of 09/10/2026 (psc.ap.gov.in)
    exam='appsc-hwo', board='APPSC', site='psc.ap.gov.in', crumb='APPSC Hostel Welfare Officer Notification 2026', faq_asof='6 December 2026',
    title='APPSC Hostel Welfare Officer Notification 2026 – 97 HWO Grade-II Posts, Qualification, Fee, Exam Pattern & Previous Papers | Learn with Anil',
    desc='APPSC Notification 25/2026 (9 October 2026): 97 Hostel Welfare Officer Grade-II posts in the A.P. Social Welfare (41), Tribal Welfare (23) and B.C. Welfare (33) '
         'Subordinate Services, pay ₹37,640–1,15,500; online applications 9 to 29 October 2026; age 18–44; graduation with B.Ed.; computer-based test of two papers '
         '(General Studies & Mental Ability, Education); and the 2026 HWO papers with answers.',
    h1='APPSC Hostel Welfare Officer notification 2026: 97 posts',
    lede='The Andhra Pradesh Public Service Commission has notified 97 posts of Hostel Welfare Officer Grade-II in the A.P. Social Welfare, Tribal Welfare and Backward '
         'Classes Welfare Subordinate Services (Notification No. 25/2026, 9 October 2026). Online applications ran from 9 to 29 October 2026; the date of the '
         'computer-based test will be announced by APPSC. Below: posts, eligibility, fee, the two-paper pattern and the 2026 papers with answers.',
    te='ఏపీపీఎస్సీ హాస్టల్ వెల్ఫేర్ ఆఫీసర్ గ్రేడ్-II నోటిఫికేషన్ (నం. 25/2026): సాంఘిక సంక్షేమం 41, గిరిజన సంక్షేమం 23, బీసీ సంక్షేమం 33 — మొత్తం 97 పోస్టులు; '
       'దరఖాస్తులు 9 నుంచి 29 అక్టోబర్ 2026; అర్హత డిగ్రీ + బి.ఎడ్.; పేపర్-1 జనరల్ స్టడీస్ & మెంటల్ ఎబిలిటీ, పేపర్-2 ఎడ్యుకేషన్. 2026 పాత ప్రశ్నాపత్రాలు సమాధానాలతో ఇక్కడ.',
    pdf='https://psc.ap.gov.in/Documents/NotificationDocuments/HWO_252026.pdf', pdfname='APPSC Notification No. 25/2026 (Hostel Welfare Officer Grade-II), 9 October 2026, psc.ap.gov.in',
    more_src=[('https://psc.ap.gov.in/Documents/NotificationDocuments/HostelWelfare_Grade_II_252026.pdf', 'APPSC brief notification, 15 September 2026'),
              ('https://psc.ap.gov.in/Documents/NotificationDocuments/HWO_Notification_152025_16092025.pdf', 'APPSC Notification No. 15/2025 (HWO Grade-II (Women), B.C. Welfare)')],
    related=[],
    sections=[
      ('Posts (Notification 25/2026)', 'table+', (['Post', 'Vacancies', 'Pay (₹ per month)'], [
        ('Hostel Welfare Officer Grade-II, A.P. Social Welfare Subordinate Service', '41 (7 carried forward)', '37,640 – 1,15,500'),
        ('Hostel Welfare Officer Grade-II, A.P. Tribal Welfare Subordinate Service', '23 (3 carried forward)', '37,640 – 1,15,500'),
        ('Hostel Welfare Officer Grade-II, A.P. Backward Classes Welfare Subordinate Service', '33 (1 carried forward)', '37,640 – 1,15,500')])),
      ('Key facts', 'table', [
        ('Notification', 'No. 25/2026, dated 9 October 2026 (brief notification 15 September 2026); general and limited recruitment; district-wide posts'),
        ('Online applications', '9 to 29 October 2026, up to 11.59 pm, at psc.ap.gov.in (after One Time Profile Registration)'),
        ('Age', '18 to 44 years as on 1 July 2026, with the usual relaxations'),
        ('Qualification', 'Social Welfare and B.C. Welfare: graduation with B.Ed. (or B.T.); Tribal Welfare: graduation with a Diploma in Education or B.Ed.'),
        ('Fee', '₹250 application processing fee + ₹80 examination fee; SC, ST, BC, PBD, ex-servicemen and white-card families are exempt from the ₹80 exam fee'),
        ('Selection', 'Written examination, online computer-based test (CBRT); date to be announced; a Computer Proficiency Test is also prescribed')]),
      ('Written examination', 'table+', (['Paper', 'Subject', 'Questions · time · marks'], [
        ('Paper I', 'General Studies & Mental Ability (degree standard)', '150 · 150 minutes · 150'),
        ('Paper II', 'Education (degree standard): foundations of education, educational psychology, trends in education', '150 · 150 minutes · 150')])),
      ('', 'note', 'A third of a mark is deducted for each wrong answer. The 2026 HWO papers on this site (Notification 15/2025: Paper I of 27 January 2026 and Paper II '
                   'Education of 28 January 2026) follow the same pattern.'),
    ],
    faqs=[
      ('How many posts are in APPSC Hostel Welfare Officer 2026?', '97 Hostel Welfare Officer Grade-II posts: 41 in Social Welfare, 23 in Tribal Welfare and 33 in B.C. Welfare (Notification 25/2026).'),
      ('What is the qualification for APPSC HWO?', 'Graduation with B.Ed. (or B.T.) for Social Welfare and B.C. Welfare; graduation with a Diploma in Education or B.Ed. for Tribal Welfare.'),
      ('What is the APPSC HWO exam pattern?', 'Two objective papers of 150 questions, 150 marks and 150 minutes each: General Studies & Mental Ability and Education, with a third of a mark deducted for each wrong answer.'),
      ('When is the APPSC HWO exam?', 'APPSC will announce the date of the computer-based test; applications closed on 29 October 2026.'),
      ('Where can I practise APPSC HWO previous papers?', 'On Learn with Anil: Paper II Education (28 January 2026) and Paper I General Studies & Mental Ability (27 January 2026), with APPSC\'s final-key answers and explanations in Telugu and English.'),
    ])
ASOF_PAGE['appsc-hwo-notification-2026.html'] = '6 December 2026'

NEW['appsc-supervisor-notification-2026.html'] = dict(   # Anil, 6 Dec 2026: APPSC Supervisor Grade-I PYQs; facts from APPSC's detailed Notification 13/2026 of 16/10/2026 (psc.ap.gov.in)
    exam='appsc-supervisor', board='APPSC', site='psc.ap.gov.in', crumb='APPSC Supervisor Grade-I Notification 2026', faq_asof='6 December 2026',
    title='APPSC Supervisor Grade-I Notification 2026 – 31 Posts (Women Only), Qualification, Fee, Exam Pattern & Previous Papers | Learn with Anil',
    desc='APPSC Notification 13/2026 (16 October 2026): 31 posts of Supervisor Grade-I in the A.P. Women Development and Child Welfare Subordinate Service, for women only, '
         'pay ₹37,640–1,15,500; online applications 16 October to 5 November 2026; age 18–44; degree in Home Science, Social Work or a listed subject; computer-based test '
         'of two papers (General Studies & Mental Ability, Home Science & Social Work); and the 2022 Supervisor papers with answers.',
    h1='APPSC Supervisor Grade-I notification 2026: 31 posts for women',
    lede='The Andhra Pradesh Public Service Commission has notified 31 posts of Supervisor Grade-I in the A.P. Women Development and Child Welfare Subordinate Service, '
         'open only to women (Notification No. 13/2026, 16 October 2026). Supervisors guide the anganwadi centres of the ICDS projects. Online applications ran from '
         '16 October to 5 November 2026; the date of the computer-based test will be announced by APPSC. Below: posts, eligibility, fee, the two-paper pattern and the '
         'previous papers with answers.',
    te='ఏపీపీఎస్సీ సూపర్వైజర్ గ్రేడ్-I నోటిఫికేషన్ (నం. 13/2026): మహిళాభివృద్ధి, శిశు సంక్షేమ శాఖలో 31 పోస్టులు (మహిళలకు మాత్రమే); దరఖాస్తులు 16 అక్టోబర్ నుంచి 5 నవంబర్ 2026; '
       'అర్హత హోమ్ సైన్స్ / సోషల్ వర్క్ డిగ్రీ లేదా నోటిఫికేషన్‌లోని డిగ్రీలు; పేపర్-1 జనరల్ స్టడీస్ & మెంటల్ ఎబిలిటీ, పేపర్-2 హోమ్ సైన్స్ & సోషల్ వర్క్. 2022 పాత ప్రశ్నాపత్రాలు సమాధానాలతో ఇక్కడ.',
    pdf='https://psc.ap.gov.in/Documents/NotificationDocuments/Supervisior_Grade_I_132026_16102026.pdf',
    pdfname='APPSC Notification No. 13/2026 (Supervisor Grade-I, A.P. Women Development and Child Welfare Subordinate Service), 16 October 2026, psc.ap.gov.in',
    more_src=[('https://psc.ap.gov.in/Documents/NotificationDocuments/Supervisor_Grade_I_132026.pdf', 'APPSC brief notification, 15 September 2026'),
              ('https://psc.ap.gov.in/Documents/NotificationDocuments/21_2021.pdf', 'APPSC Notification No. 21/2021 (Extension Officer Grade-I (Supervisor), 22 posts)')],
    related=[],
    sections=[
      ('Posts (Notification 13/2026)', 'table+', (['Zone', 'Vacancies', 'Pay (₹ per month)'], [
        ('Zone I', '5', '37,640 – 1,15,500'), ('Zone II', '5', '37,640 – 1,15,500'), ('Zone III', '4', '37,640 – 1,15,500'),
        ('Zone IV', '7 (1 carried forward)', '37,640 – 1,15,500'), ('Zone V', '5', '37,640 – 1,15,500'), ('Zone VI', '5', '37,640 – 1,15,500'),
        ('Total', '31', 'Supervisor Grade-I, A.P. Women Development and Child Welfare Subordinate Service (zonal post, women only)')])),
      ('Key facts', 'table', [
        ('Notification', 'No. 13/2026, dated 16 October 2026 (brief notification 15 September 2026); general recruitment; zonal posts; only for women'),
        ('Online applications', '16 October to 5 November 2026, up to 11.59 pm, at psc.ap.gov.in (after One Time Profile Registration)'),
        ('Age', '18 to 44 years as on 1 July 2026, with the usual relaxations'),
        ('Qualification', "Bachelor's degree in Home Science or Bachelor of Social Work; or a degree in Sociology, or one of the B.Sc. food and nutrition degrees listed in the notification (with Botany/Zoology and Chemistry/Bio-Chemistry)"),
        ('Fee', '₹250 application processing fee + ₹80 examination fee; SC, ST, BC, PBD, ex-servicemen and white-card families are exempt from the ₹80 exam fee'),
        ('Selection', 'Written examination, online computer-based test (CBRT); date to be announced; shortlisted candidates must also qualify a Computer Proficiency Test')]),
      ('Written examination', 'table+', (['Paper', 'Subject', 'Questions · time · marks'], [
        ('Paper I', 'General Studies & Mental Ability (degree standard)', '150 · 150 minutes · 150'),
        ('Paper II', 'Home Science & Social Work: food science and nutrition, child development, extension and rural development, social work', '150 · 150 minutes · 150')])),
      ('', 'note', 'A third of a mark is deducted for each wrong answer. The last recruitment (Notification 21/2021, Extension Officer Grade-I (Supervisor), 22 posts) '
                   'had the same two papers on 7 November 2022; both are on this site with APPSC\'s final-key answers.'),
    ],
    faqs=[
      ('How many posts are in APPSC Supervisor Grade-I 2026?', '31 posts of Supervisor Grade-I in the A.P. Women Development and Child Welfare Subordinate Service, for women only (Notification 13/2026).'),
      ('What is the qualification for APPSC Supervisor Grade-I?', "A bachelor's degree in Home Science or Social Work, or a degree in Sociology or one of the B.Sc. food and nutrition degrees listed in the notification."),
      ('What is the APPSC Supervisor exam pattern?', 'Two objective papers of 150 questions, 150 marks and 150 minutes each: General Studies & Mental Ability and Home Science & Social Work, with a third of a mark deducted for each wrong answer.'),
      ('When is the APPSC Supervisor Grade-I exam?', 'APPSC will announce the date of the computer-based test; applications closed on 5 November 2026.'),
      ('Where can I practise APPSC Supervisor previous papers?', "On Learn with Anil: Paper II Home Science & Social Work and Paper I General Studies & Mental Ability of 7 November 2022, with APPSC's final-key answers and explanations in Telugu and English."),
    ])
ASOF_PAGE['appsc-supervisor-notification-2026.html'] = '6 December 2026'

NEW['appsc-fso-notification-2026.html'] = dict(   # Anil, 6 Dec 2026: APPSC FSO PYQs; facts from APPSC's detailed Notification 17/2026 of 16/10/2026 (psc.ap.gov.in)
    exam='appsc-fso', board='APPSC', site='psc.ap.gov.in', crumb='APPSC Forest Section Officer Notification 2026', faq_asof='6 December 2026',
    title='APPSC Forest Section Officer Notification 2026 – 26 FSO Posts, Qualification, Physical Standards, Exam Pattern & Previous Papers | Learn with Anil',
    desc='APPSC Notification 17/2026 (16 October 2026): 26 Forest Section Officer posts in the A.P. Forest Subordinate Service in 16 districts, pay ₹32,670–1,01,970; '
         'online applications 16 October to 5 November 2026; age 18–30; science or engineering degree; physical standards and walking test; Main Examination of '
         'General Studies, Mathematics and General Forestry; and the 2025–26 FSO papers with answers.',
    h1='APPSC Forest Section Officer notification 2026: 26 posts',
    lede='The Andhra Pradesh Public Service Commission has notified 26 posts of Forest Section Officer in the A.P. Forest Subordinate Service, district-wise in 16 '
         'districts (Notification No. 17/2026, 16 October 2026). Online applications ran from 16 October to 5 November 2026; the exam date will be announced by APPSC. '
         'Below: posts, eligibility, physical standards, fee, the exam pattern and the previous papers with answers.',
    te='ఏపీపీఎస్సీ ఫారెస్ట్ సెక్షన్ ఆఫీసర్ నోటిఫికేషన్ (నం. 17/2026): 16 జిల్లాల్లో 26 పోస్టులు; దరఖాస్తులు 16 అక్టోబర్ నుంచి 5 నవంబర్ 2026; వయసు 18–30; '
       'సైన్స్/ఇంజనీరింగ్ డిగ్రీ; మెయిన్స్ పేపర్-1 జనరల్ స్టడీస్, పేపర్-2 గణితం, పేపర్-3 జనరల్ ఫారెస్ట్రీ; నడక పరీక్ష. 2025–26 పాత ప్రశ్నాపత్రాలు సమాధానాలతో ఇక్కడ.',
    pdf='https://psc.ap.gov.in/Documents/NotificationDocuments/FSODetailedNotification_172026.pdf',
    pdfname='APPSC Notification No. 17/2026 (Forest Section Officer, A.P. Forest Subordinate Service), 16 October 2026, psc.ap.gov.in',
    more_src=[('https://psc.ap.gov.in/Documents/NotificationDocuments/Forest_Section_Officer_172026.pdf', 'APPSC brief notification, 15 September 2026'),
              ('https://psc.ap.gov.in/Documents/NotificationDocuments/FSONotification_072025_22072025.pdf', 'APPSC Notification No. 07/2025 (Forest Section Officer)')],
    related=[],
    sections=[
      ('Posts by district (Notification 17/2026)', 'table+', (['District', 'Posts'], [
        ('Srikakulam', '1'), ('Vizianagaram', '1'), ('Visakhapatnam', '1'), ('Kakinada', '1'), ('East Godavari', '2'), ('Eluru', '4'), ('NTR', '2'), ('Palnadu', '2'),
        ('Prakasam', '2'), ('S.P.S.R. Nellore', '1'), ('Tirupati', '1'), ('Annamayya', '2'), ('Y.S.R. Kadapa', '2'), ('Kurnool', '2'), ('Sri Satya Sai', '1'), ('Chittoor', '1'),
        ('Total', '26 (pay ₹32,670 – 1,01,970)')])),
      ('Key facts', 'table', [
        ('Notification', 'No. 17/2026, dated 16 October 2026 (brief notification 15 September 2026); general recruitment; district posts'),
        ('Online applications', '16 October to 5 November 2026, up to 11.59 pm, at psc.ap.gov.in (after One Time Profile Registration)'),
        ('Age', '18 to 30 years as on 1 July 2026, with the usual relaxations'),
        ('Qualification', "Bachelor's degree with Botany, Forestry, Horticulture, Zoology, Physics, Chemistry, Mathematics, Statistics, Geology or Agriculture as a subject, or B.E. in Chemical, Mechanical or Civil Engineering"),
        ('Physical standards', 'Men: height 163 cm, chest 84 cm (5 cm expansion); women: height 150 cm, chest 79 cm (5 cm expansion); height relaxed by 5 cm for STs and the listed hill communities'),
        ('Walking test', 'Men 25 km and women 16 km in 4 hours (qualifying), for candidates shortlisted 1:2 after the written test, plus a medical examination'),
        ('Fee', '₹250 application processing fee + ₹80 examination fee; SC, ST, BC, ex-servicemen and white-card families are exempt from the ₹80 exam fee'),
        ('Selection', 'Written examination (computer-based); date to be announced; then the walking test and medical examination')]),
      ('Main examination', 'table+', (['Paper', 'Subject', 'Questions · time · marks'], [
        ('Qualifying', 'General English (50) and General Telugu (50), SSC standard', '100 · 100 minutes · 100'),
        ('Paper I', 'General Studies & Mental Ability', '150 · 150 minutes · 150'),
        ('Paper II', 'Mathematics (SSC standard)', '150 · 150 minutes · 150'),
        ('Paper III', 'General Forestry', '150 · 150 minutes · 150')])),
      ('', 'note', 'A third of a mark is deducted for each wrong answer. In the last recruitment (Notification 07/2025) APPSC first held a Screening Test on 7 September 2025, '
                   'then the Main Examination on 12 and 13 February 2026; all four papers are on this site with APPSC\'s answers.'),
    ],
    faqs=[
      ('How many posts are in APPSC Forest Section Officer 2026?', '26 Forest Section Officer posts in the A.P. Forest Subordinate Service, district-wise in 16 districts (Notification 17/2026).'),
      ('What is the age limit for APPSC FSO?', '18 to 30 years as on 1 July 2026, with the usual relaxations.'),
      ('What is the APPSC FSO exam pattern?', 'A qualifying test in General English and Telugu, then three papers of 150 questions and 150 marks each: General Studies & Mental Ability, Mathematics (SSC standard) and General Forestry, followed by a walking test.'),
      ('When is the APPSC FSO exam?', 'APPSC will announce the exam date; applications closed on 5 November 2026.'),
      ('Where can I practise APPSC FSO previous papers?', "On Learn with Anil: the 2025 Screening Test and the 2026 Main Examination papers (GS & MA, Mathematics, General Forestry), with APPSC's answers and explanations in Telugu and English."),
    ])
ASOF_PAGE['appsc-fso-notification-2026.html'] = '6 December 2026'

NEW['appsc-fbo-notification-2026.html'] = dict(   # Anil, 6 Dec 2026: APPSC FBO PYQs; facts from APPSC's detailed Notification 18/2026 of 16/10/2026 (psc.ap.gov.in)
    exam='appsc-fbo', board='APPSC', site='psc.ap.gov.in', crumb='APPSC Forest Beat Officer Notification 2026', faq_asof='6 December 2026',
    title='APPSC Forest Beat Officer Notification 2026 – 23 FBO Posts, Inter Qualification, Physical Standards, Exam Pattern & Previous Papers | Learn with Anil',
    desc='APPSC Notification 18/2026 (16 October 2026): 23 Forest Beat Officer posts in the A.P. Forest Subordinate Service in 10 districts, pay ₹25,220–80,910; online '
         'applications 16 October to 5 November 2026; age 18–30; Intermediate pass; physical standards and walking test; exam of General Studies and General Science & '
         'Mathematics; and the 2025–26 FBO papers with answers.',
    h1='APPSC Forest Beat Officer notification 2026: 23 posts',
    lede='The Andhra Pradesh Public Service Commission has notified 23 posts of Forest Beat Officer in the A.P. Forest Subordinate Service, district-wide in 10 districts '
         '(Notification No. 18/2026, 16 October 2026). Intermediate is the qualification. Online applications ran from 16 October to 5 November 2026; the exam date will '
         'be announced by APPSC. Below: posts, eligibility, physical standards, fee, the exam pattern and the previous papers with answers.',
    te='ఏపీపీఎస్సీ ఫారెస్ట్ బీట్ ఆఫీసర్ నోటిఫికేషన్ (నం. 18/2026): 10 జిల్లాల్లో 23 పోస్టులు; దరఖాస్తులు 16 అక్టోబర్ నుంచి 5 నవంబర్ 2026; వయసు 18–30; అర్హత ఇంటర్మీడియట్; '
       'పేపర్-1 జనరల్ స్టడీస్ & మెంటల్ ఎబిలిటీ, పేపర్-2 జనరల్ సైన్స్ & జనరల్ మ్యాథమెటిక్స్; నడక పరీక్ష. 2025–26 పాత ప్రశ్నాపత్రాలు సమాధానాలతో ఇక్కడ.',
    pdf='https://psc.ap.gov.in/Documents/NotificationDocuments/FBODetailedNotification_182026.pdf',
    pdfname='APPSC Notification No. 18/2026 (Forest Beat Officer, A.P. Forest Subordinate Service), 16 October 2026, psc.ap.gov.in',
    more_src=[('https://psc.ap.gov.in/Documents/NotificationDocuments/Forest_Beat_Officer_182026.pdf', 'APPSC brief notification, 15 September 2026'),
              ('https://psc.ap.gov.in/Documents/NotificationDocuments/FBO_ABO_Notification_14072025.pdf', 'APPSC Notification No. 06/2025 (Forest Beat Officer and Assistant Beat Officer)')],
    related=[],
    sections=[
      ('Posts by district (Notification 18/2026)', 'table+', (['District', 'Posts'], [
        ('Alluri Sitharama Raju (Agency)', '3'), ('Anakapalli', '1'), ('Eluru (Agency)', '2'), ('Prakasam', '2'), ('Nellore', '1'), ('Nandyal', '4'), ('Tirupati', '3'),
        ('Annamayya', '2'), ('Y.S.R. Kadapa', '3'), ('Chittoor', '2'), ('Total', '23 (pay ₹25,220 – 80,910)')])),
      ('Key facts', 'table', [
        ('Notification', 'No. 18/2026, dated 16 October 2026 (brief notification 15 September 2026); general recruitment; district-wide posts'),
        ('Online applications', '16 October to 5 November 2026, up to 11.59 pm, at psc.ap.gov.in (after One Time Profile Registration)'),
        ('Age', '18 to 30 years as on 1 July 2026, with the usual relaxations'),
        ('Qualification', 'Intermediate examination or its equivalent'),
        ('Physical standards', 'Men: height 163 cm, chest 84 cm (5 cm expansion); women: height 150 cm, chest 79 cm (5 cm expansion); relaxations for STs and the listed hill communities; normal eyesight'),
        ('Walking test', 'Men 25 km and women 16 km in 4 hours (qualifying), plus a medical examination'),
        ('Fee', '₹250 application processing fee + ₹80 examination fee; exemptions from the exam fee as in the notification'),
        ('Selection', 'Written examination; date to be announced; then the walking test and medical examination')]),
      ('Written examination', 'table+', (['Paper', 'Subject', 'Questions · time · marks'], [
        ('Qualifying', 'Essay in English, Telugu or Urdu (descriptive)', '1 · 45 minutes · 50'),
        ('Paper I', 'General Studies & Mental Ability', '100 · 100 minutes · 100'),
        ('Paper II', 'General Science & General Mathematics (SSC standard)', '100 · 100 minutes · 100')])),
      ('', 'note', 'A third of a mark is deducted for each wrong answer. In the last recruitment (Notification 06/2025, Forest Beat Officer and Assistant Beat Officer) APPSC '
                   'first held a Screening Test on 7 September 2025, then the Main Examination on 9 and 10 February 2026; these papers are on this site with APPSC\'s answers.'),
    ],
    faqs=[
      ('How many posts are in APPSC Forest Beat Officer 2026?', '23 Forest Beat Officer posts in the A.P. Forest Subordinate Service, district-wide in 10 districts (Notification 18/2026).'),
      ('What is the qualification for APPSC FBO?', 'A pass in the Intermediate examination or its equivalent, with the physical standards and a walking test.'),
      ('What is the APPSC FBO exam pattern?', 'A qualifying essay, then Paper I General Studies & Mental Ability and Paper II General Science & General Mathematics, each of 100 questions and 100 marks.'),
      ('When is the APPSC FBO exam?', 'APPSC will announce the exam date; applications closed on 5 November 2026.'),
      ('Where can I practise APPSC FBO previous papers?', "On Learn with Anil: the 2025 Screening Test and the 2026 Main Examination papers, with APPSC's answers and explanations in Telugu and English."),
    ])
ASOF_PAGE['appsc-fbo-notification-2026.html'] = '6 December 2026'

NEW['mpsc-group-c-notification-2026.html'] = dict(   # Anil, 15 Nov 2026: MPSC Group C (apply till 27 November; prelims 24 January 2027); facts from MPSC's own PDFs (in Marathi), read on 16 Nov 2026
    exam='mpsc-group-c', board='MPSC', site='mpsc.gov.in', crumb='MPSC Group C Notification 2026', faq_asof='16 November 2026',
    title='MPSC Group C Notification 2026: 16,717 Posts, Apply 13–27 November, Prelims 24 January 2027, Pattern & Previous Papers | Learn with Anil',
    desc='MPSC Group C 2026 (Advt. No. 017/2026): the corrigendum of 6 November 2026 raised the posts to 16,717 in 27 cadres, reopened online applications from 13 to 27 '
         'November 2026 (fee by 30 November) and moved the Group-C Combined Prelims to 24 January 2027. Cadre-wise posts, age limit, fee, exam pattern and MPSC Group C '
         'previous year papers with answers in Marathi and English.',
    h1='MPSC Group C notification 2026: 16,717 posts, prelims on 24 January 2027',
    lede='The Maharashtra Public Service Commission (MPSC) advertised the Maharashtra Group-C Services Combined Preliminary Examination 2026 (Advt. No. 017/2026) on '
         '25 June 2026 for 2,619 posts. Two corrigenda added cadres and posts, and the one of 6 November 2026 takes the total to 16,717 posts in 27 cadres, from Clerk-Typist '
         'and Talathi to Staff Nurse and Civil Engineering Assistant. Applications and cadre options are open again from 13 to 27 November 2026, and the prelims is now on '
         '24 January 2027. Below: the key dates, the posts, who can apply, the exam pattern and the MPSC Group C previous papers to practise.',
    mr='महाराष्ट्र लोकसेवा आयोग: महाराष्ट्र गट-क सेवा संयुक्त पूर्व परीक्षा-२०२६ (जाहिरात क्र. ०१७/२०२६) — शुद्धिपत्रक दि. ०६ नोव्हेंबर २०२६ नुसार २७ संवर्गांतील एकूण १६,७१७ पदे; '
       'अर्ज/विकल्प १३ ते २७ नोव्हेंबर २०२६, शुल्क ३० नोव्हेंबरपर्यंत; पूर्व परीक्षा २४ जानेवारी २०२७.',
    pdf='https://mpsc.gov.in/adv_notification/8', pdfname='MPSC Advt. No. 017/2026 and its corrigenda, mpsc.gov.in > Advertisements',
    more_src=[('https://mpsconline.gov.in', 'MPSC online application system (mpsconline.gov.in)'),
              ('https://mpsc.gov.in/prev_que_papers/9', 'MPSC previous question papers'), ('https://mpsc.gov.in/answer_keys_of_examinations/45', 'MPSC answer keys')],
    sections=[
      ('Key dates', 'table', [
        ('Advertisement', 'Advt. No. 017/2026, 25 June 2026 (2,619 posts; first applications 27 June to 17 July 2026)'),
        ('Corrigenda', '16 July 2026 (offline OMR exam), 22 July 2026 (+3,088 posts, 5,707 in all), 1 August 2026 (exam pattern), 9 September 2026 (exam moved to 3 January 2027), '
                       '6 November 2026 (16,717 posts, new applications, exam moved to 24 January 2027), 13 November 2026 (qualifications for Craft Instructor and Civil Engineering Assistant)'),
        ('New applications and cadre options', '13 November 2026, 2 pm to 27 November 2026, 11.59 pm on mpsconline.gov.in'),
        ('Last date for the fee', '30 November 2026, 11.59 pm (online only: debit or credit card, net banking, UPI; the challan option is closed)'),
        ('Group-C Combined Prelims', 'Sunday, 24 January 2027, offline (OMR), at all district centres'),
        ('Main exam', 'Dates to be announced after the prelims result')]),
      ('Posts and vacancies (16,717)', 'table+', (['Cadre', 'Department', 'Posts'], [
        ('Clerk-Typist (लिपिक-टंकलेखक)', 'Various appointing authorities', '3,966'),
        ('Staff Nurse (अधिपरिचारिका)', 'Medical Education & Drugs', '3,911'),
        ('Village Revenue Officer (Talathi), Group-C', 'Revenue & Forest', '1,840'),
        ('Craft Instructor (शिल्प निदेशक)', 'Skills, Employment, Entrepreneurship & Innovation', '1,388'),
        ('Assistant Agriculture Officer', 'Agriculture, Animal Husbandry, Dairy Development & Fisheries', '1,203'),
        ('Civil Engineering Assistant', 'Water Resources 949 · Public Works 934', '1,883'),
        ('Assistant Motor Vehicle Inspector, Group-C', 'Home (Transport)', '461'),
        ('Livestock Supervisor', 'Agriculture, Animal Husbandry, Dairy Development & Fisheries', '322'),
        ('Tax Assistant', 'Finance', '282'),
        ('Assistant Fisheries Development Officer (Technical)', 'Agriculture, Animal Husbandry, Dairy Development & Fisheries', '254'),
        ('Mathematics & Drawing Instructor', 'Skills, Employment, Entrepreneurship & Innovation', '241'),
        ('Supply Inspector', 'Food & Civil Supplies', '214'),
        ('Senior Record Keeper / Senior Clerk / Record Keeper', 'Various departments', '196'),
        ('Assistant Storekeeper', 'Skills department 182 · Public Works 6', '188'),
        ('Junior Chemist', 'Water Supply & Sanitation', '153'),
        ('Other cadres (10)', 'Junior Education Extension Officer 58, Tribal Development Inspector 47, Investigator 42, Junior Skill, Employment & Guidance Officer 32, '
                              'Assistant Superintendent 11, Industry Inspector 9, Storekeeper 9, Technical Assistant 3, Deputy Accountant / Head Clerk 3, Telephone Operator 1', '215'),
        ('Total (27 cadres)', '', '16,717')])),
      ('', 'note', 'Candidates who applied earlier need not apply again; they can add the new cadres they qualify for as an option in "My Account" (no new fee). Posts received '
                   'from the government until the prelims result is final are also counted for the prelims result. The cadre-wise reservation is in Annexure-1 of the 6 November '
                   'corrigendum on mpsc.gov.in.'),
      ('Exam pattern', 'table+', (['Stage', 'Paper', 'Marks'], [
        ('Combined Prelims (all cadres)', 'General Ability Test (सामान्य क्षमता चाचणी): 100 objective questions in Marathi and English, 1 hour; a quarter mark '
                                          'deducted for each wrong answer', '100'),
        ('Combined Main exam', 'One combined main exam for the administrative cadres that need a general degree (Clerk-Typist, Tax Assistant, Talathi and others)', '400'),
        ('Separate main exams', 'Technical cadres (such as AMVI, 300 marks, and Assistant Fisheries Development Officer) take their own main exam on their subject', 'by cadre')])),
      ('', 'note', 'The prelims syllabus covers current affairs, history (especially modern India and Maharashtra), geography (India and Maharashtra), the Indian Constitution '
                   'and polity, economy, general science, and intelligence test and arithmetic. The prelims only shortlists candidates for the main exam; the final selection '
                   'is on the main exam. The 2026 prelims was first advertised as a computer-based test; MPSC\'s corrigendum of 16 July 2026 made it an offline OMR exam.'),
      ('Who can apply', 'list', [
        'Indian citizen with a knowledge of Marathi. Most cadres need a degree from a recognised university; others need the qualification of their cadre '
        '(for example, Industry Inspector: an engineering or technology diploma or a science degree; AMVI: SSC and a 3-year diploma in automobile or mechanical engineering, '
        'with experience and driving licences as in the advertisement; Staff Nurse, Civil Engineering Assistant, Craft Instructor and Assistant Fisheries Development Officer: '
        'their professional qualification, listed in Annexure-3 of the 6 November corrigendum).',
        'Clerk-Typist and Tax Assistant: typing speed of at least 30 words a minute in Marathi and 40 in English (government commercial certificate or the equivalent '
        'computer typing course); some reserved categories get two years after appointment to pass it.',
        'Age as on 1 October 2026: at least 19 (18 for Tax Assistant); at most 38 years for the open category and 43 for backward classes, EWS and orphans, with more for '
        'sportspersons, ex-servicemen and persons with disabilities. A government resolution of 5 November 2026 relaxes the upper age limit by one more year.',
        'Prelims fee (not refundable): Rs. 394 for the open category, Rs. 294 for backward classes, EWS and orphans, Rs. 44 for ex-servicemen; bank charges extra.']),
    ],
    faqs=[
      ('What is the last date to apply for MPSC Group C 2026?', '27 November 2026 (11.59 pm) on mpsconline.gov.in; the fee can be paid online till 30 November 2026.'),
      ('When is the MPSC Group C prelims 2026 exam?', 'On 24 January 2027. It was first fixed for 25 October 2026, then for 3 January 2027; MPSC\'s corrigendum of 6 November 2026 moved it to 24 January 2027.'),
      ('How many vacancies are there in MPSC Group C 2026?', '16,717 posts in 27 cadres after the corrigendum of 6 November 2026 (the advertisement of 25 June 2026 had 2,619, and the corrigendum of 22 July 2026 raised it to 5,707).'),
      ('Do I need to apply again if I applied in June–July 2026?', 'No. Candidates who applied earlier keep their application and can add the new cadres they qualify for as options from "My Account", without paying the fee again.'),
      ('What is the MPSC Group C prelims exam pattern?', 'One objective paper, the General Ability Test: 100 questions, 100 marks, 1 hour, in Marathi and English, with a quarter mark deducted for each wrong answer.'),
      ('What is the age limit for MPSC Group C 2026?', '19 to 38 years for the open category and up to 43 for backward classes, EWS and orphans, as on 1 October 2026 (18 is the minimum for Tax Assistant), plus the one-year relaxation of 5 November 2026.'),
      ('What is the MPSC Group C application fee?', 'Rs. 394 for the open category, Rs. 294 for backward classes, EWS and orphans, and Rs. 44 for ex-servicemen, plus bank charges.'),
      ('Where can I practise MPSC Group C previous papers?', 'On Learn with Anil: the MPSC Group-C Combined Prelims 2025 and 2024 and the Group-B & C Combined Prelims 2023, with MPSC\'s final answer key and explanations in Marathi and English.'),
    ])
ASOF_PAGE['mpsc-group-c-notification-2026.html'] = '16 November 2026'

NEW['gsssb-cce-notification-2026.html'] = dict(   # Anil, 15 Nov 2026: Gujarat GSSSB CCE 2.0 (apply till 30 November); facts from GSSSB's own PDFs (in Gujarati), read on 16 Nov 2026
    exam='gsssb-cce', board='GSSSB', site='gsssb.gujarat.gov.in', crumb='GSSSB CCE Notification 2026', faq_asof='16 November 2026',
    title='GSSSB CCE 2.0 Notification 2026: 1,237 Posts, Apply by 30 November, Exam Pattern, Age, Fee & Previous Papers | Learn with Anil',
    desc='GSSSB CCE 2.0 (Advt. No. 468/2026-27): 1,237 Class-III posts, 243 in Group-A (Senior Clerk, Head Clerk, Social Welfare Inspector, Sub Registrar and others) '
         'and 994 Junior Clerk posts in Group-B. Apply on ojas.gujarat.gov.in from 5 to 30 November 2026, fee by 2 December. Age, fee, the 150-mark prelims pattern '
         'and GSSSB CCE previous year papers with answers in Gujarati and English.',
    h1='GSSSB CCE 2.0 notification 2026: 1,237 posts, apply by 30 November',
    lede='The Gujarat Subordinate Service Selection Board (GSSSB) has advertised its second Combined Competitive Examination under the new rules, "CCE 2.0" '
         '(Advt. No. 468/2026-27), for 1,237 Class-III posts: 243 Group-A posts in eight cadres and 994 Junior Clerk posts in Group-B. Online applications on '
         'ojas.gujarat.gov.in are open from 5 November (2 pm) to 30 November 2026 (11.59 pm). Below: the key dates, the posts, who can apply, the exam pattern '
         'and the GSSSB CCE previous papers to practise.',
    gu='ગુજરાત ગૌણ સેવા પસંદગી મંડળ: ગુજરાત ગૌણ સેવા વર્ગ-૩ (ગ્રુપ-A તથા ગ્રુપ-B) સંયુક્ત સ્પર્ધાત્મક પરીક્ષા, જાહેરાત ક્રમાંક ૪૬૮/૨૦૨૬૨૭ — કુલ ૧,૨૩૭ જગ્યાઓ '
       '(ગ્રુપ-A ૨૪૩, ગ્રુપ-B જુનિયર ક્લાર્ક ૯૯૪); ઓનલાઇન અરજી ૫ થી ૩૦ નવેમ્બર ૨૦૨૬, ફી ૨ ડિસેમ્બર ૨૦૨૬ સુધી; પ્રાથમિક પરીક્ષા ૧૫૦ ગુણ, ૧૨૦ મિનિટ.',
    pdf='https://gsssb.gujarat.gov.in', pdfname='GSSSB Advt. No. 468/2026-27, gsssb.gujarat.gov.in > Advertisement',
    more_src=[('https://ojas.gujarat.gov.in', 'OJAS, the Gujarat government online application site (ojas.gujarat.gov.in)')],
    sections=[
      ('Key dates', 'table', [
        ('Advertisement', 'Advt. No. 468/2026-27, Gujarat Subordinate Services Class-III (Group-A and Group-B) Combined Competitive Examination'),
        ('Online applications', '5 November 2026, 2 pm to 30 November 2026, 11.59 pm on ojas.gujarat.gov.in'),
        ('Last date for the fee', '2 December 2026, 11.59 pm (online only)'),
        ('Preliminary exam', 'Computer-based (MCQ); GSSSB will announce the date'),
        ('Main exam', 'After the prelims result: descriptive for Group-A, objective (MCQ) for Group-B')]),
      ('Posts and vacancies (1,237)', 'table+', (['Post (Class-III)', 'Office', 'Posts'], [
        ('Sub Registrar, Grade-1', 'Inspector General of Registration', '6'),
        ('Sub Registrar, Grade-2', 'Inspector General of Registration', '15'),
        ('Assistant Tribal Development Officer', 'Director, Tribal Development', '50'),
        ('Social Welfare Inspector', 'Director, Developing Castes Welfare', '89'),
        ('Office Superintendent', 'Director, Prohibition & Excise', '7'),
        ('Office Assistant', 'Gujarat Public Service Commission', '15'),
        ('Head Clerk', 'Various heads of department', '10'),
        ('Senior Clerk', 'Various heads of department', '51'),
        ('Total Group-A', '', '243'),
        ('Junior Clerk (Group-B)', 'Various heads of department', '994'),
        ('Total', '', '1,237')])),
      ('', 'note', 'Fixed pay for the first five years: Rs. 49,600 a month for Sub Registrar Grade-1, Office Superintendent and Assistant Tribal Development Officer; '
                   'Rs. 40,800 for Sub Registrar Grade-2, Social Welfare Inspector and Head Clerk; Rs. 26,000 for Senior Clerk, Office Assistant and Junior Clerk. '
                   'The category-wise reservation of each post is in the advertisement.'),
      ('Exam pattern', 'table+', (['Stage', 'Paper', 'Marks'], [
        ('Preliminary (Group-A and Group-B together)', '150 objective questions in 120 minutes: Reasoning 60, Quantitative Aptitude 30, General Awareness and Current '
                                                       'Affairs 30, English 15, Gujarati 15; 0.25 mark deducted for each wrong answer', '150'),
        ('Main exam, Group-A (descriptive)', 'Paper I Gujarati Language Skill (100), Paper II English Language Skill (100), Paper III General Studies (150), 3 hours each', '350'),
        ('Main exam, Group-B (objective)', '120 minutes: Constitution 20, Economy 20, Public Administration 20, Ethics 10, Government Schemes 30, Current Affairs 30, '
                                           'History & Geography of Gujarat 20, Cultural Heritage of Gujarat 10, Gujarati & English 20, Science, Environment & IT 20', '200'),
      ])),
      ('', 'note', 'The prelims is only a screening test: its marks are not counted for the final list. Group-A and Group-B have separate lists, and about seven times the '
                   'posts in each category are called to the main exam. The minimum qualifying mark is 40% in each stage. GSSSB\'s earlier CCE prelims (Advt. 212/2023-24, '
                   'held in April–May 2024) had 100 questions in 60 minutes; the papers on this site are from that exam.'),
      ('Who can apply', 'list', [
        'Indian citizen with a graduate degree from a recognised university, a basic knowledge of computers as in the Gujarat Civil Services rules of 1967, and an '
        'adequate knowledge of Gujarati or Hindi or both.',
        'Age as on 30 November 2026: 20 to 35 years. Relaxation: 5 years for women of the general category and for men of the reserved categories, 10 years for women of '
        'the reserved categories and for men with disabilities, up to an upper age of 45; ex-servicemen get their service period plus 3 years.',
        'Prelims fee: Rs. 500 for the unreserved category; Rs. 400 for all women, SEBC, SC, ST, EWS, persons with disabilities and ex-servicemen. GSSSB refunds the fee '
        'to candidates who appear in the exam.']),
    ],
    faqs=[
      ('What is the last date to apply for GSSSB CCE 2.0?', '30 November 2026 (11.59 pm) on ojas.gujarat.gov.in; the fee can be paid online till 2 December 2026.'),
      ('How many posts are there in GSSSB CCE 2.0?', '1,237: 243 Group-A posts (Senior Clerk 51, Social Welfare Inspector 89, Assistant Tribal Development Officer 50 and others) and 994 Junior Clerk posts in Group-B.'),
      ('What is the GSSSB CCE 2.0 prelims exam pattern?', '150 objective questions for 150 marks in 120 minutes: Reasoning 60, Quantitative Aptitude 30, General Awareness and Current Affairs 30, English 15 and Gujarati 15, with 0.25 mark cut for each wrong answer.'),
      ('What is the age limit for GSSSB CCE 2.0?', '20 to 35 years as on 30 November 2026, with relaxations for women, reserved categories, persons with disabilities and ex-servicemen up to an upper age of 45.'),
      ('What is the GSSSB CCE application fee?', 'Rs. 500 for the unreserved category and Rs. 400 for women, SEBC, SC, ST, EWS, persons with disabilities and ex-servicemen; it is refunded to those who appear in the exam.'),
      ('When is the GSSSB CCE 2.0 exam date?', 'GSSSB has not announced the prelims date yet; it will be on gsssb.gujarat.gov.in.'),
      ('Where can I practise GSSSB CCE previous papers?', 'On Learn with Anil: GSSSB\'s own CCE Preliminary papers of 2024 (Advt. 212/2023-24) with its final answers and explanations in Gujarati and English.'),
    ])
ASOF_PAGE['gsssb-cce-notification-2026.html'] = '16 November 2026'

NEW['upsssc-inter-level-notification-2026.html'] = dict(   # Anil, 15 Nov 2026: UP UPSSSC Inter level (apply till 1 December); facts from UPSSSC's own advertisement (in Hindi), read on 16 Nov 2026
    exam='upsssc-inter-level', board='UPSSSC', site='upsssc.gov.in', crumb='UPSSSC Inter Level Mains Notification 2026', faq_asof='16 November 2026',
    title='UPSSSC Inter Level Mains Notification 2026: 1,784 Posts, Apply by 1 December, Exam Pattern & Previous Papers | Learn with Anil',
    desc='UPSSSC Advt. No. 26-Exam/2026, Combined Lower Subordinate (Intermediate Level) Mains for PET-2025 candidates: 1,784 posts including Gram Vikas Adhikari 525, '
         'Gram Panchayat Adhikari 508 and Vanijya Kar Sangrah Amin 235. Apply on upsssc.gov.in from 10 November to 1 December 2026. Posts, eligibility, exam '
         'pattern and UPSSSC Mains previous papers with answers in Hindi and English.',
    h1='UPSSSC Inter level Mains notification 2026: 1,784 posts, apply by 1 December',
    lede='The Uttar Pradesh Subordinate Services Selection Commission (UPSSSC) has advertised its Combined Lower Subordinate Services (Intermediate Level) Mains '
         '(Advt. No. 26-Exam/2026, published 16 October 2026) for 1,784 posts in twelve cadres, from Gram Vikas Adhikari and Gram Panchayat Adhikari to Vanijya Kar '
         'Sangrah Amin. Only candidates with a PET-2025 score card can apply, on upsssc.gov.in from 10 November to 1 December 2026. Below: the key dates, the posts, '
         'who can apply, the exam pattern and UPSSSC Mains previous papers to practise.',
    hi='उत्तर प्रदेश अधीनस्थ सेवा चयन आयोग: विज्ञापन संख्या-26-परीक्षा/2026, संयुक्त अवर अधीनस्थ सेवा (इण्टरमीडिएट स्तरीय) मुख्य परीक्षा (प्रा.अ.प.-2025)/26 — कुल 1784 पद; '
       'ऑनलाइन आवेदन 10 नवम्बर से 01 दिसम्बर 2026, शुल्क समायोजन एवं संशोधन 08 दिसम्बर 2026 तक; केवल PET-2025 स्कोर कार्ड धारक अभ्यर्थी।',
    pdf='https://upsssc.gov.in', pdfname='UPSSSC Advt. No. 26-Exam/2026, upsssc.gov.in > Advertisements',
    more_src=[],
    sections=[
      ('Key dates', 'table', [
        ('Advertisement', 'Advt. No. 26-Exam/2026, Combined Lower Subordinate Services (Intermediate Level) Mains Examination (PET-2025)/26, published 16 October 2026'),
        ('Online applications', '10 November to 1 December 2026 on upsssc.gov.in (registration, fee and final submission)'),
        ('Fee adjustment and corrections', 'Up to 8 December 2026'),
        ('Mains', 'UPSSSC will announce the date; candidates are shortlisted on their PET-2025 normalised score'),
      ]),
      ('Posts and vacancies (1,784)', 'table+', (['Post', 'Department', 'Posts'], [
        ('Gram Vikas Adhikari (Samaj Kalyan)', 'Social Welfare Directorate', '525'),
        ('Gram Panchayat Adhikari', 'Panchayati Raj Directorate', '508'),
        ('Vanijya Kar Sangrah Amin', 'State Tax Commissioner\'s office', '235'),
        ('Bhumi Arjan Amin', 'Land Acquisition Directorate, Revenue Board', '187'),
        ('Samaj Kalyan Paryavekshak', 'Social Welfare Directorate', '137'),
        ('Bhandar Pal evam Lipik', 'Medical & Health Services Directorate (118 + 2 special recruitment)', '120'),
        ('Sahakari Krishi Paryavekshak', 'Commissioner & Registrar, Cooperatives', '50'),
        ('Saraniyak', 'Consolidation Commissioner\'s office', '14'),
        ('Grihmata', 'Tribal Development Directorate', '5'),
        ('Farm Lipik and Bikri Karta', 'Jail Administration & Reform Services', '3'),
        ('Total', '', '1,784')])),
      ('', 'note', 'Pay: Level-3 (Rs. 21,700–69,100) for Gram Vikas Adhikari, Gram Panchayat Adhikari, Vanijya Kar Sangrah Amin, Bhumi Arjan Amin, Samaj Kalyan '
                   'Paryavekshak, Sahakari Krishi Paryavekshak and Grihmata; Level-2 for the other posts. The category-wise reservation of each post is in the advertisement.'),
      ('Exam pattern', 'table+', (['Part', 'Subjects', 'Questions'], [
        ('Part 1', 'History & National Movement 5, Polity & Constitution 5, Geography 5, Indian Economy & Social Development 5, Rural Society & Development 5, '
                   'Current Affairs 5, Science & Technology 5, Environment, Ecology & Disaster Management 10, Data Interpretation 10, General Hindi 10', '65'),
        ('Part 2', 'Computer & Information Technology', '15'),
        ('Part 3', 'Uttar Pradesh General Knowledge', '20'),
        ('Total', 'One objective paper, 100 marks, 2 hours; a quarter mark deducted for each wrong answer', '100')])),
      ('', 'note', 'UPSSSC used this pattern (five options per question, in Hindi and English) in its Lekhpal Mains of 21 May 2026 and its Graduate-level Mains of '
                   '23 August 2026; their papers, with UPSSSC\'s revised answer keys, are on this site.'),
      ('Who can apply', 'list', [
        'Only candidates who appeared in UPSSSC\'s Preliminary Eligibility Test 2025 (PET-2025) and were issued its score card; those with a zero or negative score are not shortlisted.',
        'The essential qualification of the post as given in the advertisement.',
        'Age: 18 to 40 years as on 1 July 2026, with the relaxations of Uttar Pradesh government rules for reserved categories.',
        'Fee: only the online processing fee of Rs. 25 is charged with the application, for every category; candidates shortlisted for the Mains pay the Mains fee separately before downloading the admit card.']),
    ],
    faqs=[
      ('What is the last date to apply for UPSSSC Inter level Mains 2026?', '1 December 2026 on upsssc.gov.in; fee adjustment and corrections are allowed till 8 December 2026.'),
      ('How many posts are there in UPSSSC Advt. 26-Exam/2026?', '1,784, including Gram Vikas Adhikari 525, Gram Panchayat Adhikari 508, Vanijya Kar Sangrah Amin 235 and Bhumi Arjan Amin 187.'),
      ('Who can apply for the UPSSSC Inter level Mains?', 'Only candidates with a UPSSSC PET-2025 score card and the qualification of the post; they are shortlisted for the Mains on their PET-2025 normalised score.'),
      ('What is the UPSSSC Inter level Mains exam pattern?', 'One objective paper of 100 questions in 2 hours with a quarter mark negative: general studies and General Hindi 65, Computer 15 and UP GK 20.'),
      ('What is the age limit?', '18 to 40 years as on 1 July 2026, with the usual UP relaxations for reserved categories.'),
      ('Where can I practise UPSSSC Mains previous papers?', 'On Learn with Anil: the Lekhpal Mains 2026, the Lower Subordinate (Graduate Level) Mains 2026 and the Gram Panchayat Adhikari Mains 2025, with UPSSSC\'s revised answer keys and explanations in Hindi and English.'),
    ])
ASOF_PAGE['upsssc-inter-level-notification-2026.html'] = '16 November 2026'

NEW['ugc-net-december-2026-notification.html'] = dict(   # Anil, 4 Dec 2026 (UGC NET Paper 1 + Political Science PYQs); facts from NTA's public notice of 8 Oct 2026 (ugcnet.nta.nic.in), read 4 Dec 2026
    exam='ugc-net', board='NTA', site='ugcnet.nta.nic.in', crumb='UGC NET December 2026', faq_asof='4 December 2026',
    title='UGC NET December 2026: Exam 14–19 December, Pattern, Paper 1 & Political Science Previous Papers | Learn with Anil',
    desc='UGC NET December 2026: NTA holds the computer-based exam for 87 subjects from 14 to 19 December 2026 (applications closed 31 October). Exam pattern, '
         'fee, eligibility and UGC NET Paper 1 and Political Science previous year papers with answers in Hindi and English.',
    h1='UGC NET December 2026: exam from 14 to 19 December',
    lede='The National Testing Agency (NTA) conducts UGC NET December 2026 for 87 subjects in computer-based mode from 14 to 19 December 2026. Online applications '
         'ran from 8 to 28 October 2026 (with late fee till 31 October) and are closed; the exam city slips, admit cards and the subject-wise schedule are on '
         'ugcnet.nta.nic.in. Below: the dates, the pattern and the previous papers to practise in the last days.',
    hi='यूजीसी नेट दिसंबर 2026: राष्ट्रीय परीक्षा एजेंसी (NTA) 87 विषयों की कंप्यूटर आधारित परीक्षा 14 से 19 दिसंबर 2026 तक आयोजित करेगी। ऑनलाइन आवेदन 8 से 28 अक्टूबर 2026 तक '
       '(विलंब शुल्क के साथ 31 अक्टूबर तक) थे। परीक्षा 3 घंटे की, पेपर-1 में 50 और विषय (पेपर-2) में 100 प्रश्न, प्रत्येक 2 अंक का, कोई ऋणात्मक अंकन नहीं।',
    pdf='https://ugcnet.nta.nic.in', pdfname="NTA public notice of 8 October 2026 (opening of the online application for UGC-NET December 2026), ugcnet.nta.nic.in",
    more_src=[],
    sections=[
      ('Key dates', 'table', [
        ('Online applications', '8 to 28 October 2026 (fee by 28 October); late submission with ₹500 late fee 29 to 31 October 2026 — closed'),
        ('Corrections in the form', '2 to 4 November 2026'),
        ('Examination', '14 to 19 December 2026, computer-based test; the date and shift of each candidate are on the admit card'),
        ('Answer keys and recorded responses', 'To be announced on ugcnet.nta.nic.in'),
      ]),
      ('Application fee', 'table', [
        ('General / Unreserved', '₹1,150'),
        ('General-EWS / OBC-NCL', '₹600'),
        ('SC / ST / PwD / Third gender', '₹325')]),
      ('Exam pattern', 'table+', (['Paper', 'What it tests', 'Questions · marks'], [
        ('Paper I (common to all subjects)', 'Teaching and research aptitude: teaching, research, comprehension, communication, mathematical and logical reasoning, data interpretation, ICT, people–development–environment, higher education', '50 · 100'),
        ('Paper II', 'The subject chosen by the candidate (for example Political Science, code 02)', '100 · 200'),
        ('Total', 'One sitting of 3 hours, no break; 2 marks per question, no negative marking', '150 · 300')])),
      ('What UGC NET qualifies you for', 'list', [
        'Junior Research Fellowship (JRF) and appointment as Assistant Professor, or',
        'appointment as Assistant Professor and admission to PhD, or',
        'admission to PhD only — in Indian universities and colleges, depending on the category the candidate qualifies in.']),
    ],
    faqs=[
      ('When is UGC NET December 2026?', 'From 14 to 19 December 2026, in computer-based mode, for 87 subjects; each candidate\'s date and shift are on the admit card.'),
      ('Can I still apply for UGC NET December 2026?', 'No. Applications closed on 28 October 2026, and on 31 October 2026 with the late fee.'),
      ('What is the UGC NET exam pattern?', 'Paper I (50 questions, 100 marks) and Paper II (100 questions, 200 marks) in one 3-hour sitting; every question carries 2 marks and there is no negative marking.'),
      ('Is UGC NET Paper 1 the same for all subjects?', 'Yes. Paper I (Teaching and Research Aptitude) is common to every subject, so its previous papers help every candidate.'),
      ('Where can I practise UGC NET previous papers?', 'On Learn with Anil: 12 Paper 1 shift papers and 11 Political Science papers from October 2022 to January 2026, in Hindi and English, with answers matched to NTA\'s final key and explanations.'),
    ])
ASOF_PAGE['ugc-net-december-2026-notification.html'] = '4 December 2026'

NEW['uppsc-ro-aro-notification-2026.html'] = dict(   # Anil, 15 Nov 2026: UPPSC RO/ARO (apply till 26 November); facts from UPPSC's own advertisement A-4/E-1/2026, read on 16 Nov 2026
    exam='uppsc-ro-aro', board='UPPSC', site='uppsc.up.nic.in', crumb='UPPSC RO/ARO Notification 2026', faq_asof='16 November 2026',
    title='UPPSC RO/ARO Notification 2026: 501 Posts, Apply by 26 November, Age, Fee, Exam Pattern & Previous Papers | Learn with Anil',
    desc='UPPSC Samiksha Adhikari / Sahayak Samiksha Adhikari (RO/ARO) Examination-2026, Advt. A-4/E-1/2026: 501 posts in the UP Secretariat, UPPSC, Board of Revenue '
         'and the Advocate General\'s office. Apply on uppsc.up.nic.in from 26 October to 26 November 2026. Age 21–40, fee, the 200-question prelims pattern and '
         'UPPSC RO/ARO previous papers with answers in Hindi and English.',
    h1='UPPSC RO/ARO notification 2026: 501 posts, apply by 26 November',
    lede='The Uttar Pradesh Public Service Commission (UPPSC) has advertised the Samiksha Adhikari / Sahayak Samiksha Adhikari Etc. (General / Special Recruitment) '
         'Examination-2026 (Advt. No. A-4/E-1/2026, 26 October 2026) for 501 posts. Online applications, with a One Time Registration (OTR) number, are open on '
         'uppsc.up.nic.in from 26 October to 26 November 2026. Below: the key dates, the posts, who can apply, the exam pattern and the UPPSC RO/ARO previous papers to practise.',
    hi='उत्तर प्रदेश लोक सेवा आयोग: समीक्षा अधिकारी/सहायक समीक्षा अधिकारी आदि (सामान्य/विशेष चयन) परीक्षा-2026, विज्ञापन संख्या A-4/E-1/2026 — कुल 501 पद; '
       'ऑनलाइन आवेदन 26 अक्टूबर से 26 नवम्बर 2026, संशोधन 03 दिसम्बर 2026 तक; प्रारंभिक परीक्षा 200 प्रश्न (सामान्य अध्ययन 140, सामान्य हिंदी 60), 3 घंटे।',
    pdf='https://uppsc.up.nic.in', pdfname='UPPSC Advt. No. A-4/E-1/2026, uppsc.up.nic.in > All Notifications/Advertisements',
    more_src=[('https://otr.pariksha.nic.in', 'One Time Registration (OTR) portal')],
    sections=[
      ('Key dates', 'table', [
        ('Advertisement', 'Advt. No. A-4/E-1/2026, 26 October 2026'),
        ('Online applications', '26 October to 26 November 2026 on uppsc.up.nic.in (an OTR number from otr.pariksha.nic.in is needed first)'),
        ('Last date for the fee', '26 November 2026'),
        ('Corrections and fee reconciliation', 'Up to 3 December 2026'),
        ('Prelims', 'UPPSC will announce the date'),
      ]),
      ('Posts and vacancies (501)', 'table+', (['Post', 'Office', 'Posts'], [
        ('Samiksha Adhikari', 'U.P. Secretariat 122 · UPPSC 3 · Board of Revenue 6', '131'),
        ('Samiksha Adhikari (Account)', 'U.P. Secretariat', '31'),
        ('Sahayak Samiksha Adhikari', 'U.P. Secretariat 261 · UPPSC 21 · Board of Revenue 2 · Office of the Advocate General 45', '329'),
        ('Sahayak Samiksha Adhikari (Account), special recruitment', 'U.P. Secretariat', '6'),
        ('Manager, Care-Taker, Receptionist, Store Keeper', 'UPPSC (1 each)', '4'),
        ('Total', '', '501')])),
      ('', 'note', 'Pay scales from Rs. 29,200–64,700 (Level 5) to Rs. 47,600–1,51,100 (Level 8), as in the advertisement. The category-wise posts are in the advertisement; '
                   'the number of vacancies may change before the prelims result.'),
      ('Exam pattern', 'table+', (['Stage', 'Paper', 'Marks'], [
        ('Prelims (screening)', 'One objective paper, 3 hours: General Studies 140 questions and General Hindi 60 questions, 1 mark each; four options, one third of a '
                                'mark deducted for each wrong answer', '200'),
        ('Mains (written)', 'Selection is on the total marks of the Mains; fifteen times the vacancies are called from the prelims', 'as notified'),
      ])),
      ('', 'note', 'General Studies covers general science, history of India and the national movement, polity, economy and culture, agriculture, commerce and '
                   'trade, population, ecology and urbanisation, world and Indian geography, current events, general intelligence and Uttar Pradesh. General Hindi '
                   'covers opposites, sentence correction, one-word substitution, words of similar use, nouns and adjectives, and synonyms.'),
      ('Who can apply', 'list', [
        'A bachelor\'s degree. Sahayak Samiksha Adhikari posts also need a computer qualification (such as the NIELIT \'O\' Level) and a Hindi typing speed of '
        '25 words a minute; the Account posts need a B.Com. with accountancy. Check the exact qualification of each post in the advertisement.',
        'Age: 21 to 40 years as on 1 July 2026 (born between 2 July 1986 and 1 July 2005); 5 years more for SC, ST and OBC of U.P., 15 years more for persons with '
        'disabilities, and the rules\' relaxation for ex-servicemen.',
        'Fee (exam fee + Rs. 25 online processing fee): Rs. 125 for unreserved, EWS and OBC; Rs. 65 for SC, ST and ex-servicemen; Rs. 25 for persons with disabilities.']),
    ],
    faqs=[
      ('What is the last date to apply for UPPSC RO/ARO 2026?', '26 November 2026 on uppsc.up.nic.in, which is also the last date for the fee; corrections are allowed till 3 December 2026.'),
      ('How many posts are there in UPPSC RO/ARO 2026?', '501: 131 Samiksha Adhikari, 31 Samiksha Adhikari (Account), 329 Sahayak Samiksha Adhikari, 6 Sahayak Samiksha Adhikari (Account) in special recruitment and 4 other UPPSC posts.'),
      ('What is the UPPSC RO/ARO prelims exam pattern?', 'One objective paper of 200 questions in 3 hours: General Studies 140 and General Hindi 60, with one third of a mark cut for each wrong answer.'),
      ('What is the age limit for UPPSC RO/ARO 2026?', '21 to 40 years as on 1 July 2026, with 5 more years for SC, ST and OBC of U.P. and 15 more for persons with disabilities.'),
      ('What is the UPPSC RO/ARO application fee?', 'Rs. 125 for unreserved, EWS and OBC, Rs. 65 for SC, ST and ex-servicemen, and Rs. 25 for persons with disabilities (including the Rs. 25 processing fee).'),
      ('Where can I practise UPPSC RO/ARO previous papers?', 'On Learn with Anil: the 27 July 2025 prelims (200 questions, UPPSC\'s own booklet with its key) and the 2021 General Studies and General Hindi papers, with explanations in Hindi and English.'),
    ])
ASOF_PAGE['uppsc-ro-aro-notification-2026.html'] = '16 November 2026'

NEW['ukpsc-lower-pcs-notification-2026.html'] = dict(   # Anil, 15 Nov 2026: Uttarakhand Lower PCS (apply till 26 November); facts from UKPSC's own advertisement A-1/E-2/DR/LSS/2026-27 and notice of 6 Nov 2026, read on 16 Nov 2026
    exam='ukpsc-lower-pcs', board='UKPSC', site='psc.uk.gov.in', crumb='UKPSC Lower PCS Notification 2026', faq_asof='24 December 2026',
    title='UKPSC Lower PCS 2026: Prelims on 27 December, Admit Card Out, 54 Posts, Exam Pattern & Previous Papers | Learn with Anil',
    desc='Uttarakhand Combined State (Civil) Lower Subordinate Service Exam-2026 (UKPSC Lower PCS), Advt. A-1/E-2/DR/LSS/2026-27: 54 posts including Naib Tehsildar, '
         'Excise Inspector and Marketing Inspector. Prelims on 27 December 2026 (11 am to 1 pm); admit cards out. Age 21–42, fee, the 150-question prelims pattern and UKPSC '
         'Lower PCS previous papers with answers in Hindi and English.',
    h1='UKPSC Lower PCS 2026: prelims on 27 December (11 am to 1 pm), 54 posts',
    lede='The Uttarakhand Public Service Commission (UKPSC), Haridwar, has advertised the Uttarakhand Combined State (Civil) Lower Subordinate Service Examination-2026 '
         '(Advt. No. A-1/E-2/DR/LSS/2026-27, 6 November 2026) for 54 posts. Applications closed on 26 November 2026. The preliminary exam is on Sunday 27 December 2026 from 11 am to 1 pm, and admit cards are on psc.uk.gov.in since 19 December. Below: the key '
         'dates, the posts, who can apply, the exam pattern and the UKPSC Lower PCS previous papers to practise.',
    hi='उत्तराखण्ड लोक सेवा आयोग: उत्तराखण्ड सम्मिलित राज्य (सिविल) अवर अधीनस्थ सेवा परीक्षा-2026, विज्ञापन संख्या A-1/E-2/DR/LSS/2026-27 — कुल 54 पद; '
       'ऑनलाइन आवेदन 06 से 26 नवम्बर 2026 (रात्रि 11:59 बजे तक), संशोधन 03 से 12 दिसम्बर 2026; प्रारंभिक परीक्षा: सामान्य अध्ययन एवं सामान्य अभिरुचि परीक्षण, 150 प्रश्न, 2 घंटे।',
    pdf='https://psc.uk.gov.in', pdfname='UKPSC Advt. No. A-1/E-2/DR/LSS/2026-27, psc.uk.gov.in > Candidate Corner > Recruitment',
    sections=[
      ('Key dates', 'table', [
        ('Advertisement', 'Advt. No. A-1/E-2/DR/LSS/2026-27, 6 November 2026 (notice No. 235/03/E-2/DR/LSS/2026-27)'),
        ('Online applications', '6 to 26 November 2026 (11:59 pm) on psc.uk.gov.in'),
        ('Last date for the fee (net banking, card or UPI)', '26 November 2026 (11:59 pm)'),
        ('Corrections to the online form', '3 to 12 December 2026 (11:59 pm)'),
        ('Admit card', 'On psc.uk.gov.in since 19 December 2026'),
        ('Prelims', 'Sunday 27 December 2026, 11 am to 1 pm (one shift, offline)'),
      ]),
      ('Posts and vacancies (54)', 'table+', (['Post', 'Department', 'Posts'], [
        ('Naib Tehsildar', 'Revenue (Level 7)', '13'),
        ('Excise Inspector', 'Excise (Level 7)', '4'),
        ('Supply Inspector', 'Food, Civil Supply and Consumer Affairs (Level 6)', '2'),
        ('Marketing Inspector', 'Food, Civil Supply and Consumer Affairs (Level 6)', '20'),
        ('Labour Enforcement Officer', 'Labour (Level 6)', '5'),
        ('Tax Officer, Zila Panchayat', 'Panchayati Raj (Level 6)', '5'),
        ('Senior Cane Development Inspector', 'Sugarcane Development & Sugar Industry (Level 6)', '1'),
        ('Cane Development Inspector', 'Sugarcane Development & Sugar Industry (Level 5)', '4'),
        ('Total', '', '54')])),
      ('', 'note', 'Pay: Level 7 is Rs. 44,900–1,42,400, Level 6 Rs. 35,400–1,12,400 and Level 5 Rs. 29,200–92,300. The category-wise and horizontal reservation of each '
                   'post is in the advertisement; the number of vacancies may change.'),
      ('Exam pattern', 'table+', (['Stage', 'Paper', 'Marks'], [
        ('Prelims (objective)', 'General Studies & General Aptitude Test: 150 questions, 2 hours; a quarter of a question\'s marks deducted for each wrong answer. '
                                'Prelims marks only decide who goes to the Mains', '150'),
        ('Mains (descriptive)', 'Language (General Hindi) 100, 2 hours (35% needed); Essay 100, 2 hours; General Studies Paper I 200, 3 hours; General Studies Paper II 200, 3 hours', '600'),
        ('Personality test', 'Interview', '75'),
      ])),
      ('', 'note', 'The Mains is held at Haldwani and Haridwar. The full syllabus is in Appendix 2 of the advertisement.'),
      ('Who can apply', 'list', [
        'A bachelor\'s degree from a recognised university; the two Cane Development Inspector posts need a bachelor\'s degree in agriculture. Naib Tehsildar and '
        'Excise Inspector have height and chest standards; two years in the Territorial Army or an NCC \'B\' certificate gets preference.',
        'Age: 21 to 42 years as on 1 July 2026 (born between 2 July 1984 and 1 July 2005); 5 years more for SC, ST and OBC of Uttarakhand and dependants of '
        'freedom fighters, 10 years more for persons with disabilities of Uttarakhand, and the rules\' relaxation for ex-servicemen.',
        'Fee (application fee + Rs. 16.36 processing fee): Rs. 166.36 for unreserved, EWS and OBC of Uttarakhand; Rs. 76.36 for SC, ST and persons with disabilities '
        'of Uttarakhand; no fee for orphans living in the state\'s children\'s homes.']),
    ],
    faqs=[
      ('What is the last date to apply for UKPSC Lower PCS 2026?', 'Applications closed on 26 November 2026 (11:59 pm), which was also the last date for the fee; corrections were allowed from 3 to 12 December 2026.'),
      ('When is the UKPSC Lower PCS prelims 2026?', 'On Sunday 27 December 2026, from 11 am to 1 pm, in one offline shift. Admit cards have been on psc.uk.gov.in since 19 December 2026; the reporting time is on your admit card.'),
      ('How many posts are there in UKPSC Lower PCS 2026?', '54: Naib Tehsildar 13, Excise Inspector 4, Supply Inspector 2, Marketing Inspector 20, Labour Enforcement Officer 5, Tax Officer (Zila Panchayat) 5, Senior Cane Development Inspector 1 and Cane Development Inspector 4.'),
      ('What is the UKPSC Lower PCS prelims exam pattern?', 'One objective paper, General Studies & General Aptitude Test, of 150 questions for 150 marks in 2 hours, with a quarter of a question\'s marks cut for each wrong answer.'),
      ('What is the age limit for UKPSC Lower PCS 2026?', '21 to 42 years as on 1 July 2026, with 5 more years for SC, ST and OBC of Uttarakhand and 10 more for persons with disabilities.'),
      ('What is the UKPSC Lower PCS application fee?', 'Rs. 166.36 for unreserved, EWS and OBC, and Rs. 76.36 for SC, ST and persons with disabilities of Uttarakhand (including the Rs. 16.36 processing fee).'),
      ('Where can I practise UKPSC Lower PCS previous papers?', 'On Learn with Anil: the Lower PCS prelims 2024 and 2021 and the RO/ARO prelims 2023 (UKPSC\'s own booklets with its final keys), with explanations in Hindi and English.'),
    ])
ASOF_PAGE['ukpsc-lower-pcs-notification-2026.html'] = '16 November 2026'

NEW['cg-vyapam-group-2-notification-2026.html'] = dict(   # Anil, 15 Nov 2026: Chhattisgarh Vyapam Group 2 (apply till 27 November); facts from CGSSB's detailed advertisement, press note and syllabus of 5 Nov 2026, read on 16 Nov 2026
    exam='cg-vyapam-group-2', board='CG Vyapam', site='cgssb.cgstate.gov.in', crumb='CG Vyapam Group 2 Notification 2026', faq_asof='16 November 2026',
    title='CG Vyapam Group 2 Notification 2026: 1,703 Posts (Assistant Grade 3, Steno, DEO, ASI), Apply by 27 November, Exam 10 January | Learn with Anil',
    desc='Chhattisgarh Karmchari Chayan Mandal (CGSSB, formerly CG Vyapam) Group-2 Sub-group-02 exam (G20227): 1,703 posts including 1,206 Assistant Grade-3, ASI, '
         'stenographers and data entry operators. Apply on cgssb.cgstate.gov.in from 5 to 27 November 2026; exam on 10 January 2027. Eligibility, fee, the 100-question '
         'pattern and CG Vyapam previous papers with answers in Hindi and English.',
    h1='CG Vyapam Group 2 notification 2026: 1,703 posts, apply by 27 November',
    lede='The Chhattisgarh Karmchari Chayan Mandal (CGSSB, which has taken over from CG Vyapam) has advertised the written exam for the Group-2, Class III (postgraduate '
         'and graduate level) Sub-group-02 posts (exam code G20227) on 5 November 2026: 1,703 posts in all. Online applications are open on cgssb.cgstate.gov.in from 5 to '
         '27 November 2026, and the exam is on 10 January 2027. Below: the key dates, the posts, who can apply, the exam pattern and the CG Vyapam previous papers to practise.',
    hi='छत्तीसगढ़ कर्मचारी चयन मण्डल: समूह-2 तृतीय श्रेणी (स्नातकोत्तर एवं स्नातक स्तर) उप समूह-02 लिखित भर्ती परीक्षा (G20227) — कुल 1,703 पद (सहायक ग्रेड-3: 1,206); '
       'ऑनलाइन आवेदन 05 से 27 नवम्बर 2026 (सायं 5 बजे तक), त्रुटि सुधार 28 से 30 नवम्बर 2026; परीक्षा 10 जनवरी 2027 (रविवार), 10:00 से 12:15 बजे; 100 प्रश्न, 2 घंटे।',
    pdf='https://cgssb.cgstate.gov.in', pdfname='CGSSB detailed advertisement No. SSB/Pariksha F-20/2026 of 5 November 2026 (G20227), cgssb.cgstate.gov.in',
    sections=[
      ('Key dates', 'table', [
        ('Advertisement and press note', '5 November 2026 (exam code G20227)'),
        ('Online applications', '5 to 27 November 2026 (5 pm) on cgssb.cgstate.gov.in'),
        ('Corrections to the online form', '28 to 30 November 2026 (5 pm)'),
        ('Admit cards (expected)', '4 January 2027'),
        ('Written exam', 'Sunday, 10 January 2027, 10:00 am to 12:15 pm, at the 5 divisional headquarters'),
      ]),
      ('Posts and vacancies (1,703)', 'table+', (['Post', 'Posts'], [
        ('Assistant Grade-3', '1,206'),
        ('Assistant Sub-Inspector-A (District-unit cadre)', '279'),
        ('Registration Clerk', '50'),
        ('Assistant Sub-Inspector-A (General Branch)', '40'),
        ('Sub-Inspector-A (Stenographer) (General Branch) (Hindi)', '34'),
        ('Stenographer (Hindi)', '30'),
        ('Data Entry Operator', '25'),
        ('Steno Typist', '23'),
        ('Stenographer (Bilingual)', '13'),
        ('Stenographer (English)', '3'),
        ('Total', '1,703')])),
      ('', 'note', 'Candidates choose their posts and departments in order of preference in the online form, and the choice cannot be changed later. The post codes, '
                   'departments and category-wise vacancies are in the advertisement.'),
      ('Exam pattern', 'table+', (['Part', 'Subject', 'Questions (marks)'], [
        ('1', 'General knowledge of computers', '20'),
        ('2', '(a) General Studies · (b) General knowledge of Chhattisgarh', '20 + 20'),
        ('3', 'General Mental Ability', '10'),
        ('4', 'General Mathematics', '10'),
        ('5', 'General Hindi', '10'),
        ('6', 'General English', '10'),
        ('Total', 'Objective, 2 hours, in Hindi and English (except the language parts); 1 mark a question, a quarter mark cut for each wrong answer', '100'),
      ])),
      ('', 'note', 'Minimum qualifying marks: 33% for unreserved and 23% for reserved categories and persons with disabilities. For the 7 Home and Police posts, 15 times '
                   'the vacancies are called to a qualifying physical measurement test; the final allotment is on the written marks, the post preferences and the '
                   'reservation rules.'),
      ('Who can apply', 'list', [
        'A bachelor\'s degree with a one-year computer diploma, or 10+2 with the Modern Office Management (MOM) diploma of a Chhattisgarh polytechnic, plus a skill '
        'certificate from the Chhattisgarh Shorthand-Typing-Computer Skill Test Council: typing at 5,000 key depressions an hour (Hindi or English) for Assistant '
        'Grade-3, Registration Clerk and ASI; 8,000 in Hindi and English for Data Entry Operator; shorthand at 100 words a minute with typing at 10,000 for the '
        'stenographers; shorthand at 60 words a minute with typing at 5,000 for Steno Typist.',
        'Age: at least 21 years on 1 January 2026; the upper age and its relaxations follow the state\'s rules, with no one over 45 after all relaxations. The '
        'police posts follow the Home (Police) Department\'s own age rules and physical standards.',
        'Fee: Rs. 350 general, Rs. 250 OBC, Rs. 200 SC, ST and persons with disabilities. Candidates domiciled in Chhattisgarh who sit the exam get the fee back '
        'in the bank account it was paid from.']),
    ],
    faqs=[
      ('What is the last date to apply for CG Vyapam Group 2 2026?', '27 November 2026 (5 pm) on cgssb.cgstate.gov.in; corrections are allowed from 28 to 30 November 2026.'),
      ('When is the CG Vyapam Group 2 exam?', 'On Sunday, 10 January 2027, from 10:00 am to 12:15 pm, at the five divisional headquarters; admit cards are expected on 4 January 2027.'),
      ('How many posts are there?', '1,703, of which 1,206 are Assistant Grade-3; the rest are ASI-A (319), Registration Clerk (50), stenographers and steno typists (103) and Data Entry Operator (25).'),
      ('What is the exam pattern?', '100 objective questions for 100 marks in 2 hours: Computer 20, General Studies 20, Chhattisgarh GK 20, Mental Ability 10, Maths 10, Hindi 10 and English 10, with a quarter mark cut for each wrong answer.'),
      ('What is the application fee?', 'Rs. 350 general, Rs. 250 OBC and Rs. 200 SC, ST and persons with disabilities; refunded to Chhattisgarh domicile candidates who sit the exam.'),
      ('Where can I practise CG Vyapam previous papers?', 'On Learn with Anil: Vyapam\'s own VDAG 2021, AGDO 2021 and Stenographer 2021 general papers with its final keys, with explanations in Hindi and English.'),
    ])
ASOF_PAGE['cg-vyapam-group-2-notification-2026.html'] = '16 November 2026'

NEW['opsc-aso-notification-2026.html'] = dict(   # Anil, 15 Nov 2026: Odisha OPSC ASO (apply till 30 November); facts from OPSC's Advt. No. 15 of 2026-27 (notice and long advertisement of 5 Nov 2026), read on 16 Nov 2026
    exam='opsc-aso', board='OPSC', site='opsc.gov.in', crumb='OPSC ASO Notification 2026', faq_asof='16 November 2026',
    title='OPSC ASO Notification 2026: 340 Posts, Apply by 30 November, Exam 17 January, Age, Fee, Pattern & Previous Papers | Learn with Anil',
    desc='OPSC Assistant Section Officer (Group-B), Odisha Secretariat Service under the Home Department, Advt. No. 15 of 2026-27: 340 posts (114 for women). Apply on '
         'opsc.gov.in from 9 to 30 November 2026; written exam on 17 January 2027. Age 21–42, fee, the three-paper pattern and OPSC ASO previous papers with answers.',
    h1='OPSC ASO notification 2026: 340 posts, apply by 30 November',
    lede='The Odisha Public Service Commission (OPSC) has advertised 340 posts of Assistant Section Officer (Group-B) in the Odisha Secretariat Service cadre under '
         'the Home Department (Advt. No. 15 of 2026-27, 5 November 2026). Online applications are open on opsc.gov.in from 9 to 30 November 2026, and the written '
         'exam is on 17 January 2027. Below: the key dates, the vacancies, who can apply, the exam pattern and the OPSC ASO previous papers to practise.',
    pdf='https://www.opsc.gov.in', pdfname='OPSC Advt. No. 15 of 2026-27, opsc.gov.in > Advertisements',
    sections=[
      ('Key dates', 'table', [
        ('Advertisement', 'Advt. No. 15 of 2026-27, notice of 5 November 2026'),
        ('Online applications and fee', '9 to 30 November 2026 (5 pm) on opsc.gov.in'),
        ('Written exam', 'Sunday, 17 January 2027 (schedule and centres to be notified)'),
        ('Computer skill test', 'For candidates shortlisted from the written exam; OPSC will announce the date'),
      ]),
      ('Vacancies (340, of which 114 for women)', 'table+', (['Category', 'Posts'], [
        ('Unreserved', '144 (48 women)'), ('SEBC', '38 (13 women)'), ('SC', '81 (27 women)'), ('ST', '77 (26 women)'), ('Total', '340 (114 women)')])),
      ('', 'note', 'Within these, 25 posts are for persons with disabilities (40% or more), 19 for ex-servicemen and 3 for sports persons. Pay: Rs. 35,400 a month, '
                   'Level 9 of the ORSP Rules, 2017, with allowances.'),
      ('Exam pattern', 'table+', (['Paper', 'Subjects', 'Questions (marks) · time'], [
        ('Paper I', 'General Awareness', '100 · 1½ hours'),
        ('Paper II', '(A) Reasoning & Mental Ability 50 · (B) Mathematics (Class 10 level) 50', '100 · 1½ hours'),
        ('Paper III', '(A) English 100 · (B) Odia 100', '200 · 2 hours'),
        ('Skill test', 'Computer application (practical), qualifying: 40% needed', '50'),
      ])),
      ('', 'note', 'All written questions are multiple choice, 1 mark each, with 0.25 cut for each wrong answer. A minimum in each paper is needed (35% for UR and SEBC, '
                   '30% for SC and ST, 28% for persons with disabilities); about 1.5 times the vacancies go to the skill test, and the final merit is on the 400 written marks.'),
      ('Who can apply', 'list', [
        'A bachelor\'s degree in any discipline with adequate knowledge of computer application, and the ability to speak, read and write Odia (Odia at Middle '
        'School or Class VII level, Odia-medium Matriculation, or the Middle English School standard Odia test).',
        'Age: 21 to 42 years on 1 January 2026 (born between 2 January 1984 and 1 January 2005); 5 years more for SEBC, SC, ST, women and ex-servicemen, 10 more for '
        'persons with disabilities (15 for those also SEBC, SC or ST).',
        'Fee: Rs. 700 online; no fee for SC, ST and persons with disabilities. The fee is refunded to candidates who actually sit the written exam.']),
    ],
    faqs=[
      ('What is the last date to apply for OPSC ASO 2026?', '30 November 2026 (5 pm) on opsc.gov.in, for both the application and the fee.'),
      ('When is the OPSC ASO written exam?', 'On Sunday, 17 January 2027.'),
      ('How many posts are there in OPSC ASO 2026?', '340 Assistant Section Officer posts in the Odisha Secretariat: 144 UR, 38 SEBC, 81 SC and 77 ST, of which 114 are for women.'),
      ('What is the OPSC ASO exam pattern?', 'Three objective papers for 400 marks — General Awareness 100, Reasoning & Mathematics 100, English 100 and Odia 100 — with 0.25 cut for each wrong answer, then a qualifying 50-mark computer skill test.'),
      ('What is the age limit for OPSC ASO 2026?', '21 to 42 years on 1 January 2026, with 5 more years for SEBC, SC, ST, women and ex-servicemen and 10 more for persons with disabilities.'),
      ('Where can I practise OPSC ASO previous papers?', 'On Learn with Anil: all three papers of the 2025 and 2022 ASO exams (OPSC\'s own booklets with its keys), the Odia section in Odia.'),
    ])
ASOF_PAGE['opsc-aso-notification-2026.html'] = '16 November 2026'

NEW['osssc-medical-laboratory-technician-notification-2026.html'] = dict(   # Anil, 23 Nov 2026: OSSSC Medical Laboratory Technician PYQs; facts from OSSSC's Advertisement No. IIE-99/2026-3440/OSSSC dated 17.11.2026 (read on 23 Nov 2026)
    exam='osssc-mlt', board='OSSSC', site='osssc.gov.in', crumb='OSSSC Lab Technician Notification 2026', faq_asof='23 November 2026',
    title='OSSSC Medical Laboratory Technician Notification 2026: 380 Posts, Apply by 17 December, Exam Pattern, Age, Fee & Previous Paper | Learn with Anil',
    desc='OSSSC Advertisement No. IIE-99/2026-3440/OSSSC (17 November 2026): 380 District Cadre posts of Medical Laboratory Technician in 13 districts '
         'under the Health & Family Welfare Department. Apply on osssc.gov.in by 17 December 2026. +2 Science with DMLT/BMLT, age 21–42, pay Level 7, '
         'a 100-question written test, and the OSSSC Lab Technician previous paper with answers.',
    h1='OSSSC Medical Laboratory Technician notification 2026: 380 posts, apply by 17 December',
    lede='The Odisha Sub-ordinate Staff Selection Commission (OSSSC) has advertised 380 District Cadre Group-C posts of Medical Laboratory Technician '
         'in 13 districts under the Health & Family Welfare Department (Advertisement No. IIE-99/2026-3440/OSSSC, 17 November 2026). Register or '
         're-register on osssc.gov.in by 10 December 2026 and submit the online application by 17 December 2026. Below: the key dates, who can '
         'apply, the written test and OSSSC\'s previous Lab Technician paper to practise.',
    pdf='https://www.osssc.gov.in', pdfname='OSSSC Advertisement No. IIE-99/2026-3440/OSSSC, osssc.gov.in > Notifications',
    sections=[
      ('Key dates', 'table', [
        ('Advertisement', 'No. IIE-99/2026-3440/OSSSC, 17 November 2026'),
        ('Online registration / re-registration', '17 November to 10 December 2026 on osssc.gov.in'),
        ('Submission of online application', '17 November to 17 December 2026'),
        ('Written test', 'Date, time and venue to be notified on osssc.gov.in and in local newspapers'),
      ]),
      ('Post and pay', 'table+', (['Post', 'Posts', 'Pay'], [
        ('Medical Laboratory Technician (District Cadre, Group-C)', '380 in 13 districts', 'Rs. 25,500–81,100, Pay Matrix Level 7')])),
      ('Written test', 'table+', (['Part', 'Questions (marks)', 'Time'], [
        ('Diploma in Medical Laboratory Technology syllabus', '60', ''),
        ('Questions based on practical skills', '25', ''),
        ('Arithmetic (High School Certificate standard)', '10', ''),
        ('English (High School Certificate standard)', '5', ''),
        ('Total (one paper, MCQ, OMR/CBRE mode)', '100', '2 hours'),
      ])),
      ('', 'note', 'A wrong answer (or more than one answer) costs 0.25 mark; a question left blank costs nothing. The minimum qualifying score is 35%, '
                   'or 30% for SC, ST, persons with disabilities, ex-servicemen and sportspersons.'),
      ('Who can apply', 'list', [
        'Passed +2 Science (CHSE Odisha or equivalent) and a Diploma in Medical Laboratory Technology (DMLT) or Bachelor in Medical Laboratory '
        'Technology (BMLT) from a Government Medical College & Hospital of Odisha or another institution recognised by the Government of Odisha or AICTE.',
        'Registered with the Laboratory Technician Council of Odisha, with a valid registration or renewal certificate on the date of applying.',
        'Able to speak, read and write Odia (Odia at Middle School level, Odia-medium Matriculation, Odia up to Class VII, or the M.E. School standard Odia test).',
        'Age: 21 to 42 years on the date of advertisement; 5 years more for SC, ST, SEBC and women, 10 more for persons with disabilities; up to 45 for '
        'contractual Medical Laboratory Technicians under the OSH&FW Society/Scheme.',
        'Fee: Rs. 500 online; no fee for SC, ST and persons with disabilities. The fee is refunded to candidates who appear in the written test.']),
    ],
    faqs=[
      ('What is the last date to apply for OSSSC Medical Laboratory Technician 2026?', 'Registration or re-registration closes on 10 December 2026 and the online application on 17 December 2026, on osssc.gov.in.'),
      ('How many posts are there?', '380 District Cadre Group-C posts of Medical Laboratory Technician in 13 districts under the Health & Family Welfare Department.'),
      ('What is the OSSSC Lab Technician exam pattern?', 'One written test of 100 multiple-choice questions in 2 hours: DMLT syllabus 60, practical skills 25, Arithmetic 10 and English 5, with 0.25 cut for each wrong answer.'),
      ('What qualification is needed?', '+2 Science with DMLT or BMLT, registration with the Laboratory Technician Council of Odisha, and knowledge of Odia.'),
      ('Where can I practise the OSSSC Lab Technician previous paper?', 'On Learn with Anil: OSSSC\'s Laboratory Technician-2021 written test of 6 February 2022, all 100 questions with answers and explanations.'),
    ])
ASOF_PAGE['osssc-medical-laboratory-technician-notification-2026.html'] = '23 November 2026'

NEW['olm-recruitment-2026.html'] = dict(   # Anil, 23 Nov 2026: OLM / Mission Shakti PYQs; facts from OLM's advertisement (applications 6 Nov - 5 Dec 2026, missionshakti.odisha.gov.in), read on 23 Nov 2026
    exam='olm', board='OLM', site='missionshakti.odisha.gov.in', crumb='OLM Recruitment 2026', faq_asof='23 November 2026',
    title='OLM Recruitment 2026: 1,115 Posts (Block Manager, BMM, Block Accountant), Apply by 5 December, CBT Pattern, Age, Fee & PYQs | Learn with Anil',
    desc='Odisha Livelihoods Mission (OLM), Department of Mission Shakti: 1,115 contractual posts at state, district and block level. Apply on '
         'missionshakti.odisha.gov.in from 6 November to 5 December 2026. Block Manager, Block Mission Manager, Block Accountant cum MIS Assistant; '
         'age 21–42, fee Rs. 500, one 100-question CBT in English, and OLM / Mission Shakti practice questions with answers.',
    h1='OLM recruitment 2026: 1,115 posts, apply by 5 December',
    lede='The Odisha Livelihoods Mission (OLM), under the Department of Mission Shakti, Government of Odisha, is filling 1,115 contractual positions at '
         'state, district and block level, including 453 Block Managers, 174 Block Mission Managers and 247 Block Accountant cum MIS Assistants. '
         'Online applications are open on missionshakti.odisha.gov.in from 6 November to 5 December 2026 (11:55 pm). Selection is by one Computer Based '
         'Test and document verification, with no interview. Below: the key dates, the block-level posts, who can apply, the CBT pattern and practice questions.',
    pdf='https://missionshakti.odisha.gov.in', pdfname='OLM advertisement, missionshakti.odisha.gov.in',
    sections=[
      ('Key dates', 'table', [
        ('Online applications and fee', '6 November to 5 December 2026 (11:55 pm) on missionshakti.odisha.gov.in'),
        ('Computer Based Test', 'Date, shift and centre will be on the e-admit card'),
        ('After the CBT', 'Provisional answer key with objections, provisional merit list, document verification, final merit list'),
      ]),
      ('Block-level posts', 'table+', (['Post', 'Posts', 'Pay a month'], [
        ('Block Manager', '453', 'Rs. 19,080'), ('Block Mission Manager', '174', 'Rs. 31,338'), ('Block Accountant cum MIS Assistant', '247', 'Rs. 20,700')])),
      ('', 'note', 'In all, about 1,115 positions in 57 roles: about 53 at state level, 188 at district level and 874 at block level. The engagement is '
                   'contractual, first for one year, renewable on performance; it gives no right to regularisation.'),
      ('Exam pattern', 'table+', (['Paper', 'Questions', 'Time'], [
        ('Computer Based Test (English only): domain-specific syllabus of the post + common syllabus', '100 multiple-choice questions, 1 mark each', '90 minutes (120 for PwD)'),
      ])),
      ('', 'note', '0.33 mark is cut for each wrong answer; a question left blank costs nothing. There is no group discussion or interview: three candidates '
                   'per vacancy are called for document verification from the provisional merit list, and the final merit list uses the normalised CBT marks.'),
      ('Who can apply', 'list', [
        'Block Manager and Block Mission Manager: a postgraduate or master\'s degree in Arts, Science or Commerce, MBA, MSW or Rural Development, with at least 3 years of relevant experience.',
        'Block Accountant cum MIS Assistant: B.Com with PGDCA, Computer Science or IT, with at least 3 years of relevant experience.',
        'Age: 21 to 42 years on 1 January 2026; 5 years more for SC, ST, SEBC and women, 10 more for persons with disabilities. No upper age limit for candidates already working with OLM.',
        'Fee: Rs. 500 online; no fee for SC, ST and persons with disabilities. The fee is refunded to candidates who appear in the CBT.']),
    ],
    faqs=[
      ('What is the last date to apply for OLM recruitment 2026?', '5 December 2026 (11:55 pm), on missionshakti.odisha.gov.in.'),
      ('How many posts are in OLM recruitment 2026?', 'About 1,115 contractual posts, including 453 Block Managers, 174 Block Mission Managers and 247 Block Accountant cum MIS Assistants.'),
      ('What is the OLM exam pattern?', 'One Computer Based Test of 100 multiple-choice questions in 90 minutes, in English only, 1 mark each with 0.33 cut for a wrong answer, then document verification. No interview.'),
      ('When is the OLM CBT?', 'OLM has not announced the date yet; it will be on the e-admit card.'),
      ('Is this the Mission Shakti recruitment?', 'Yes. OLM works under the Department of Mission Shakti, Government of Odisha, and applications are made on the Mission Shakti website.'),
      ('Where can I practise for the OLM CBT?', 'On Learn with Anil: two sets of real exam questions on SHGs, NRLM, Mission Shakti, rural development and financial inclusion with official answers, and the Jeebika OLM mock test series in the CBT pattern.'),
    ])
ASOF_PAGE['olm-recruitment-2026.html'] = '23 November 2026'

NEW['wbpsc-ido-notification-2026.html'] = dict(   # Anil, 16 Nov 2026 ("ok continue": West Bengal IDO, apply till 26 Nov); facts from WBPSC's Advertisement No. 15/2024 (detailed advertisement and announcement of 5 Nov 2026), read on 16 Nov 2026
    exam='wbpsc-ido', board='WBPSC', site='psc.wb.gov.in', crumb='WBPSC IDO Notification 2026', faq_asof='16 November 2026',
    title='WBPSC IDO Notification 2026: 247 Posts, Apply by 26 November, Age, Fee, Exam Pattern & Previous Papers | Learn with Anil',
    desc='WBPSC Industrial Development Officer (IDO), Directorate of MSME, West Bengal, Advt. No. 15/2024: 247 posts, pay Level 10. Apply on psc.wb.gov.in from 6 to '
         '26 November 2026. Age 18–44, fee Rs. 160, the 100-mark written test pattern and WBPSC IDO previous papers with answers.',
    h1='WBPSC IDO notification 2026: 247 posts, apply by 26 November',
    lede='The West Bengal Public Service Commission (WBPSC) has advertised 247 posts of Industrial Development Officer (IDO) in the Directorate of Micro, Small & '
         'Medium Enterprises under the MSME & Textiles Department (Advertisement No. 15/2024; detailed advertisement of 5 November 2026). Online applications are '
         'open on psc.wb.gov.in from 6 to 26 November 2026; WBPSC will announce the screening test date. Below: the key dates, the vacancies, who can apply, the '
         'exam pattern and the WBPSC IDO previous papers to practise.',
    pdf='https://psc.wb.gov.in', pdfname='WBPSC Advertisement No. 15/2024, psc.wb.gov.in',
    sections=[
      ('Key dates', 'table', [
        ('Advertisement', 'No. 15/2024 (indicative advertisement of 24 December 2024; detailed advertisement 5 November 2026)'),
        ('Online applications', '6 to 26 November 2026 (up to 3 pm) on psc.wb.gov.in'),
        ('Last date for the fee', '26 November 2026 (up to 3 pm), online only'),
        ('Edit window', '27 November to 2 December 2026 (up to 3 pm)'),
        ('Written test (screening)', 'Date to be announced by WBPSC'),
      ]),
      ('Vacancies (247)', 'table+', (['Category', 'Posts'], [
        ('SC', '52'), ('ST', '14'), ('OBC (non-creamy layer)', '18'), ('EWS', '25'), ('Unreserved', '138'), ('Total', '247')])),
      ('', 'note', 'Within these, 9 posts are for persons with benchmark disabilities (7 unreserved, 2 SC) and 5 for meritorious sports persons. Pay: Level 10 '
                   '(Rs. 32,100 – 82,900) of the WBS (ROPA) Rules, 2019, with allowances. Reserved posts are for candidates of West Bengal only.'),
      ('Exam pattern', 'table+', (['Part', 'Subjects', 'Marks'], [
        ('Part I: written test (100 questions, 1 hour 30 minutes)', 'English 15 · Industrial Safety/Security Measures & Pollution Control 10 · Environmental Issues '
         '(Energy Conservation & Renewable Energy) 15 · Physical Science 15 · Elementary Computer Knowledge 10 · Industrial Scenario & Industrial Potential in '
         'West Bengal 15 · Mental Ability & Arithmetic 20', '100'),
        ('Part II: interview', 'Personality test (Bengali reading, writing and speaking is tested here)', '15'),
      ])),
      ('', 'note', 'All written questions are multiple choice, 1 mark each, with 0.25 cut for each wrong answer. The final merit list is on Part I and Part II '
                   'together (115 marks); the minimum aggregate is 40% for UR, EWS and MSP, 38% for OBC, 35% for SC and 30% for ST and PwBD.'),
      ('Who can apply', 'list', [
        'A degree from a recognised university, or a diploma in engineering or technology from a recognised university or institution.',
        'Age: 18 to 44 years on 1 January 2024; 5 years more for SC and ST and 3 years more for OBC (non-creamy layer) candidates of West Bengal, and up to 45 '
        'years for persons with disabilities (40% or more).',
        'Ability to read, write and speak Bengali (not required for candidates whose mother tongue is Nepali).',
        'Fee: Rs. 160 plus service charges, online only; no fee for SC and ST candidates of West Bengal and persons with benchmark disabilities.']),
    ],
    faqs=[
      ('What is the last date to apply for WBPSC IDO 2026?', '26 November 2026 (3 pm) on psc.wb.gov.in, for both the application and the fee. Applications can be edited from 27 November to 2 December 2026.'),
      ('How many posts are there in WBPSC IDO 2026?', '247 Industrial Development Officer posts in the Directorate of MSME, West Bengal: 52 SC, 14 ST, 18 OBC, 25 EWS and 138 unreserved.'),
      ('What is the WBPSC IDO exam pattern?', 'A 100-question, 100-mark written test in 1½ hours (English, Industrial Safety & Pollution Control, Environment & Energy, Physical Science, Computer, Industry in West Bengal, Mental Ability & Arithmetic) with 0.25 cut for each wrong answer, then a 15-mark interview.'),
      ('What is the age limit for WBPSC IDO?', '18 to 44 years on 1 January 2024, with 5 more years for SC and ST and 3 more for OBC candidates of West Bengal.'),
      ('When is the WBPSC IDO exam?', 'WBPSC has not announced the date yet; it says the date of the screening test will be announced.'),
      ('Where can I practise WBPSC IDO previous papers?', 'On Learn with Anil: the WBPSC IDO screening test of 2019 and the WBPSC Miscellaneous (Prelims) 2023 paper in English and Bengali, with WBPSC\'s keys and explanations.'),
    ])
ASOF_PAGE['wbpsc-ido-notification-2026.html'] = '16 November 2026'

NEW['dsssb-mts-je-notification-2026.html'] = dict(   # Anil, 16 Nov 2026 ("ok continue"); facts from DSSSB's Vacancy Notice / Advertisement No. 06/2026 of 6 Nov 2026 (Combined Examinations 2026), read on 16 Nov 2026
    exam='dsssb', board='DSSSB', site='dsssb.delhi.gov.in', crumb='DSSSB MTS & JE Notification 2026', faq_asof='16 November 2026',
    title='DSSSB MTS & JE Notification 2026: 1,260 Posts, Apply by 11 December, Age, Fee, Exam Pattern & Previous Papers | Learn with Anil',
    desc='DSSSB Advt. No. 06/2026: 1,075 Multi-Tasking Staff (MTS, MTS-Aaya, MTS General Duty) and 185 Junior Engineer (Electric/Electrical) posts in Delhi. '
         'Apply on dsssbonline.nic.in from 12 November to 11 December 2026. Age, fee, exam pattern and DSSSB previous papers with answers.',
    h1='DSSSB MTS & JE notification 2026: 1,260 posts, apply by 11 December',
    lede='The Delhi Subordinate Services Selection Board (DSSSB) has advertised 1,260 posts in its Combined Examinations, 2026 (Advertisement No. 06/2026, '
         '6 November 2026): 1,075 Multi-Tasking Staff posts (Post Code 810/26) and 185 Junior Engineer (Electric/Electrical) posts (Post Code 809/26) in '
         'departments of the Government of NCT of Delhi and its bodies. Online applications are open on dsssbonline.nic.in from 12 November to 11 December 2026. '
         'Below: the dates, posts, eligibility, exam pattern and the DSSSB previous papers to practise.',
    pdf='https://dsssb.delhi.gov.in', pdfname='DSSSB Advt. No. 06/2026, dsssb.delhi.gov.in > DSSSB Vacancies',
    sections=[
      ('Key dates', 'table', [
        ('Advertisement', 'Vacancy Notice / Advt. No. 06/2026, Combined Examinations 2026, dated 6 November 2026'),
        ('Online applications', '12 November 2026 (12 noon) to 11 December 2026 (11:59 pm) on dsssbonline.nic.in'),
        ('Exam dates', 'To be announced on the Board\'s website'),
      ]),
      ('Posts (1,260)', 'table+', (['Post (code)', 'Departments', 'Posts', 'Pay'], [
        ('MTS (General Duty)', 'Directorate of Education', '757', 'Level 1 (Rs. 18,000 – 56,900)'),
        ('MTS – Aaya (female)', 'Directorate of Education', '239', 'Level 1'),
        ('MTS', 'Trade & Taxes 26, DUSIB 20, Weights & Measures 19, Land & Building 7, Higher Education 3, Accounts 2, Chief Electoral Officer 2', '79', 'Level 1'),
        ('Junior Engineer (Electric/Electrical), 809/26', 'Delhi Transco 75, NDMC 67, MCD 26, DUSIB 14, Agricultural Marketing Board 3', '185', 'Level 6 (Rs. 35,400 – 1,12,400); Delhi Transco Level 8'),
      ])),
      ('', 'note', 'By category, all posts: UR 537, OBC 325, SC 181, ST 94, EWS 123 (including 52 for persons with disabilities, 107 for ex-servicemen and 52 '
                   'for sportspersons). The vacancies are tentative, as reported by the departments.'),
      ('Exam pattern', 'table+', (['Exam', 'What it has', 'Questions · time'], [
        ('MTS (one tier)', 'General Awareness, General Intelligence & Reasoning, Arithmetical & Numerical Ability, Hindi, English — 40 each', '200 (200 marks) · 2 hours'),
        ('JE Tier-I', 'Section A: the same five general parts, 20 each · Section B: 100 questions on Electrical Engineering', '200 (200 marks) · 2 hours'),
        ('JE Tier-II', 'Electrical Engineering: Part I 100 one-mark questions, Part II 50 two-mark application questions', '150 (200 marks) · 2½ hours'),
      ])),
      ('', 'note', 'Wrong answers cost 0.25 mark (0.50 for a two-mark question). Questions are in Hindi and English, except the language parts. For JE, Tier-I '
                   'only shortlists candidates for Tier-II, and the final merit list is on Tier-II marks.'),
      ('Who can apply', 'list', [
        'MTS: Matriculation (Class 10) pass; age 18 to 27 years.',
        'JE: a degree or diploma in Electrical Engineering (some departments ask for 2 years\' experience with the diploma); age 18 to 27 years '
        '(18 to 32 for the NDMC posts).',
        'Age relaxation for reserved categories, persons with disabilities, ex-servicemen and Delhi government employees as given in the advertisement.',
        'Fee: Rs. 100 through SBI e-pay; no fee for women, SC, ST, persons with disabilities and ex-servicemen.']),
    ],
    faqs=[
      ('What is the last date to apply for DSSSB MTS and JE 2026?', '11 December 2026 (till 11:59 pm) on dsssbonline.nic.in. Applications opened on 12 November 2026.'),
      ('How many DSSSB MTS posts are there in 2026?', '1,075 Multi-Tasking Staff posts (Post Code 810/26), most of them in the Directorate of Education (757 MTS General Duty and 239 MTS-Aaya).'),
      ('How many DSSSB JE Electrical posts are there?', '185 Junior Engineer (Electric/Electrical) posts (Post Code 809/26) in Delhi Transco, NDMC, MCD, DUSIB and the Delhi Agricultural Marketing Board.'),
      ('What is the DSSSB MTS exam pattern?', 'One 2-hour test of 200 questions for 200 marks: General Awareness, Reasoning, Arithmetic, Hindi and English, 40 each, with 0.25 cut for each wrong answer.'),
      ('What is the age limit for DSSSB MTS 2026?', '18 to 27 years, with relaxation for reserved categories as per the advertisement.'),
      ('Where can I practise DSSSB previous papers?', 'On Learn with Anil: the DSSSB JE (Electrical) and Patwari papers of 2022 with DSSSB\'s own answers, in Hindi and English with explanations.'),
    ])
ASOF_PAGE['dsssb-mts-je-notification-2026.html'] = '16 November 2026'

NEW['jkssb-je-civil-notification-2026.html'] = dict(   # Anil, 16 Nov 2026 ("JKSSB JE Civil ... do it"); facts from JKSSB Advertisement Notification No. 11 of 2026 (27 Oct 2026), read on 16 Nov 2026
    exam='jkssb-je-civil', board='JKSSB', site='jkssb.nic.in', crumb='JKSSB JE Civil Notification 2026', faq_asof='16 November 2026',
    title='JKSSB JE Civil Notification 2026: 458 Posts, Apply 30 November – 29 December, Age, Fee, Exam & Previous Papers | Learn with Anil',
    desc='JKSSB Advertisement Notification No. 11 of 2026: 458 Junior Engineer (Civil) posts in the Jal Shakti (282) and PWD (R&B) (176) departments, Level-6. '
         'Apply on jkssb.nic.in from 30 November to 29 December 2026. Age, fee, qualification, exam scheme and JKSSB JE Civil previous papers with answers.',
    h1='JKSSB JE Civil notification 2026: 458 posts, apply 30 November – 29 December',
    lede='The Jammu & Kashmir Services Selection Board (JKSSB) has advertised 458 posts of Junior Engineer (Civil), UT cadre, in the Jal Shakti Department '
         '(282) and the Public Works (R&B) Department (176) (Advertisement Notification No. 11 of 2026, 27 October 2026). Online applications are open on '
         'jkssb.nic.in from 30 November to 29 December 2026. Below: the dates, vacancies, eligibility, exam scheme and the JKSSB JE Civil previous papers to practise.',
    pdf='https://jkssb.nic.in', pdfname='JKSSB Advertisement Notification No. 11 of 2026, jkssb.nic.in > Advertisement',
    sections=[
      ('Key dates', 'table', [
        ('Advertisement', 'Notification No. 11 of 2026, dated 27 October 2026'),
        ('Online applications', '30 November to 29 December 2026 on jkssb.nic.in'),
        ('Written exam', 'Date and centres to be notified separately by JKSSB'),
      ]),
      ('Vacancies (458)', 'table+', (['Department', 'OM', 'SC', 'ST-1', 'ST-2', 'OBC', 'ALC/IB', 'RBA', 'EWS', 'Total'], [
        ('Jal Shakti (Item 266)', '113', '23', '28', '28', '22', '11', '28', '29', '282'),
        ('PWD (R&B) (Item 267)', '71', '14', '18', '18', '14', '7', '17', '17', '176'),
        ('Total', '184', '37', '46', '46', '36', '18', '45', '46', '458')])),
      ('', 'note', 'Pay: Level-6 (Rs. 35,400 – 1,12,400). Horizontal reservation for ex-servicemen and persons with benchmark disabilities as per the rules.'),
      ('Exam scheme', 'list', [
        'An objective, multiple-choice written (OMR) exam in English only, with one-fourth of the marks cut for each wrong answer.',
        'Selection is on merit in the written exam, followed by document verification.',
        'JKSSB will notify the syllabus separately. The 2025 and 2023 JE (Civil) papers had 120 Civil Engineering questions in 120 minutes.']),
      ('Who can apply', 'list', [
        'Domicile of the Union Territory of Jammu & Kashmir (certificate on or before 29 December 2026).',
        'A 3-year Diploma in Civil Engineering from a government-recognised institute, or a degree in Civil Engineering, or AMIE Sections A and B.',
        'Age on 1 January 2026: 40 years at most for Open Merit; 43 for SC, ST-1, ST-2, RBA, ALC/IB, EWS and OBC; 42 for physically challenged persons; '
        'candidates must not be born after 1 January 2008.',
        'Fee: Rs. 600 online (Rs. 500 for SC, ST-1, ST-2, EWS and PwBD candidates).']),
    ],
    faqs=[
      ('What is the last date to apply for JKSSB JE Civil 2026?', '29 December 2026. Online applications on jkssb.nic.in open on 30 November 2026.'),
      ('How many JKSSB JE Civil posts are there?', '458: 282 in the Jal Shakti Department and 176 in the Public Works (R&B) Department.'),
      ('What is the JKSSB JE Civil exam pattern?', 'An objective (OMR) written test in English with negative marking of one-fourth for each wrong answer; selection is on merit in the written exam. Past papers had 120 questions in 120 minutes.'),
      ('What is the age limit for JKSSB JE Civil?', 'On 1 January 2026, at most 40 years for Open Merit and 43 for SC, ST, RBA, ALC/IB, EWS and OBC candidates (42 for physically challenged persons).'),
      ('What is the fee for JKSSB JE Civil?', 'Rs. 600, or Rs. 500 for SC, ST-1, ST-2, EWS and PwBD candidates, paid online.'),
      ('Where can I practise JKSSB JE Civil previous papers?', 'On Learn with Anil: the JKSSB JE (Civil) papers of 2025 and 2023, JKSSB\'s own booklets with its final keys and explanations.'),
    ])
ASOF_PAGE['jkssb-je-civil-notification-2026.html'] = '16 November 2026'

NEW['jkssb-junior-assistant-result-2026.html'] = dict(   # Anil, 22 Dec 2026 (JKSSB Junior Assistant added); facts from JKSSB's notices for Advt. No. 08 of 2025 on jkssb.nic.in (Whatsnew)
    exam='jkssb-junior-assistant', board='JKSSB', site='jkssb.nic.in', crumb='JKSSB Junior Assistant 2026', faq_asof='22 December 2026',
    title='JKSSB Junior Assistant 2026: Result, Answer Key, Type Test & Next Notification (Advt. 08 of 2025) | Learn with Anil',
    desc='JKSSB Junior Assistant Advertisement Notification No. 08 of 2025: 343 posts; OMR written exam 19 April 2026, final answer key June 2026, '
         'type-test shortlist 1 July 2026, type-test result 12 October 2026 and combined result 15 October 2026. Exam pattern and the 2026 paper with answers.',
    h1='JKSSB Junior Assistant 2026: result, answer key and what comes next',
    lede='The Jammu & Kashmir Services Selection Board (JKSSB) recruited 343 Junior Assistants in various departments under Advertisement Notification '
         'No. 08 of 2025 (27 September 2025). The OMR written exam was held on 19 April 2026, and JKSSB has since published the final answer key, the '
         'type-test shortlist and the results. No new Junior Assistant notification has come out as of 22 December 2026. Below: the timeline, the exam '
         'pattern and the 2026 question paper with answers to practise.',
    pdf='https://jkssb.nic.in', pdfname="JKSSB notices for Advertisement Notification No. 08 of 2025, jkssb.nic.in > What's New",
    sections=[
      ('Timeline (Advt. No. 08 of 2025)', 'table', [
        ('Advertisement', 'Notification No. 08 of 2025, dated 27 September 2025 (343 Junior Assistant posts)'),
        ('OMR written exam', '19 April 2026; provisional answer key the same day'),
        ('Final answer key', 'June 2026 (Set A: Q6 accepts A and C, Q12 changed to A, Q13, Q29 and Q78 discarded)'),
        ('Type test', 'Shortlist of candidates on 1 July 2026; type-test result on 12 October 2026'),
        ('Result', 'Combined result of the written exam and type test on 15 October 2026'),
        ('Next notification', 'Not announced as of 22 December 2026'),
      ]),
      ('Exam pattern (2026 paper)', 'list', [
        'An objective (OMR) written test in English: 80 questions in 80 minutes, 1 mark each (80 marks).',
        'A penalty of 0.25 mark for each wrong answer; a blank question costs nothing, and marking two answers counts as wrong.',
        'The 2026 Series A paper had 20 questions each of General English, Aptitude & Reasoning, General Knowledge (with Jammu & Kashmir) and Computers.',
        'Candidates who qualify in the written test take a type (typing) test before the final selection.']),
    ],
    faqs=[
      ('Is the JKSSB Junior Assistant 2026 result out?', 'Yes. JKSSB published the type-test result on 12 October 2026 and the combined result of the written exam and type test on 15 October 2026, for Advertisement Notification No. 08 of 2025.'),
      ('When was the JKSSB Junior Assistant exam held?', 'On 19 April 2026, as an OMR-based written test of 80 questions in 80 minutes.'),
      ('Is there negative marking in the JKSSB Junior Assistant exam?', 'Yes. 0.25 mark is cut for each wrong answer; unanswered questions carry no penalty.'),
      ('Which questions were dropped in the final answer key?', 'In Set A, questions 13, 29 and 78 were discarded; question 6 accepts options A and C, and the answer to question 12 was changed to A.'),
      ('Is there a new JKSSB Junior Assistant notification?', 'Not as of 22 December 2026. JKSSB announces new advertisements on jkssb.nic.in.'),
      ('Where can I practise the JKSSB Junior Assistant previous paper?', "On Learn with Anil: the 19 April 2026 paper, JKSSB's own Series A booklet with its final answer key and explanations, also as an 80-minute mock test."),
    ])
ASOF_PAGE['jkssb-junior-assistant-result-2026.html'] = '22 December 2026'

NEW['kerala-psc-exams-2026.html'] = dict(   # Anil, 22 Dec 2026 (Kerala PSC added); facts from the Kerala PSC booklets and final keys on keralapsc.gov.in
    exam='kerala-psc', board='Kerala PSC', site='keralapsc.gov.in', crumb='Kerala PSC Exams 2026', faq_asof='22 December 2026',
    title='Kerala PSC Exams 2026: LDC, LGS, Degree Level Prelims & Police Constable – Dates, Pattern, Answer Keys & Previous Papers | Learn with Anil',
    desc='Kerala PSC OMR exams of 2026: Degree Level Preliminary (16 May), Police Constable (20 June) and LGS/Storeman/LDC SSLC-level Preliminary '
         '(1 August), with question paper codes, the exam pattern (100 questions, 75 minutes, 1/3 negative) and the papers with final keys to practise.',
    h1='Kerala PSC exams 2026: LDC, LGS, Degree Level and Police Constable',
    lede='The Kerala Public Service Commission conducts OMR tests every month and publishes each question booklet with its provisional and final answer '
         'keys on keralapsc.gov.in. Below: the major 2026 tests whose papers are on Learn with Anil, the exam pattern, and links to practise them.',
    pdf='https://www.keralapsc.gov.in/answerkey_omrexams', pdfname='Kerala PSC answer keys (OMR exams), keralapsc.gov.in',
    sections=[
      ('2026 papers on Learn with Anil', 'table', [
        ('Degree Level Preliminary (048/2026)', '16 May 2026 — Special Branch Assistant, Excise Inspector, SI of Police, Assistant and other posts; English medium; final key 23 June 2026'),
        ('Police Constable APB / Woman Police Constable (58/2026)', '20 June 2026 — Malayalam medium; final key published'),
        ('LGS, Storeman, LDC SSLC-level Preliminary (072/2026)', '1 August 2026 — Malayalam medium; final key published'),
      ]),
      ('Exam pattern', 'list', [
        '100 objective (OMR) questions in 1 hour 15 minutes, 1 mark each.',
        'One-third of a mark is cut for each wrong answer; no mark is lost for a question left blank.',
        'Questions are printed in Malayalam (with Tamil and Kannada versions for some tests); in the degree-level paper, questions 1–70 are in English and Malayalam and doubts are settled by the English text.']),
    ],
    faqs=[
      ('Where does Kerala PSC publish answer keys?', 'On keralapsc.gov.in under Answer Key (OMR exams and online exams). The provisional key comes first; complaints are made through the OTR profile within 5 days, and the final key follows.'),
      ('Is there negative marking in Kerala PSC exams?', 'Yes. One-third of a mark is deducted for each wrong answer in the OMR tests.'),
      ('How long is a Kerala PSC OMR exam?', 'The LDC, LGS, degree-level and police constable papers have 100 questions in 1 hour 15 minutes.'),
      ('Where can I practise Kerala PSC previous papers?', 'On Learn with Anil: the 2026 Degree Level Preliminary, Police Constable and LGS/LDC papers, Kerala PSC\'s own booklets with final keys, explanations and 75-minute mock tests.'),
    ])
ASOF_PAGE['kerala-psc-exams-2026.html'] = '22 December 2026'

NEW['appsc-ae-notification-2025.html'] = dict(   # Anil, 23 Dec 2026 (APPSC AE added); APPSC portal (RecruitmentNotifications, KeysToPapers), web note of 2 Dec 2025
    exam='appsc-ae', board='APPSC', site='psc.ap.gov.in', crumb='APPSC AE Notification 20/2025', faq_asof='23 December 2026',
    title='APPSC AE Notification No. 20/2025 – Assistant Engineer Exam Dates, Pattern, Final Keys, Selection & Previous Papers | Learn with Anil',
    desc='APPSC Assistant Engineer Notification No. 20/2025 (24 September 2025): papers held on 27 and 30 January 2026, final keys on 8 May 2026 and the selection '
         'notification on 17 July 2026. The two-paper pattern and the AE previous papers of 2026 and 2022 with answers.',
    h1='APPSC AE notification 20/2025: Assistant Engineer in engineering subordinate services',
    lede='The latest APPSC Assistant Engineer (AE) recruitment on this page is Notification No. 20/2025, dated 24 September 2025. The exam was held in January 2026 and '
         'the selection notification came out on 17 July 2026, so this recruitment is over. Use the papers below to prepare for the next AE notification.',
    te='ఏపీపీఎస్సీ అసిస్టెంట్ ఇంజనీర్ (AE) నోటిఫికేషన్ నం. 20/2025: పరీక్షలు 27, 30 జనవరి 2026న జరిగాయి; ఫైనల్ కీ 8 మే 2026న, ఎంపిక నోటిఫికేషన్ 17 జూలై 2026న విడుదలయ్యాయి.',
    pdf='https://portal-psc.ap.gov.in/HomePages/RecruitmentNotifications', pdfname='APPSC Notification No. 20/2025, dated 24 September 2025 (Assistant Engineer in Various Engineering Subordinate Services), APPSC portal',
    sections=[
      ('Key dates', 'table', [
        ('Notification', 'No. 20/2025, dated 24 September 2025 (General / Limited Recruitment)'),
        ('Paper I', '27 January 2026, 9:30 am to 12 noon'),
        ('Paper II', '30 January 2026, 9:30 am to 12 noon'),
        ('Initial keys', '3 February 2026'),
        ('Final keys', '8 May 2026'),
        ('Selection notification', '17 July 2026'),
        ('Next AE notification', 'No new AE notification found as of 23 December 2026; watch psc.ap.gov.in')]),
      ('Exam pattern in 2026', 'table+', (['Paper', 'Subject', 'Questions · minutes · marks'], [
        ('Paper I', 'General Studies & Mental Ability', '150 · 150 · 150'),
        ('Paper II', 'Civil & Mechanical Engineering (Common)', '150 · 150 · 150')])),
      ('', 'note', 'One-third of a mark was deducted for each wrong answer. This is the Andhra Pradesh commission; the Arunachal Pradesh commission is also called APPSC and holds a different Assistant Engineer exam.'),
    ],
    faqs=[
      ('When was the last APPSC AE exam held?', 'Paper I was held on 27 January 2026 and Paper II on 30 January 2026, for Notification No. 20/2025.'),
      ('What is the APPSC AE exam pattern?', 'In 2026 there were two objective papers of 150 questions, 150 marks and 150 minutes each: General Studies & Mental Ability, and Civil & Mechanical Engineering (Common). One-third of a mark was cut for a wrong answer.'),
      ('Is the final key of the APPSC AE 2026 exam released?', 'Yes. APPSC published the final keys on 8 May 2026 and the selection notification on 17 July 2026.'),
      ('Are AE and AEE the same post?', 'No. AE is Assistant Engineer in the subordinate services; AEE is Assistant Executive Engineer. They have separate notifications and engineering papers.'),
      ('Where can I practise APPSC AE previous papers?', 'On Learn with Anil: the 2026 and 2022 Assistant Engineer papers with APPSC\'s final keys, explanations and timed mock tests.'),
    ])
ASOF_PAGE['appsc-ae-notification-2025.html'] = '23 December 2026'

NEW['rajasthan-rssb-exams-2026.html'] = dict(   # Anil, 23 Dec 2026 (Rajasthan RSSB added); facts from RSSB's master papers and final keys on rssb.rajasthan.gov.in
    exam='rajasthan-rssb', board='RSSB', site='rssb.rajasthan.gov.in', crumb='RSSB Patwari, LDC, VDO & 4th Grade', faq_asof='23 December 2026',
    title='Rajasthan Patwari, LDC, VDO & 4th Grade Exams – Dates, Pattern, Answer Keys & Previous Papers | Learn with Anil',
    desc='RSSB (Rajasthan Staff Selection Board) exams for Patwari (17 August 2025), VDO (2 November 2025), 4th Grade (19-21 September 2025) and LDC / '
         'Junior Assistant (5 July 2026): paper codes, the exam pattern and the papers with RSSB\'s final keys to practise.',
    h1='Rajasthan RSSB exams: Patwari, LDC, VDO and 4th Grade',
    lede='The Rajasthan Staff Selection Board (RSSB, formerly RSMSSB) publishes each master question paper and its primary and final answer keys on '
         'rssb.rajasthan.gov.in. Below: the recent papers that are on Learn with Anil, the exam pattern, and links to practise them.',
    pdf='https://rssb.rajasthan.gov.in/answerkeys', pdfname='RSSB answer keys, rssb.rajasthan.gov.in',
    sections=[
      ('Papers on Learn with Anil', 'table', [
        ('Patwari 2025 (SPZ8 and DQ69)', '17 August 2025, two shifts; final key 5 December 2025'),
        ('Fourth Class Employee (DS22)', '19 September 2025, morning shift; final key 21 January 2026'),
        ('Village Development Officer 2025 (K23L)', '2 November 2025; final key 23 December 2025'),
        ('LDC Grade-II / Junior Assistant 2026 (Paper I DG28, Paper II BB6)', '5 July 2026; final keys 29 September 2026'),
      ]),
      ('Exam pattern', 'list', [
        'Objective OMR papers printed in Hindi and English.',
        'One-third of the marks of a question is cut for a wrong answer.',
        'Each question has a fifth bubble, (E) "Question not attempted", which must be filled for a question left blank.']),
    ],
    faqs=[
      ('Where does RSSB publish answer keys?', 'On rssb.rajasthan.gov.in under Answer Key: the primary key comes first, objections are taken online, and the final key follows. The master question papers are under Question Paper.'),
      ('Is there negative marking in RSSB exams?', 'Yes. One-third of the marks of a question is deducted for each wrong answer.'),
      ('Are RSSB papers in Hindi?', 'Yes. The papers are printed in Hindi and English (language papers are printed in their own language).'),
      ('Where can I practise RSSB previous papers?', 'On Learn with Anil: Patwari 2025 (both shifts), LDC / Junior Assistant 2026 (Paper I and II), VDO 2025 and 4th Grade, RSSB\'s own papers with final keys, explanations and timed mock tests.'),
    ])
ASOF_PAGE['rajasthan-rssb-exams-2026.html'] = '23 December 2026'

NEW['ap-eapcet-2026.html'] = dict(   # Anil, 23 Dec 2026 (AP EAPCET added); facts from APSCHE's EAPCET pages on cets.apsche.ap.gov.in
    exam='ap-eapcet', board='APSCHE', site='cets.apsche.ap.gov.in', crumb='AP EAPCET 2026', faq_asof='23 December 2026',
    title='AP EAPCET 2026 – Exam Dates, Pattern, Master Question Papers & Keys | Learn with Anil',
    desc='AP EAPCET 2026 (formerly EAMCET), conducted by JNTU Kakinada for APSCHE: Engineering on 12 to 15 and 18 May 2026, Agriculture & Pharmacy on '
         '19 and 20 May 2026, the exam pattern, and the master question papers with APSCHE\'s preliminary key to practise.',
    h1='AP EAPCET 2026: dates, pattern and question papers',
    lede='APSCHE publishes every session\'s master question paper with the preliminary key on cets.apsche.ap.gov.in. Below: the 2026 exam sessions, '
         'the exam pattern, and the papers that are on Learn with Anil.',
    pdf='https://cets.apsche.ap.gov.in/EAPCET/Eapcet/EAPCET_ExamPapers.aspx', pdfname='AP EAPCET master question papers, cets.apsche.ap.gov.in',
    sections=[
      ('AP EAPCET 2026 sessions', 'table', [
        ('Engineering', '12, 13, 14, 15 and 18 May 2026, forenoon and afternoon (10 sessions)'),
        ('Agriculture & Pharmacy', '19 and 20 May 2026, forenoon and afternoon (4 sessions)'),
      ]),
      ('Exam pattern (Engineering)', 'list', [
        '160 multiple-choice questions in 180 minutes, on a computer.',
        'Mathematics 80, Physics 40 and Chemistry 40 questions.',
        '1 mark per question, no negative marking.']),
      ('Papers on Learn with Anil', 'list', [
        'Engineering, 12 May 2026, Shift 1 (forenoon), 160 questions in English and Telugu with solutions.',
        'Engineering, 12 May 2026, Shift 2 (afternoon), 160 questions in English and Telugu with solutions.']),
    ],
    faqs=[
      ('Where does APSCHE publish AP EAPCET question papers?', 'On cets.apsche.ap.gov.in/EAPCET, under Master Question Papers With Preliminary Keys: one PDF per session, with the correct option marked.'),
      ('Is there negative marking in AP EAPCET?', 'No. Each question carries 1 mark and there is no negative marking.'),
      ('Is the AP EAPCET paper in Telugu?', 'Yes. Every question is shown in English and Telugu (or English and Urdu).'),
      ('Where can I practise AP EAPCET previous papers?', 'On Learn with Anil: AP EAPCET 2026 Engineering, 12 May 2026 Shift 1 and Shift 2, with answers, worked solutions and timed mock tests.'),
    ])
ASOF_PAGE['ap-eapcet-2026.html'] = '23 December 2026'

NEW['rpsc-ras-prelims-2026.html'] = dict(   # Anil, 23 Dec 2026 (RPSC RAS added); facts from RPSC's question paper and final key on rpsc.rajasthan.gov.in
    exam='rpsc-ras', board='RPSC', site='rpsc.rajasthan.gov.in', crumb='RPSC RAS Prelims 2026', faq_asof='23 December 2026',
    title='RPSC RAS Prelims 2026 – Exam Date, Pattern, Question Paper & Final Answer Key | Learn with Anil',
    desc='RPSC RAS Prelims 2026 (Raj. State and Sub. Services Combined Competitive Pre Exam): held on 6 December 2026, final answer key published on '
         '22 December 2026, exam pattern, and the question paper with answers to practise.',
    h1='RPSC RAS Prelims 2026: exam, pattern and final key',
    lede='RPSC held the RAS Prelims 2026 on 6 December 2026 and published its final answer key on 22 December 2026, with question 53 deleted. Below: '
         'the exam pattern and the paper on Learn with Anil.',
    pdf='https://rpsc.rajasthan.gov.in/Static/AnswerKeys/FEE41C1F-E870-453E-8E71-1CDC58C6DE14.pdf', pdfname='RPSC final answer key, RAS Pre 2026 (G.K. & G.S.)',
    sections=[
      ('RAS Prelims 2026 at a glance', 'table', [
        ('Exam date', '6 December 2026'),
        ('Final answer key', 'Published 22 December 2026 (question 53 deleted)'),
        ('Paper', 'General Knowledge & General Science, Paper Code 29'),
      ]),
      ('Exam pattern', 'list', [
        '150 objective questions for 200 marks in 3 hours.',
        'One-third of the marks of a question is cut for a wrong answer.',
        'Printed in English and Hindi; a fifth bubble, "Question not attempted", must be filled for a question left blank.']),
    ],
    faqs=[
      ('When was RAS Prelims 2026 held?', 'On 6 December 2026. RPSC published the final answer key on 22 December 2026.'),
      ('Is there negative marking in RAS Prelims?', 'Yes. One-third of the marks of a question is cut for a wrong answer.'),
      ('Where can I practise the RAS Prelims 2026 paper?', 'On Learn with Anil: the full paper in English and Hindi with RPSC\'s final answers, explanations and a timed mock test.'),
    ])
ASOF_PAGE['rpsc-ras-prelims-2026.html'] = '23 December 2026'

NEW['ap-pgecet-2026.html'] = dict(   # Anil, 26 Dec 2026 (AP PGECET added); facts from APSCHE's AP PGECET 2026 pages on cets.apsche.ap.gov.in
    exam='ap-pgecet', board='APSCHE', site='cets.apsche.ap.gov.in', crumb='AP PGECET 2026', faq_asof='26 December 2026',
    title='AP PGECET 2026 – Question Papers, Pattern & Preliminary Key | Learn with Anil',
    desc='AP PGECET 2026: the April 2026 subject papers, APSCHE\'s preliminary key and the exam pattern.',
    h1='AP PGECET 2026: question papers and key',
    lede='Andhra University held AP PGECET 2026 for APSCHE from 28 to 30 April 2026; APSCHE has published the master question papers with the preliminary key for 13 subjects.',
    pdf='https://cets.apsche.ap.gov.in/PGECET/PGECET/PGECET_ExamPaper.aspx', pdfname='APSCHE AP PGECET 2026 exam papers page',
    sections=[
      ('Exam pattern', 'list', [
        '120 multiple-choice questions for 120 marks in 2 hours, all from the chosen subject.',
        'No negative marking.']),
      ('Subjects', 'list', [
        '13 papers, including Computer Science, Electronics & Communication, Civil, Mechanical, Electrical, Pharmacy, Chemical, Biotechnology, Food Technology, Geo-Informatics, Instrumentation, Metallurgy and Nanotechnology.']),
    ],
    faqs=[
      ('Where is the AP PGECET 2026 question paper?', 'On cets.apsche.ap.gov.in, as subject-wise master question papers with key.'),
      ('Where can I practise AP PGECET 2026 questions?', 'On Learn with Anil: CSE, ECE, Civil, Mechanical, Electrical and Pharmacy papers with APSCHE\'s answers and an explanation for each.'),
    ])
ASOF_PAGE['ap-pgecet-2026.html'] = '26 December 2026'


NEW['ap-edcet-2026.html'] = dict(   # Anil, 26 Dec 2026 (AP EdCET added); facts from APSCHE's AP EdCET 2026 pages on cets.apsche.ap.gov.in
    exam='ap-edcet', board='APSCHE', site='cets.apsche.ap.gov.in', crumb='AP EdCET 2026', faq_asof='26 December 2026',
    title='AP EdCET 2026 – Question Papers, Pattern & Preliminary Key | Learn with Anil',
    desc='AP EdCET 2026: the 8 May 2026 methodology papers, APSCHE\'s preliminary key and the exam pattern.',
    h1='AP EdCET 2026: question papers and key',
    lede='Dravidian University held AP EdCET 2026 for APSCHE on 8 May 2026 in two shifts; APSCHE has published the master question papers with the preliminary key.',
    pdf='https://cets.apsche.ap.gov.in/EDCET/EDCET/EDCET_ExamPapersKeys.aspx', pdfname='APSCHE AP EdCET 2026 exam papers and keys page',
    sections=[
      ('Exam pattern', 'list', [
        '150 multiple-choice questions for 150 marks in 2 hours.',
        'Part A: General English 25, General Knowledge 15, Teaching Aptitude 10.',
        'Part B: the chosen methodology 100 (Mathematics, Physical Science, Biological Science, Social Studies or English).',
        'No negative marking.']),
      ('Shifts', 'list', [
        'Shift 1: Mathematics, Physical Science and Biological Science.',
        'Shift 2: English and Social Studies.']),
    ],
    faqs=[
      ('Where is the AP EdCET 2026 question paper?', 'On cets.apsche.ap.gov.in, as methodology-wise master question papers with key.'),
      ('Where can I practise AP EdCET 2026 questions?', 'On Learn with Anil: all five methodology papers with APSCHE\'s answers and an explanation for each.'),
    ])
ASOF_PAGE['ap-edcet-2026.html'] = '26 December 2026'


NEW['ap-ecet-2026.html'] = dict(   # Anil, 26 Dec 2026 (AP ECET added); facts from APSCHE's AP ECET 2026 pages on cets.apsche.ap.gov.in
    exam='ap-ecet', board='APSCHE', site='cets.apsche.ap.gov.in', crumb='AP ECET 2026', faq_asof='26 December 2026',
    title='AP ECET 2026 – Question Papers, Pattern & Preliminary Key | Learn with Anil',
    desc='AP ECET 2026: the 23 April 2026 branch papers, APSCHE\'s preliminary key, the exam pattern and the result date.',
    h1='AP ECET 2026: question papers and key',
    lede='JNTU Anantapur held AP ECET 2026 for APSCHE on 23 April 2026 in two shifts; the master question papers with the preliminary key came out on 27 April 2026.',
    pdf='https://cets.apsche.ap.gov.in/ECET/ECET/ECET_ExamPapersKeys.aspx', pdfname='APSCHE AP ECET 2026 exam papers and keys page',
    sections=[
      ('Exam pattern (engineering branches)', 'list', [
        '200 multiple-choice questions for 200 marks in 3 hours.',
        'Mathematics 50, Physics 25, Chemistry 25, branch subject 100.',
        'No negative marking.']),
      ('Key and result', 'list', [
        'Master question papers with preliminary key: 27 April 2026 (objections until 29 April 2026).',
        'Results: 7 May 2026. APSCHE did not publish a separate final key.']),
    ],
    faqs=[
      ('Where is the AP ECET 2026 question paper?', 'On cets.apsche.ap.gov.in, as branch-wise master question papers with key.'),
      ('Where can I practise AP ECET 2026 questions?', 'On Learn with Anil: CSE, ECE, EEE, Mechanical and Civil papers with APSCHE\'s answers and an explanation for each.'),
    ])
ASOF_PAGE['ap-ecet-2026.html'] = '26 December 2026'


NEW['ap-icet-2026.html'] = dict(   # Anil, 26 Dec 2026 (AP ICET added); facts from APSCHE's AP ICET 2026 pages on cets.apsche.ap.gov.in
    exam='ap-icet', board='APSCHE', site='cets.apsche.ap.gov.in', crumb='AP ICET 2026', faq_asof='26 December 2026',
    title='AP ICET 2026 – Question Papers, Pattern & Preliminary Key | Learn with Anil',
    desc='AP ICET 2026: both shifts of 2 May 2026, APSCHE\'s preliminary key, the exam pattern and the result date.',
    h1='AP ICET 2026: question papers and key',
    lede='Andhra University held AP ICET 2026 for APSCHE on 2 May 2026 in two shifts; the master question papers with the preliminary key came out on 6 May 2026.',
    pdf='https://cets.apsche.ap.gov.in/ICET/ICET/ICET_ExamPapersKeys.aspx', pdfname='APSCHE AP ICET 2026 exam papers and keys page',
    sections=[
      ('Exam pattern', 'list', [
        '200 multiple-choice questions for 200 marks in 150 minutes.',
        'Analytical Ability 75, Communication Ability 70, Mathematical Ability 55.',
        'No negative marking.']),
      ('Key and result', 'list', [
        'Master question papers with preliminary key: 6 May 2026 (objections until 8 May 2026).',
        'Results: 16 May 2026. APSCHE did not publish a separate final key.']),
    ],
    faqs=[
      ('Where is the AP ICET 2026 question paper?', 'On cets.apsche.ap.gov.in, as the Shift 1 and Shift 2 master question papers with key.'),
      ('Where can I practise AP ICET 2026 questions?', 'On Learn with Anil: both shifts with APSCHE\'s answers and an explanation for each.'),
    ])
ASOF_PAGE['ap-icet-2026.html'] = '26 December 2026'


NEW['upsc-legal-recruitment-2023.html'] = dict(   # Anil, 25 Dec 2026 (UPSC Public Prosecutor (CBI & NIA) added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='upsc-legal-recruitment', board='UPSC', site='upsc.gov.in', crumb='Public Prosecutor (Law) 2023', faq_asof='25 December 2026',
    title='UPSC Public Prosecutor (CBI & NIA) – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Combined Recruitment Test (Law) for 105 posts: Public Prosecutor in CBI (48) and NIA (23), Assistant Public Prosecutor in CBI (7), Prosecutor (12) and Assistant Director (Corporate Law) (13) in SFIO, and Legal Officer in DGCA (2): the 17 December 2023 paper, UPSC's answer key and the test pattern.",
    h1='UPSC Public Prosecutor (CBI & NIA): paper and key',
    lede='UPSC held the Combined Recruitment Test (Law) for 105 posts: Public Prosecutor in CBI (48) and NIA (23), Assistant Public Prosecutor in CBI (7), Prosecutor (12) and Assistant Director (Corporate Law) (13) in SFIO, and Legal Officer in DGCA (2) on 17 December 2023 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['Law: 120 multiple-choice questions for 300 marks in 2 hours, in English.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped 1 question (Q52 of Series A)."])],
    faqs=[('Where is the UPSC Public Prosecutor (CBI & NIA) question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['upsc-legal-recruitment-2023.html'] = '25 December 2026'


NEW['upsc-geophysics-recruitment-2023.html'] = dict(   # Anil, 25 Dec 2026 (UPSC Assistant Geophysicist (GSI) added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='upsc-geophysics-recruitment', board='UPSC', site='upsc.gov.in', crumb='Asst Geophysicist 2023', faq_asof='25 December 2026',
    title='UPSC Assistant Geophysicist (GSI) – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Combined Recruitment Test (Geophysics) for 41 posts of Assistant Geophysicist in the Geological Survey of India and 1 post of Scientist B (Geophysics) in CSMRS, New Delhi: the 2 April 2023 paper, UPSC's answer key and the test pattern.",
    h1='UPSC Assistant Geophysicist (GSI): paper and key',
    lede='UPSC held the Combined Recruitment Test (Geophysics) for 41 posts of Assistant Geophysicist in the Geological Survey of India and 1 post of Scientist B (Geophysics) in CSMRS, New Delhi on 2 April 2023 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['Geophysics: 120 multiple-choice questions for 300 marks in 2 hours, in English.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped no question."])],
    faqs=[('Where is the UPSC Assistant Geophysicist (GSI) question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['upsc-geophysics-recruitment-2023.html'] = '25 December 2026'


NEW['upsc-homoeopathy-medical-officer-2023.html'] = dict(   # Anil, 25 Dec 2026 (UPSC GDMO (Homoeopathy) & Assistant Professor (Homoeopathy) added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='upsc-homoeopathy-medical-officer', board='UPSC', site='upsc.gov.in', crumb='Homoeopathy GDMO 2023', faq_asof='25 December 2026',
    title='UPSC GDMO (Homoeopathy) & Assistant Professor (Homoeopathy) – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Combined Recruitment Test (Homoeopathy) for 35 posts of General Duty Medical Officer (Homoeopathy) and Assistant Professor/Lecturer (Homoeopathic Pharmacy, Materia Medica, Organon of Medicine and Repertory), Directorate of AYUSH, Government of NCT of Delhi: the 5 November 2023 paper, UPSC's answer key and the test pattern.",
    h1='UPSC GDMO (Homoeopathy) & Assistant Professor (Homoeopathy): paper and key',
    lede='UPSC held the Combined Recruitment Test (Homoeopathy) for 35 posts of General Duty Medical Officer (Homoeopathy) and Assistant Professor/Lecturer (Homoeopathic Pharmacy, Materia Medica, Organon of Medicine and Repertory), Directorate of AYUSH, Government of NCT of Delhi on 5 November 2023 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['Homoeopathy: 150 multiple-choice questions for 300 marks in 2 hours, in English.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped no question."])],
    faqs=[('Where is the UPSC GDMO (Homoeopathy) & Assistant Professor (Homoeopathy) question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['upsc-homoeopathy-medical-officer-2023.html'] = '25 December 2026'


NEW['upsc-administrative-officer-2024.html'] = dict(   # Anil, 24 Dec 2026 (UPSC Administrative Officer (DRDO SAO) added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='upsc-administrative-officer', board='UPSC', site='upsc.gov.in', crumb='Administrative Officer GAT 2024', faq_asof='24 December 2026',
    title='UPSC Administrative Officer (DRDO SAO) – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Combined Recruitment Test (General Ability Test) for Administrative Officer posts, including 20 posts of Senior Administrative Officer Grade-II in DRDO: the 9 March 2024 paper, UPSC's answer key and the test pattern.",
    h1='UPSC Administrative Officer (DRDO SAO): paper and key',
    lede='UPSC held the Combined Recruitment Test (General Ability Test) for Administrative Officer posts, including 20 posts of Senior Administrative Officer Grade-II in DRDO on 9 March 2024 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['General Ability Test: 120 multiple-choice questions for 300 marks in 2 hours, in Hindi and English.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped no question."])],
    faqs=[('Where is the UPSC Administrative Officer (DRDO SAO) question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['upsc-administrative-officer-2024.html'] = '24 December 2026'


NEW['cpwd-architect-2024.html'] = dict(   # Anil, 24 Dec 2026 (UPSC CPWD Deputy Architect added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='cpwd-architect', board='UPSC', site='upsc.gov.in', crumb='CPWD Deputy Architect 2024', faq_asof='24 December 2026',
    title='UPSC CPWD Deputy Architect – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Recruitment Test (Architecture) for 53 posts of Deputy Architect in the Central Public Works Department (CPWD): the 11 August 2024 paper, UPSC's answer key and the test pattern.",
    h1='UPSC CPWD Deputy Architect: paper and key',
    lede='UPSC held the Recruitment Test (Architecture) for 53 posts of Deputy Architect in the Central Public Works Department (CPWD) on 11 August 2024 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['Architecture: 120 multiple-choice questions for 300 marks in 2 hours.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped no question."])],
    faqs=[('Where is the UPSC CPWD Deputy Architect question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['cpwd-architect-2024.html'] = '24 December 2026'


NEW['upsc-scientist-b-civil-2024.html'] = dict(   # Anil, 24 Dec 2026 (UPSC Scientist B (Civil Engineering) added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='upsc-scientist-b-civil', board='UPSC', site='upsc.gov.in', crumb='Scientist B (Civil) 2024', faq_asof='24 December 2026',
    title='UPSC Scientist B (Civil Engineering) – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Recruitment Test (Civil Engineering) for Scientist B (Civil Engineering) in the Ministry of Jal Shakti (Advts. 01/2023, 02/2024 and 06/2024): the 10 August 2024 paper, UPSC's answer key and the test pattern.",
    h1='UPSC Scientist B (Civil Engineering): paper and key',
    lede='UPSC held the Recruitment Test (Civil Engineering) for Scientist B (Civil Engineering) in the Ministry of Jal Shakti (Advts. 01/2023, 02/2024 and 06/2024) on 10 August 2024 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['Civil Engineering: 120 multiple-choice questions for 300 marks in 2 hours.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped no question."])],
    faqs=[('Where is the UPSC Scientist B (Civil Engineering) question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['upsc-scientist-b-civil-2024.html'] = '24 December 2026'


NEW['upsc-gdmo-delhi-2023.html'] = dict(   # Anil, 24 Dec 2026 (UPSC GDMO Medical Officer (Delhi) added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='upsc-gdmo-delhi', board='UPSC', site='upsc.gov.in', crumb='Delhi GDMO 2023', faq_asof='24 December 2026',
    title='UPSC GDMO Medical Officer (Delhi) – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Recruitment Test (Medical Science) for 234 posts of Medical Officer (GDMO sub-cadre), Government of NCT of Delhi: the 2023 paper, UPSC's answer key and the test pattern.",
    h1='UPSC GDMO Medical Officer (Delhi): paper and key',
    lede='UPSC held the Recruitment Test (Medical Science) for 234 posts of Medical Officer (GDMO sub-cadre), Government of NCT of Delhi on 2023 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['Medical Science: 120 multiple-choice questions for 300 marks in 2 hours.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped 1 question (Q99 of Series A)."])],
    faqs=[('Where is the UPSC GDMO Medical Officer (Delhi) question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['upsc-gdmo-delhi-2023.html'] = '24 December 2026'


NEW['upsc-assistant-director-cost-2024.html'] = dict(   # Anil, 24 Dec 2026 (UPSC Assistant Director (Cost) added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='upsc-assistant-director-cost', board='UPSC', site='upsc.gov.in', crumb='AD (Cost) 2024', faq_asof='24 December 2026',
    title='UPSC Assistant Director (Cost) – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Recruitment Test (Cost and Management Accounting) for 36 posts of Assistant Director (Cost), Office of the Chief Adviser (Cost), Ministry of Finance, and 7 posts of Assistant Cost Accounts Officer, GSI: the 2024 paper, UPSC's answer key and the test pattern.",
    h1='UPSC Assistant Director (Cost): paper and key',
    lede='UPSC held the Recruitment Test (Cost and Management Accounting) for 36 posts of Assistant Director (Cost), Office of the Chief Adviser (Cost), Ministry of Finance, and 7 posts of Assistant Cost Accounts Officer, GSI on 2024 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['Cost and Management Accounting: 120 multiple-choice questions for 300 marks in 2 hours.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped no question."])],
    faqs=[('Where is the UPSC Assistant Director (Cost) question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['upsc-assistant-director-cost-2024.html'] = '24 December 2026'


NEW['upsc-msme-assistant-director-2024.html'] = dict(   # Anil, 24 Dec 2026 (UPSC MSME Assistant Director added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='upsc-msme-assistant-director', board='UPSC', site='upsc.gov.in', crumb='MSME AD Grade-II 2024', faq_asof='24 December 2026',
    title='UPSC MSME Assistant Director – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Recruitment Test (General Ability Test) for Assistant Director Grade-II (IEDS) in the Ministry of MSME (Food, Chemical, Hosiery, Leather & Footwear and Metal Finishing): the 20 October 2024 paper, UPSC's answer key and the test pattern.",
    h1='UPSC MSME Assistant Director: paper and key',
    lede='UPSC held the Recruitment Test (General Ability Test) for Assistant Director Grade-II (IEDS) in the Ministry of MSME (Food, Chemical, Hosiery, Leather & Footwear and Metal Finishing) on 20 October 2024 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['General Ability Test (GAT-AD): 120 multiple-choice questions for 300 marks in 2 hours.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped no question."])],
    faqs=[('Where is the UPSC MSME Assistant Director question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['upsc-msme-assistant-director-2024.html'] = '24 December 2026'


NEW['upsc-chemist-recruitment-2023.html'] = dict(   # Anil, 24 Dec 2026 (UPSC Assistant Chemist added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='upsc-chemist-recruitment', board='UPSC', site='upsc.gov.in', crumb='Combined Chemistry RT 2023', faq_asof='24 December 2026',
    title='UPSC Assistant Chemist – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Combined Recruitment Test (Chemistry and Chemical Engineering) for Assistant Chemist (GSI, IBM, CGWB), Chemist (IBM) and Scientist B (Chemistry): the 1 April 2023 paper, UPSC's answer key and the test pattern.",
    h1='UPSC Assistant Chemist: paper and key',
    lede='UPSC held the Combined Recruitment Test (Chemistry and Chemical Engineering) for Assistant Chemist (GSI, IBM, CGWB), Chemist (IBM) and Scientist B (Chemistry) on 1 April 2023 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['Chemistry and Chemical Engineering: 120 multiple-choice questions for 300 marks in 2 hours.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped no question."])],
    faqs=[('Where is the UPSC Assistant Chemist question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['upsc-chemist-recruitment-2023.html'] = '24 December 2026'


NEW['upsc-geology-recruitment-2023.html'] = dict(   # Anil, 24 Dec 2026 (UPSC Assistant Hydrogeologist & Geologist added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='upsc-geology-recruitment', board='UPSC', site='upsc.gov.in', crumb='Combined Geology RT 2023', faq_asof='24 December 2026',
    title='UPSC Assistant Hydrogeologist & Geologist – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Combined Recruitment Test (Geology) for 70 posts of Assistant Hydrogeologist (CGWB), Assistant Geologist (GSI), Junior and Assistant Mining Geologist (IBM) and Scientist B (Geology): the 2023 paper, UPSC's answer key and the test pattern.",
    h1='UPSC Assistant Hydrogeologist & Geologist: paper and key',
    lede='UPSC held the Combined Recruitment Test (Geology) for 70 posts of Assistant Hydrogeologist (CGWB), Assistant Geologist (GSI), Junior and Assistant Mining Geologist (IBM) and Scientist B (Geology) on 2023 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['Geology: 120 multiple-choice questions for 300 marks in 2 hours.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped no question."])],
    faqs=[('Where is the UPSC Assistant Hydrogeologist & Geologist question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['upsc-geology-recruitment-2023.html'] = '24 December 2026'


NEW['upsc-adco-investigator-2023.html'] = dict(   # Anil, 24 Dec 2026 (UPSC ADCO (Technical) & Investigator Grade-I added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='upsc-adco-investigator', board='UPSC', site='upsc.gov.in', crumb='ADCO & Investigator 2023', faq_asof='24 December 2026',
    title='UPSC ADCO (Technical) & Investigator Grade-I – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Combined Recruitment Test (General Ability Test) for Assistant Director of Census Operations (Technical), RGI, and Investigator Grade-I, Ministry of Labour and Employment: the 4 November 2023 paper, UPSC's answer key and the test pattern.",
    h1='UPSC ADCO (Technical) & Investigator Grade-I: paper and key',
    lede='UPSC held the Combined Recruitment Test (General Ability Test) for Assistant Director of Census Operations (Technical), RGI, and Investigator Grade-I, Ministry of Labour and Employment on 4 November 2023 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['General Ability Test: 120 multiple-choice questions for 300 marks in 2 hours.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped 1 question (Q90 of Series A)."])],
    faqs=[('Where is the UPSC ADCO (Technical) & Investigator Grade-I question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['upsc-adco-investigator-2023.html'] = '24 December 2026'


NEW['dgca-air-safety-officer-2023.html'] = dict(   # Anil, 24 Dec 2026 (UPSC DGCA Air Safety Officer added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='dgca-air-safety-officer', board='UPSC', site='upsc.gov.in', crumb='DGCA Air Safety Officer 2023', faq_asof='24 December 2026',
    title='UPSC DGCA Air Safety Officer – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Recruitment Test (Aeronautical Engineering) for 44 posts of Air Safety Officer in the Directorate General of Civil Aviation (DGCA): the 17 December 2023 paper, UPSC's answer key and the test pattern.",
    h1='UPSC DGCA Air Safety Officer: paper and key',
    lede='UPSC held the Recruitment Test (Aeronautical Engineering) for 44 posts of Air Safety Officer in the Directorate General of Civil Aviation (DGCA) on 17 December 2023 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['Aeronautical Engineering: 120 multiple-choice questions for 300 marks in 2 hours.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped no question."])],
    faqs=[('Where is the UPSC DGCA Air Safety Officer question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['dgca-air-safety-officer-2023.html'] = '24 December 2026'


NEW['esic-junior-engineer-2023.html'] = dict(   # Anil, 24 Dec 2026 (UPSC ESIC Junior Engineer added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='esic-junior-engineer', board='UPSC', site='upsc.gov.in', crumb='ESIC JE Civil 2023', faq_asof='24 December 2026',
    title='UPSC ESIC Junior Engineer – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Recruitment Test for Junior Engineer (Civil: 58 posts; Electrical: 20 posts) in ESIC: the 8 October 2023 paper, UPSC's answer key and the test pattern.",
    h1='UPSC ESIC Junior Engineer: paper and key',
    lede='UPSC held the Recruitment Test for Junior Engineer (Civil: 58 posts; Electrical: 20 posts) in ESIC on 8 October 2023 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['Civil or Electrical Engineering paper: 120 multiple-choice questions for 300 marks in 2 hours.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's keys dropped no question."])],
    faqs=[('Where is the UPSC ESIC Junior Engineer question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['esic-junior-engineer-2023.html'] = '24 December 2026'


NEW['upsc-ayurveda-medical-officer-2024.html'] = dict(   # Anil, 24 Dec 2026 (UPSC Medical Officer (Ayurveda) added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='upsc-ayurveda-medical-officer', board='UPSC', site='upsc.gov.in', crumb='Ayurveda MO (MCD) 2024', faq_asof='24 December 2026',
    title='UPSC Medical Officer (Ayurveda) – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Recruitment Test for 40 posts of Medical Officer (Ayurveda) in the Municipal Corporation of Delhi (MCD): the 22 December 2024 paper, UPSC's answer key and the test pattern.",
    h1='UPSC Medical Officer (Ayurveda): paper and key',
    lede='UPSC held the Recruitment Test for 40 posts of Medical Officer (Ayurveda) in the Municipal Corporation of Delhi (MCD) on 22 December 2024 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['Ayurveda: 150 multiple-choice questions for 300 marks in 2 hours, in Hindi and English.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped no question."])],
    faqs=[('Where is the UPSC Medical Officer (Ayurveda) question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['upsc-ayurveda-medical-officer-2024.html'] = '24 December 2026'


NEW['upsc-data-processing-assistant-2022.html'] = dict(   # Anil, 24 Dec 2026 (UPSC Data Processing Assistant added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='upsc-data-processing-assistant', board='UPSC', site='upsc.gov.in', crumb='Data Processing Assistant 2022', faq_asof='24 December 2026',
    title='UPSC Data Processing Assistant – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Combined Recruitment Test (Computer Science and Engineering) for 116 posts of Data Processing Assistant in the Government of NCT of Delhi and 2 in NCRB: the 30 January 2022 paper, UPSC's answer key and the test pattern.",
    h1='UPSC Data Processing Assistant: paper and key',
    lede='UPSC held the Combined Recruitment Test (Computer Science and Engineering) for 116 posts of Data Processing Assistant in the Government of NCT of Delhi and 2 in NCRB on 30 January 2022 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['Computer Science and Engineering: 120 multiple-choice questions for 300 marks in 2 hours.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped 1 question (Q98 of Series A)."])],
    faqs=[('Where is the UPSC Data Processing Assistant question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['upsc-data-processing-assistant-2022.html'] = '24 December 2026'


NEW['esic-nursing-officer-2024.html'] = dict(   # Anil, 24 Dec 2026 (UPSC ESIC Nursing Officer added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='esic-nursing-officer', board='UPSC', site='upsc.gov.in', crumb='ESIC Nursing Officer 2024', faq_asof='24 December 2026',
    title='UPSC ESIC Nursing Officer – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Recruitment Test for 1930 vacancies of Nursing Officer in the Employees’ State Insurance Corporation (ESIC), Ministry of Labour and Employment: the 7 July 2024 paper, UPSC's answer key and the test pattern.",
    h1='UPSC ESIC Nursing Officer: paper and key',
    lede='UPSC held the Recruitment Test for 1930 vacancies of Nursing Officer in the Employees’ State Insurance Corporation (ESIC), Ministry of Labour and Employment on 7 July 2024 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['Nursing paper: 150 multiple-choice questions for 300 marks in 2 hours.', "One-third of a question's marks is deducted for each wrong answer.", "UPSC's key dropped 3 questions (Q10, Q82 and Q139 of Series A)."])],
    faqs=[('Where is the UPSC ESIC Nursing Officer question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['esic-nursing-officer-2024.html'] = '24 December 2026'


NEW['dgca-ado-2025.html'] = dict(   # Anil, 24 Dec 2026 (UPSC DGCA Assistant Director of Operations added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='dgca-ado', board='UPSC', site='upsc.gov.in', crumb='DGCA ADO 2025', faq_asof='24 December 2026',
    title='UPSC DGCA Assistant Director of Operations – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Recruitment Test for 51 posts of Assistant Director of Operations in the Directorate General of Civil Aviation (DGCA): the 23 March 2025 paper, UPSC's answer key and the test pattern.",
    h1='UPSC DGCA Assistant Director of Operations: paper and key',
    lede='UPSC held the Recruitment Test for 51 posts of Assistant Director of Operations in the Directorate General of Civil Aviation (DGCA) on 23 March 2025 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['General Aptitude Test: 120 multiple-choice questions for 300 marks in 2 hours.', 'Mostly aviation: aerodynamics, aircraft, air navigation and air traffic control, meteorology and regulations.', "One-third of a question's marks is deducted for each wrong answer; UPSC's key dropped no question."])],
    faqs=[('Where is the UPSC DGCA Assistant Director of Operations question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['dgca-ado-2025.html'] = '24 December 2026'


NEW['ib-dcio-tech-2025.html'] = dict(   # Anil, 24 Dec 2026 (UPSC IB DCIO (Technical) added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='ib-dcio-tech', board='UPSC', site='upsc.gov.in', crumb='IB DCIO Tech 2025', faq_asof='24 December 2026',
    title='UPSC IB DCIO (Technical) – Paper, Pattern & Answer Key | Learn with Anil',
    desc="UPSC Recruitment Test for 13 posts of Deputy Central Intelligence Officer (Technical) in the Intelligence Bureau, MHA: the 5 October 2025 paper, UPSC's answer key and the test pattern.",
    h1='UPSC IB DCIO (Technical): paper and key',
    lede='UPSC held the Recruitment Test for 13 posts of Deputy Central Intelligence Officer (Technical) in the Intelligence Bureau, MHA on 5 October 2025 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[('Test pattern', 'list', ['General Aptitude Test (GAT-DCIO): 100 multiple-choice questions for 300 marks in 2 hours.', 'Mostly computer science, networks, communication and electronics, with some reasoning and aptitude.', "One-third of a question's marks is deducted for each wrong answer; UPSC's key dropped no question."])],
    faqs=[('Where is the UPSC IB DCIO (Technical) question paper?', "In UPSC's archived question papers for recruitment tests on upsc.gov.in."),
          ('Where can I practise it?', "On Learn with Anil: the paper's questions with UPSC's official answers and an explanation for each.")])
ASOF_PAGE['ib-dcio-tech-2025.html'] = '24 December 2026'


NEW['upsc-drugs-inspector-2025.html'] = dict(   # Anil, 24 Dec 2026 (UPSC Drugs Inspector added); facts from UPSC's archived paper and key on upsc.gov.in
    exam='upsc-drugs-inspector', board='UPSC', site='upsc.gov.in', crumb='Drugs Inspector (MD) 2025', faq_asof='24 December 2026',
    title='UPSC Drugs Inspector (Medical Devices) 2025 – Paper, Pattern & Answer Key | Learn with Anil',
    desc='UPSC Recruitment Test for 20 posts of Drugs Inspector (Medical Devices), CDSCO: the 2 November 2025 paper, UPSC\'s answer key and the test pattern.',
    h1='UPSC Drugs Inspector (Medical Devices) 2025: paper and key',
    lede='UPSC held the Recruitment Test for 20 posts of Drugs Inspector (Medical Devices) on 2 November 2025 and has published the question paper and answer key in its archives.',
    pdf='https://www.upsc.gov.in/recruitment-tests/answer-keys/archives/', pdfname='UPSC archived answer keys for recruitment tests, upsc.gov.in',
    sections=[
      ('Test pattern', 'list', [
        'General Aptitude Test: 120 multiple-choice questions for 300 marks in 2 hours.',
        'One-third of a question\'s marks is deducted for each wrong answer.',
        'UPSC\'s key dropped no question.']),
    ],
    faqs=[
      ('Where is the UPSC Drugs Inspector (Medical Devices) question paper?', 'In UPSC\'s archived question papers for recruitment tests on upsc.gov.in.'),
      ('Where can I practise it?', 'On Learn with Anil: the paper\'s questions with UPSC\'s official answers and an explanation for each.'),
    ])
ASOF_PAGE['upsc-drugs-inspector-2025.html'] = '24 December 2026'


NEW['clat-2026.html'] = dict(   # Anil, 24 Dec 2026 (CLAT added); facts from the Consortium's notices on consortiumofnlus.ac.in
    exam='clat', board='Consortium of NLUs', site='consortiumofnlus.ac.in', crumb='CLAT 2026', faq_asof='24 December 2026',
    title='CLAT 2026 – UG Paper, Pattern & Final Answer Key | Learn with Anil',
    desc='CLAT 2026 UG: the 7 December 2025 paper, the Consortium\'s final answer key, the exam pattern and the Allahabad High Court order on one question.',
    h1='CLAT 2026: UG paper and final key',
    lede='The Consortium of National Law Universities held CLAT 2026 on 7 December 2025 and kept its provisional UG answer key as final on 16 December 2025.',
    pdf='https://consortiumofnlus.ac.in/', pdfname='Consortium of NLUs official website, consortiumofnlus.ac.in',
    sections=[
      ('Exam pattern (UG)', 'list', [
        '120 multiple-choice questions for 120 marks in 2 hours.',
        'Sections: English Language, Current Affairs including General Knowledge, Legal Reasoning, Logical Reasoning, Quantitative Techniques.',
        '1 mark for a right answer, minus 0.25 for a wrong one.']),
      ('Answer key', 'list', [
        'Final key (16 December 2025): no change to the UG provisional key; one question was withdrawn, so UG is evaluated out of 119 marks.',
        'On 3 February 2026 the Allahabad High Court directed that two options be accepted for Q9 of Booklet C (and its equivalents); the Consortium said it would appeal.']),
    ],
    faqs=[
      ('Where is the CLAT 2026 question paper?', 'On consortiumofnlus.ac.in, with the provisional answer key notification of 10 December 2025.'),
      ('Where can I practise CLAT 2026 questions?', 'On Learn with Anil: CLAT 2026 UG questions with the Consortium\'s answers and an explanation for each.'),
    ])
ASOF_PAGE['clat-2026.html'] = '24 December 2026'


NEW['jee-main-2026.html'] = dict(   # Anil, 24 Dec 2026 (JEE Main added); facts from NTA's papers and final key on jeemain.nta.nic.in
    exam='jee-main', board='NTA', site='jeemain.nta.nic.in', crumb='JEE Main 2026', faq_asof='24 December 2026',
    title='JEE Main 2026 – Session 2 Papers, Pattern & Final Answer Key | Learn with Anil',
    desc='JEE (Main) 2026 Session 2 B.E./B.Tech: shift-wise question papers (exam held 2 to 8 April 2026), NTA\'s final answer key and the exam pattern, '
         'with the papers to practise.',
    h1='JEE Main 2026: Session 2 papers and final key',
    lede='NTA published the JEE (Main) 2026 Session 2 B.E./B.Tech question papers shift by shift and the final answer key on which the result was compiled.',
    pdf='https://jeemain.nta.nic.in/', pdfname='JEE (Main) official website, jeemain.nta.nic.in',
    sections=[
      ('Exam pattern (B.E./B.Tech)', 'list', [
        '75 questions for 300 marks in 3 hours, on a computer.',
        '25 questions each in Mathematics, Physics and Chemistry: 20 multiple-choice and 5 numerical-value.',
        '4 marks for a correct answer, minus 1 for a wrong one.']),
    ],
    faqs=[
      ('Where are the JEE Main 2026 question papers?', 'On jeemain.nta.nic.in, which lists the Session 2 B.Tech papers shift by shift.'),
      ('Where can I practise JEE Main 2026 papers?', 'On Learn with Anil: Session 2 shift papers with NTA\'s final answers and a worked solution for every question.'),
    ])
ASOF_PAGE['jee-main-2026.html'] = '24 December 2026'


NEW['wbjee-2026.html'] = dict(   # Anil, 24 Dec 2026 (WBJEE added); facts from WBJEEB's papers and final key
    exam='wbjee', board='WBJEEB', site='wbjeeb.nic.in', crumb='WBJEE 2026', faq_asof='24 December 2026',
    title='WBJEE 2026 – Exam Date, Pattern, Question Papers & Final Answer Key | Learn with Anil',
    desc='WBJEE 2026: held on 24 May 2026 (Mathematics 11 am to 1 pm, Physics & Chemistry 2 pm to 4 pm), final answer key of 17 June 2026, the exam '
         'pattern and the papers to practise.',
    h1='WBJEE 2026: exam, pattern and final key',
    lede='WBJEEB held WBJEE 2026 on 24 May 2026 and published the final answer keys on 17 June 2026; the question booklets are on wbjeeb.nic.in.',
    pdf='https://wbjeeb.nic.in/old-question-paper-wbjee/', pdfname='WBJEE old question papers, wbjeeb.nic.in',
    sections=[
      ('WBJEE 2026 at a glance', 'table', [
        ('Exam date', '24 May 2026'),
        ('Paper I Mathematics', '11:00 am to 1:00 pm'),
        ('Paper II Physics & Chemistry', '2:00 pm to 4:00 pm'),
        ('Final answer key', '17 June 2026'),
      ]),
      ('Exam pattern', 'list', [
        'Mathematics: 75 questions, 100 marks.',
        'Physics & Chemistry: 40 + 40 questions, 50 + 50 marks.',
        'Three categories; categories 1 and 2 have negative marking.']),
    ],
    faqs=[
      ('When was WBJEE 2026 held?', 'On 24 May 2026: Mathematics from 11 am to 1 pm and Physics & Chemistry from 2 pm to 4 pm.'),
      ('Where can I practise WBJEE 2026 papers?', 'On Learn with Anil: both papers with the final answers, worked solutions and timed mock tests.'),
    ])
ASOF_PAGE['wbjee-2026.html'] = '24 December 2026'


NEW['gate-2026.html'] = dict(   # Anil, 24 Dec 2026 (GATE added); facts from gate2026.iitg.ac.in
    exam='gate', board='IIT Guwahati', site='gate2026.iitg.ac.in', crumb='GATE 2026', faq_asof='24 December 2026',
    title='GATE 2026 – Exam Dates, Paper Schedule, Question Papers & Answer Keys | Learn with Anil',
    desc='GATE 2026 (IIT Guwahati): held on 7, 8, 14 and 15 February 2026, the paper-wise schedule, the exam pattern, and the official question papers '
         'and answer keys to practise.',
    h1='GATE 2026: schedule, pattern and answer keys',
    lede='IIT Guwahati held GATE 2026 on 7, 8, 14 and 15 February 2026 and published every paper with its answer key on gate2026.iitg.ac.in.',
    pdf='https://gate2026.iitg.ac.in/QPs-answer-keys.html', pdfname='GATE 2026 question papers and answer keys, gate2026.iitg.ac.in',
    sections=[
      ('Main papers: when they were held', 'table', [
        ('CS-1 / CS-2', '8 February 2026, forenoon / afternoon'),
        ('CE-1, EE', '14 February 2026, forenoon'),
        ('CE-2, ME', '14 February 2026, afternoon'),
        ('EC', '15 February 2026, forenoon'),
        ('DA', '15 February 2026, afternoon'),
      ]),
      ('Exam pattern', 'list', [
        '65 questions for 100 marks in 3 hours.',
        'General Aptitude: 10 questions, 15 marks; subject: 55 questions, 85 marks.',
        'MCQ, MSQ and NAT questions; only wrong MCQ answers carry negative marks.']),
    ],
    faqs=[
      ('When was GATE 2026 held?', 'On 7, 8, 14 and 15 February 2026, in forenoon and afternoon sessions.'),
      ('Is there negative marking in GATE?', 'Only for MCQs: one-third of the marks for a wrong answer. MSQ and NAT questions have no negative marking.'),
      ('Where can I practise GATE 2026 papers?', 'On Learn with Anil: GATE 2026 papers with the official answers and a worked solution for every question.'),
    ])
ASOF_PAGE['gate-2026.html'] = '24 December 2026'


NEW['jee-advanced-2026.html'] = dict(   # Anil, 24 Dec 2026 (JEE Advanced added); facts from jeeadv.ac.in announcements
    exam='jee-advanced', board='IIT', site='jeeadv.ac.in', crumb='JEE Advanced 2026', faq_asof='24 December 2026',
    title='JEE Advanced 2026 – Exam Date, Papers & Final Answer Keys | Learn with Anil',
    desc='JEE (Advanced) 2026: held on 17 May 2026 (Paper 1 and Paper 2, organised by IIT Roorkee), question papers, provisional and final answer '
         'keys, and the papers to practise with solutions.',
    h1='JEE Advanced 2026: exam date, papers and final keys',
    lede='IIT Roorkee held JEE (Advanced) 2026 on 17 May 2026 and released the question papers the same evening; the final answer keys came with the '
         'result on 1 June 2026.',
    pdf='https://jeeadv.ac.in/archive.html', pdfname='JEE (Advanced) past question papers, jeeadv.ac.in',
    sections=[
      ('JEE Advanced 2026 at a glance', 'table', [
        ('Exam date', '17 May 2026'),
        ('Paper 1', '9:00 am to 12:00 noon'),
        ('Paper 2', '2:30 pm to 5:30 pm'),
        ('Provisional answer keys', '25 May 2026'),
        ('Final answer keys and result', '1 June 2026'),
      ]),
    ],
    faqs=[
      ('When was JEE Advanced 2026 held?', 'On 17 May 2026: Paper 1 from 9 am to 12 noon and Paper 2 from 2:30 pm to 5:30 pm.'),
      ('Where are the JEE Advanced 2026 question papers?', 'On jeeadv.ac.in, in the archive of past question papers (English and Hindi).'),
      ('Where can I practise JEE Advanced 2026 with solutions?', 'On Learn with Anil: both papers with the official answers and a worked solution for every question.'),
    ])
ASOF_PAGE['jee-advanced-2026.html'] = '24 December 2026'


NEW['htet-2024.html'] = dict(   # Anil, 24 Dec 2026 (HTET added); facts from BSEH's HTET 2024 pages on bseh.org.in
    exam='htet', board='BSEH', site='bseh.org.in', crumb='HTET 2024', faq_asof='24 December 2026',
    title='HTET 2024 – Exam, Pattern, Question Papers & Final Answer Keys | Learn with Anil',
    desc='HTET 2024 (BSEH): held on 30 and 31 July 2025 at Level 1, 2 and 3; the exam pattern, BSEH\'s final answer keys and the papers to practise.',
    h1='HTET 2024: exam, pattern and final keys',
    lede='BSEH published the HTET 2024 Set-A question booklets and the final answer keys on bseh.org.in.',
    pdf='https://bseh.org.in/answerkeyhtet24new', pdfname='HTET 2024 final answer keys, bseh.org.in',
    sections=[
      ('HTET 2024 at a glance', 'table', [
        ('Exam dates', '30 and 31 July 2025'),
        ('Levels', 'Level 1 (PRT), Level 2 (TGT) and Level 3 (PGT)'),
      ]),
      ('Exam pattern', 'list', [
        '150 questions per level in 2 hours 30 minutes.',
        'One mark per question, no negative marking.',
        'Printed in Hindi and English.']),
    ],
    faqs=[
      ('Is there negative marking in HTET?', 'No. Each question carries one mark and there is no negative marking.'),
      ('Where are the HTET 2024 answer keys?', 'On bseh.org.in, under HTET 2024 Answer Keys: final keys for Level 1, Level 2 (each subject) and Level 3, sets A to D.'),
      ('Where can I practise HTET 2024 papers?', 'On Learn with Anil: Level 1 and Level 2 papers in Hindi and English with the final answers, explanations and timed mock tests.'),
    ])
ASOF_PAGE['htet-2024.html'] = '24 December 2026'


NEW['keam-2026.html'] = dict(   # Anil, 24 Dec 2026 (KEAM added); facts from CEE Kerala's KEAM 2026 answer-key page
    exam='keam', board='CEE Kerala', site='cee.kerala.gov.in', crumb='KEAM 2026', faq_asof='24 December 2026',
    title='KEAM 2026 – Exam Dates, Pattern & Final Answer Keys | Learn with Anil',
    desc='KEAM 2026 (CEE Kerala): Engineering papers on 17 to 22 April 2026, B.Pharm sessions on 18 to 20 April, the exam pattern and the final '
         'answer keys, with the papers to practise.',
    h1='KEAM 2026: sessions, pattern and final keys',
    lede='CEE Kerala published the final answer key of every KEAM 2026 session on cee.kerala.gov.in, with each question and its correct option.',
    pdf='https://cee.kerala.gov.in/keam2026/anskey', pdfname='KEAM 2026 final answer keys, cee.kerala.gov.in',
    sections=[
      ('KEAM 2026 sessions', 'table', [
        ('Engineering', '17, 18, 19, 20, 21 and 22 April 2026'),
        ('B.Pharm', '18, 19 and 20 April 2026 (forenoon)'),
      ]),
      ('Exam pattern (Engineering)', 'list', [
        '150 multiple-choice questions on a computer, five options each.',
        'Mathematics 75, Physics 45 and Chemistry 30.']),
    ],
    faqs=[
      ('Where are the KEAM 2026 answer keys?', 'On cee.kerala.gov.in, KEAM 2026 > Answer Key: one final key per session, printing each question with its correct option.'),
      ('How many questions are in KEAM Engineering?', '150: Mathematics 75, Physics 45 and Chemistry 30, each with five options.'),
      ('Where can I practise KEAM 2026 papers?', 'On Learn with Anil: all six Engineering papers with the final answers, worked solutions and timed mock tests.'),
    ])
ASOF_PAGE['keam-2026.html'] = '24 December 2026'


NEW['ap-high-court-notification-2026.html'] = dict(   # Anil, 22 Dec 2026 (new exam AP High Court); facts from the High Court's Notification No.01/2026/Estt., dated 20.03.2026, and its notices of 19 May, 28 May and 19 Dec 2026 on aphc.gov.in, read on 22 Dec 2026
    exam='ap-high-court', board='High Court of A.P.', site='aphc.gov.in', crumb='AP High Court Notification 2026', faq_asof='22 December 2026',
    title='AP High Court Notification 2026: 300 Posts (Assistant, Examiner, Typist, Copyist, DEO, Section Officer), Exam Pattern, Final Key & Papers | Learn with Anil',
    desc='High Court of Andhra Pradesh Notification No.01/2026/Estt. (20 March 2026): 300 posts including Assistant 78, Data Entry Operator 50, Typist 44, '
         'Copyist 34, Computer Operator 31, Examiner 27 and Office Subordinate 20. CBT held 23–25 May 2026; final key published 19 December 2026. Pattern, '
         'qualifying marks, age, fee and the official papers with answers.',
    h1='AP High Court notification 2026: 300 posts, CBT held 23–25 May, final key out',
    lede='The High Court of Andhra Pradesh, Amaravati, invited online applications for 300 posts in the High Court service (Notification No.01/2026/Estt., '
         'dated 20 March 2026; applications 30 March to 19 April 2026). The computer-based tests were held from 23 to 25 May 2026, and the Master Question '
         'Papers with the final key were published on aphc.gov.in on 19 December 2026, along with the selection and skill-test lists. Below: posts, eligibility, '
         'exam pattern, qualifying marks and the official papers with answers.',
    pdf='https://aphc.gov.in/docs/notification_1774248554_0.pdf', pdfname='High Court of A.P. Notification No.01/2026/Estt., dated 20.03.2026 (aphc.gov.in)',
    sections=[
      ('Key dates', 'table', [
        ('Notification', 'No.01/2026/Estt., dated 20 March 2026 (posted on aphc.gov.in on 23 March 2026)'),
        ('Online applications', '30 March to 19 April 2026, 11:59 pm, on aphc.gov.in'),
        ('Hall tickets', 'From 19 May 2026'),
        ('Computer-based test', '23, 24 and 25 May 2026, in shifts'),
        ('Preliminary key and response sheets', '28 May 2026 (objections till 3 June 2026)'),
        ('Final key, master question papers and selection / skill-test lists', '19 December 2026'),
      ]),
      ('Vacancies (300)', 'table+', (['Post', 'Vacancies', 'Pay scale (Rs.)'], [
        ('Section Officer', '5', '57,100 – 1,47,760'), ('Senior System Officer', '1', '44,570 – 1,27,480'), ('Computer Operator', '31', '40,970 – 1,24,380'),
        ('Assistant Librarian', '1', '40,970 – 1,24,380'), ('Librarian Grade-II', '1', '35,570 – 1,09,910'), ('U.D. Stenographer', '7', '34,580 – 1,27,480'),
        ('Assistant', '78', '25,220 – 80,910'), ('Examiner', '27', '25,220 – 80,910'), ('Typist', '44', '25,220 – 80,910'), ('Copyist', '34', '25,220 – 80,910'),
        ('Data Entry Operator', '50', '25,220 – 80,910'), ('Stenographer', '1', '25,220 – 80,910'), ('Office Subordinate', '20', '20,000 – 61,960'),
        ('Total', '300', '')])),
      ('Exam pattern', 'list', [
        'A computer-based test of 80 questions, 1 mark each, in 90 minutes, in English and Telugu (English prevails in case of doubt).',
        'Section Officer: General Knowledge 20, Mental Ability 10 and Law (Civil & Criminal) 50, at degree standard.',
        'Senior System Officer, Computer Operator, Assistant Librarian, Librarian Grade-II, U.D. Stenographer, Assistant, Examiner, Typist, Copyist, Data Entry '
        'Operator and Stenographer: one common test of General Knowledge 40 and Mental Ability 40, at degree standard.',
        'Office Subordinate: General Knowledge 50 and Mental Ability 30, at 10th-class standard.',
        'Minimum qualifying marks: 40% for OC and EWS, 35% for BC, 30% for SC, ST and PwBD. Scores of different shifts are normalised.',
        'Section Officer, Assistant Librarian, Librarian Gr-II, Assistant, Examiner and Office Subordinate are selected on the CBT marks. For Senior System Officer, '
        'Computer Operator, the stenographer posts, Typist, Copyist and Data Entry Operator the CBT only shortlists; selection is on a separate skill test.']),
      ('Who could apply', 'list', [
        'Assistant and Examiner: a degree in Arts, Science, Commerce or Law. Typist and Copyist: a degree and the Government Technical Examination in English '
        'typewriting, Higher Grade (45 w.p.m.). Data Entry Operator: a degree with Computer Science as a main subject and English typewriting Higher Grade.',
        'Section Officer: a degree in Law (3 or 5 years). Office Subordinate: a pass in 7th class; candidates with qualifications above Intermediate were not considered.',
        'Age: 18 to 42 years on 1 January 2026 (G.O.Ms.No.109 of 8 October 2025), with 5 years more for SC, ST, BC and EWS and 10 years for persons with disabilities.',
        'Fee: Rs. 800 for OC, EWS and BC; Rs. 400 for SC, ST and PH candidates (concession for SC/ST of Andhra Pradesh only), separately for each post.']),
    ],
    faqs=[
      ('Is the AP High Court final answer key 2026 out?', 'Yes. On 19 December 2026 the High Court published the Master Question Papers with the final key for all shifts of the 23–25 May 2026 CBT, after deciding the objections. Learn with Anil has all 9 papers with that key and an explanation for each question.'),
      ('How many posts are in the AP High Court notification 2026?', '300: Assistant 78, Data Entry Operator 50, Typist 44, Copyist 34, Computer Operator 31, Examiner 27, Office Subordinate 20, U.D. Stenographer 7, Section Officer 5, and one each of Senior System Officer, Assistant Librarian, Librarian Grade-II and Stenographer.'),
      ('What is the AP High Court exam pattern?', '80 questions of 1 mark in 90 minutes, in English and Telugu. The common test for most posts has 40 General Knowledge and 40 Mental Ability questions; the Section Officer paper has 50 Law questions, and the Office Subordinate paper 50 GK and 30 Mental Ability at 10th-class level.'),
      ('What are the qualifying marks in the AP High Court CBT?', '40% for OC and EWS, 35% for BC and 30% for SC, ST and PwBD candidates.'),
      ('Is there a skill test for Typist, Copyist and Data Entry Operator?', 'Yes. For Typist, Copyist, Data Entry Operator, the stenographer posts, Computer Operator and Senior System Officer the CBT only shortlists candidates; the final selection is on the skill test. The provisional list for the skill test came out on 19 December 2026.'),
      ('Is the AP High Court notification the same as the district court recruitment?', 'No. This notification is for posts in the High Court itself at Amaravati. The district judiciary (district courts) recruits Junior Assistant, Typist, Copyist, Field Assistant, Examiner, Office Subordinate and other posts through separate notifications; its CBT has a similar GK and Mental Ability pattern.'),
    ])
ASOF_PAGE['ap-high-court-notification-2026.html'] = '22 December 2026'

NEW['meghalaya-psc-notification-2026.html'] = dict(   # Anil, 16 Nov 2026 ("Meghalaya PSC ... do it"); facts from MPSC Advt. No. 01/2026-2027 of 12 Nov 2026 (mpsc.meghalaya.gov.in), read on 16 Nov 2026
    exam='meghalaya-psc', board='Meghalaya PSC', site='mpsc.meghalaya.gov.in', crumb='Meghalaya PSC Notification 2026', faq_asof='16 November 2026',
    title='Meghalaya PSC Notification 2026 (Advt. 01/2026-27): 20 Posts, Apply by 12 December, Age, Fee, Screening Test & Previous Papers | Learn with Anil',
    desc='Meghalaya PSC Advt. No. 01/2026-2027: 20 posts — Assistant Engineer (Mechanical), Assistant Research Officer (Finance), Junior Athletic and Archery '
         'Coaches, Journalist. Apply online by 5 pm on 12 December 2026. Age, fee, screening test pattern and Meghalaya PSC previous papers with answers.',
    h1='Meghalaya PSC notification 2026: 20 posts, apply by 12 December',
    lede='The Meghalaya Public Service Commission (MPSC) has advertised 20 posts in five departments (Advt. No. 01/2026-2027, 12 November 2026). Online '
         'applications are open till 5 pm on 12 December 2026. Selection is by an MCQ screening test and a personal interview. Below: the posts, '
         'eligibility, fee, the screening test for each post and the Meghalaya PSC previous papers to practise.',
    pdf='https://mpsc.meghalaya.gov.in/advertisements.html', pdfname='MPSC Advt. No. 01/2026-2027, mpsc.meghalaya.gov.in > Advertisements',
    sections=[
      ('Key dates', 'table', [
        ('Advertisement', 'Advt. No. 01/2026-2027, dated 12 November 2026'),
        ('Last date to apply online', '12 December 2026, 5 pm'),
        ('Screening test and interview', 'Dates to be notified by MPSC; exam centres at Shillong, Tura, Jowai, Williamnagar and Nongstoin'),
      ]),
      ('Posts (20)', 'table+', (['Post', 'Department', 'Posts', 'Pay'], [
        ('Assistant Engineer (Mechanical), Group A', 'PWD (R&B)', '4', 'Level 15'),
        ('Assistant Research Officer', 'Finance (Economic Affairs)', '5', 'Level 15'),
        ('Junior Athletic Coach', 'Sports & Youth Affairs', '2', 'Level 11'),
        ('Junior Archery Coach', 'Sports & Youth Affairs', '1', 'Level 11'),
        ('Journalist', 'Information & Public Relations', '8', 'Level 8'),
      ])),
      ('Screening test (MCQ)', 'table+', (['Post', 'Parts', 'Marks'], [
        ('AE (Mechanical)', 'General English 50 · GK & Current Affairs 60 · Aptitude & Reasoning 20 · Mechanical Engineering (degree level) 170', '300'),
        ('Assistant Research Officer', 'General English 50 · GK & Current Affairs 50 · Basic Computer, Aptitude & Reasoning 30 · Economics/Statistics/Maths/Commerce 170', '300'),
        ('Junior Athletic / Archery Coach', 'General English 50 · GK & Current Affairs 100 · Reasoning 50 (Class XII level)', '200'),
        ('Journalist', 'General English 50 · GK & Current Affairs 50 · Basic Computer, Aptitude & Reasoning 30 · Mass Communication/Journalism 170', '300'),
      ])),
      ('', 'note', 'Candidates who pass the screening test are called for a personal interview with their original documents.'),
      ('Who can apply', 'list', [
        'Qualification as listed for each post (for example, B.E. Mechanical for AE; a master\'s in Economics/Statistics/Commerce/Mathematics for ARO; a '
        'degree with a diploma or degree in mass communication/journalism for Journalist; sports-coaching qualifications for the coaches).',
        'Age on 1 January 2026: 21 to 32 years for AE (Mechanical); 18 to 32 for the other posts; 5 more years for SC/ST candidates with a Meghalaya '
        'certificate.',
        'Fee: Rs. 460 (AE, ARO), Rs. 350 (coaches), Rs. 320 (Journalist); half for SC/ST permanent residents of Meghalaya; persons with disabilities exempt.']),
    ],
    faqs=[
      ('What is the last date to apply for Meghalaya PSC Advt. 01/2026-2027?', '12 December 2026, 5 pm, online on the MPSC website.'),
      ('How many posts are in Meghalaya PSC Advt. 01/2026-2027?', '20: Assistant Engineer (Mechanical) 4, Assistant Research Officer 5, Junior Athletic Coach 2, Junior Archery Coach 1 and Journalist 8.'),
      ('What is the Meghalaya PSC screening test pattern?', 'MCQ papers with General English, General Knowledge & Current Affairs and Aptitude/Reasoning (plus a subject part for AE, ARO and Journalist), followed by a personal interview.'),
      ('What is the age limit?', 'On 1 January 2026, 21–32 years for AE (Mechanical) and 18–32 for the other posts, with 5 years\' relaxation for SC/ST candidates of Meghalaya.'),
      ('Where can I practise Meghalaya PSC previous papers?', 'On Learn with Anil: MCS Prelims 2026 Papers I and II and the LDA screening test 2026, MPSC\'s own booklets with its answer keys and explanations.'),
    ])
ASOF_PAGE['meghalaya-psc-notification-2026.html'] = '16 November 2026'


# ---- 16 Nov 2026 (Anil: "why mistake book and notification is not present in every exam tile"): pages for the six exams that had no notification card.
# Facts read on 16 Nov 2026 from news and coaching pages that quote the official notices (sources named on each page); re-check before big changes.

NEW['upsc-ifos-2027-notification.html'] = dict(
    exam=None, ename='UPSC IFoS',   # the IFoS hub is not an app exam (tools/upscmains.py), so no exam id here
    board='UPSC', site='upsc.gov.in', crumb='IFoS 2026 Mains & 2027 Notification', faq_asof='16 November 2026',
    title='UPSC IFoS 2026 Mains (22–29 November) & IFoS 2027 Notification on 13 January: Vacancies, Eligibility, Pattern | Learn with Anil',
    desc='UPSC Indian Forest Service: the IFoS 2026 Main exam runs from 22 to 29 November 2026 (about 80 vacancies). IFoS 2027 will be notified with the Civil '
         'Services on 13 January 2027; Prelims on 23 May 2027, Mains from 21 November 2027. Eligibility, age, the Mains pattern and IFoS previous papers.',
    h1='UPSC IFoS: 2026 Mains from 22 November, 2027 notification on 13 January',
    lede='The Indian Forest Service (IFoS) Main Examination 2026 is from 22 to 29 November 2026, with General English and General Knowledge on the first day. '
         'The next cycle, IFoS 2027, will be notified together with the Civil Services on 13 January 2027 (apply by 2 February), with the common Prelims on '
         '23 May 2027. Below: the dates, vacancies, who can apply, the Mains pattern and the IFoS previous papers to practise.',
    hi='यूपीएससी भारतीय वन सेवा: मुख्य परीक्षा 2026 — 22 से 29 नवंबर; IFoS 2027 की अधिसूचना 13 जनवरी 2027 को, प्रारंभिक परीक्षा 23 मई 2027 (सिविल सेवा के साथ)।',
    pdf='https://upsc.gov.in', pdfname='UPSC: Indian Forest Service Examination Notice No. 06/2026-IFoSE, IFoS (Main) 2026 time-table and the UPSC Calendar 2027 (upsc.gov.in)',
    related=['upsc-cse-2027-notification.html'],
    sections=[
      ('IFoS 2026: where it stands', 'table', [
        ('Notification', 'Examination Notice No. 06/2026-IFoSE, 4 February 2026 (applications closed 27 February 2026)'),
        ('Preliminary exam', '24 May 2026, through the Civil Services (Preliminary) Examination'),
        ('Main exam', '22 to 29 November 2026, two sessions a day (9 am–12 noon and 2:30–5:30 pm); no paper on 24 November'),
        ('First day (22 November)', 'Paper I General English (forenoon) and Paper II General Knowledge (afternoon); the optional papers follow from 23 November'),
        ('e-Admit cards', 'Out on upsconline.nic.in'),
        ('Then', 'Interview (personality test) for those who clear the Mains, then the final result'),
      ]),
      ('IFoS 2026 vacancies: about 80', 'table+', (['Category', 'Posts'], [
        ('Unreserved', '33'), ('OBC', '21'), ('SC', '12'), ('EWS', '8'), ('ST', '6'), ('Total', 'about 80')])),
      ('IFoS 2027: expected dates (UPSC Calendar 2027)', 'table', [
        ('Notification (with Civil Services 2027)', '13 January 2027'), ('Last date to apply', '2 February 2027'),
        ('Preliminary exam (common with CSE)', 'Sunday, 23 May 2027'), ('Main exam', 'From Sunday, 21 November 2027 (7 days)'),
        ('Vacancies', 'Will be given in the 2027 notification'),
      ]),
      ('Who can apply', 'list', [
        'A bachelor\'s degree with at least one of Animal Husbandry & Veterinary Science, Botany, Chemistry, Geology, Mathematics, Physics, Statistics or Zoology, '
        'or a bachelor\'s degree in Agriculture, Forestry or Engineering.',
        'Age 21 to 32 years on 1 August of the exam year, with the usual relaxations (5 years for SC and ST, 3 for OBC, 10 for persons with benchmark disabilities).',
        'One online form covers both the Civil Services and IFoS Prelims; tick IFoS in it. Fee Rs. 100, no fee for women, SC, ST and persons with benchmark disabilities.']),
      ('Main exam pattern (1,400 marks + 300 interview)', 'table+', (['Paper', 'Marks'], [
        ('Paper I: General English (essay, précis, comprehension, grammar)', '300'), ('Paper II: General Knowledge', '300'),
        ('Papers III–VI: two optional subjects, two papers each', '4 × 200 = 800'), ('Personality test (interview)', '300')])),
      ('', 'note', 'IFoS has its own Prelims cut-off, usually higher than the Civil Services cut-off, though the two papers are the same. Optional subjects include '
                   'Forestry, Botany, Zoology, Agriculture, Geology, Physics, Chemistry, Mathematics, Statistics and the engineering subjects; some pairs cannot be taken together.'),
    ],
    tail_html='<h2>Practise the IFoS previous papers</h2><p>Learn with Anil has the IFoS Mains Paper I (General English) and Paper II (General Knowledge) '
              'from UPSC\'s official papers, 2019–2025, each question with a model answer, and the common Civil Services Prelims papers with answer keys and '
              'explanations in English and Hindi.</p><p><a href="/upsc-ifos/">UPSC IFoS home</a> · <a href="/upsc-ifos/mains-pyqs/">IFoS Mains PYQs with model answers</a> · '
              '<a href="/upsc-prelims/pyqs.html">Prelims previous papers</a></p>',
    faqs=[
      ('When is the UPSC IFoS Mains 2026?', 'From 22 to 29 November 2026. General English and General Knowledge are on 22 November; the optional papers follow (no paper on 24 November).'),
      ('When will the IFoS 2027 notification come?', 'On 13 January 2027, together with the Civil Services 2027 notification, as per the UPSC Calendar 2027. The last date to apply is 2 February 2027.'),
      ('When is the IFoS Prelims 2027?', 'On Sunday, 23 May 2027. It is the same paper as the Civil Services Prelims; IFoS has its own cut-off.'),
      ('How many IFoS vacancies are there in 2026?', 'About 80: 33 unreserved, 21 OBC, 12 SC, 8 EWS and 6 ST, as given in UPSC\'s notice.'),
      ('What is the age limit for IFoS?', '21 to 32 years on 1 August of the exam year, with relaxation for SC, ST, OBC and persons with benchmark disabilities.'),
      ('Where can I practise IFoS Mains previous questions?', 'On Learn with Anil: Paper I General English and Paper II General Knowledge, 2019–2025, with model answers.'),
    ])
ASOF_PAGE['upsc-ifos-2027-notification.html'] = '16 November 2026'

NEW['appsc-aso-notification-2026.html'] = dict(
    exam='appsc-aso', board='APPSC', site='psc.ap.gov.in', crumb='APPSC ASO Notification 2026', faq_asof='16 November 2026',
    title='APPSC ASO Notification 2026: 196 Assistant Statistical Officer Posts, Last Date 12 November, Exam Pattern, Age 44 & Previous Papers | Learn with Anil',
    desc='APPSC Notification No. 20/2026: 196 Assistant Statistical Officer posts in the A.P. Economics & Statistical Subordinate Service. Applications closed on '
         '12 November 2026 (extended from 2 November); the exam date is awaited. Degree with Statistics, age 18–44, the two-paper CBRT pattern and ASO previous papers.',
    h1='APPSC ASO notification 2026: 196 Assistant Statistical Officer posts',
    lede='The Andhra Pradesh Public Service Commission (APPSC) has notified 196 posts of Assistant Statistical Officer (ASO) in the A.P. Economics & Statistical '
         'Subordinate Service (Notification No. 20/2026). Online applications ran from 13 October to 12 November 2026 (the last date was extended from 2 November); '
         'APPSC will announce the exam date. Below: the dates, who could apply, the exam pattern and the ASO previous papers to practise.',
    te='ఏపీపీఎస్సీ అసిస్టెంట్ స్టాటిస్టికల్ ఆఫీసర్ నోటిఫికేషన్ (నం. 20/2026): 196 పోస్టులు. దరఖాస్తు గడువు నవంబర్ 12, 2026తో ముగిసింది; పరీక్ష తేదీ ఇంకా ప్రకటించలేదు. '
       'పేపర్-1 జనరల్ స్టడీస్ & మెంటల్ ఎబిలిటీ, పేపర్-2 ఎకనామిక్స్, అకౌంటింగ్, కంప్యూటర్స్ & స్టాటిస్టిక్స్.',
    pdf='https://psc.ap.gov.in', pdfname='APPSC Notification No. 20/2026 (Assistant Statistical Officer, A.P. Economics & Statistical Subordinate Service), psc.ap.gov.in',
    related=['tgpsc-mpso-aso-notification-2026.html'],
    sections=[
      ('Key dates', 'table', [
        ('Notification', 'No. 20/2026 (brief notice 15 September 2026; detailed notification with the online application from 13 October 2026)'),
        ('Online applications', '13 October to 12 November 2026, 11:59 pm (extended from 2 November); now closed'),
        ('Written exam (CBRT)', 'Date to be announced by APPSC; there is no screening test'),
        ('Computer Proficiency Test', 'For candidates who qualify in the written exam'),
      ]),
      ('Posts and pay', 'table', [
        ('Post', 'Assistant Statistical Officer, A.P. Economics & Statistical Subordinate Service'), ('Vacancies', '196 (provisional)'),
        ('Pay', 'Rs. 37,640 – 1,15,500 (RPS 2022), with allowances')]),
      ('Exam pattern (single level, online CBRT, degree standard)', 'table+', (['Paper', 'Subject', 'Questions · minutes · marks'], [
        ('Paper I', 'General Studies & Mental Ability', '150 · 150 · 150'),
        ('Paper II', 'Economics, Financial Accounting, Basics of Computers and Statistics', '150 · 150 · 150'),
        ('CPT', 'Computer Proficiency Test: fundamentals (20%) and word processing, spreadsheet and presentation practicals (80%); qualifying', '—')])),
      ('', 'note', 'The written exam is 300 marks; one-third of a mark is cut for each wrong answer. Marks may be normalised if the exam is held in more than one session. '
                   'The CPT only has to be passed: 40% for OC, 35% for BC and 30% for SC, ST and persons with disabilities.'),
      ('Who could apply', 'list', [
        'A bachelor\'s degree with Statistics as a main subject, or with Mathematics, Economics, Commerce or Computer Science as a main subject and Statistics '
        'studied as a paper.',
        'Age 18 to 44 years on 1 July 2026 (the upper limit was raised from 42 to 44 by G.O.Ms.No.187 of 14 September 2026); 5 years more for SC, ST, BC and EWS, '
        '10 more for persons with disabilities.',
        'Fee: Rs. 250 application fee plus Rs. 80 exam fee; the exam fee is waived for SC, ST, BC, persons with disabilities, ex-servicemen, white-card families '
        'and unemployed youth as defined in the notification.']),
    ],
    faqs=[
      ('What is the last date to apply for APPSC ASO 2026?', 'It was 12 November 2026 (extended from 2 November). Applications are now closed.'),
      ('When is the APPSC ASO exam 2026?', 'APPSC has not announced the date yet. It will be a single online (CBRT) exam with no screening test; watch psc.ap.gov.in for the date and hall tickets.'),
      ('How many posts are there in APPSC ASO 2026?', '196 Assistant Statistical Officer posts in the A.P. Economics & Statistical Subordinate Service (provisional).'),
      ('What is the APPSC ASO exam pattern?', 'Paper I General Studies & Mental Ability and Paper II Economics, Accounting, Computers and Statistics, 150 questions and 150 marks each, then a qualifying Computer Proficiency Test.'),
      ('What is the age limit for APPSC ASO 2026?', '18 to 44 years on 1 July 2026, with 5 more years for SC, ST, BC and EWS and 10 more for persons with disabilities.'),
      ('Where can I practise APPSC ASO previous papers?', 'On Learn with Anil: the Paper II (Statistics) papers of the 2025 and 2022 ASO exams with APPSC\'s final keys and explanations in English and Telugu.'),
    ])
ASOF_PAGE['appsc-aso-notification-2026.html'] = '16 November 2026'

_TG1_FAQ_STATUS = 'No. As of 16 November 2026 TGPSC has not issued a new Group-I notification. The last one was Notification No. 02/2024 (563 posts), whose selection list came in September 2025.'
NEW['tgpsc-group-1-notification-2026.html'] = dict(
    exam='tgpsc-group-1', board='TGPSC', site='tgpsc.gov.in', crumb='TGPSC Group-I Notification', faq_asof='16 November 2026',
    title='TGPSC Group 1 Notification 2026: Latest Status, 2024 Recruitment (563 Posts) Timeline, Exam Pattern & Previous Papers | Learn with Anil',
    desc='Is there a new TGPSC Group-I notification? Not yet (16 November 2026). The last recruitment, Notification 02/2024 for 563 posts: Prelims 9 June 2024, '
         'Mains 21–27 October 2024, 562 selected; the High Court and the Supreme Court upheld it in 2026. Prelims and Mains pattern and Group-I previous papers.',
    h1='TGPSC Group-I notification 2026: latest status',
    lede='As of 16 November 2026, the Telangana Public Service Commission (TGPSC) has not issued a new Group-I notification. The last recruitment, under '
         'Notification No. 02/2024 for 563 posts, is complete: 562 candidates were selected, and the courts upheld the result in 2026. Below: that timeline, the '
         'Prelims and Mains pattern, and the Group-I previous papers to start with while the next notification is awaited.',
    te='టీజీపీఎస్సీ గ్రూప్-1: 16 నవంబర్ 2026 నాటికి కొత్త నోటిఫికేషన్ రాలేదు. చివరి నోటిఫికేషన్ 02/2024 (563 పోస్టులు) — ప్రిలిమ్స్ 9 జూన్ 2024, '
       'మెయిన్స్ అక్టోబర్ 2024, 562 మంది ఎంపిక. పరీక్ష విధానం, గత ప్రశ్నపత్రాలు ఇక్కడ.',
    pdf='https://www.tgpsc.gov.in', pdfname='TGPSC Notification No. 02/2024 (Group-I Services) and its results, tgpsc.gov.in',
    related=['tgpsc-group-2-notification-2026.html', 'tgpsc-mpso-aso-notification-2026.html'],
    sections=[
      ('Status', 'table', [
        ('New Group-I notification', 'Not issued yet (checked 16 November 2026). It will appear on tgpsc.gov.in; ignore notices shared only on social media.'),
        ('Last notification', 'No. 02/2024, 19 February 2024, 563 posts (Deputy Collector, DSP, Commercial Tax Officer, District Registrar and others)'),
      ]),
      ('How the 2024 recruitment went', 'table', [
        ('Prelims', '9 June 2024 (31,382 qualified for the Mains at 1:50)'), ('Mains', '21 to 27 October 2024 (about 30,000 wrote)'),
        ('General Ranking List', '30 March 2025'),
        ('Selection list', 'September 2025: 562 provisionally selected, one post withheld because of a court case'),
        ('Court cases', 'A single judge set the Mains result aside on 9 September 2025; a division bench of the High Court upheld it on 5 February 2026, '
                        'and the Supreme Court rejected the plea against it in April 2026'),
      ]),
      ('Exam pattern (as in Notification 02/2024)', 'table+', (['Stage', 'Papers', 'Marks'], [
        ('Prelims (screening)', 'General Studies & Mental Ability, 150 questions, 2½ hours, objective', '150 (not counted in the final merit)'),
        ('Mains (written, descriptive)', 'General English (qualifying) and six papers of 3 hours each: I General Essay; II History, Culture & Geography; '
                                         'III Indian Society, Constitution & Governance; IV Economy & Development; V Science & Technology and Data Interpretation; '
                                         'VI Telangana Movement & State Formation', '6 × 150 = 900'),
      ])),
      ('', 'note', 'There is no interview: the final selection is on the 900 Mains marks. The Mains papers can be written in English, Telugu or Urdu.'),
    ],
    faqs=[
      ('Is there a TGPSC Group-I notification in 2026?', _TG1_FAQ_STATUS),
      ('How many posts were there in the last TGPSC Group-I?', '563 posts under Notification No. 02/2024; 562 candidates were selected and one post was withheld because of a court case.'),
      ('Is there an interview in TGPSC Group-I?', 'No. Selection is on the Mains written marks (six papers of 150 marks); the Prelims only screens candidates for the Mains.'),
      ('What is the TGPSC Group-I Prelims pattern?', 'One objective paper of General Studies & Mental Ability: 150 questions, 150 marks, 2½ hours.'),
      ('Where can I practise TGPSC Group-I previous papers?', 'On Learn with Anil: the 2024, 2023 and 2022 Prelims papers with TGPSC\'s final keys and explanations in English and Telugu, and the 2024 Mains questions.'),
    ])
ASOF_PAGE['tgpsc-group-1-notification-2026.html'] = '16 November 2026'

NEW['tgpsc-group-2-notification-2026.html'] = dict(
    exam='tgpsc-group-2', board='TGPSC', site='tgpsc.gov.in', crumb='TGPSC Group-II Notification', faq_asof='16 November 2026',
    title='TGPSC Group 2 Notification 2026: Latest Status, 783-Post Recruitment (28/2022) Timeline, Exam Pattern & Previous Papers | Learn with Anil',
    desc='Is there a new TGPSC Group-II notification? Not yet (16 November 2026); posts of a "2026 notification for 783 posts" are the old 2022 one. Notification '
         '28/2022: exam 15–16 December 2024, 782 selected on 28 September 2025. The four-paper pattern and Group-II previous papers with answers.',
    h1='TGPSC Group-II notification 2026: latest status',
    lede='As of 16 November 2026, TGPSC has not issued a new Group-II notification. Job sites that show a "Group-2 2026 notification for 783 posts" are repeating '
         'the 2022 notification, whose recruitment is complete: 782 candidates were selected on 28 September 2025. Below: that timeline, the exam pattern and the '
         'Group-II previous papers to start with.',
    te='టీజీపీఎస్సీ గ్రూప్-2: 16 నవంబర్ 2026 నాటికి కొత్త నోటిఫికేషన్ రాలేదు. చివరి నోటిఫికేషన్ 28/2022 (783 పోస్టులు) — పరీక్ష డిసెంబర్ 2024లో, '
       '782 మంది ఎంపిక (సెప్టెంబర్ 28, 2025). పరీక్ష విధానం, గత ప్రశ్నపత్రాలు ఇక్కడ.',
    pdf='https://www.tgpsc.gov.in', pdfname='TGPSC Notification No. 28/2022 (Group-II Services) and its results, tgpsc.gov.in',
    related=['tgpsc-group-1-notification-2026.html', 'tgpsc-mpso-aso-notification-2026.html'],
    sections=[
      ('Status', 'table', [
        ('New Group-II notification', 'Not issued yet (checked 16 November 2026). Trust only tgpsc.gov.in; "2026" posts with 783 posts are the 2022 notification.'),
        ('Last notification', 'No. 28/2022, 29 December 2022: 783 posts in 18 post codes (Municipal Commissioner Gr. III, Assistant Commercial Tax Officer, '
                              'Sub-Registrar, Mandal Revenue Officer posts and others)'),
      ]),
      ('How the 28/2022 recruitment went', 'table', [
        ('Applications', '18 January to 16 February 2023 (about 5.5 lakh applied)'), ('Written exam', '15 and 16 December 2024 (after several postponements)'),
        ('General Ranking List', '11 March 2025'), ('Selection list', '28 September 2025: 782 provisionally selected, one post withheld'),
      ]),
      ('Exam pattern (objective, no interview)', 'table+', (['Paper', 'Subject', 'Questions · marks · time'], [
        ('Paper I', 'General Studies & General Abilities', '150 · 150 · 2½ hours'), ('Paper II', 'History, Polity & Society', '150 · 150 · 2½ hours'),
        ('Paper III', 'Economy & Development', '150 · 150 · 2½ hours'), ('Paper IV', 'Telangana Movement & State Formation', '150 · 150 · 2½ hours'),
        ('Total', '', '600 marks')])),
      ('', 'note', 'Selection is on the 600 written marks; there is no interview. The papers are bilingual (English and Telugu), with Urdu on request.'),
    ],
    faqs=[
      ('Is there a TGPSC Group-II notification in 2026?', 'No. As of 16 November 2026 TGPSC has not issued one. The last was Notification No. 28/2022 for 783 posts, completed in September 2025.'),
      ('Is the "TGPSC Group 2 2026 notification for 783 posts" real?', 'No. 783 posts is the 2022 notification (No. 28/2022), whose exam was in December 2024 and selection list in September 2025.'),
      ('How many were selected in TGPSC Group-II 2024?', '782 against 783 posts; one post was withheld. The list came on 28 September 2025.'),
      ('What is the TGPSC Group-II exam pattern?', 'Four objective papers of 150 questions and 150 marks each (600 marks): GS & General Abilities; History, Polity & Society; Economy & Development; Telangana Movement. No interview.'),
      ('Where can I practise TGPSC Group-II previous papers?', 'On Learn with Anil: all four papers of the December 2024 exam with TGPSC\'s final key and explanations in English and Telugu.'),
    ])
ASOF_PAGE['tgpsc-group-2-notification-2026.html'] = '16 November 2026'

NEW['sbi-po-2026-notification.html'] = dict(
    exam='sbi-po', board='SBI', site='sbi.bank.in', crumb='SBI PO 2026', faq_asof='16 November 2026',
    title='SBI PO 2026: 1,500 Posts, Mains Result Out, Group Exercise & Interview from 18 November, Final Result, Pattern & Mock Tests | Learn with Anil',
    desc='SBI PO 2026 (CRPD/PO/2026-27/09): 1,500 Probationary Officer posts. Prelims 1–2 August, Mains 12 September; 4,367 shortlisted for Phase III — psychometric '
         'test 31 October, group exercise and interviews from 18 November 2026. Vacancies, final merit, the Prelims pattern and free-pattern mock tests.',
    h1='SBI PO 2026: group exercise and interviews from 18 November',
    lede='The State Bank of India is recruiting 1,500 Probationary Officers (Advertisement CRPD/PO/2026-27/09). The Prelims and Mains are over; the Mains result '
         'shortlisted 4,367 candidates for Phase III. The psychometric test was held on 31 October and the group exercise and interviews start on 18 November 2026 '
         '(tentative), with the final result expected in November–December. Below: the dates, vacancies, how the final merit works and the exam pattern.',
    hi='एसबीआई पीओ 2026 (विज्ञापन CRPD/PO/2026-27/09): 1,500 पद। मेन्स का परिणाम आ चुका है; ग्रुप एक्सरसाइज़ और इंटरव्यू 18 नवंबर 2026 से (संभावित)।',
    pdf='https://sbi.bank.in/web/careers/current-openings', pdfname='SBI Advertisement No. CRPD/PO/2026-27/09 and its notices, sbi.bank.in > Careers',
    related=['ibps-so-2026-notification.html'],
    sections=[
      ('Key dates', 'table', [
        ('Notification', '18 June 2026 (CRPD/PO/2026-27/09)'), ('Online applications', '18 June to 8 July 2026 (closed)'),
        ('Phase I: Prelims', '1 and 2 August 2026 (result at the end of August)'), ('Phase II: Mains', '12 September 2026 (result in mid-October; 4,367 shortlisted)'),
        ('Phase III: psychometric test', '31 October 2026'), ('Phase III: group exercise and interview', 'From 18 November 2026 (tentative)'),
        ('Final result', 'November–December 2026 (tentative)'),
      ]),
      ('Vacancies: 1,500', 'table+', (['Category', 'Regular', 'Backlog'], [
        ('UR', '588', '—'), ('OBC', '390', '—'), ('SC', '216', '18'), ('ST', '108', '36'), ('EWS', '144', '—'), ('Total', '1,446', '54')])),
      ('How the final merit is made', 'list', [
        'Prelims marks do not count; the Prelims only shortlists for the Mains.',
        'Mains (objective + descriptive) marks are converted to 75, and Phase III (group exercise 20 + interview 30 = 50) to 25: final merit out of 100.']),
      ('Prelims pattern (Phase I)', 'table+', (['Section', 'Questions (marks)', 'Time'], [
        ('English Language', '40', '20 minutes'), ('Quantitative Aptitude', '30', '20 minutes'), ('Reasoning Ability', '30', '20 minutes'),
        ('Total', '100', '1 hour')])),
      ('', 'note', 'A quarter of the marks for a question is cut for each wrong answer. Who could apply: graduates in any discipline, aged 21 to 30 on 1 April 2026 '
                   '(born 2 April 1996 to 1 April 2005), with the usual relaxations.'),
    ],
    faqs=[
      ('When is the SBI PO 2026 interview?', 'The group exercise and interviews start on 18 November 2026 (tentative); each candidate\'s date is on the Phase III call letter on sbi.bank.in.'),
      ('How many candidates cleared the SBI PO 2026 Mains?', '4,367 candidates were shortlisted for Phase III (psychometric test, group exercise and interview) for 1,500 posts.'),
      ('When will the SBI PO 2026 final result come?', 'SBI\'s tentative schedule puts it in November–December 2026, after the interviews.'),
      ('How many vacancies are there in SBI PO 2026?', '1,500: 1,446 regular (588 UR, 390 OBC, 216 SC, 108 ST, 144 EWS) and 54 backlog (18 SC, 36 ST).'),
      ('How is the SBI PO final merit calculated?', 'Mains marks out of 75 plus group exercise and interview out of 25. Prelims marks are not counted.'),
      ('Are SBI PO previous papers available?', 'SBI does not publish its papers. Learn with Anil has its own full-length SBI PO Prelims mock tests in the real pattern, in English and Hindi, with explanations.'),
    ])
ASOF_PAGE['sbi-po-2026-notification.html'] = '16 November 2026'

NEW['ibps-so-2026-notification.html'] = dict(
    exam='ibps-so', board='IBPS', site='ibps.in', crumb='IBPS SO 2026 (CRP SPL-XVI)', faq_asof='16 November 2026',
    title='IBPS SO 2026 (CRP SPL-XVI): Vacancies Revised to 1,043, Mains Held 1 November, Interview Next, Post-wise Posts & Mock Tests | Learn with Anil',
    desc='IBPS Specialist Officer 2026, CRP SPL-XVI: vacancies revised from 745 to 1,043 (IT 376, AFO 370, Law 125, Rajbhasha 102, HR 60, Marketing 10). Prelims '
         '29 August, result 15 October, Mains 1 November 2026; interviews next. The Prelims pattern and free-pattern mock tests.',
    h1='IBPS SO 2026: 1,043 posts, Mains over, interviews next',
    lede='IBPS is recruiting Specialist Officers (Scale I) for the public sector banks through CRP SPL-XVI, for the vacancy year 2027-28. The notification of 30 June '
         '2026 gave 745 posts; IBPS has since raised them to 1,043. The Prelims (29 August) and Mains (1 November 2026) are over; the Mains result and the interviews '
         'come next. Below: the dates, the post-wise vacancies, the selection process and the Prelims pattern.',
    hi='आईबीपीएस एसओ 2026 (CRP SPL-XVI): रिक्तियाँ बढ़कर 1,043। मेन्स परीक्षा 1 नवंबर 2026 को हुई; अब मेन्स का परिणाम और इंटरव्यू।',
    pdf='https://www.ibps.in', pdfname='IBPS CRP SPL-XVI notification (30 June 2026) and the revised vacancy list (27 August 2026), ibps.in',
    related=['sbi-po-2026-notification.html'],
    sections=[
      ('Key dates', 'table', [
        ('Notification', '30 June 2026, CRP SPL-XVI (vacancy year 2027-28)'), ('Online applications', 'July 2026 (closed)'),
        ('Vacancies revised', '745 → 1,035 (20 July) → 1,043 (27 August 2026)'),
        ('Prelims', '29 August 2026 (result 15 October)'), ('Mains', '1 November 2026'),
        ('Interview', 'After the Mains result; IBPS\'s tentative schedule says December 2026 – January 2027'),
        ('Provisional allotment', 'Early 2027 (tentative)'),
      ]),
      ('Post-wise vacancies (revised, 27 August 2026)', 'table+', (['Post (Scale I)', 'Posts'], [
        ('IT Officer', '376'), ('Agricultural Field Officer', '370'), ('Law Officer', '125'), ('Rajbhasha Adhikari', '102'), ('HR / Personnel Officer', '60'),
        ('Marketing Officer', '10'), ('Total', '1,043')])),
      ('', 'note', 'The list is indicative: IBPS may change it again with the banks\' reports. Final selection: Mains and interview, with 80% and 20% weightage.'),
      ('Prelims pattern (IT, AFO, HR, Marketing)', 'table+', (['Section', 'Questions · marks', 'Time'], [
        ('English Language', '25 · 25', '20 minutes'), ('Reasoning', '25 · 25', '20 minutes'), ('Quantitative Aptitude', '25 · 25', '20 minutes'),
        ('Professional Knowledge', '25 · 50', '20 minutes'), ('Total', '100 · 125', '80 minutes')])),
      ('', 'note', 'A quarter of the marks for a question is cut for each wrong answer. Law Officer and Rajbhasha Adhikari candidates have General Awareness '
                   '(banking) in place of Quantitative Aptitude.'),
    ],
    faqs=[
      ('How many vacancies are there in IBPS SO 2026?', '1,043 after the revision of 27 August 2026: IT Officer 376, AFO 370, Law 125, Rajbhasha 102, HR 60 and Marketing 10. The notification first gave 745.'),
      ('When was the IBPS SO Mains 2026?', 'On 1 November 2026. The Prelims was on 29 August and its result came on 15 October 2026.'),
      ('When is the IBPS SO 2026 interview?', 'After the Mains result. IBPS\'s tentative schedule puts the interviews in December 2026 – January 2027.'),
      ('How is the IBPS SO final selection made?', 'On the Mains and interview marks, with 80% and 20% weightage. The Prelims only shortlists for the Mains.'),
      ('Are IBPS SO previous papers available?', 'IBPS does not publish its papers. Learn with Anil has its own IBPS SO Prelims mock tests (IT, AFO, HR and Marketing) in the real pattern, in English and Hindi.'),
    ])
ASOF_PAGE['ibps-so-2026-notification.html'] = '16 November 2026'

NEW['ssc-chsl-2026-notification.html'] = dict(
    exam='ssc-chsl', board='SSC', site='ssc.gov.in', crumb='SSC CHSL 2026', faq_asof='16 November 2026',
    title='SSC CHSL 2026: Tier-1 Exam 30 November – 31 December, 2,536 Vacancies, Pattern with 15-Minute Sectional Timer & Previous Papers | Learn with Anil',
    desc='SSC CHSL 2026 (10+2): 2,536 tentative vacancies for LDC/JSA, DEO and DEO Grade A; Tier-I computer-based exam from 30 November to 31 December 2026. '
         'Dates, age limit 18–27, fee, Tier-I pattern with the new 15-minute sectional timer, Tier-II, pay and free CHSL 2025 Tier-I previous papers.',
    h1='SSC CHSL 2026: Tier-1 from 30 November',
    lede='The Staff Selection Commission\'s Combined Higher Secondary Level (10+2) Examination 2026 fills Lower Divisional Clerk / Junior Secretariat Assistant and '
         'Data Entry Operator posts in central ministries and offices. Applications closed on 7 October; the Tier-I computer-based exam runs from 30 November to '
         '31 December 2026. Below: the dates, posts, eligibility and the exam pattern, with this year\'s change: a 15-minute timer for each Tier-I section.',
    hi='एसएससी सीएचएसएल 2026: 2,536 पद (एलडीसी/जेएसए, डीईओ)। टियर-I कंप्यूटर आधारित परीक्षा 30 नवंबर से 31 दिसंबर 2026 तक। हर सेक्शन के लिए 15 मिनट का अलग टाइमर।',
    pdf='https://ssc.gov.in', pdfname='SSC CHSL 2026 notice (7 September 2026) and the Tier-I schedule, ssc.gov.in',
    related=['ssc-mts-2026-notification.html', 'ssc-cgl-2026-notification.html'],
    sections=[
      ('Key dates', 'table', [
        ('Notification', '7 September 2026'), ('Online applications', '7 September – 7 October 2026 (11 PM); fee till 8 October'),
        ('Correction window', '14 – 16 October 2026'), ('Tier-I (computer-based)', '30 November – 31 December 2026'),
        ('Tier-II', 'Date to be announced by SSC'),
      ]),
      ('Posts and pay', 'table+', (['Post', 'Pay level'], [
        ('Lower Divisional Clerk (LDC) / Junior Secretariat Assistant (JSA)', 'Level 2 (₹19,900 – 63,200)'),
        ('Data Entry Operator (DEO)', 'Level 4 (₹25,500 – 81,100) and Level 5 (₹29,200 – 92,300)'),
        ('Data Entry Operator Grade \'A\'', 'Level 4 (₹25,500 – 81,100)'),
        ('Total vacancies (tentative)', '2,536')])),
      ('Eligibility', 'table', [
        ('Age', '18 – 27 years as on 1 August 2026 (relaxation for SC/ST, OBC, PwBD, ex-servicemen as per rules)'),
        ('Education', 'Class 12 (10+2) or equivalent; DEO Grade \'A\' needs Class 12 Science with Mathematics'),
        ('Fee', '₹100; no fee for women, SC, ST, PwBD and ex-servicemen'),
      ]),
      ('Tier-I pattern', 'table+', (['Section', 'Questions · marks', 'Time'], [
        ('English Language (Basic Knowledge)', '25 · 50', '15 minutes'), ('General Intelligence', '25 · 50', '15 minutes'),
        ('Quantitative Aptitude (Basic Arithmetic Skill)', '25 · 50', '15 minutes'), ('General Awareness', '25 · 50', '15 minutes'),
        ('Total', '100 · 200', '60 minutes')])),
      ('', 'note', 'Half a mark (0.5) is cut for each wrong answer. New in 2026: each section has its own 15-minute timer, so time cannot be moved between sections. '
                   'Tier-I is a screening test; Tier-II (Session I: Mathematics, Reasoning, English, General Awareness and Computer Knowledge, 1 mark cut per wrong '
                   'answer; Session II: skill/typing test) decides the merit list.'),
    ],
    faqs=[
      ('When is the SSC CHSL 2026 Tier-1 exam?', 'From 30 November to 31 December 2026, in many shifts. Your own date, shift and centre are on your SSC admit card.'),
      ('How many vacancies are there in SSC CHSL 2026?', '2,536 tentative vacancies for LDC/JSA, DEO and DEO Grade A. SSC may revise the number before the final result.'),
      ('Is there a sectional time limit in SSC CHSL 2026 Tier-1?', 'Yes. From this cycle each of the four sections has its own 15-minute timer (60 minutes in all).'),
      ('What is the age limit for SSC CHSL 2026?', '18 to 27 years as on 1 August 2026, with the usual relaxation for reserved categories.'),
      ('Where can I practise SSC CHSL previous papers?', 'Learn with Anil has SSC CHSL 2025 Tier-I shift papers with SSC\'s answer key and explanations, in English and Hindi, as timed 60-minute mocks and 15-minute sectionals.'),
    ])
ASOF_PAGE['ssc-chsl-2026-notification.html'] = '16 November 2026'

NEW['ibps-rrb-clerk-2026-notification.html'] = dict(
    exam='ibps-rrb', board='IBPS', site='ibps.in', crumb='IBPS RRB Clerk 2026 (CRP RRBs-XV)', faq_asof='16 November 2026',
    title='IBPS RRB Clerk 2026 (CRP RRBs-XV): Prelims 6, 12 & 13 December, Mains 30 January, Office Assistant Pattern, Eligibility & Mock Tests | Learn with Anil',
    desc='IBPS RRB Office Assistant (Clerk) 2026, CRP RRBs-XV: Prelims on 6, 12 and 13 December 2026, Mains on 30 January 2027. Prelims pattern (Reasoning 40 in 25 '
         'minutes, Numerical Ability 40 in 20 minutes), Mains pattern, age 18–28, eligibility, local language rule and free-pattern mock tests.',
    h1='IBPS RRB Clerk 2026: Prelims on 6, 12 and 13 December',
    lede='IBPS is recruiting Office Assistants (Multipurpose) and Officers for the Regional Rural Banks through CRP RRBs-XV. Applications closed on 21 September 2026. '
         'The Office Assistant (Clerk) Prelims is on 6, 12 and 13 December 2026 and the Mains on 30 January 2027; there is no interview for Office Assistants. '
         'Below: the dates, eligibility and the exam pattern.',
    hi='आईबीपीएस आरआरबी ऑफिस असिस्टेंट (क्लर्क) 2026: प्रारंभिक परीक्षा 6, 12 और 13 दिसंबर 2026, मुख्य परीक्षा 30 जनवरी 2027। प्रारंभिक: तर्कशक्ति 40 (25 मिनट) और संख्यात्मक योग्यता 40 (20 मिनट)।',
    pdf='https://www.ibps.in', pdfname='IBPS CRP RRBs-XV notification (1 September 2026) and IBPS\'s exam schedule, ibps.in',
    related=['ibps-so-2026-notification.html', 'sbi-po-2026-notification.html'],
    sections=[
      ('Key dates (Office Assistant)', 'table', [
        ('Notification', '31 August 2026 (short notice); detailed notification 1 September 2026'), ('Online applications', '1 – 21 September 2026 (closed)'),
        ('Prelims', '6, 12 and 13 December 2026'), ('Mains', '30 January 2027'), ('Provisional allotment', 'After the Mains result (IBPS\'s tentative schedule: February–March 2027)'),
      ]),
      ('Eligibility', 'table', [
        ('Age', '18 – 28 years as on 1 September 2026 (born not earlier than 2 September 1998 and not later than 1 September 2008); relaxation as per rules'),
        ('Education', 'A bachelor\'s degree in any discipline; working knowledge of computers is desirable'),
        ('Local language', 'Proficiency in the official language of the state where the RRB is (studied up to Class 8 or a certificate); otherwise it must be learnt within six months of joining'),
        ('Fee', '₹850; ₹175 for SC, ST, PwBD and ex-servicemen'),
      ]),
      ('Prelims pattern', 'table+', (['Test', 'Questions · marks', 'Time'], [
        ('Reasoning', '40 · 40', '25 minutes'), ('Numerical Ability', '40 · 40', '20 minutes'), ('Total', '80 · 80', '45 minutes')])),
      ('', 'note', 'A quarter of a mark (0.25) is cut for each wrong answer, and candidates must clear the cut-off in each test. The exam is offered in English, Hindi and '
                   'the regional language of the state (for example Telugu in Andhra Pradesh and Telangana).'),
      ('Mains pattern', 'table+', (['Test', 'Questions · marks', 'Time'], [
        ('Reasoning', '40 · 50', '30 minutes'), ('Computer Knowledge', '40 · 20', '15 minutes'), ('General Awareness', '40 · 40', '15 minutes'),
        ('English or Hindi Language', '40 · 40', '30 minutes'), ('Numerical Ability', '40 · 50', '30 minutes'), ('Total', '200 · 200', '120 minutes')])),
      ('', 'note', 'Allotment is on the Mains marks only; the Prelims just shortlists. Vacancies are listed bank-wise and state-wise in the notification and are indicative.'),
    ],
    faqs=[
      ('When is the IBPS RRB Clerk Prelims 2026?', 'On 6, 12 and 13 December 2026 (CRP RRBs-XV, Office Assistant). The Mains is on 30 January 2027.'),
      ('What is the IBPS RRB Clerk Prelims pattern?', 'Reasoning 40 questions in 25 minutes and Numerical Ability 40 questions in 20 minutes: 80 questions, 80 marks, 45 minutes, 0.25 mark cut per wrong answer.'),
      ('Is there an interview for IBPS RRB Office Assistant?', 'No. Office Assistants are allotted on the Mains marks alone. Officer Scale I candidates have an interview.'),
      ('What is the age limit for IBPS RRB Clerk 2026?', '18 to 28 years as on 1 September 2026, with the usual relaxation for reserved categories.'),
      ('Are IBPS RRB previous papers available?', 'IBPS does not publish its papers. Learn with Anil has its own IBPS RRB Clerk Prelims mock tests in the real pattern, in English and Hindi, with 25-minute and 20-minute sectional tests.'),
    ])
ASOF_PAGE['ibps-rrb-clerk-2026-notification.html'] = '16 November 2026'


KFD_ASOF = '23 December 2026'
NEW['karnataka-forest-beat-forester-notification-2026.html'] = dict(   # Anil, 22 Dec 2026: "is this exam pyqs are uploaded to site ... pls do all the neccesary things for this exam". Facts read from the notification PDF itself (KFD/HOFF/B9(RCT)/8/2026-PnR-KFD, 17.11.2026, 46 pages), hosted at /Karnataka-Forest-Beat-Forester-RPC-355-Notification-2026.pdf
    exam='kfd-beat-forester', board='Karnataka Forest Department', site='aranya.gov.in (Nemakati) and cetonline.karnataka.gov.in/kea', crumb='Karnataka Forest Beat Forester 2026', faq_asof=KFD_ASOF,   # 23 Dec 2026: kfd-beat-forester is now a built exam (2025 and 2021 papers)
    title='Karnataka Forest Beat Forester Notification 2026 – 355 Aranya Rakshak Posts (RPC), Last Date 22 Dec, Eligibility, Physical Test, Exam Pattern & Syllabus | Learn with Anil',
    desc='Karnataka Forest Department notification of 17 November 2026 for 355 Gasthu Aranya Palaka (Beat Forester / Aranya Rakshak / Forest Guard) Group-C posts in the '
         'Residual Parent Cadre: online application through KEA from 23 November to 22 December 2026, fee till 23 December, PUC eligibility, age limits, physical standards, '
         'endurance and efficiency tests, the 100-mark written exam (Maths 40, GK 60), syllabus, circle-wise posts and the official notification PDF.',
    h1='Karnataka Forest Beat Forester 2026: 355 posts, apply by 22 December',
    lede='The Karnataka Forest Department notified 355 Gasthu Aranya Palaka (Beat Forester, called Aranya Rakshak in the rules) Group-C posts in the Residual Parent Cadre '
         'on 17 November 2026: 320 new posts and 35 backlog posts. Applications are online only, through the Karnataka Examinations Authority (KEA), and close on '
         '22 December 2026. Selection is on PUC marks (50%) and a written exam (50%), after physical tests. Below: dates, fee, eligibility, physical standards, exam pattern, '
         'syllabus, posts by forest circle, and the full notification.',
    kn='ಕರ್ನಾಟಕ ಅರಣ್ಯ ಇಲಾಖೆ: ಉಳಿಕೆ ಮೂಲ ವೃಂದದ 355 ಗಸ್ತು ಅರಣ್ಯ ಪಾಲಕ (ಅರಣ್ಯ ರಕ್ಷಕ) ಗ್ರೂಪ್-ಸಿ ಹುದ್ದೆಗಳು — ಅಧಿಸೂಚನೆ ದಿನಾಂಕ 17.11.2026. ಕೆಇಎ ಮೂಲಕ ಆನ್‌ಲೈನ್ ಅರ್ಜಿ '
       '23.11.2026 ರಿಂದ 22.12.2026ರವರೆಗೆ; ಶುಲ್ಕ ಪಾವತಿಗೆ ಕೊನೆಯ ದಿನಾಂಕ 23.12.2026. ವಿದ್ಯಾರ್ಹತೆ: ಪಿ.ಯು.ಸಿ. ಅಥವಾ ತತ್ಸಮಾನ.',
    pdf='/Karnataka-Forest-Beat-Forester-RPC-355-Notification-2026.pdf', pdfname='Karnataka Forest Department notification No. KFD/HOFF/B9(RCT)/8/2026-PnR-KFD, 17 November 2026 (46 pages, Kannada)',
    more_src=[('https://aranya.gov.in/aranyacms/downloads/Recruitment/beat%20forester%20rpc%20355.pdf', 'Karnataka Forest Department: the notification (official copy)'),
              ('https://cetonline.karnataka.gov.in/kea/kfdrrpc2026', 'KEA: Karnataka Forest Department Recruitment (RPC) 2026 page'),
              ('https://cetonline.karnataka.gov.in/keawebentry456/gpcfdasdakk2026/KAN_EXAM_SCH_11122026kannada.pdf', 'KEA: Kannada language test timetable, 11 December 2026'),
              ('https://aranya.gov.in/aranyacms/downloads/latestNews/Publication%20of%20540%20FG%20Key%20Answers_25-07-2025_11.26.23.pdf', 'Karnataka Forest Department: key answers of the 20 July 2025 written exam')],
    sections=[
      ('', 'html', '<p><a class="cta" href="/Karnataka-Forest-Beat-Forester-RPC-355-Notification-2026.pdf" target="_blank" rel="noopener">⬇ Download the full notification (PDF, Kannada, 46 pages)</a>'
                   '<a class="cta alt" href="https://cetonline.karnataka.gov.in/kea/kfdrrpc2026" target="_blank" rel="nofollow noopener">Apply on the KEA website</a></p>'
                   '<p class="note">Official copies of the notification: <a href="https://aranya.gov.in/aranyacms/downloads/Recruitment/beat%20forester%20rpc%20355.pdf" target="_blank" rel="nofollow noopener">Karnataka Forest Department (aranya.gov.in)</a> · '
                   '<a href="https://cetonline.karnataka.gov.in/keawebentry456/kfdrrpc2026/Beat_Forester_Forest_Gurad_355_RPC211126kannada.pdf" target="_blank" rel="nofollow noopener">KEA</a>. The download above is the same notification, made smaller for phones.</p>'),
      ('Important dates', 'table', [
        ('Notification', '17 November 2026, No. KFD/HOFF/B9(RCT)/8/2026-PnR-KFD (Principal Chief Conservator of Forests, Head of Forest Force, Aranya Bhavan, Bengaluru)'),
        ('Online application opens', '23 November 2026'),
        ('Last date to apply online', '22 December 2026'),
        ('Last date to pay the fee', '23 December 2026'),
        ('Kannada language test', 'Saturday, 2 January 2027, 3.00 to 5.00 pm (KEA timetable of 11 December 2026): 100 questions, 150 marks, qualifying only; at least 50 marks needed. Not needed if you passed Kannada as a first or second language in SSLC (or higher), studied in Kannada medium, or passed an earlier compulsory Kannada test'),
        ('Physical tests and written exam', 'Dates to be announced on aranya.gov.in (Nemakati) and the KEA website; candidates get an SMS on the mobile number in their application')]),
      ('', 'note', 'Apply only online on the KEA website. Applications sent any other way (post, courier, email, by hand) are not considered, and details cannot be corrected after you submit.'),
      ('Posts and pay', 'table', [
        ('Post', 'Gasthu Aranya Palaka (Beat Forester), "Aranya Rakshak" in the cadre and recruitment rules, Group C'),
        ('Posts', '355 in the Residual Parent Cadre: 320 new + 35 backlog (left unfilled from the 540-post notification of 17 November 2023)'),
        ('Pay scale', '₹37,500 – 76,100'),
        ('Local forest dwelling tribes', 'In the tiger reserves and wildlife divisions marked in the notification, 30% of the posts are reserved for ST local forest dwelling tribe candidates')]),
      ('Posts by forest circle', 'table+', (['Forest circle', 'New posts', 'Backlog', 'Total'], [
        ('Bengaluru', '20', '5', '25'), ('Ballari', '–', '1', '1'), ('Chamarajanagar', '75', '3', '78'), ('Chikkamagaluru', '27', '2', '29'),
        ('Dharwad', '3', '–', '3'), ('Hassan', '18', '–', '18'), ('Kenara (Canara)', '33', '12', '45'), ('Kodagu', '26', '1', '27'),
        ('Mangaluru', '32', '4', '36'), ('Mysuru', '28', '1', '29'), ('Shivamogga', '58', '6', '64'), ('Total', '320', '35', '355')])),
      ('', 'note', 'The biggest units are Bandipur Tiger Reserve (44 posts) and Kali Tiger Reserve, Dandeli (19). Division-wise and category-wise (vertical and horizontal reservation) tables are on pages 3 to 23 of the notification.'),
      ('Application fee', 'table', [
        ('General merit and Categories 2A, 2B, 3A, 3B', '₹750 (₹500 application fee + ₹250 processing fee)'),
        ('SC, ST, Category-1, ex-servicemen, transgender', '₹500 (₹250 + ₹250 processing fee)'),
        ('Persons with disabilities', '₹250 (processing fee only)'),
        ('How to pay', 'Online only: UPI, NEFT, credit or debit card, net banking. The fee is not refunded or carried over to any other exam')]),
      ('Eligibility', 'table', [
        ('Education', 'PUC (II PUC) of the Karnataka Pre-University board, or an equivalent, passed by the last date for applications. Equivalents include Class 12 of CBSE, ICSE or another state board, NIOS senior secondary, and the 3-year diploma; a 2-year ITI or JOC counts only with a pass in one language and one subject through NIOS or the PU board. JOC alone is not accepted, because PUC marks count in the merit list'),
        ('Results awaited', 'Not eligible: the marks card must be in hand by the last date'),
        ('Age', 'At least 18 on the last date. Upper limit, including the one-time 5-year relaxation of the government order of 29 January 2026: 32 (general merit), 35 (Categories 2A, 2B, 3A, 3B), 37 (SC, ST, Category-1)'),
        ('Ex-servicemen', 'Years of service in the armed forces + 3 years added to the upper age limit of their category'),
        ('Aranya Prerakas', 'With 5 years of continuous service as Aranya Preraka: 43 (general merit), 46 (2A, 2B, 3A, 3B), 48 (SC, ST, Category-1)'),
        ('Other', 'Indian citizen; physically and mentally fit')]),
      ('How you are selected', 'steps', [
        'Shortlist: candidates are called circle-wise in a 1:20 ratio (posts : candidates) on their PUC marks.',
        'Physical Standard Test (height, chest, weight, eyesight, hearing), then the Physical Endurance Test (running).',
        'Physical Efficiency Test: pass at least 3 of the 5 events.',
        'Written exam by KEA (objective, OMR) for those who pass the physical tests.',
        'Merit list: 50% of your PUC marks + 50% of your written exam marks. On a tie, the older candidate ranks higher.',
        'Provisional selection list (1:1), document verification, then the final selection list on aranya.gov.in.']),
      ('Physical standards', 'table+', (['Measure', 'Men', 'Women'], [
        ('Height (other categories)', 'At least 163 cm', 'At least 150 cm'),
        ('Height (ST local forest dwelling tribes)', 'At least 152 cm', 'At least 145 cm'),
        ('Chest', 'At least 79 cm normal (74 cm for ST forest tribes), with 5 cm expansion', '–'),
        ('Weight', '–', 'At least 40 kg (38 kg for ST forest tribes)')])),
      ('', 'note', 'Not eligible: knock-knees, bow legs, flat feet, varicose veins, speech or hearing impediment, hydrocele (men), poor vision, colour blindness or night blindness. '
                   'Eyesight (with or without glasses): distant 6/6 in the better eye or 6/9 in the worse eye; near 0.6 or 0.8. A colour vision test is compulsory. '
                   'Transgender candidates take the standards of men or women as they apply.'),
      ('Physical Endurance Test (running)', 'table+', (['Candidates', 'Distance', 'Time'], [
        ('Men', '1,600 metres', 'Within 7 minutes'),
        ('Women and ex-servicemen', '1,000 metres', 'Within 6 minutes')])),
      ('Physical Efficiency Test (pass any 3 of 5)', 'table+', (['Event', 'Men', 'Women and ex-servicemen'], [
        ('100 m run', '15 seconds', '18.5 seconds'),
        ('High jump', '1.20 m', '0.90 m'),
        ('Long jump', '3.80 m', '2.50 m'),
        ('Shot put', '5.60 m (16 lb)', '3.76 m (8 lb)'),
        ('800 m run (men) / 200 m run (women)', '2 minutes 50 seconds', '40 seconds')])),
      ('Written exam pattern', 'table+', (['Paper', 'Questions · marks', 'Time'], [
        ('General Knowledge (60) and Mathematics (40)', '100 objective questions · 100 marks', '2 hours')])),
      ('', 'note', 'Offline OMR exam by KEA, question paper in Kannada and English, four options per question. 0.25 mark is deducted for every wrong answer, for more than one answer, '
                   'and for a question left without shading the fifth ("not attempted") circle. Unsigned OMR sheets, or ones without the register number, question paper number and version code, are not evaluated. '
                   'Exam centres: Bengaluru, Ballari, Dharwad, Kalaburagi, Hassan, Mangaluru, Mysuru and Shivamogga.'),
      ('Syllabus', 'table', [
        ('Mathematics (40 marks)', 'II PUC or equivalent level'),
        ('General Knowledge (60 marks)', 'II PUC level: Indian civilisation, history, the Indian independence movement, Indian polity, Indian economy, geography and natural resources, '
                                         'science and technology, art and culture, infrastructure development, current affairs and sports')]),
      ('The last Beat Forester written exam (20 July 2025)', 'table', [
        ('Recruitment', '540 Gasthu Aranya Palaka posts, notification KFD/HOFF/B9(RCT)/3/2022-PnR-KFD of 17 November 2023 (the 35 backlog posts of this 2026 notification were left from it)'),
        ('Written exam', 'Sunday, 20 July 2025, held by the Karnataka Forest Department itself in all 13 forest circles, with question booklets A, B, C and D'),
        ('Key answers', 'Published on aranya.gov.in on 25 July 2025 (objections till 31 July 2025), followed by a revised key'),
        ('Question paper', 'Not published by the department: its website has only the key answers. The version C booklet, with the department\'s key and explanations, is on <a href="/kfd-beat-forester/">Learn with Anil\'s Beat Forester page</a>. The 2026 written exam is conducted by KEA for the first time')]),
      ('', 'html', '<p class="note">Kalyana Karnataka: a separate notification of the same date for <b>95 Beat Forester posts</b> in the Kalyana Karnataka region (Ballari and Kalaburagi circles) is on the '
                   '<a href="https://aranya.gov.in/aranyacms/downloads/Recruitment/beat%20forester%2095%20HK.pdf" target="_blank" rel="nofollow noopener">Forest Department\'s recruitment page</a> and '
                   '<a href="https://cetonline.karnataka.gov.in/kea/kfdrkk2026" target="_blank" rel="nofollow noopener">KEA\'s Kalyana Karnataka page</a>. This page covers the Residual Parent Cadre (355 posts).</p>'),
    ],
    tail_html=('<h2>Start practising now</h2><p>The last two Beat Forester written exams are on Learn with Anil with the Forest Department\'s keys and explanations in '
               'Kannada and English:</p>'
               '<ul><li><a href="/kfd-beat-forester/">Karnataka Beat Forester previous papers: 20 July 2025 and 5 December 2021 (Forest Guard)</a></li>'
               '<li><a href="/kfd-beat-forester/mock-test.html">Beat Forester 2-hour mock test</a></li>'
               '<li><a href="/karnataka-police-constable/">KSP Police Constable 2026 papers (PUC-level GK and mental ability)</a></li>'
               '<li><a href="/karnataka-fda-sda/">KEA FDA &amp; SDA papers (general knowledge, Karnataka GK)</a></li></ul>'),
    faqs=[
      ('What is the last date for Karnataka Forest Beat Forester 2026?', 'Online applications on the KEA website close on 22 December 2026, and the fee can be paid till 23 December 2026, as per the notification of 17 November 2026. Check the KEA website for any extension.'),
      ('How many Beat Forester posts are there in 2026?', '355 in the Residual Parent Cadre: 320 new posts and 35 backlog posts, across 11 forest circles. Chamarajanagar circle has the most (78) and Bandipur Tiger Reserve alone has 44.'),
      ('What is the qualification for Karnataka Beat Forester?', 'PUC (II PUC) or an equivalent such as Class 12, NIOS senior secondary or a 3-year diploma, passed by the last date. JOC alone is not accepted.'),
      ('What is the age limit for Karnataka Forest Guard 2026?', 'At least 18. The upper limit, with the one-time 5-year relaxation, is 32 for general merit, 35 for Categories 2A, 2B, 3A and 3B, and 37 for SC, ST and Category-1.'),
      ('What is the Beat Forester exam pattern?', 'One offline OMR paper of 100 questions and 100 marks in 2 hours: General Knowledge 60 and Mathematics 40, at II PUC level, in Kannada and English, with 0.25 deducted for each wrong answer.'),
      ('How is the Beat Forester merit list made?', '50% of your PUC marks plus 50% of your written exam marks. Only those who pass the physical standard, endurance and efficiency tests write the exam; candidates for those tests are shortlisted 1:20 on PUC marks.'),
      ('What is the running test for Karnataka Forest Guard?', 'Men run 1,600 m in 7 minutes; women and ex-servicemen run 1,000 m in 6 minutes. Then you must pass 3 of 5 events: 100 m, high jump, long jump, shot put, and 800 m (men) or 200 m (women).'),
      ('What is the height for Karnataka Beat Forester?', 'Men 163 cm and women 150 cm; for ST local forest dwelling tribe candidates, 152 cm and 145 cm. Men also need a 79 cm chest with 5 cm expansion, and women a weight of 40 kg.'),
      ('What is the Beat Forester salary in Karnataka?', 'The pay scale is ₹37,500 – 76,100.'),
      ('When is the Kannada language test for Beat Forester?', 'On Saturday, 2 January 2027, from 3 to 5 pm, as per KEA\'s timetable of 11 December 2026. It is a qualifying test of 100 questions for 150 marks; you need 50. Those who passed Kannada as a language in SSLC or higher, or studied in Kannada medium, do not have to write it.'),
      ('Are Karnataka Beat Forester previous question papers available?', 'Yes. Learn with Anil has the Forest Department\'s written exams of 20 July 2025 (540 posts, booklet version C, English and Kannada) and 5 December 2021 (Forest Guard, booklet FG-21) with the department\'s keys and explanations, as subject-wise practice and 2-hour mock tests. The department itself published only the key answers.'),
    ])
ASOF_PAGE['karnataka-forest-beat-forester-notification-2026.html'] = KFD_ASOF


# ---------- FMGE and Gulf Prometric nursing guide pages (Anil, 25 Dec 2026: "Do the seo & chatgpt traffic of these exams") ----------
# Neither exam has official papers to publish, so these pages answer what candidates (and AI assistants) ask - date, pattern, subject-wise
# marks, eligibility, fee - and carry free sample questions with answers taken from Learn with Anil's own blind-checked Mock 1.
# Facts read on 25 Dec 2026 from NBEMS / news reports of its notices (FMGE) and the regulators' guidelines as reported (Gulf nursing).
FMGE_SAMPLES = ['Anatomy: Which muscle initiates abduction of the arm at the shoulder joint during the first 15 degrees? (A) Supraspinatus (B) Deltoid (C) Infraspinatus (D) Teres major. Answer: (A) Supraspinatus. Supraspinatus initiates abduction, after which the deltoid takes over (from about 15 degrees) and the trapezius and serratus anterior rotate the scapula beyond 90 degrees. Infraspinatus is a lateral rotator, and teres major an adductor and medial rotator (BD Chaurasia, Upper Limb).', 'Physiology: The receptor responsible for the inverse stretch reflex (autogenic inhibition) is the: (A) Muscle spindle (B) Pacinian corpuscle (C) Ruffini ending (D) Golgi tendon organ. Answer: (D) Golgi tendon organ. Golgi tendon organs in series with the muscle sense tension and, via Ib fibres and inhibitory interneurons, relax the same muscle (inverse stretch reflex, clasp-knife response). Muscle spindles lie in parallel with extrafusal fibres and mediate the ordinary stretch reflex (Guyton & Hall).', "Biochemistry: A 3-year-old boy with developmental delay and choreoathetosis bites his lips and fingers; his urine shows orange 'sand' crystals and serum uric acid is high. Which enzyme is deficient? (A) Adenosine deaminase (B) Xanthine oxidase (C) Hypoxanthine-guanine phosphoribosyltransferase (D) Adenine phosphoribosyltransferase. Answer: (C) Hypoxanthine-guanine phosphoribosyltransferase. Lesch-Nyhan syndrome is X-linked HGPRT deficiency; the purine salvage pathway fails, PRPP accumulates and de novo purine synthesis and uric acid rise, with self-mutilation. Adenosine deaminase deficiency causes severe combined immunodeficiency, not hyperuricaemia (Lippincott's Biochemistry).", 'Pathology: Amyloid deposited in patients on long-term haemodialysis is derived from: (A) Immunoglobulin light chains (B) Beta-2 microglobulin (C) Serum amyloid A protein (D) Transthyretin. Answer: (B) Beta-2 microglobulin. Beta-2 microglobulin is not cleared by standard dialysis membranes and builds up as Abeta2m amyloid in joints, synovium and tendon sheaths (e.g. carpal tunnel syndrome). Serum amyloid A gives AA amyloid in chronic inflammation, and light chains give AL amyloid. (Robbins 10e)', 'Microbiology: Which hepatitis virus is a defective RNA virus that can replicate only in the presence of hepatitis B virus, because it uses HBsAg for its envelope? (A) Hepatitis A virus (B) Hepatitis C virus (C) Hepatitis E virus (D) Hepatitis D (delta) virus. Answer: (D) Hepatitis D (delta) virus. Hepatitis D virus has a circular RNA genome and delta antigen but borrows HBsAg as its coat, so it causes disease only as co-infection with or superinfection on HBV; HBV vaccination therefore also prevents HDV. Hepatitis C virus is a complete flavivirus that replicates independently and is not helper-dependent. (Ananthanarayan 10e)', 'Pharmacology: Vancomycin kills bacteria by: (A) Binding the D-alanyl-D-alanine terminus of cell-wall precursors (B) Acylating penicillin-binding proteins (C) Inhibiting DNA gyrase (D) Binding the 30S ribosomal subunit. Answer: (A) Binding the D-alanyl-D-alanine terminus of cell-wall precursors. Vancomycin, a glycopeptide, binds the D-Ala-D-Ala end of peptidoglycan precursors and blocks transglycosylation and transpeptidation. Enterococci become resistant by changing this to D-Ala-D-lactate. Beta-lactams act by acylating penicillin-binding proteins instead. (KDT 8e)', "Forensic Medicine: A police inquest into a suspicious or unnatural death is held under which section of the Bharatiya Nagarik Suraksha Sanhita, 2023? (A) Section 174 (B) Section 176 (C) Section 196 (D) Section 194. Answer: (D) Section 194. BNSS Section 194 (formerly CrPC 174) lets the officer in charge of a police station hold an inquest into suicide, homicide, accident or suspicious death. Magistrate's inquest is under BNSS Section 196 (formerly CrPC 176), and Sections 174 and 176 are the old CrPC numbers. (BNSS 2023, in force 1 July 2024)", 'Medicine: The investigation of choice to confirm suspected acute pulmonary embolism in a haemodynamically stable adult with normal renal function is: (A) Chest X-ray (B) D-dimer assay (C) CT pulmonary angiography (D) Electrocardiogram. Answer: (C) CT pulmonary angiography. CT pulmonary angiography directly shows filling defects in the pulmonary arteries and is the investigation of choice to confirm PE. D-dimer is sensitive but non-specific and is used only to exclude PE when clinical probability is low; ECG and chest X-ray are non-diagnostic. Ref: Harrison 21e; ESC PE guideline.', "General Surgery: A 55-year-old woman with known gallstones presents with high fever with rigors, jaundice and right upper quadrant pain. Ultrasound shows a dilated common bile duct. The most likely diagnosis is: (A) Acute cholangitis (B) Acute cholecystitis (C) Acute pancreatitis (D) Empyema of the gallbladder. Answer: (A) Acute cholangitis. Fever with rigors, jaundice and right upper quadrant pain form Charcot's triad of acute (ascending) cholangitis, usually from a CBD stone; adding hypotension and confusion gives Reynolds' pentad. Acute cholecystitis does not usually cause jaundice or CBD dilatation. (Bailey & Love 28e)", "Obstetrics & Gynaecology: A 26-year-old primigravida at 34 weeks with pre-eclampsia presents with sudden severe abdominal pain and scanty dark vaginal bleeding. The uterus is tense, tender and 'woody hard', and fetal parts are difficult to feel. What is the most likely diagnosis? (A) Abruptio placentae (B) Placenta praevia (C) Vasa praevia (D) Cervical ectropion. Answer: (A) Abruptio placentae. Painful bleeding with a tense, tender uterus in a hypertensive woman is typical of placental abruption, and the bleeding may be concealed, so the visible loss underestimates the blood loss. Placenta praevia causes painless bleeding with a soft uterus (Williams 26e).", 'Paediatrics: A 2-year-old child has a barking cough, hoarse voice and inspiratory stridor after 2 days of coryza and low-grade fever. A neck X-ray shows subglottic narrowing (steeple sign). What is the most common causative organism? (A) Respiratory syncytial virus (B) Haemophilus influenzae type b (C) Parainfluenza virus (D) Staphylococcus aureus. Answer: (C) Parainfluenza virus. This is croup (laryngotracheobronchitis), most often caused by parainfluenza virus (especially type 1), and treated with corticosteroids and nebulised adrenaline if severe. Hib causes epiglottitis (thumb sign on X-ray), and RSV mainly causes bronchiolitis (Nelson 22e).', 'Community Medicine: In a cohort study, 40 of 1000 smokers and 20 of 2000 non-smokers develop a disease. The attributable risk per cent (attributable fraction among the exposed) is: (A) 3% (B) 25% (C) 75% (D) 300%. Answer: (C) 75%. Incidence in exposed = 40/1000 = 4%, in non-exposed = 20/2000 = 1%; attributable risk % = (4 - 1)/4 x 100 = 75% (relative risk is 4). 3% is the absolute attributable risk (risk difference), not the percentage attributable to exposure (Park 27e).', "Ophthalmology: A 'sunflower cataract' is characteristically seen in: (A) Diabetes mellitus (B) Chalcosis (intraocular copper) (C) Galactosaemia (D) Myotonic dystrophy. Answer: (B) Chalcosis (intraocular copper). Copper deposition from a retained copper foreign body (chalcosis) or Wilson's disease produces a sunflower cataract. Diabetes causes a snowflake cataract, galactosaemia an 'oil droplet' cataract and myotonic dystrophy a 'Christmas tree' cataract (Khurana 8e).", "ENT: A 45-year-old woman has recurrent episodes of vertigo lasting hours, with fluctuating low-frequency hearing loss, tinnitus and aural fullness in the right ear. The underlying pathology is: (A) Otoconia in the posterior semicircular canal (B) Endolymphatic hydrops (C) Viral inflammation of the vestibular nerve (D) Fixation of the stapes footplate. Answer: (B) Endolymphatic hydrops. Ménière's disease results from endolymphatic hydrops, causing episodic vertigo, fluctuating SNHL, tinnitus and fullness. Otoconia in the posterior canal cause BPPV, with brief positional vertigo and no hearing loss (Dhingra 8e).", "Psychiatry: A 30-year-old man started on haloperidol 4 days ago develops fever of 40 °C, 'lead-pipe' muscle rigidity, fluctuating consciousness, labile blood pressure and a markedly raised serum creatine kinase. The most likely diagnosis is: (A) Serotonin syndrome (B) Acute dystonia (C) Tardive dyskinesia (D) Neuroleptic malignant syndrome. Answer: (D) Neuroleptic malignant syndrome. Hyperthermia, lead-pipe rigidity, altered sensorium, autonomic instability and high CK soon after starting an antipsychotic indicate neuroleptic malignant syndrome; treatment is stopping the drug, cooling, and dantrolene or bromocriptine. Serotonin syndrome follows serotonergic drugs and shows clonus and hyperreflexia rather than lead-pipe rigidity. Ref: Kaplan & Sadock's Synopsis 12e."]

GRN_SAMPLES = ["Nursing Fundamentals: A patient with right-sided hemiparesis after a stroke is to be moved from the bed to a chair. Where should the nurse place the chair? (A) On the patient's left (unaffected) side, angled close to the bed (B) On the patient's right (affected) side, so that side is exercised (C) At the foot of the bed, facing away from the patient (D) Directly in front of the patient, 1 metre from the bed. Answer: (A) On the patient's left (unaffected) side, angled close to the bed. The chair goes on the strong side so the patient can bear weight and pivot on the unaffected leg, which is safer and reduces falls. Placing it on the weak side makes the patient pivot on the leg that cannot support weight.", 'Nursing Fundamentals: For an intramuscular injection of 2 mL in an adult, which site is generally preferred because it is away from major nerves and blood vessels? (A) Dorsogluteal (B) Deltoid (C) Ventrogluteal (D) Rectus femoris. Answer: (C) Ventrogluteal. The ventrogluteal site has thick muscle and no major nerves or vessels, so it is preferred for adult IM injections. The dorsogluteal site risks sciatic nerve injury, and the deltoid holds small volumes (about 1 mL) (Potter & Perry).', "Nursing Fundamentals: A prescription reads 'Potassium chloride 20 mmol IV push now' for a patient with a serum potassium of 3.0 mmol/L (3.0 mEq/L). What should the nurse do? (A) Give it slowly over 2-3 minutes through a large vein (B) Give it as prescribed because the patient is hypokalaemic (C) Give half the dose by IV push and the rest orally (D) Withhold it and contact the prescriber, because IV potassium must be diluted and infused, never given as a push. Answer: (D) Withhold it and contact the prescriber, because IV potassium must be diluted and infused, never given as a push. Concentrated potassium chloride given by IV push can cause fatal arrhythmias and cardiac arrest; it must be diluted and given by controlled infusion. The low potassium does not make an unsafe route acceptable, so the nurse questions the order (ISMP high-alert medication).", "Adult Nursing: On the third day after hip replacement surgery, a client suddenly becomes short of breath with sharp chest pain on breathing in, a pulse of 120/min and SpO2 88% on air. Which complication should the nurse suspect first? (A) Atelectasis (B) Myocardial infarction (C) Pulmonary embolism (D) Hospital-acquired pneumonia. Answer: (C) Pulmonary embolism. Sudden dyspnoea, pleuritic pain, tachycardia and hypoxaemia after major orthopaedic surgery strongly suggest a PE from a leg DVT; oxygen, sitting the client up and urgent medical review follow. Atelectasis usually develops gradually in the first 48 hours with low-grade fever. (Lewis's Medical-Surgical Nursing; NICE NG158)", 'Adult Nursing: A client starting treatment for pulmonary tuberculosis with isoniazid, rifampicin, pyrazinamide and ethambutol is being taught. Which statement by the nurse is correct? (A) "Rifampicin may turn your urine, sweat and tears orange-red; this is harmless, but it can stain soft contact lenses." (B) "You can stop the tablets once your cough has gone." (C) "Yellowing of the skin or eyes is an expected effect and does not need reporting." (D) "Rifampicin makes your contraceptive pill work better, so no other method is needed.". Answer: (A) "Rifampicin may turn your urine, sweat and tears orange-red; this is harmless, but it can stain soft contact lenses.". Rifampicin harmlessly colours body fluids orange-red and can permanently stain soft contact lenses, so clients are warned in advance. Treatment must continue for the full course (usually 6 months: 2 months HRZE then 4 months HR) even after symptoms settle, jaundice can signal drug-induced hepatitis and must be reported, and rifampicin induces liver enzymes and reduces the effect of hormonal contraceptives. (WHO consolidated TB guidelines 2022; BNF)', "Adult Nursing: When assessing a functioning arteriovenous fistula in a client's left forearm used for haemodialysis, which finding does the nurse expect? (A) Absence of a pulse distal to the fistula (B) A palpable thrill and an audible bruit over the fistula (C) A cool, pale hand on the fistula side (D) A firm, non-pulsatile cord along the vein. Answer: (B) A palpable thrill and an audible bruit over the fistula. Turbulent high-flow blood through a patent fistula produces a vibration (thrill) and a whooshing sound (bruit); loss of these suggests thrombosis. A cool pale hand suggests steal syndrome, and BP and venepuncture are avoided in that arm. (Lewis's Medical-Surgical Nursing)", 'Adult Nursing: A client with small-cell lung cancer develops the syndrome of inappropriate antidiuretic hormone (SIADH). Which finding does the nurse expect? (A) Serum sodium 124 mmol/L with concentrated urine (B) Serum sodium 152 mmol/L with dilute urine (C) Large volumes of dilute urine and intense thirst (D) Serum osmolality 310 mOsm/kg with dehydration. Answer: (A) Serum sodium 124 mmol/L with concentrated urine. Excess ADH causes water retention, giving dilutional hyponatraemia, low serum osmolality and inappropriately concentrated urine; fluid restriction is a mainstay. Hypernatraemia with dilute polyuria describes diabetes insipidus. (Harrison 21e)', "Maternal-Child Nursing: Fifteen minutes after an epidural is started, a labouring woman's blood pressure falls from 118/74 to 86/50 mm Hg. Which is the nurse's first action? (A) Place her flat in Trendelenburg position (B) Turn the woman onto her side to move the uterus off the vena cava (C) Stop the IV infusion to prevent fluid overload (D) Ask her to push with the next contraction. Answer: (B) Turn the woman onto her side to move the uterus off the vena cava. Hypotension from sympathetic block is the commonest epidural side effect; the first step is left lateral positioning (uterine displacement) and then a fluid bolus, oxygen and a vasopressor as ordered. Trendelenburg can let the block spread upward and is not the first step. (Ref: Lowdermilk Maternity & Women's Health Care.)", 'Maternal-Child Nursing: A woman who is not immune to rubella receives MMR vaccine before discharge after birth. What must the nurse teach her? (A) Avoid becoming pregnant for 28 days (B) Keep the baby away from her for 72 hours (C) Stop breastfeeding for 2 weeks (D) She will need a booster in 6 months. Answer: (A) Avoid becoming pregnant for 28 days. MMR is a live vaccine, so CDC advises avoiding pregnancy for 28 days after vaccination; it is safe during breastfeeding and does not need separation from the baby. (Ref: CDC MMR vaccine guidance.)', 'Maternal-Child Nursing: A woman in preterm labour at 30 weeks is to receive antenatal corticosteroids. Which regimen is standard? (A) Hydrocortisone 100 mg IV every 8 hours for 5 days (B) Prednisolone 40 mg orally once daily for 7 days (C) Betamethasone 12 mg IM, two doses 24 hours apart (D) Dexamethasone 4 mg orally once only. Answer: (C) Betamethasone 12 mg IM, two doses 24 hours apart. Betamethasone 12 mg IM given twice 24 hours apart (or dexamethasone 6 mg IM every 12 hours for 4 doses) speeds fetal lung maturity when preterm birth is expected between 24 and 34 weeks. Oral steroids and hydrocortisone are not used for this. (Ref: WHO 2022 recommendations on antenatal corticosteroids.)', "Management & Leadership: A patient is about to sign a surgical consent form. Which finding should make the nurse stop and contact the surgeon before the form is signed? (A) The patient asks for a family member to be present (B) The patient received IV morphine for pain 20 minutes ago and is drowsy (C) The patient's first language is English (D) The patient is 70 years old. Answer: (B) The patient received IV morphine for pain 20 minutes ago and is drowsy. Consent is valid only if the patient is competent and not impaired; a drowsy patient who has just had an opioid may not have capacity. Age alone or asking for family support does not invalidate consent.", "Management & Leadership: A nurse receives a telephone order from a doctor during an emergency. What is the safest way to receive it? (A) Write the order down, read it back to the doctor and get confirmation (B) Remember the order and write it down after the emergency (C) Ask another nurse to listen in instead of writing it down (D) Accept the order and have the doctor sign it within one week without reading back. Answer: (A) Write the order down, read it back to the doctor and get confirmation. Write-down and read-back with confirmation (closed-loop communication) is the standard for verbal and telephone orders. Relying on memory or another person's hearing leads to errors (Joint Commission NPSG)."]

NEW['fmge-2027-exam-date-pattern-syllabus.html'] = dict(
    exam='fmge', board='NBEMS', site='natboard.edu.in', crumb='FMGE 2027: Date, Pattern & Syllabus', faq_asof='25 December 2026',
    title='FMGE 2027 Exam Date (January/February Session), Pattern, Subject-wise Marks, Passing Marks & Free Sample Questions | Learn with Anil',
    desc='FMGE 2027: the session set for 9 January 2027 moves to January/February 2027 (date to be notified by NBEMS). Exam pattern (300 MCQs, two parts, no negative '
         'marking, pass 150/300), the NBEMS subject-wise blueprint, eligibility, fee, and 15 free FMGE sample questions with answers and explanations.',
    h1='FMGE 2027: the January session moves to January/February; pattern, subject-wise marks and free questions',
    lede='The Foreign Medical Graduate Examination (FMGE) is the screening test that Indian citizens and OCI holders with a medical degree from outside India must pass '
         'to register with the National Medical Commission or a State Medical Council. The National Board of Examinations in Medical Sciences (NBEMS) now holds it three '
         'times a year. The session that was set for 9 January 2027 has been postponed to a date in January or February 2027, which NBEMS will notify on natboard.edu.in. '
         'Below: the pattern, the subject-wise marks, who can appear, the fee, and free sample questions from Learn with Anil\'s FMGE mock tests.',
    hi='एफएमजीई (विदेशी चिकित्सा स्नातक परीक्षा) 2027: 9 जनवरी 2027 की परीक्षा अब जनवरी/फ़रवरी 2027 में होगी (नई तारीख NBEMS बताएगा)। 300 बहुविकल्पीय प्रश्न, दो भाग, '
       'कोई नकारात्मक अंकन नहीं, उत्तीर्ण अंक 300 में 150।',
    pdf='https://natboard.edu.in', pdfname='NBEMS FMGE information bulletins and notices, natboard.edu.in > FMGE',
    sections=[
      ('FMGE sessions', 'table', [
        ('June 2026', 'Held (regular June session)'),
        ('October 2026 (additional session)', 'Applications 11 to 25 September 2026; exam on 31 October 2026; result by 30 November 2026'),
        ('January 2027', 'Originally 9 January 2027; postponed to a date in January or February 2027, to be notified by NBEMS'),
      ]),
      ('Exam pattern', 'table+', (['Item', 'Details'], [
        ('Questions', '300 single-best-answer multiple-choice questions, one mark each'),
        ('Parts', 'Two parts of 150 questions on the same day, each part in three timed sections of 50 questions'),
        ('Negative marking', 'None'),
        ('Passing marks', '150 out of 300 (50%), the same for every category'),
        ('Language', 'English'),
        ('Mode', 'Computer-based, at NBEMS centres in India'),
      ])),
      ('Subject-wise marks (NBEMS blueprint)', 'table+', (['Subject', 'Marks'], [
        ('Anatomy', '17'), ('Physiology', '17'), ('Biochemistry', '17'), ('Pathology', '13'), ('Microbiology', '13'), ('Pharmacology', '13'),
        ('Forensic Medicine', '10'), ('Medicine', '33'), ('General Surgery', '32'), ('Obstetrics & Gynaecology', '30'), ('Community Medicine', '30'),
        ('Paediatrics', '15'), ('Ophthalmology', '15'), ('ENT', '15'),
        ('Psychiatry, Dermatology & STD, Radiotherapy, Anaesthesiology, Orthopaedics, Radiodiagnosis', '5 each (30)'), ('Total', '300')])),
      ('Who can appear', 'list', [
        'Indian citizens and Overseas Citizens of India who hold a primary medical qualification from a medical institution outside India.',
        'Students who joined a foreign course after 18 November 2021 must meet the NMC Foreign Medical Graduate Licentiate (FMGL) Regulations, 2021 (course length, '
        'internship in the same foreign institution, and eligibility to practise in that country); where NBEMS asks for it, the NMC eligibility certificate.',
        'Proof of passing the final MBBS-equivalent exam by the cut-off date in that session\'s information bulletin, with embassy attestation or apostille of the documents.']),
      ('', 'note', 'Fee: the October 2026 session fee was Rs. 4,650 (Rs. 3,940.68 + 18% GST). Check the January/February 2027 information bulletin for its fee, '
                   'cut-off dates and document list before you apply; NBEMS can change them for each session.'),
      ('Free FMGE sample questions with answers', 'list', FMGE_SAMPLES),
      ('', 'note', 'These 15 questions are from Sanjeevani FMGE Mock 1, Learn with Anil\'s own full-length FMGE mock test (300 questions in the NBEMS blueprint, every '
                   'answer checked by a second reviewer who solved it blind). NBEMS does not publish FMGE papers, so these are not previous-year questions.'),
    ],
    faqs=[
      ('When is FMGE 2027?', 'The FMGE session that was set for 9 January 2027 has been postponed to a date in January or February 2027. NBEMS will announce the new date and the application window on natboard.edu.in.'),
      ('How many times a year is FMGE held now?', 'Three times in 2026: the June session, an additional session on 31 October 2026, and the January session (now moved to January/February 2027).'),
      ('What is the FMGE passing mark?', '150 out of 300 (50%), the same for all categories. There is no negative marking, so answer every question.'),
      ('How many questions are there in FMGE?', '300 single-best-answer MCQs of one mark each, in two parts of 150 held on the same day.'),
      ('What is the subject-wise weightage in FMGE?', 'Anatomy, Physiology and Biochemistry 17 each; Pathology, Microbiology and Pharmacology 13 each; Forensic Medicine 10; Medicine 33, Surgery 32, OBG 30, Community Medicine 30, Paediatrics, Ophthalmology and ENT 15 each; Psychiatry, Dermatology, Radiotherapy, Anaesthesiology, Orthopaedics and Radiodiagnosis 5 each.'),
      ('What was the FMGE fee?', 'Rs. 4,650 (Rs. 3,940.68 plus 18% GST) for the October 2026 session; check the new information bulletin for the January/February 2027 fee.'),
      ('Are FMGE previous year question papers available?', 'No. NBEMS does not release FMGE papers or an official answer key; papers online are coaching recalls. Learn with Anil has its own full-length FMGE mock tests in the NBEMS blueprint, with explanations, for ₹149 (or US$5 from outside India) in the All-in-One Pass.'),
    ])
ASOF_PAGE['fmge-2027-exam-date-pattern-syllabus.html'] = '25 December 2026'

NEW['prometric-exam-for-nurses-dha-doh-snle-qatar.html'] = dict(
    exam='gulf-nursing', board='DHA, DOH, MOHAP, SCFHS, DHP', site='prometric.com', crumb='Prometric Exam for Nurses: Pattern & Questions', faq_asof='25 December 2026',
    title='Prometric Exam for Nurses 2026: DHA, DOH, MOHAP, Saudi SNLE, Qatar, Kuwait Pattern, Pass Mark, Fee & Free Sample Questions | Learn with Anil',
    desc='The Gulf Registered Nurse licensing exams compared: DHA Dubai (150 questions, 3 hours, 50% pass), DHP Qatar, Kuwait MOH, Saudi SNLE (200 questions), DOH Abu Dhabi and '
         'MOHAP. How to become eligible, booking, the four content areas, and 12 free Prometric-style nursing questions with answers and explanations.',
    h1='Prometric exam for nurses: DHA, DOH, MOHAP, SNLE, Qatar and Kuwait compared, with free questions',
    lede='Every Gulf country licenses nurses through its own computer-based exam, usually called "the Prometric exam": the Dubai Health Authority (DHA), the Department of '
         'Health Abu Dhabi (DOH), the UAE Ministry of Health and Prevention (MOHAP), the Saudi Commission for Health Specialties (SNLE), Qatar\'s Department of Healthcare '
         'Professions (DHP), Kuwait\'s Ministry of Health and Oman\'s OMSB. You cannot book the exam on your own: the regulator first checks your documents and issues '
         'an eligibility ID. Below: how the exams compare, what they test, and free sample questions from Learn with Anil\'s Gulf Registered Nurse mock tests.',
    hi='खाड़ी देशों (दुबई DHA, अबू धाबी DOH, UAE MOHAP, सऊदी SNLE, क़तर DHP, कुवैत, ओमान) की रजिस्टर्ड नर्स लाइसेंस परीक्षा: DHA में 150 प्रश्न, 3 घंटे, 50% उत्तीर्ण अंक।',
    pdf='https://www.prometric.com', pdfname='Each regulator\'s licensing guideline (DHA Sheryan, DOH TAMM, MOHAP, SCFHS Mumaris+, DHP Qatar) and prometric.com',
    sections=[
      ('Registered Nurse exams at a glance', 'table+', (['Regulator', 'Exam', 'Questions and time', 'Pass mark'], [
        ('DHA (Dubai)', 'Registered Nurse CBT at Prometric', '150 questions, 3 hours', '50%'),
        ('DHP (Qatar, formerly QCHP)', 'Prometric CBT', '150 questions, 3 hours', '50% cut score'),
        ('Kuwait MOH', 'Prometric CBT', '150 questions, 170 minutes', 'Set by MOH'),
        ('SCFHS (Saudi Arabia)', 'Saudi Nursing Licensure Exam (SNLE)', '200 questions in two parts of 100', 'Scaled score'),
        ('DOH (Abu Dhabi)', 'Pearson VUE CBT', 'Set in the DOH guideline', 'Set by DOH'),
        ('MOHAP (UAE) and OMSB (Oman)', 'Prometric CBT', 'Set in each guideline', 'Set by the regulator'),
      ])),
      ('', 'note', 'Check the current guideline of your regulator before you book: question counts, time and pass marks can change. The DHA exam fee paid to Prometric '
                   'for nurses is US$240 (non-refundable), on top of the regulator\'s application and primary source verification (DataFlow) fees.'),
      ('What the exams test', 'table+', (['Area', 'Share in Learn with Anil\'s mocks'], [
        ('Nursing fundamentals: infection control, medication safety and dose calculation, fluids, wound care, oxygenation, BLS', '20% (30 of 150)'),
        ('Adult nursing: medical-surgical, critical care, mental health, community health, pharmacology', '40% (60)'),
        ('Maternal-child nursing: antenatal, labour, postnatal, newborn, paediatrics, immunisation', '30% (45)'),
        ('Management and leadership: delegation, ethics, law, consent, quality and patient safety', '10% (15)'),
      ])),
      ('How to get to the exam', 'list', [
        'Create an account with the regulator (for example DHA Sheryan, DOH TAMM, SCFHS Mumaris+) and choose your title (Registered Nurse, Assistant Nurse, Midwife).',
        'Upload your degree or diploma, nursing council registration, experience letters and BLS certificate; the regulator checks your eligibility under its '
        'professional qualification requirements (for DHA, the Unified PQR). Experience rules depend on the title and on whether you hold a BSc or a diploma.',
        'Complete primary source verification (DataFlow), which confirms your documents with your college, council and employers.',
        'Once the regulator issues your eligibility ID, book a date and centre at Prometric (or Pearson VUE for DOH); there are centres in India and in the Gulf.']),
      ('Free Prometric nursing sample questions with answers', 'list', GRN_SAMPLES),
      ('', 'note', 'These 12 questions are from Seva Gulf RN Mock 1, Learn with Anil\'s own full-length mock test (150 questions in 3 hours, every answer checked by a '
                   'second reviewer who solved it blind). The regulators do not publish their papers, so these are not real exam questions.'),
    ],
    faqs=[
      ('How many questions are there in the DHA exam for nurses?', '150 multiple-choice questions in 3 hours for the Registered Nurse exam, with a 50% pass mark.'),
      ('What is the DHA exam fee for nurses?', 'The Prometric exam fee for nurses is US$240, non-refundable; the DHA application, DataFlow verification and licence fees are separate.'),
      ('Can I book the Prometric exam directly?', 'No. Your regulator (DHA, DOH, MOHAP, SCFHS, DHP and so on) must first check your documents and give you an eligibility ID; only then can you book a slot.'),
      ('What is the Saudi SNLE pattern?', 'The Saudi Nursing Licensure Exam has 200 questions in two parts of 100 and is scored on a scale, unlike the 150-question DHA and Qatar exams.'),
      ('Which topics come in the Prometric nursing exam?', 'Nursing fundamentals, adult medical-surgical nursing (with critical care, mental health and pharmacology), maternal and child nursing, and management and leadership.'),
      ('Where can I practise Prometric nursing questions?', 'Learn with Anil\'s Seva Gulf RN mock tests: full 150-question tests in 3 hours with an explanation for every answer, US$5 for nurses abroad (₹149 in India) in the All-in-One Pass.'),
    ])
ASOF_PAGE['prometric-exam-for-nurses-dha-doh-snle-qatar.html'] = '25 December 2026'


def apply(NOTIFS):
    for rel, f in FAQS.items():
        if rel in NOTIFS: NOTIFS[rel]['faqs'] = f; NOTIFS[rel]['faq_asof'] = ASOF_PAGE.get(rel, ASOF)
    for rel, N in NEW.items():
        N.setdefault('faq_asof', ASOF_PAGE.get(rel, ASOF))
        NOTIFS[rel] = N


# Sample questions shown on each exam's main page (build.py samples_html), 26 Dec 2026.
SAMPLES_BY_EXAM = {'fmge': FMGE_SAMPLES, 'gulf-nursing': GRN_SAMPLES}

# Eight exams abroad (26 Dec 2026): free sample questions from each Mock 1 (tools/foreign_samples.py) and an answer-first guide page each.
import foreign_exams, foreign_samples
SAMPLES_BY_EXAM.update(foreign_samples.SAMPLES)
for _x in foreign_exams.FX:
    _g = foreign_exams.GUIDE[_x['id']]
    _secs = [('Exam pattern', 'table+', (['Item', 'Details'], _g['pattern'])),
             ('What the exam covers', 'table+', (['Area', 'Weight / detail'], [(a, b or '-') for a, b in _g['areas']])),
             ('', 'note', 'Check the exam body\'s current rules before you book: question counts, time, fees and pass marks can change.'),
             ('How to get to the exam', 'list', _g['steps'])]
    _s = foreign_samples.SAMPLES.get(_x['id'], [])
    if _s:
        _secs += [(f'Free {_x["short"]} sample questions with answers', 'list', _s),
                  ('', 'note', f'These {len(_s)} questions are from {_x["pack"]["name"]} {"Test" if _x["id"] == "life-in-the-uk" else "Mock"} 1, Learn with Anil\'s own '
                               f'{_x["short"]} practice test (every answer checked by a second reviewer who solved it blind). {_x["papers_note"]} '
                               f'Mock 1 is free for every registered student.')]
    NEW[_g['slug']] = dict(exam=_x['id'], board=_x['board'], site=_g['site'], crumb=_g['crumb'], faq_asof='26 December 2026', title=_g['title'],
                           desc=_g['desc'], h1=_g['h1'], lede=_g['lede'], hi=_x['l2line'], pdf=_g['pdf'], pdfname=_g['pdfname'], sections=_secs,
                           faqs=_x['faq'](0, 0))
    ASOF_PAGE[_g['slug']] = '26 December 2026'


# ---------- added 30 Dec 2026: CBSE Board, TG High Court, KCET (facts from each body's own papers, keys and notices) ----------
NEW['cbse-board-exam-2027-date-sheet.html'] = dict(   # CBSE date sheet letter CBSE/Date Sheet/X-XII/2026-27 of 6 Nov 2026
    exam='cbse-board', board='CBSE', site='cbse.gov.in', crumb='CBSE Board Exam 2027', faq_asof='30 December 2026',
    title='CBSE Board Exam 2027 – Date Sheet, Start Date & Previous Year Papers with Answers | Learn with Anil',
    desc='CBSE Board Examinations 2027 for Class 10 and 12 begin on 16 February 2027 (date sheet of 6 November 2026), at 10:30 am. '
         'Practise the Section A questions of CBSE\'s 2026 papers with answers from the official marking scheme.',
    h1='CBSE Board Exam 2027: date sheet and previous papers',
    lede='CBSE released the date sheets for the Class 10 and Class 12 Board Examinations 2027 on 6 November 2026; the exams begin on 16 February 2027.',
    pdf='https://www.cbse.gov.in/cbsenew/documents/Datesheet_ClassX%20_XII_2027_Main_06112026.pdf', pdfname='CBSE date sheet 2027 (Class X & XII), cbse.gov.in',
    sections=[
      ('CBSE Board Exam 2027 at a glance', 'table', [
        ('Date sheet released', '6 November 2026'),
        ('Exams begin', '16 February 2027 (Tuesday)'),
        ('Start time', '10:30 am (IST) for every paper'),
        ('Subjects', 'Class 10: 83 subjects; Class 12: 121 subjects'),
      ]),
      ('Previous papers on Learn with Anil', 'list', [
        'Class 10 Mathematics (Standard) and Science: Section A of three 2026 sets each.',
        'Class 12 Physics, Chemistry and Mathematics: Section A of three 2026 sets each.',
        'Every answer is from CBSE\'s official marking scheme for that set.']),
    ],
    faqs=[
      ('When do the CBSE Board Exams 2027 start?', 'On 16 February 2027, as per CBSE\'s date sheet of 6 November 2026. Every paper starts at 10:30 am.'),
      ('Where can I practise CBSE 2026 board papers with answers?', 'On Learn with Anil: the Section A questions of CBSE\'s 2026 papers with marking-scheme answers and explanations.'),
    ])
ASOF_PAGE['cbse-board-exam-2027-date-sheet.html'] = '30 December 2026'

NEW['tg-high-court-copyist-typist-exam.html'] = dict(   # from the High Court's own 2019 question papers (tshc.gov.in)
    exam='tg-high-court', board='High Court for the State of Telangana', site='tshc.gov.in', crumb='TS High Court Copyist & Typist', faq_asof='30 December 2026',
    title='Telangana High Court Copyist & Typist Exam – Pattern & Previous Papers with Answers | Learn with Anil',
    desc='Telangana High Court Copyist and Typist written exam: the 4 November 2019 computer-based test pattern (50 questions: General Knowledge and '
         'General English) and the High Court\'s own papers with answers.',
    h1='Telangana High Court Copyist & Typist exam: pattern and papers',
    lede='The High Court for the State of Telangana held the Copyist and Typist written exam as a computer-based test on 4 November 2019; its question papers, '
         'with the answers marked, are on tshc.gov.in.',
    pdf='https://tshc.gov.in/', pdfname='Recruitment section, tshc.gov.in',
    sections=[
      ('2019 written exam at a glance', 'table', [
        ('Exam date', '4 November 2019 (computer-based test)'),
        ('Questions', '50 multiple-choice questions'),
        ('Sections', 'General Knowledge 25 (English and Telugu), General English 25'),
      ]),
      ('Previous papers on Learn with Anil', 'list', [
        'Copyist (Shift 3) and Typist (Shift 2) papers of 4 November 2019.',
        'Every answer is the one marked in the High Court\'s own paper.']),
    ],
    faqs=[
      ('What is asked in the Telangana High Court Copyist and Typist exam?', 'The 2019 written exam had 50 questions: 25 on General Knowledge and 25 on General English.'),
      ('Where can I see the new notification?', 'The High Court publishes its recruitment notifications on tshc.gov.in.'),
    ])
ASOF_PAGE['tg-high-court-copyist-typist-exam.html'] = '30 December 2026'

NEW['kcet-ugcet-exam-pattern-previous-papers.html'] = dict(   # from KEA's own KCET 2021 booklets and key (cetonline.karnataka.gov.in)
    exam='kcet', board='KEA', site='cetonline.karnataka.gov.in', crumb='KCET (UGCET)', faq_asof='30 December 2026',
    title='KCET (UGCET) – Exam Pattern & Previous Year Papers with Answers | Learn with Anil',
    desc='KCET (UGCET) by KEA: four papers of 60 questions each (Physics, Chemistry, Mathematics, Biology), 80 minutes each, and KEA\'s own 2021 papers '
         'with answers.',
    h1='KCET (UGCET): exam pattern and previous papers',
    lede='The Karnataka Examinations Authority (KEA) conducts KCET (UGCET); its 2021 question papers and answer keys are in the archive on cetonline.karnataka.gov.in.',
    pdf='https://cetonline.karnataka.gov.in/kea/Qpaper.aspx', pdfname='KEA previous question papers with key answers',
    sections=[
      ('KCET pattern', 'table', [
        ('Papers', 'Physics, Chemistry, Mathematics, Biology'),
        ('Questions', '60 per paper, 1 mark each'),
        ('Time', '80 minutes per paper'),
      ]),
      ('Previous papers on Learn with Anil', 'list', [
        'KCET 2021 (28-29 August 2021), version A1: all four papers.',
        'Every answer is from KEA\'s answer key of 1 September 2021; grace questions are left out.']),
    ],
    faqs=[
      ('How many questions are there in KCET?', 'Each of the four papers has 60 questions for 60 marks, in 80 minutes.'),
      ('Where can I see KCET 2027 details?', 'KEA publishes UGCET 2027 details on cetonline.karnataka.gov.in.'),
    ])
ASOF_PAGE['kcet-ugcet-exam-pattern-previous-papers.html'] = '30 December 2026'

NEW['tg-icet-exam-pattern-previous-papers.html'] = dict(   # added 30 Dec 2026, from TGCHE's own TG ICET 2025 master paper
    exam='tg-icet', board='TGCHE', site='icet.tgche.ac.in', crumb='TG ICET', faq_asof='30 December 2026',
    title='TG ICET – Exam Pattern & Previous Year Question Papers with Answers | Learn with Anil',
    desc='TG ICET: 200 questions in 150 minutes (Analytical 75, Mathematical 75, Communication 50) and TGCHE\'s own 2025 paper with the marked answers.',
    h1='TG ICET: exam pattern and previous papers',
    lede='TGCHE publishes the TG ICET master question papers on icet.tgche.ac.in (Test Papers); the 2025 exam was held on 8 and 9 June 2025.',
    pdf='https://icet.tgche.ac.in/UI/TestPapers.aspx', pdfname='TG ICET test papers, icet.tgche.ac.in',
    sections=[
      ('TG ICET pattern', 'table', [
        ('Questions', '200 multiple-choice, 1 mark each'), ('Time', '150 minutes'),
        ('Sections', 'Analytical Ability 75, Mathematical Ability 75, Communication Ability 50'),
      ]),
      ('Previous papers on Learn with Anil', 'list', ['TG ICET 2025, 8 June 2025, Shifts 1 and 2, and 9 June 2025, Shift 1: 200 questions each with the answers marked in TGCHE\'s master papers.', 'TS ICET 2023, 26 May 2023, Shift 1: 200 questions with the answers marked in TSCHE\'s master paper.']),
    ],
    faqs=[
      ('How many questions are there in TG ICET?', '200 multiple-choice questions in 150 minutes: Analytical 75, Mathematical 75 and Communication 50.'),
      ('Where are the official TG ICET papers?', 'TGCHE publishes them on icet.tgche.ac.in under Test Papers.'),
    ])
ASOF_PAGE['tg-icet-exam-pattern-previous-papers.html'] = '30 December 2026'

NEW['ailet-2027-answer-key-question-paper.html'] = dict(   # added 30 Dec 2026, from NLU Delhi's notices and booklet
    exam='ailet', board='NLU Delhi', site='nationallawuniversitydelhi.in', crumb='AILET 2027', faq_asof='30 December 2026',
    title='AILET 2027 – Exam Date, Final Answer Key & Question Paper with Answers | Learn with Anil',
    desc='AILET 2027 was held on 13 December 2026; NLU Delhi published the final answer key on 17 December 2026. Practise the B.A.LL.B. paper with answers.',
    h1='AILET 2027: final key and question paper',
    lede='NLU Delhi held AILET 2027 on 13 December 2026 and published the final answer keys and question booklets on 17 December 2026.',
    pdf='https://nationallawuniversitydelhi.in/ballb/answer-key.html', pdfname='AILET 2027 B.A.LL.B. booklets and keys, NLU Delhi',
    sections=[
      ('AILET 2027 at a glance', 'table', [
        ('Exam date', '13 December 2026'), ('Final answer key', '17 December 2026'), ('Result', '17 December 2026'),
        ('B.A.LL.B. paper', '150 questions, 120 minutes: English 50, GK 30, Logical Reasoning 70'),
      ]),
      ('Previous papers on Learn with Anil', 'list', ['AILET 2027 B.A.LL.B. Set A with NLU Delhi\'s final answers (question 59 withdrawn).']),
    ],
    faqs=[
      ('When was AILET 2027 held?', 'On 13 December 2026. NLU Delhi published the final answer keys and the results on 17 December 2026.'),
      ('Where can I practise the AILET 2027 paper?', 'On Learn with Anil: the B.A.LL.B. paper with NLU Delhi\'s final answers and explanations.'),
    ])
ASOF_PAGE['ailet-2027-answer-key-question-paper.html'] = '30 December 2026'

NEW['jkssb-constable-exam-2026-answer-key.html'] = dict(   # added 30 Dec 2026, from JKSSB's own notices and 2024 paper (jkssb.nic.in)
    exam='jk-police-constable', board='JKSSB', site='jkssb.nic.in', crumb='JKSSB Constable', faq_asof='30 December 2026',
    title='JKSSB Constable Exam 2026 – Answer Key Dates & Previous Paper with Answers | Learn with Anil',
    desc='JKSSB held the Constable (Executive) exam on 13 December 2026 and Constable (Armed/IRP/SDRF) on 20 December 2026 and posted provisional '
         'answer keys; practise the 2024 Constable paper with JKSSB\'s final answers.',
    h1='JKSSB Constable: 2026 exams and previous paper',
    lede='JKSSB posted provisional answer keys for the Constable (Executive) exam of 13 December 2026 and the Constable (Armed/IRP/SDRF) exam of 20 December 2026 on jkssb.nic.in.',
    pdf='https://jkssb.nic.in/Whatsnew.html', pdfname="What's New, jkssb.nic.in",
    sections=[
      ('Constable exams at a glance', 'table', [
        ('Constable (Executive)', '13 December 2026, provisional key posted'),
        ('Constable (Armed/IRP/SDRF)', '20 December 2026, provisional key posted'),
        ('2024 exam', '1 December 2024: 100 questions, 120 minutes, ¼ mark negative'),
      ]),
      ('Previous paper on Learn with Anil', 'list', ['Constable 2024 (Series A) with JKSSB\'s final answer key of 15 January 2025.']),
    ],
    faqs=[
      ('When was the JKSSB Constable exam held in 2026?', 'Constable (Executive) on 13 December 2026 and Constable (Armed/IRP/SDRF) on 20 December 2026.'),
      ('What is the JKSSB Constable exam pattern?', 'The 2024 paper had 100 multiple-choice questions in 120 minutes, with a quarter mark deducted for each wrong answer.'),
    ])
ASOF_PAGE['jkssb-constable-exam-2026-answer-key.html'] = '30 December 2026'


NEW['wbpsc-clerkship-2024-answer-key-question-paper.html'] = dict(   # added 30 Dec 2026, from WBPSC's own booklets and key of 28 Dec 2026
    exam='wbpsc-clerkship', board='WBPSC', site='psc.wb.gov.in', crumb='WBPSC Clerkship', faq_asof='30 December 2026',
    title='WBPSC Clerkship 2024 Answer Key & Question Papers (Part-I) | Learn with Anil',
    desc='WBPSC Clerkship (Part-I) 2024: question papers of all 3 sessions (26–27 December 2026) with WBPSC\'s answer key of 28 December 2026, and the exam pattern.',
    h1='WBPSC Clerkship 2024: answer key and question papers',
    lede='WBPSC held the Clerkship Examination (Part-I), 2024 (Advt. No. 13/2024) in three sessions on 26 and 27 December 2026 and published the question papers and answer keys on 28–29 December 2026; candidates can report discrepancies from 30 December 2026 to 1 January 2027.',
    pdf='https://psc.wb.gov.in/answer_key.jsp', pdfname='WBPSC answer keys, psc.wb.gov.in',
    sections=[
      ('Clerkship (Part-I) pattern', 'table', [
        ('Questions', '100 objective questions, 1 mark each'), ('Time', '1½ hours (90 minutes)'),
        ('Subjects', 'English, General Studies and Arithmetic'), ('Negative marking', '0.25 mark for each wrong answer'),
      ]),
      ('Previous papers on Learn with Anil', 'list', ['WBPSC Clerkship (Part-I) 2024, Sessions I, II and III (Series A): 100 questions each with WBPSC\'s answer key of 28 December 2026.']),
    ],
    faqs=[
      ('When was the WBPSC Clerkship 2024 Part-I exam held?', 'In three sessions on 26 and 27 December 2026. WBPSC published the answer keys on 28 December 2026.'),
      ('How can I report a wrong answer in the WBPSC Clerkship key?', 'WBPSC asked candidates to report discrepancies through the link on its website between 30 December 2026 and 1 January 2027, giving the booklet series and question number.'),
    ])
ASOF_PAGE['wbpsc-clerkship-2024-answer-key-question-paper.html'] = '30 December 2026'

NEW['wbcs-prelims-2024-final-answer-key-question-paper.html'] = dict(   # added 30 Dec 2026, from WBPSC's own booklet and final key of 27 Aug 2026
    exam='wbcs', board='WBPSC', site='psc.wb.gov.in', crumb='WBCS Prelims', faq_asof='30 December 2026',
    title='WBCS Prelims 2024 Final Answer Key & Question Paper | Learn with Anil',
    desc='WBCS (Exe) etc. Preliminary 2024 (held 14 June 2026): WBPSC\'s question paper with the final answer keys of 27 August 2026, and the exam pattern.',
    h1='WBCS Prelims 2024: final answer key and question paper',
    lede='WBPSC held the W.B.C.S. (Exe) etc. Preliminary Examination, 2024 (Advt. No. 08/2024) on 14 June 2026 and published the final answer keys on 27 August 2026.',
    pdf='https://psc.wb.gov.in/answer_key.jsp', pdfname='WBPSC answer keys, psc.wb.gov.in',
    sections=[
      ('WBCS Prelims pattern', 'table', [
        ('Questions', '200 objective questions, 1 mark each'), ('Time', '2½ hours (150 minutes)'),
        ('Areas', 'English, General Science, Current Events, History of India, Geography of India, Indian Polity & Economy, Indian National Movement, General Mental Ability'),
        ('Negative marking', '0.25 mark for each wrong answer'),
      ]),
      ('Previous papers on Learn with Anil', 'list', ['WBCS Prelims 2024 (Series A): 198 questions with WBPSC\'s final answer keys; Q10 and Q192 were cancelled.']),
    ],
    faqs=[
      ('When was the WBCS Prelims 2024 held?', 'On 14 June 2026. WBPSC published the final answer keys on 27 August 2026.'),
      ('Is there negative marking in WBCS Prelims?', 'Yes. The question booklet says 0.25 mark is deducted for each wrong answer.'),
    ])
ASOF_PAGE['wbcs-prelims-2024-final-answer-key-question-paper.html'] = '30 December 2026'
