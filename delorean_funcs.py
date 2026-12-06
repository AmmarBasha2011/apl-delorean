"""مولّد تلقائياً — مكتبة delorean لـ APL.

مكتبة delorean للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية delorean، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DELOREAN_FUNCS = {
    "ديلورين_تيميزونيس_تيميزون": "delorean.timezones.timezone",
    "ديلورين_داتيس_تاريخ_ووقت_تيميزون": "delorean.dates.datetime_timezone",
    "ديلورين_داتيس_جلب_إجمالي_ثانية": "delorean.dates.get_total_second",
    "ديلورين_داتيس_ديلورين": "delorean.dates.Delorean",
    "ديلورين_داتيس_ديلورين_ترونكات": "delorean.dates.Delorean.truncate",
    "ديلورين_داتيس_ديلورين_ريبلاك": "delorean.dates.Delorean.replace",
    "ديلورين_داتيس_ديلورين_شيفت": "delorean.dates.Delorean.shift",
    "ديلورين_داتيس_ديلورين_فورمات_تاريخ_ووقت": "delorean.dates.Delorean.format_datetime",
    "ديلورين_داتيس_ديلورين_نو": "delorean.dates.Delorean.now",
    "ديلورين_داتيس_ديلورين_هومانيز": "delorean.dates.Delorean.humanize",
    "ديلورين_داتيس_ديلورين_وتكنو": "delorean.dates.Delorean.utcnow",
    "ديلورين_داتيس_لوكاليز": "delorean.dates.localize",
    "ديلورين_داتيس_موف_تاريخ_ووقت_أسبوع": "delorean.dates.move_datetime_week",
    "ديلورين_داتيس_موف_تاريخ_ووقت_ثانية": "delorean.dates.move_datetime_second",
    "ديلورين_داتيس_موف_تاريخ_ووقت_دقيقة": "delorean.dates.move_datetime_minute",
    "ديلورين_داتيس_موف_تاريخ_ووقت_ساعة": "delorean.dates.move_datetime_hour",
    "ديلورين_داتيس_موف_تاريخ_ووقت_سنة": "delorean.dates.move_datetime_year",
    "ديلورين_داتيس_موف_تاريخ_ووقت_شهر": "delorean.dates.move_datetime_month",
    "ديلورين_داتيس_موف_تاريخ_ووقت_ناميدي": "delorean.dates.move_datetime_namedday",
    "ديلورين_داتيس_موف_تاريخ_ووقت_يوم": "delorean.dates.move_datetime_day",
    "ديلورين_داتيس_نورماليز": "delorean.dates.normalize",
    "ديلورين_داتيس_هل_تاريخ_ووقت_نيف": "delorean.dates.is_datetime_naive",
    "ديلورين_داتيس_هل_تاريخ_ووقت_ينستانك": "delorean.dates.is_datetime_instance",
    "ديلورين_يكسيبتيونس_ديلورين_خطأ": "delorean.exceptions.DeloreanError",
    "ديلورين_يكسيبتيونس_ديلورين_ينفاليد_تاريخ_ووقت": "delorean.exceptions.DeloreanInvalidDatetime",
    "ديلورين_يكسيبتيونس_ديلورين_ينفاليد_تيميزون": "delorean.exceptions.DeloreanInvalidTimezone",
    "ديلورين_ينتيرفاك_بارس": "delorean.interface.parse",
    "ديلورين_ينتيرفاك_ستوبس": "delorean.interface.stops",
    "ديلورين_ينتيرفاك_فروم_تيميستامب": "delorean.interface.from_timestamp",
    "ديلورين_ينتيرفاك_فلوكس": "delorean.interface.flux",
    "ديلورين_ينتيرفاك_مدى_ديلي": "delorean.interface.range_daily",
    "ديلورين_ينتيرفاك_مدى_مونثلي": "delorean.interface.range_monthly",
    "ديلورين_ينتيرفاك_مدى_هاورلي": "delorean.interface.range_hourly",
    "ديلورين_ينتيرفاك_مدى_يرلي": "delorean.interface.range_yearly",
    "ديلورين_ينتيرفاك_نو": "delorean.interface.now",
    "ديلورين_ينتيرفاك_وتكنو": "delorean.interface.utcnow",
    "ديلورين_ينتيرفاك_يبوتش": "delorean.interface.epoch",
}

DELOREAN_CONSTS = {
    "ديلورين_DAILY": "delorean.DAILY",
    "ديلورين_سيكوندلي": "delorean.SECONDLY",
    "ديلورين_مونثلي": "delorean.MONTHLY",
    "ديلورين_مينوتيلي": "delorean.MINUTELY",
    "ديلورين_هاورلي": "delorean.HOURLY",
    "ديلورين_ويكلي": "delorean.WEEKLY",
    "ديلورين_يرلي": "delorean.YEARLY",
    "ديلورين_ينتيرفاك_DAILY": "delorean.interface.DAILY",
    "ديلورين_ينتيرفاك_مونثلي": "delorean.interface.MONTHLY",
    "ديلورين_ينتيرفاك_هاورلي": "delorean.interface.HOURLY",
    "ديلورين_ينتيرفاك_يرلي": "delorean.interface.YEARLY",
}

IMPORT_MODULES = ['delorean', 'delorean.dates', 'delorean.exceptions', 'delorean.interface', 'delorean.timezones']
IMPORT_CHECK = r"(?<![\w.])(?:delorean)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DELOREAN_HELP = [
    "# delorean - مكتبة delorean للغة APL",
]

_DELOREAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _delorean_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DELOREAN_CONSTS:
        return DELOREAN_CONSTS[word]
    if word in DELOREAN_FUNCS:
        return DELOREAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DELOREAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DELOREAN_TOKEN.sub(_delorean_replace, text)
