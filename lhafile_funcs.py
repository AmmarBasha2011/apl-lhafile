"""مولّد تلقائياً — مكتبة lhafile لـ APL.

مكتبة lhafile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lhafile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LHAFILE_FUNCS = {
    "لهافيل_لهافيل_اميجا_بروتيكتيون": "lhafile.lhafile.amiga_protection",
    "لهافيل_لهافيل_باد_لهافيل": "lhafile.lhafile.BadLhafile",
    "لهافيل_لهافيل_لها_معلومات": "lhafile.lhafile.LhaInfo",
    "لهافيل_لهافيل_لها_معلومات_هل_دير": "lhafile.lhafile.LhaInfo.is_dir",
    "لهافيل_لهافيل_لها_ملف": "lhafile.lhafile.LhaFile",
    "لهافيل_لهافيل_لها_ملف_اقرأ": "lhafile.lhafile.LhaFile.read",
    "لهافيل_لهافيل_لها_ملف_لهانام": "lhafile.lhafile.LhaFile.lhaname",
    "لهافيل_لهافيل_لها_ملف_ناميليست": "lhafile.lhafile.LhaFile.namelist",
    "لهافيل_لهافيل_لها_ملف_ينفوليست": "lhafile.lhafile.LhaFile.infolist",
    "لهافيل_لهافيل_هل_لهافيل": "lhafile.lhafile.is_lhafile",
    "لهافيل_لهافيل_ورد": "lhafile.lhafile.ord",
    "لهافيل_لهافيل_ونباك": "lhafile.lhafile.unpack",
}

LHAFILE_CONSTS = {
    "لهافيل_OS_ID_AMIGA": "lhafile.OS_ID_AMIGA",
    "لهافيل_لهافيل_OS_ID_AMIGA": "lhafile.lhafile.OS_ID_AMIGA",
}

IMPORT_MODULES = ['lhafile', 'lhafile.lhafile']
IMPORT_CHECK = r"(?<![\w.])(?:lhafile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LHAFILE_HELP = [
    "# lhafile - مكتبة lhafile للغة APL",
]

_LHAFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lhafile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LHAFILE_CONSTS:
        return LHAFILE_CONSTS[word]
    if word in LHAFILE_FUNCS:
        return LHAFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LHAFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LHAFILE_TOKEN.sub(_lhafile_replace, text)
