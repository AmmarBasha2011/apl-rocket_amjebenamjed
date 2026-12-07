"""مولّد تلقائياً — مكتبة rocket_amjebenamjed لـ APL.

مكتبة rocket للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rocket، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROCKET_AMJEBENAMJED_FUNCS = {
    "روكيت_روكيت_روكيت": "rocket.rocket.Rocket",
    "روكيت_روكيت_روكيت_جلب_ديستانك": "rocket.rocket.Rocket.get_distance",
    "روكيت_روكيت_روكيت_موف_روكيت": "rocket.rocket.Rocket.move_rocket",
    "روكيت_روكيت_سيركل_روكيت": "rocket.rocket.CircleRocket",
    "روكيت_روكيت_سيركل_روكيت_جلب_اري": "rocket.rocket.CircleRocket.get_area",
    "روكيت_روكيت_سيركل_روكيت_جلب_سيركومفيرينك": "rocket.rocket.CircleRocket.get_circumference",
    "روكيت_روكيت_شوتل": "rocket.rocket.Shuttle",
}

ROCKET_AMJEBENAMJED_CONSTS = {
}

IMPORT_MODULES = ['rocket', 'rocket.rocket']
IMPORT_CHECK = r"(?<![\w.])(?:rocket)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROCKET_AMJEBENAMJED_HELP = [
    "# rocket_amjebenamjed - مكتبة rocket للغة APL",
]

_ROCKET_AMJEBENAMJED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rocket_amjebenamjed_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROCKET_AMJEBENAMJED_CONSTS:
        return ROCKET_AMJEBENAMJED_CONSTS[word]
    if word in ROCKET_AMJEBENAMJED_FUNCS:
        return ROCKET_AMJEBENAMJED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROCKET_AMJEBENAMJED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROCKET_AMJEBENAMJED_TOKEN.sub(_rocket_amjebenamjed_replace, text)
