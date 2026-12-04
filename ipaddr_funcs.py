"""مولّد تلقائياً — مكتبة ipaddr لـ APL.

مكتبة ipaddr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ipaddr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPADDR_FUNCS = {
    "يبادر_IP_ادريس": "ipaddr.IPAddress",
    "يبادر_IP_نيتورك": "ipaddr.IPNetwork",
    "يبادر_I_بف_4_ادريس": "ipaddr.IPv4Address",
    "يبادر_I_بف_4_نيتورك": "ipaddr.IPv4Network",
    "يبادر_I_بف_4_نيتورك_هل_RFC_1918": "ipaddr.IPv4Network.IsRFC1918",
    "يبادر_I_بف_4_نيتورك_هل_لوباك": "ipaddr.IPv4Network.IsLoopback",
    "يبادر_I_بف_4_نيتورك_هل_لينك_لوكال": "ipaddr.IPv4Network.IsLinkLocal",
    "يبادر_I_بف_4_نيتورك_هل_مولتيكاست": "ipaddr.IPv4Network.IsMulticast",
    "يبادر_I_بف_6_ادريس": "ipaddr.IPv6Address",
    "يبادر_I_بف_6_نيتورك": "ipaddr.IPv6Network",
    "يبادر_ادريس_قيمة_خطأ": "ipaddr.AddressValueError",
    "يبادر_اطوِ_ادريس_قائمة": "ipaddr.collapse_address_list",
    "يبادر_جلب_ميكسيد_نوع_مفتاح": "ipaddr.get_mixed_type_key",
    "يبادر_سوماريز_ادريس_مدى": "ipaddr.summarize_address_range",
    "يبادر_ف_4_صحيح_إلى_باكيد": "ipaddr.v4_int_to_packed",
    "يبادر_ف_6_صحيح_إلى_باكيد": "ipaddr.v6_int_to_packed",
    "يبادر_نيتماسك_قيمة_خطأ": "ipaddr.NetmaskValueError",
}

IPADDR_CONSTS = {
    "يبادر_يبف4لينجث": "ipaddr.IPV4LENGTH",
    "يبادر_يبف6لينجث": "ipaddr.IPV6LENGTH",
}

IMPORT_MODULES = ['ipaddr']
IMPORT_CHECK = r"(?<![\w.])(?:ipaddr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPADDR_HELP = [
    "# ipaddr - مكتبة ipaddr للغة APL",
]

_IPADDR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipaddr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPADDR_CONSTS:
        return IPADDR_CONSTS[word]
    if word in IPADDR_FUNCS:
        return IPADDR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPADDR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPADDR_TOKEN.sub(_ipaddr_replace, text)
