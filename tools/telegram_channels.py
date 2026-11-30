"""Learn with Anil channels (Telegram and WhatsApp), one per exam family (Anil, 30 Nov 2026: "in future I have other exams
also, so I need different channels or groups for different exams"; he chose one channel per exam family).

Channels, not groups: followers cannot see each other, so students' phone numbers stay private (his 30 Nov condition).
Telegram Web would not log in on 30 Nov, so the first family channel was made on WhatsApp ("try same in whatapp").
The main Telegram channel @learn_with_anil06 stays for all exams (it is linked from YouTube, Instagram and the site's
structured data).

To add a family: create the channel, put its link in CHANNELS[family] ('whatsapp' and/or 'url' for Telegram), map its exam
ids in FAMILY, rebuild and publish. A family with a WhatsApp channel gets WhatsApp follow buttons; otherwise its pages link
to its Telegram channel, or to the main Telegram channel.
"""
MAIN = 'https://t.me/learn_with_anil06'

CHANNELS = {
    'police': {   # AP & TS Police SI and Constable (Anil, 30 Nov 2026: "add all the registered SI and Constable students of AP & TG")
        'name': 'Learn with Anil | AP & TS Police SI & Constable',
        'url': '',   # Telegram (not made yet)
        'whatsapp': 'https://whatsapp.com/channel/0029VbEZc1PAojYxyBcqML2g',   # created 30 Nov 2026
    },
}

FAMILY = {
    'ts-police-si': 'police',
    'ts-police-constable': 'police',
    'ap-police-si': 'police',
    'ap-police-constable': 'police',
}


def url_for(exam_id):
    """Telegram link for an exam: its family channel, else the main channel."""
    fam = FAMILY.get(exam_id)
    return (CHANNELS.get(fam) or {}).get('url') or MAIN


def wa_for(exam_id):
    """WhatsApp channel link for an exam's family, or '' if the family has none."""
    fam = FAMILY.get(exam_id)
    return (CHANNELS.get(fam) or {}).get('whatsapp') or ''


def has_own(exam_id):
    return url_for(exam_id) != MAIN or bool(wa_for(exam_id))
