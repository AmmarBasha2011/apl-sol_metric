"""مولّد تلقائياً — مكتبة sol_metric لـ APL.

مكتبة sol_metric للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sol_metric، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOL_METRIC_FUNCS = {
    "سول_متريك_فيتوريس_ديريكتيون_بلوك": "sol_metric.features.direction_block",
    "سول_متريك_فيتوريس_فيتوريس": "sol_metric.features.Features",
    "سول_متريك_فيتوريس_فيتوريس_أغلق": "sol_metric.features.Features.close",
    "سول_متريك_فيتوريس_فيتوريس_بلوك": "sol_metric.features.Features.block",
    "سول_متريك_فيتوريس_فيتوريس_حمّل": "sol_metric.features.Features.load",
    "سول_متريك_فيتوريس_فيتوريس_ساف": "sol_metric.features.Features.save",
    "سول_متريك_متري_SOL": "sol_metric.metric.SOL",
    "سول_متريك_متري_SOL_إعداد": "sol_metric.metric.SOLConfig",
    "سول_متريك_متري_SOL_فروم_توكينس": "sol_metric.metric.SOL.from_tokens",
    "سول_متريك_متري_SOL_فروم_تيكستس": "sol_metric.metric.SOL.from_texts",
    "سول_متريك_متري_SOL_فروم_فيتوريس": "sol_metric.metric.SOL.from_features",
    "سول_متريك_متري_SOL_فيتوريز": "sol_metric.metric.SOL.featurize",
    "سول_متريك_متري_SOL_فيتوريز_تيكستس": "sol_metric.metric.SOL.featurize_texts",
    "سول_متريك_نص_اس_كوربوس": "sol_metric.text.as_corpus",
    "سول_متريك_نص_بوسيتيون_حد": "sol_metric.text.position_limit",
    "سول_متريك_نص_نص_ينكودير": "sol_metric.text.TextEncoder",
    "سول_متريك_نص_ينكوديد_ستاتيس": "sol_metric.text.encoded_states",
}

SOL_METRIC_CONSTS = {
    "سول_متريك_فيتوريس_PAGE_BYTES": "sol_metric.features.PAGE_BYTES",
    "سول_متريك_فيتوريس_ستشيما": "sol_metric.features.SCHEMA",
    "سول_متريك_متري_GP_نورماليزاتيون": "sol_metric.metric.GP_NORMALIZATION",
    "سول_متريك_متري_كوانتيل_كونفينتيون": "sol_metric.metric.QUANTILE_CONVENTION",
    "سول_متريك_نص_افتراضي_MODEL": "sol_metric.text.DEFAULT_MODEL",
}

IMPORT_MODULES = ['sol_metric', 'sol_metric.features', 'sol_metric.metric', 'sol_metric.text']
IMPORT_CHECK = r"(?<![\w.])(?:sol_metric)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOL_METRIC_HELP = [
    "# sol_metric - مكتبة sol_metric للغة APL",
]

_SOL_METRIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sol_metric_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOL_METRIC_CONSTS:
        return SOL_METRIC_CONSTS[word]
    if word in SOL_METRIC_FUNCS:
        return SOL_METRIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOL_METRIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOL_METRIC_TOKEN.sub(_sol_metric_replace, text)
