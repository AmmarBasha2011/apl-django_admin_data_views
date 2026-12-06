"""مولّد تلقائياً — مكتبة django_admin_data_views لـ APL.

مكتبة admin_data_views للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية admin_data_views، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_ADMIN_DATA_VIEWS_FUNCS = {
    "ادمين_بيانات_عروض_ابس_ادمين_بيانات_عروض_إعداد": "admin_data_views.apps.AdminDataViewsConfig",
    "ادمين_بيانات_عروض_تيبينج_URL_إعداد": "admin_data_views.typing.URLConfig",
    "ادمين_بيانات_عروض_تيبينج_اب_قاموس": "admin_data_views.typing.AppDict",
    "ادمين_بيانات_عروض_تيبينج_اب_موديل": "admin_data_views.typing.AppModel",
    "ادمين_بيانات_عروض_تيبينج_بيرمس": "admin_data_views.typing.Perms",
    "ادمين_بيانات_عروض_تيبينج_تابل_عرض_كونتيكست": "admin_data_views.typing.TableViewContext",
    "ادمين_بيانات_عروض_تيبينج_تابل_كونتيكست": "admin_data_views.typing.TableContext",
    "ادمين_بيانات_عروض_تيبينج_تابل_كونتيكست_أساس": "admin_data_views.typing.TableContextBase",
    "ادمين_بيانات_عروض_تيبينج_سيكتيون_بيانات": "admin_data_views.typing.SectionData",
    "ادمين_بيانات_عروض_تيبينج_سيكتيون_بيانات_أساس": "admin_data_views.typing.SectionDataBase",
    "ادمين_بيانات_عروض_تيبينج_عنصر_إعداد": "admin_data_views.typing.ItemConfig",
    "ادمين_بيانات_عروض_تيبينج_عنصر_عرض_كونتيكست": "admin_data_views.typing.ItemViewContext",
    "ادمين_بيانات_عروض_تيبينج_عنصر_كونتيكست": "admin_data_views.typing.ItemContext",
    "ادمين_بيانات_عروض_تيبينج_عنصر_كونتيكست_أساس": "admin_data_views.typing.ItemContextBase",
    "ادمين_بيانات_عروض_تيبينج_عنصر_كونتيكست_لابيليد": "admin_data_views.typing.ItemContextLabeled",
    "ادمين_بيانات_عروض_تيمبلاتيتاجس_ادمين_بيانات_وتيلس_إلى_كسف": "admin_data_views.templatetags.admin_data_utils.to_csv",
    "ادمين_بيانات_عروض_تيمبلاتيتاجس_ادمين_بيانات_وتيلس_جسونيفي": "admin_data_views.templatetags.admin_data_utils.jsonify",
    "ادمين_بيانات_عروض_تيمبلاتيتاجس_ادمين_بيانات_وتيلس_جلب_نوع": "admin_data_views.templatetags.admin_data_utils.get_type",
    "ادمين_بيانات_عروض_تيمبلاتيتاجس_ادمين_بيانات_وتيلس_عناصر": "admin_data_views.templatetags.admin_data_utils.items",
    "ادمين_بيانات_عروض_تيمبلاتيتاجس_ادمين_بيانات_وتيلس_فيلدس_ويث_هيلب_تيكستس": "admin_data_views.templatetags.admin_data_utils.fields_with_help_texts",
    "ادمين_بيانات_عروض_سيتينجس_ادمين_بيانات_عروض_سيتينجس": "admin_data_views.settings.AdminDataViewsSettings",
    "ادمين_بيانات_عروض_سيتينجس_ورلس_فاليداتور": "admin_data_views.settings.urls_validator",
    "ادمين_بيانات_عروض_وتيلس_ريندير_ويث_تابل_عرض": "admin_data_views.utils.render_with_table_view",
    "ادمين_بيانات_عروض_وتيلس_ريندير_ويث_عنصر_عرض": "admin_data_views.utils.render_with_item_view",
    "ادمين_بيانات_عروض_وتيلس_عنصر_لينك": "admin_data_views.utils.ItemLink",
}

DJANGO_ADMIN_DATA_VIEWS_CONSTS = {
    "ادمين_بيانات_عروض_تيمبلاتيتاجس_ادمين_بيانات_وتيلس_TYPE_تشيكينج": "admin_data_views.templatetags.admin_data_utils.TYPE_CHECKING",
    "ادمين_بيانات_عروض_سيتينجس_سيتينج_NAME": "admin_data_views.settings.SETTING_NAME",
    "ادمين_بيانات_عروض_وتيلس_TYPE_تشيكينج": "admin_data_views.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['admin_data_views', 'admin_data_views.apps', 'admin_data_views.settings', 'admin_data_views.templatetags.admin_data_utils', 'admin_data_views.typing', 'admin_data_views.utils']
IMPORT_CHECK = r"(?<![\w.])(?:admin_data_views)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_ADMIN_DATA_VIEWS_HELP = [
    "# django_admin_data_views - مكتبة admin_data_views للغة APL",
]

_DJANGO_ADMIN_DATA_VIEWS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_admin_data_views_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_ADMIN_DATA_VIEWS_CONSTS:
        return DJANGO_ADMIN_DATA_VIEWS_CONSTS[word]
    if word in DJANGO_ADMIN_DATA_VIEWS_FUNCS:
        return DJANGO_ADMIN_DATA_VIEWS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_ADMIN_DATA_VIEWS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_ADMIN_DATA_VIEWS_TOKEN.sub(_django_admin_data_views_replace, text)
