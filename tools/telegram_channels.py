"""Telegram channels of Learn with Anil, one per exam family (Anil, 30 Nov 2026: "in future I have other exams also, so I need
different channels or groups for different exams"; he chose one channel per exam family).

Channels, not groups: subscribers cannot see each other, so students' phone numbers stay private (his 30 Nov condition).
The main channel @learn_with_anil06 stays for all exams (it is linked from YouTube, Instagram and the site's structured data).

To add a family: create the channel in Telegram, put its public link in CHANNELS[family]['url'], map its exam ids in FAMILY,
rebuild and publish. Pages of an exam whose family has no channel yet link to the main channel.
"""
MAIN = 'https://t.me/learn_with_anil06'

CHANNELS = {
    'ts-police': {'name': 'Learn with Anil | TS Police SI & Constable', 'url': ''},   # set the t.me link once the channel exists
}

FAMILY = {
    'ts-police-si': 'ts-police',
    'ts-police-constable': 'ts-police',
}


def url_for(exam_id):
    fam = FAMILY.get(exam_id)
    return (CHANNELS.get(fam) or {}).get('url') or MAIN


def has_own(exam_id):
    return url_for(exam_id) != MAIN
