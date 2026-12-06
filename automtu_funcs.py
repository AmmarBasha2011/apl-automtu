"""مولّد تلقائياً — مكتبة automtu لـ APL.

مكتبة automtu للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية automtu، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUTOMTU_FUNCS = {
    "اوتومتو_اوتبوت_اوتبوت_نمط": "automtu.output.OutputMode",
    "اوتومتو_اوتبوت_اوتبوت_نمط_فاليدات": "automtu.output.OutputMode.validate",
    "اوتومتو_اوتبوت_لوجير": "automtu.output.Logger",
    "اوتومتو_اوتبوت_لوجير_سجل": "automtu.output.Logger.log",
    "اوتومتو_اوتبوت_يميت_جسون": "automtu.output.emit_json",
    "اوتومتو_اوتبوت_يميت_سينجل_رقم": "automtu.output.emit_single_number",
    "اوتومتو_بمتو_بروب_بمتو": "automtu.pmtu.probe_pmtu",
    "اوتومتو_بيرسيست_بيرسيست_دوكير": "automtu.persist.persist_docker",
    "اوتومتو_بيرسيست_بيرسيست_سيستيمد": "automtu.persist.persist_systemd",
    "اوتومتو_بيرسيست_ونينستال_دوكير": "automtu.persist.uninstall_docker",
    "اوتومتو_بيرسيست_ونينستال_سيستيمد": "automtu.persist.uninstall_systemd",
    "اوتومتو_دوكير_ديتيكت_دوكير_يفاسيس": "automtu.docker.detect_docker_ifaces",
    "اوتومتو_كلي_بويلد_بارسير": "automtu.cli.build_parser",
    "اوتومتو_كور_شغّل_اوتومتو": "automtu.core.run_automtu",
    "اوتومتو_كور_نتيجة": "automtu.core.Result",
    "اوتومتو_نيت_افتراضي_راوت_وسيس_يفاك": "automtu.net.default_route_uses_iface",
    "اوتومتو_نيت_اقرأ_يفاك_متو": "automtu.net.read_iface_mtu",
    "اوتومتو_نيت_ديتيكت_يجريس_يفاك": "automtu.net.detect_egress_iface",
    "اوتومتو_نيت_ريكوير_روت": "automtu.net.require_root",
    "اوتومتو_نيت_ضبط_يفاك_متو": "automtu.net.set_iface_mtu",
    "اوتومتو_نيت_قائمة_يفاسيس": "automtu.net.list_ifaces",
    "اوتومتو_نيت_يفاك_يكسيستس": "automtu.net.iface_exists",
    "اوتومتو_وج_وج_بير_يندبوينتس": "automtu.wg.wg_peer_endpoints",
    "اوتومتو_وج_وج_هل_اكتيف": "automtu.wg.wg_is_active",
}

AUTOMTU_CONSTS = {
}

IMPORT_MODULES = ['automtu', 'automtu.cli', 'automtu.core', 'automtu.docker', 'automtu.net', 'automtu.output', 'automtu.persist', 'automtu.pmtu', 'automtu.wg']
IMPORT_CHECK = r"(?<![\w.])(?:automtu)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUTOMTU_HELP = [
    "# automtu - مكتبة automtu للغة APL",
]

_AUTOMTU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _automtu_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUTOMTU_CONSTS:
        return AUTOMTU_CONSTS[word]
    if word in AUTOMTU_FUNCS:
        return AUTOMTU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUTOMTU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUTOMTU_TOKEN.sub(_automtu_replace, text)
