"""مولّد تلقائياً — مكتبة convcolors لـ APL.

مكتبة convcolors للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية convcolors، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONVCOLORS_FUNCS = {
    "كونفكولورس_رجب_إلى_كسيز": "convcolors.rgb_to_xyz",
    "كونفكولورس_رجب_إلى_لاب": "convcolors.rgb_to_lab",
    "كونفكولورس_كسيز_إلى_رجب": "convcolors.xyz_to_rgb",
    "كونفكولورس_كسيز_إلى_لاب": "convcolors.xyz_to_lab",
    "كونفكولورس_لاب_إلى_رجب": "convcolors.lab_to_rgb",
    "كونفكولورس_لاب_إلى_كسيز": "convcolors.lab_to_xyz",
}

CONVCOLORS_CONSTS = {
}

IMPORT_MODULES = ['convcolors']
IMPORT_CHECK = r"(?<![\w.])(?:convcolors)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONVCOLORS_HELP = [
    "# convcolors - مكتبة convcolors للغة APL",
]

_CONVCOLORS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _convcolors_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONVCOLORS_CONSTS:
        return CONVCOLORS_CONSTS[word]
    if word in CONVCOLORS_FUNCS:
        return CONVCOLORS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONVCOLORS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONVCOLORS_TOKEN.sub(_convcolors_replace, text)
