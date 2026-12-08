"""مولّد تلقائياً — مكتبة hieudzbahon لـ APL.

مكتبة hieudz للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hieudz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HIEUDZBAHON_FUNCS = {
    "هيودز_كود": "hieudz.code",
    "هيودز_كور_بويتشونج": "hieudz.core.boichung",
    "هيودز_كور_تاتشدس": "hieudz.core.tachds",
    "هيودز_كور_تامجياك": "hieudz.core.tamgiac",
    "هيودز_كور_داونجوك": "hieudz.core.daonguoc",
    "هيودز_كور_دينهجيانج": "hieudz.core.dinhgiang",
    "هيودز_كور_سونجوينتو": "hieudz.core.songuyento",
    "هيودز_كور_سوهونهاو": "hieudz.core.sohoanhao",
    "هيودز_كور_فانتيتش": "hieudz.core.phantich",
    "هيودز_كور_نجوينتو": "hieudz.core.nguyento",
    "هيودز_كور_وكتشونج": "hieudz.core.uocchung",
    "هيودز_كور_وكلونهات": "hieudz.core.uoclonnhat",
    "هيودز_هيلب": "hieudz.help",
}

HIEUDZBAHON_CONSTS = {
}

IMPORT_MODULES = ['hieudz', 'hieudz.core']
IMPORT_CHECK = r"(?<![\w.])(?:hieudz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HIEUDZBAHON_HELP = [
    "# hieudzbahon - مكتبة hieudz للغة APL",
]

_HIEUDZBAHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hieudzbahon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HIEUDZBAHON_CONSTS:
        return HIEUDZBAHON_CONSTS[word]
    if word in HIEUDZBAHON_FUNCS:
        return HIEUDZBAHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HIEUDZBAHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HIEUDZBAHON_TOKEN.sub(_hieudzbahon_replace, text)
