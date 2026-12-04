"""مولّد تلقائياً — مكتبة aioresponses لـ APL.

مكتبة aioresponses للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aioresponses، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIORESPONSES_FUNCS = {
    "يوريسبونسيس_كور_رد_نداء_نتيجة": "aioresponses.core.CallbackResult",
    "يوريسبونسيس_كور_ريكويست_استدعاء": "aioresponses.core.RequestCall",
    "يوريسبونسيس_كور_ريكويست_طابق": "aioresponses.core.RequestMatch",
    "يوريسبونسيس_كور_ريكويست_طابق_بويلد_ريسبونس": "aioresponses.core.RequestMatch.build_response",
    "يوريسبونسيس_كور_ريكويست_طابق_طابق": "aioresponses.core.RequestMatch.match",
    "يوريسبونسيس_كور_ريكويست_طابق_طابق_ريجيكسب": "aioresponses.core.RequestMatch.match_regexp",
    "يوريسبونسيس_كور_ريكويست_طابق_طابق_نص": "aioresponses.core.RequestMatch.match_str",
    "يوريسبونسيس_كور_يوريسبونسيس": "aioresponses.core.aioresponses",
    "يوريسبونسيس_كور_يوريسبونسيس_أضف": "aioresponses.core.aioresponses.add",
    "يوريسبونسيس_كور_يوريسبونسيس_إيقاف": "aioresponses.core.aioresponses.stop",
    "يوريسبونسيس_كور_يوريسبونسيس_احذف": "aioresponses.core.aioresponses.delete",
    "يوريسبونسيس_كور_يوريسبونسيس_اسيرت_أي_استدعاء": "aioresponses.core.aioresponses.assert_any_call",
    "يوريسبونسيس_كور_يوريسبونسيس_اسيرت_كاليد": "aioresponses.core.aioresponses.assert_called",
    "يوريسبونسيس_كور_يوريسبونسيس_اسيرت_كاليد_ونك": "aioresponses.core.aioresponses.assert_called_once",
    "يوريسبونسيس_كور_يوريسبونسيس_اسيرت_كاليد_ونك_ويث": "aioresponses.core.aioresponses.assert_called_once_with",
    "يوريسبونسيس_كور_يوريسبونسيس_اسيرت_كاليد_ويث": "aioresponses.core.aioresponses.assert_called_with",
    "يوريسبونسيس_كور_يوريسبونسيس_اسيرت_نوت_كاليد": "aioresponses.core.aioresponses.assert_not_called",
    "يوريسبونسيس_كور_يوريسبونسيس_امسح": "aioresponses.core.aioresponses.clear",
    "يوريسبونسيس_كور_يوريسبونسيس_باتش": "aioresponses.core.aioresponses.patch",
    "يوريسبونسيس_كور_يوريسبونسيس_بدء": "aioresponses.core.aioresponses.start",
    "يوريسبونسيس_كور_يوريسبونسيس_بوت": "aioresponses.core.aioresponses.put",
    "يوريسبونسيس_كور_يوريسبونسيس_بوست": "aioresponses.core.aioresponses.post",
    "يوريسبونسيس_كور_يوريسبونسيس_جلب": "aioresponses.core.aioresponses.get",
    "يوريسبونسيس_كور_يوريسبونسيس_خيارات": "aioresponses.core.aioresponses.options",
    "يوريسبونسيس_كور_يوريسبونسيس_رأس": "aioresponses.core.aioresponses.head",
    "يوريسبونسيس_كور_يوريسبونسيس_طابق": "aioresponses.core.aioresponses.match",
    "يوريسبونسيس_كور_يوريسبونسيس_هل_استثناء": "aioresponses.core.aioresponses.is_exception",
    "يوريسبونسيس_كومبات_تدفق_ريدير_فاكتوري": "aioresponses.compat.stream_reader_factory",
    "يوريسبونسيس_كومبات_ميرج_بارامس": "aioresponses.compat.merge_params",
    "يوريسبونسيس_كومبات_نورماليز_ورل": "aioresponses.compat.normalize_url",
}

AIORESPONSES_CONSTS = {
}

IMPORT_MODULES = ['aioresponses', 'aioresponses.compat', 'aioresponses.core']
IMPORT_CHECK = r"(?<![\w.])(?:aioresponses)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIORESPONSES_HELP = [
    "# aioresponses - مكتبة aioresponses للغة APL",
]

_AIORESPONSES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aioresponses_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIORESPONSES_CONSTS:
        return AIORESPONSES_CONSTS[word]
    if word in AIORESPONSES_FUNCS:
        return AIORESPONSES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIORESPONSES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIORESPONSES_TOKEN.sub(_aioresponses_replace, text)
