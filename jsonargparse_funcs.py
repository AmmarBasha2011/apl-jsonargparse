"""مولّد تلقائياً — مكتبة jsonargparse لـ APL.

مكتبة jsonargparse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonargparse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONARGPARSE_FUNCS = {
    "جسونارجبارس_تيبينج_أضف_نوع": "jsonargparse.typing.add_type",
    "جسونارجبارس_تيبينج_افتح_ونيت_ينتيرفال": "jsonargparse.typing.OpenUnitInterval",
    "جسونارجبارس_تيبينج_بايتات_ديسيرياليزير": "jsonargparse.typing.bytes_deserializer",
    "جسونارجبارس_تيبينج_بايتات_سيرياليزير": "jsonargparse.typing.bytes_serializer",
    "جسونارجبارس_تيبينج_بوسيتيف_صحيح": "jsonargparse.typing.PositiveInt",
    "جسونارجبارس_تيبينج_بوسيتيف_عشري": "jsonargparse.typing.PositiveFloat",
    "جسونارجبارس_تيبينج_بيتيري_ديسيرياليزير": "jsonargparse.typing.bytearray_deserializer",
    "جسونارجبارس_تيبينج_بيدانتيك_ديسيرياليزير": "jsonargparse.typing.pydantic_deserializer",
    "جسونارجبارس_تيبينج_بيدانتيك_سيرياليزير": "jsonargparse.typing.pydantic_serializer",
    "جسونارجبارس_تيبينج_بيدانتيك_سيكريت_نص_ديسيرياليزير": "jsonargparse.typing.pydantic_secret_str_deserializer",
    "جسونارجبارس_تيبينج_جلب_ريجيسترانت_مودول": "jsonargparse.typing.get_registrant_module",
    "جسونارجبارس_تيبينج_جلب_ريجيستيريد_نوع": "jsonargparse.typing.get_registered_type",
    "جسونارجبارس_تيبينج_ريجيستير_بيدانتيك_أنواع": "jsonargparse.typing.register_pydantic_types",
    "جسونارجبارس_تيبينج_ريجيستير_بيدانتيك_نوع": "jsonargparse.typing.register_pydantic_type",
    "جسونارجبارس_تيبينج_ريجيستير_نوع": "jsonargparse.typing.register_type",
    "جسونارجبارس_تيبينج_ريجيستير_نوع_عند_أول_وس": "jsonargparse.typing.register_type_on_first_use",
    "جسونارجبارس_تيبينج_ريجيستيريد_نوع": "jsonargparse.typing.RegisteredType",
    "جسونارجبارس_تيبينج_ريجيستيريد_نوع_ديسيرياليزير": "jsonargparse.typing.RegisteredType.deserializer",
    "جسونارجبارس_تيبينج_ريجيستيريد_نوع_هل_قيمة_من_نوع": "jsonargparse.typing.RegisteredType.is_value_of_type",
    "جسونارجبارس_تيبينج_ريستريكتيد_رقم_نوع": "jsonargparse.typing.restricted_number_type",
    "جسونارجبارس_تيبينج_ريستريكتيد_نص_نوع": "jsonargparse.typing.restricted_string_type",
    "جسونارجبارس_تيبينج_سيكريت_نص": "jsonargparse.typing.SecretStr",
    "جسونارجبارس_تيبينج_سيكريت_نص_جلب_سيكريت_قيمة": "jsonargparse.typing.SecretStr.get_secret_value",
    "جسونارجبارس_تيبينج_سيكريت_نص_ديسيرياليزير": "jsonargparse.typing.secret_str_deserializer",
    "جسونارجبارس_تيبينج_فرق_زمني_ديسيرياليزير": "jsonargparse.typing.timedelta_deserializer",
    "جسونارجبارس_تيبينج_فيل_يف_سيكريت_نص_ماسك": "jsonargparse.typing.fail_if_secret_str_mask",
    "جسونارجبارس_تيبينج_كسول_ينستانك": "jsonargparse.typing.lazy_instance",
    "جسونارجبارس_تيبينج_كلاس_فروم_فونكتيون": "jsonargparse.typing.class_from_function",
    "جسونارجبارس_تيبينج_كلوسيد_ونيت_ينتيرفال": "jsonargparse.typing.ClosedUnitInterval",
    "جسونارجبارس_تيبينج_مدى_ديسيرياليزير": "jsonargparse.typing.range_deserializer",
    "جسونارجبارس_تيبينج_مدى_سيرياليزير": "jsonargparse.typing.range_serializer",
    "جسونارجبارس_تيبينج_مدّد_أساس_نوع": "jsonargparse.typing.extend_base_type",
    "جسونارجبارس_تيبينج_مسار_درو": "jsonargparse.typing.Path_drw",
    "جسونارجبارس_تيبينج_مسار_دك": "jsonargparse.typing.Path_dc",
    "جسونارجبارس_تيبينج_مسار_دو": "jsonargparse.typing.Path_dw",
    "جسونارجبارس_تيبينج_مسار_فر": "jsonargparse.typing.Path_fr",
    "جسونارجبارس_تيبينج_مسار_فك": "jsonargparse.typing.Path_fc",
    "جسونارجبارس_تيبينج_مسار_نوع": "jsonargparse.typing.path_type",
    "جسونارجبارس_تيبينج_نوت_يمبتي_نص": "jsonargparse.typing.NotEmptyStr",
    "جسونارجبارس_تيبينج_نون_نيجاتيف_صحيح": "jsonargparse.typing.NonNegativeInt",
    "جسونارجبارس_تيبينج_نون_نيجاتيف_عشري": "jsonargparse.typing.NonNegativeFloat",
    "جسونارجبارس_تيبينج_هل_بيدانتيك_نوع": "jsonargparse.typing.is_pydantic_type",
    "جسونارجبارس_تيبينج_يميل": "jsonargparse.typing.Email",
}

JSONARGPARSE_CONSTS = {
    "جسونارجبارس_ONE_OR_MORE": "jsonargparse.ONE_OR_MORE",
    "جسونارجبارس_ZERO_OR_MORE": "jsonargparse.ZERO_OR_MORE",
    "جسونارجبارس_بارسير": "jsonargparse.PARSER",
    "جسونارجبارس_ريميندير": "jsonargparse.REMAINDER",
    "جسونارجبارس_سوبريس": "jsonargparse.SUPPRESS",
    "جسونارجبارس_وبتيونال": "jsonargparse.OPTIONAL",
}

IMPORT_MODULES = ['jsonargparse', 'jsonargparse.typing']
IMPORT_CHECK = r"(?<![\w.])(?:jsonargparse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONARGPARSE_HELP = [
    "# jsonargparse - مكتبة jsonargparse للغة APL",
]

_JSONARGPARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonargparse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONARGPARSE_CONSTS:
        return JSONARGPARSE_CONSTS[word]
    if word in JSONARGPARSE_FUNCS:
        return JSONARGPARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONARGPARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONARGPARSE_TOKEN.sub(_jsonargparse_replace, text)
