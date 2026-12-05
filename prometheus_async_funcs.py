"""مولّد تلقائياً — مكتبة prometheus_async لـ APL.

مكتبة prometheus_async للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prometheus_async، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROMETHEUS_ASYNC_FUNCS = {
    "بروميثيوس_اسينك_أنواع_سيرفيك_ديسكوفيري": "prometheus_async.types.ServiceDiscovery",
    "بروميثيوس_اسينك_أنواع_سيرفيك_ديسكوفيري_ريجيستير": "prometheus_async.types.ServiceDiscovery.register",
    "بروميثيوس_اسينك_أنواع_وبسيرفير": "prometheus_async.types.Observer",
    "بروميثيوس_اسينك_أنواع_وبسيرفير_وبسيرف": "prometheus_async.types.Observer.observe",
    "بروميثيوس_اسينك_أنواع_ينك_ديكريمينتير": "prometheus_async.types.IncDecrementer",
    "بروميثيوس_اسينك_أنواع_ينك_ديكريمينتير_ديك": "prometheus_async.types.IncDecrementer.dec",
    "بروميثيوس_اسينك_أنواع_ينك_ديكريمينتير_ينك": "prometheus_async.types.IncDecrementer.inc",
    "بروميثيوس_اسينك_أنواع_ينكريمينتير": "prometheus_async.types.Incrementer",
    "بروميثيوس_اسينك_أنواع_ينكريمينتير_ينك": "prometheus_async.types.Incrementer.inc",
    "بروميثيوس_اسينك_يو_سد_كونسول_اجينت": "prometheus_async.aio.sd.ConsulAgent",
    "بروميثيوس_اسينك_يو_سد_كونسول_اجينت_ريجيستير": "prometheus_async.aio.sd.ConsulAgent.register",
    "بروميثيوس_اسينك_يو_ويب_بدء_هتب_سيرفير": "prometheus_async.aio.web.start_http_server",
    "بروميثيوس_اسينك_يو_ويب_بدء_هتب_سيرفير_ين_ثريد": "prometheus_async.aio.web.start_http_server_in_thread",
    "بروميثيوس_اسينك_يو_ويب_ثريديد_ميتريكس_HTTP_سيرفير": "prometheus_async.aio.web.ThreadedMetricsHTTPServer",
    "بروميثيوس_اسينك_يو_ويب_ثريديد_ميتريكس_HTTP_سيرفير_أغلق": "prometheus_async.aio.web.ThreadedMetricsHTTPServer.close",
    "بروميثيوس_اسينك_يو_ويب_سوكيت": "prometheus_async.aio.web.Socket",
    "بروميثيوس_اسينك_يو_ويب_سيرفير_إحصاءات": "prometheus_async.aio.web.server_stats",
    "بروميثيوس_اسينك_يو_ويب_ميتريكس_HTTP_سيرفير": "prometheus_async.aio.web.MetricsHTTPServer",
    "بروميثيوس_اسينك_يو_ويب_ميتريكس_HTTP_سيرفير_أغلق": "prometheus_async.aio.web.MetricsHTTPServer.close",
    "بروميثيوس_اسينك_يو_ويب_ميتريكس_HTTP_سيرفير_فروم_سيرفير": "prometheus_async.aio.web.MetricsHTTPServer.from_server",
}

PROMETHEUS_ASYNC_CONSTS = {
    "بروميثيوس_اسينك_أنواع_TYPE_تشيكينج": "prometheus_async.types.TYPE_CHECKING",
    "بروميثيوس_اسينك_يو_سد_TYPE_تشيكينج": "prometheus_async.aio.sd.TYPE_CHECKING",
    "بروميثيوس_اسينك_يو_ويب_TYPE_تشيكينج": "prometheus_async.aio.web.TYPE_CHECKING",
    "بروميثيوس_اسينك_يو_ويب_كونتينت_TYPE_لاتيست": "prometheus_async.aio.web.CONTENT_TYPE_LATEST",
}

IMPORT_MODULES = ['prometheus_async', 'prometheus_async.aio.sd', 'prometheus_async.aio.web', 'prometheus_async.types']
IMPORT_CHECK = r"(?<![\w.])(?:prometheus_async)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROMETHEUS_ASYNC_HELP = [
    "# prometheus_async - مكتبة prometheus_async للغة APL",
]

_PROMETHEUS_ASYNC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prometheus_async_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROMETHEUS_ASYNC_CONSTS:
        return PROMETHEUS_ASYNC_CONSTS[word]
    if word in PROMETHEUS_ASYNC_FUNCS:
        return PROMETHEUS_ASYNC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROMETHEUS_ASYNC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROMETHEUS_ASYNC_TOKEN.sub(_prometheus_async_replace, text)
