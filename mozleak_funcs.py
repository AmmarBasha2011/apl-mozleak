"""مولّد تلقائياً — مكتبة mozleak لـ APL.

مكتبة mozleak للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mozleak، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOZLEAK_FUNCS = {
    "موزليك_اسان_A_سان_خطأ_بارسير": "mozleak.asan.ASanErrorParser",
    "موزليك_اسان_A_سان_خطأ_بارسير_اتريبوت": "mozleak.asan.ASanErrorParser.attribute",
    "موزليك_اسان_A_سان_خطأ_بارسير_تجاهل": "mozleak.asan.ASanErrorParser.discard",
    "موزليك_اسان_A_سان_خطأ_بارسير_سجل": "mozleak.asan.ASanErrorParser.log",
    "موزليك_اسان_A_سان_خطأ_بارسير_فلوش": "mozleak.asan.ASanErrorParser.flush",
    "موزليك_اسان_A_سان_خطأ_بارسير_مفتاح_من": "mozleak.asan.ASanErrorParser.key_of",
    "موزليك_لسان_LSAN_ليكس": "mozleak.lsan.LSANLeaks",
    "موزليك_لسان_LSAN_ليكس_بروسيس": "mozleak.lsan.LSANLeaks.process",
    "موزليك_لسان_LSAN_ليكس_سجل": "mozleak.lsan.LSANLeaks.log",
    "موزليك_لسان_LSAN_ليكس_ضبط_الويد": "mozleak.lsan.LSANLeaks.setAllowed",
    "موزليك_ليكلوج_بروسيس_سينجل_ليك_ملف": "mozleak.leaklog.process_single_leak_file",
    "موزليك_ليكلوج_بروسيس_ليك_سجل": "mozleak.leaklog.process_leak_log",
}

MOZLEAK_CONSTS = {
}

IMPORT_MODULES = ['mozleak', 'mozleak.asan', 'mozleak.leaklog', 'mozleak.lsan']
IMPORT_CHECK = r"(?<![\w.])(?:mozleak)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOZLEAK_HELP = [
    "# mozleak - مكتبة mozleak للغة APL",
]

_MOZLEAK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mozleak_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOZLEAK_CONSTS:
        return MOZLEAK_CONSTS[word]
    if word in MOZLEAK_FUNCS:
        return MOZLEAK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOZLEAK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOZLEAK_TOKEN.sub(_mozleak_replace, text)
