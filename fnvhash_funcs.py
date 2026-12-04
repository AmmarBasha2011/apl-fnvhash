"""مولّد تلقائياً — مكتبة fnvhash لـ APL.

مكتبة fnvhash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fnvhash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FNVHASH_FUNCS = {
    "فنفهاش_فنف": "fnvhash.fnv",
    "فنفهاش_فنف_0_32": "fnvhash.fnv0_32",
    "فنفهاش_فنف_0_64": "fnvhash.fnv0_64",
    "فنفهاش_فنف_1_32": "fnvhash.fnv1_32",
    "فنفهاش_فنف_1_64": "fnvhash.fnv1_64",
    "فنفهاش_فنف_1_ا_32": "fnvhash.fnv1a_32",
    "فنفهاش_فنف_1_ا_64": "fnvhash.fnv1a_64",
    "فنفهاش_فنفا": "fnvhash.fnva",
}

FNVHASH_CONSTS = {
    "فنفهاش_FNV0_32_INIT": "fnvhash.FNV0_32_INIT",
    "فنفهاش_FNV0_64_INIT": "fnvhash.FNV0_64_INIT",
    "فنفهاش_FNV1_32A_INIT": "fnvhash.FNV1_32A_INIT",
    "فنفهاش_FNV1_32_INIT": "fnvhash.FNV1_32_INIT",
    "فنفهاش_FNV1_64A_INIT": "fnvhash.FNV1_64A_INIT",
    "فنفهاش_FNV1_64_INIT": "fnvhash.FNV1_64_INIT",
    "فنفهاش_FNV_32_PRIME": "fnvhash.FNV_32_PRIME",
    "فنفهاش_FNV_64_PRIME": "fnvhash.FNV_64_PRIME",
}

IMPORT_MODULES = ['fnvhash']
IMPORT_CHECK = r"(?<![\w.])(?:fnvhash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FNVHASH_HELP = [
    "# fnvhash - مكتبة fnvhash للغة APL",
]

_FNVHASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fnvhash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FNVHASH_CONSTS:
        return FNVHASH_CONSTS[word]
    if word in FNVHASH_FUNCS:
        return FNVHASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FNVHASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FNVHASH_TOKEN.sub(_fnvhash_replace, text)
