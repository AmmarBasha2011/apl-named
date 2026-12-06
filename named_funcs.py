"""مولّد تلقائياً — مكتبة named لـ APL.

مكتبة named للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية named، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NAMED_FUNCS = {
    "ناميد_كور_جلب_اسم": "named.core.get_name",
    "ناميد_كور_جلب_مودول": "named.core.get_module",
    "ناميد_كور_جلب_نوع_اسم": "named.core.get_type_name",
    "ناميد_كور_جلب_نوع_مودول": "named.core.get_type_module",
    "ناميد_كور_ضبط_اسم": "named.core.set_name",
    "ناميد_كور_ضبط_مودول": "named.core.set_module",
    "ناميد_كور_ضبط_نوع_اسم": "named.core.set_type_name",
    "ناميد_كور_ضبط_نوع_مودول": "named.core.set_type_module",
    "ناميد_كور_مودوليد": "named.core.Moduled",
    "ناميد_كور_ناميد": "named.core.Named",
    "ناميد_كور_هل_مودوليد": "named.core.is_moduled",
    "ناميد_كور_هل_ناميد": "named.core.is_named",
}

NAMED_CONSTS = {
    "ناميد_NAME": "named.NAME",
    "ناميد_كور_NAME": "named.core.NAME",
    "ناميد_كور_مودول": "named.core.MODULE",
    "ناميد_مودول": "named.MODULE",
}

IMPORT_MODULES = ['named', 'named.core']
IMPORT_CHECK = r"(?<![\w.])(?:named)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NAMED_HELP = [
    "# named - مكتبة named للغة APL",
]

_NAMED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _named_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NAMED_CONSTS:
        return NAMED_CONSTS[word]
    if word in NAMED_FUNCS:
        return NAMED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NAMED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NAMED_TOKEN.sub(_named_replace, text)
