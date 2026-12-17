"""مولّد تلقائياً — مكتبة mibz2 لـ APL.

مكتبة mibz2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mibz2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MIBZ2_FUNCS = {
    "ميبز_2_BZ_2_ريدير": "mibz2.BZ2Reader",
    "ميبز_2_BZ_2_ريدير_أغلق": "mibz2.BZ2Reader.close",
    "ميبز_2_BZ_2_ريدير_اقرأ": "mibz2.BZ2Reader.read",
    "ميبز_2_BZ_2_ريدير_ريدابل": "mibz2.BZ2Reader.readable",
    "ميبز_2_BZ_2_ريدير_ريدال": "mibz2.BZ2Reader.readall",
    "ميبز_2_BZ_2_ريدير_ريدلين": "mibz2.BZ2Reader.readline",
    "ميبز_2_BZ_2_ريدير_ريدلينيس": "mibz2.BZ2Reader.readlines",
    "ميبز_2_BZ_2_ريدير_ريدينتو": "mibz2.BZ2Reader.readinto",
    "ميبز_2_افتح": "mibz2.open",
}

MIBZ2_CONSTS = {
    "ميبز_2_TYPE_تشيكينج": "mibz2.TYPE_CHECKING",
}

IMPORT_MODULES = ['mibz2']
IMPORT_CHECK = r"(?<![\w.])(?:mibz2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MIBZ2_HELP = [
    "# mibz2 - مكتبة mibz2 للغة APL",
]

_MIBZ2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mibz2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MIBZ2_CONSTS:
        return MIBZ2_CONSTS[word]
    if word in MIBZ2_FUNCS:
        return MIBZ2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MIBZ2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MIBZ2_TOKEN.sub(_mibz2_replace, text)
