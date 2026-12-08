"""مولّد تلقائياً — مكتبة eve_negotiable_auth لـ APL.

مكتبة eve_negotiable_auth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية eve_negotiable_auth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EVE_NEGOTIABLE_AUTH_FUNCS = {
    "يف_نيجوتيابل_اوث_نيجوتيابل_اوث_نيجوتيابل_اوث": "eve_negotiable_auth.negotiable_auth.NegotiableAuth",
    "يف_نيجوتيابل_اوث_نيجوتيابل_اوث_نيجوتيابل_اوث_اوثوريزيد": "eve_negotiable_auth.negotiable_auth.NegotiableAuth.authorized",
    "يف_نيجوتيابل_اوث_نيجوتيابل_اوث_نيجوتيابل_اوث_اوثينتيكات": "eve_negotiable_auth.negotiable_auth.NegotiableAuth.authenticate",
    "يف_نيجوتيابل_اوث_نيجوتيابل_اوث_نيجوتيابل_اوث_بروسيس_كليمس": "eve_negotiable_auth.negotiable_auth.NegotiableAuth.process_claims",
    "يف_نيجوتيابل_اوث_نيجوتيابل_اوث_نيجوتيابل_اوث_تشيك_اوث": "eve_negotiable_auth.negotiable_auth.NegotiableAuth.check_auth",
    "يف_نيجوتيابل_اوث_نيجوتيابل_اوث_نيجوتيابل_اوث_جلب_اوث_كليمس": "eve_negotiable_auth.negotiable_auth.NegotiableAuth.get_auth_claims",
    "يف_نيجوتيابل_اوث_نيجوتيابل_اوث_نيجوتيابل_اوث_جلب_اوث_يسوي": "eve_negotiable_auth.negotiable_auth.NegotiableAuth.get_auth_issue",
    "يف_نيجوتيابل_اوث_نيجوتيابل_اوث_نيجوتيابل_اوث_ضبط_اوث_كليمس": "eve_negotiable_auth.negotiable_auth.NegotiableAuth.set_auth_claims",
    "يف_نيجوتيابل_اوث_نيجوتيابل_اوث_نيجوتيابل_اوث_ضبط_اوث_يسوي": "eve_negotiable_auth.negotiable_auth.NegotiableAuth.set_auth_issue",
}

EVE_NEGOTIABLE_AUTH_CONSTS = {
}

IMPORT_MODULES = ['eve_negotiable_auth', 'eve_negotiable_auth.negotiable_auth']
IMPORT_CHECK = r"(?<![\w.])(?:eve_negotiable_auth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EVE_NEGOTIABLE_AUTH_HELP = [
    "# eve_negotiable_auth - مكتبة eve_negotiable_auth للغة APL",
]

_EVE_NEGOTIABLE_AUTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _eve_negotiable_auth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EVE_NEGOTIABLE_AUTH_CONSTS:
        return EVE_NEGOTIABLE_AUTH_CONSTS[word]
    if word in EVE_NEGOTIABLE_AUTH_FUNCS:
        return EVE_NEGOTIABLE_AUTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EVE_NEGOTIABLE_AUTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EVE_NEGOTIABLE_AUTH_TOKEN.sub(_eve_negotiable_auth_replace, text)
