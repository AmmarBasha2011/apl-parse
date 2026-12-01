"""مولّد تلقائياً — مكتبة parse لـ APL.

التحليل بقوالب النصوص.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية parse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARSE_FUNCS = {
    "باراس_بارس": "parse.parse",
    "باراس_بارسير": "parse.Parser",
    "باراس_بارسير_بارس": "parse.Parser.parse",
    "باراس_بارسير_سيرتش": "parse.Parser.search",
    "باراس_بارسير_فيندال": "parse.Parser.findall",
    "باراس_بارسير_يفالوات_نتيجة": "parse.Parser.evaluate_result",
    "باراس_بيرسينتاج": "parse.percentage",
    "باراس_تاريخ_كونفيرت": "parse.date_convert",
    "باراس_تو_كثير_فيلدس": "parse.TooManyFields",
    "باراس_ثابت_تز_وفسيت": "parse.FixedTzOffset",
    "باراس_ثابت_تز_وفسيت_تزنام": "parse.FixedTzOffset.tzname",
    "باراس_ثابت_تز_وفسيت_دست": "parse.FixedTzOffset.dst",
    "باراس_ثابت_تز_وفسيت_وتكوفسيت": "parse.FixedTzOffset.utcoffset",
    "باراس_جلب_ريجيكس_فور_تاريخ_ووقت_فورمات": "parse.get_regex_for_datetime_format",
    "باراس_ريبيتيد_اسم_خطأ": "parse.RepeatedNameError",
    "باراس_سترف_تاريخ_كونفيرت": "parse.strf_date_convert",
    "باراس_سيرتش": "parse.search",
    "باراس_صحيح_كونفيرت": "parse.int_convert",
    "باراس_طابق": "parse.Match",
    "باراس_طابق_يفالوات_نتيجة": "parse.Match.evaluate_result",
    "باراس_فيندال": "parse.findall",
    "باراس_كومبيل": "parse.compile",
    "باراس_كونفيرت_أول": "parse.convert_first",
    "باراس_نتيجة": "parse.Result",
    "باراس_نتيجة_مكرر": "parse.ResultIterator",
    "باراس_نتيجة_مكرر_التالي": "parse.ResultIterator.next",
    "باراس_ويث_باتيرن": "parse.with_pattern",
    "باراس_يكستراكت_فورمات": "parse.extract_format",
}

PARSE_CONSTS = {
    "باراس_ALL_مونثس_PAT": "parse.ALL_MONTHS_PAT",
    "باراس_AM_PAT": "parse.AM_PAT",
    "باراس_DAYS_PAT": "parse.DAYS_PAT",
    "باراس_TIME_PAT": "parse.TIME_PAT",
    "باراس_TZ_PAT": "parse.TZ_PAT",
    "باراس_صحيح_كونفيرت_CHARS": "parse.int_convert.CHARS",
    "باراس_مونثس_PAT": "parse.MONTHS_PAT",
}

IMPORT_MODULES = ['parse']
IMPORT_CHECK = r"(?<![\w.])(?:parse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARSE_HELP = [
    "# parse - التحليل بقوالب النصوص",
]

_PARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _parse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARSE_CONSTS:
        return PARSE_CONSTS[word]
    if word in PARSE_FUNCS:
        return PARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARSE_TOKEN.sub(_parse_replace, text)
