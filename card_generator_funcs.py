"""مولّد تلقائياً — مكتبة card_generator لـ APL.

مكتبة card_generator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية card_generator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CARD_GENERATOR_FUNCS = {
    "كارد_جينيراتور_كارد_جينيراتور_كارد_جينيراتور": "card_generator.card_generator.CardGenerator",
    "كارد_جينيراتور_كارد_جينيراتور_كارد_جينيراتور_جينيرات": "card_generator.card_generator.CardGenerator.generate",
    "كارد_جينيراتور_كارد_جينيراتور_كارد_جينيراتور_فورمات_كارد_رقم": "card_generator.card_generator.CardGenerator.format_card_number",
    "كارد_جينيراتور_كارد_فاليداتور_كارد_فاليداتور": "card_generator.card_validator.CardValidator",
    "كارد_جينيراتور_كارد_فاليداتور_كارد_فاليداتور_جلب_بين_معلومات": "card_generator.card_validator.CardValidator.get_bin_info",
    "كارد_جينيراتور_كارد_فاليداتور_كارد_فاليداتور_هل_لوهن_فاليد": "card_generator.card_validator.CardValidator.is_luhn_valid",
}

CARD_GENERATOR_CONSTS = {
}

IMPORT_MODULES = ['card_generator', 'card_generator.card_generator', 'card_generator.card_validator']
IMPORT_CHECK = r"(?<![\w.])(?:card_generator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CARD_GENERATOR_HELP = [
    "# card_generator - مكتبة card_generator للغة APL",
]

_CARD_GENERATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _card_generator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CARD_GENERATOR_CONSTS:
        return CARD_GENERATOR_CONSTS[word]
    if word in CARD_GENERATOR_FUNCS:
        return CARD_GENERATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CARD_GENERATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CARD_GENERATOR_TOKEN.sub(_card_generator_replace, text)
