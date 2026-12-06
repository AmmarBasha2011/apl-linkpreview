"""مولّد تلقائياً — مكتبة linkpreview لـ APL.

مكتبة linkpreview للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية linkpreview، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LINKPREVIEW_FUNCS = {
    "لينكبريفيو_بريفيو_أساس_بريفيو_أساس": "linkpreview.preview.base.PreviewBase",
    "لينكبريفيو_بريفيو_تويتيركارد_تويتير_كارد": "linkpreview.preview.twittercard.TwitterCard",
    "لينكبريفيو_بريفيو_جسونلد_جسون_لد": "linkpreview.preview.jsonld.JsonLd",
    "لينكبريفيو_بريفيو_جسونلد_جسون_لد_جلب_ستشيما": "linkpreview.preview.jsonld.JsonLd.get_schema",
    "لينكبريفيو_بريفيو_جينيريك_جينيريك": "linkpreview.preview.generic.Generic",
    "لينكبريفيو_بريفيو_ستشيماباس_ستشيما_بريفيو_أساس": "linkpreview.preview.schemabase.SchemaPreviewBase",
    "لينكبريفيو_بريفيو_ستشيماباس_ستشيما_بريفيو_أساس_جلب_ستشيما": "linkpreview.preview.schemabase.SchemaPreviewBase.get_schema",
    "لينكبريفيو_بريفيو_ستشيماباس_ستشيما_بريفيو_أساس_ستشيما": "linkpreview.preview.schemabase.SchemaPreviewBase.schema",
    "لينكبريفيو_بريفيو_ستشيماباس_ستشيما_بريفيو_أساس_مرتب_ستشيما": "linkpreview.preview.schemabase.SchemaPreviewBase.sorted_schema",
    "لينكبريفيو_بريفيو_ميتاباس_ميتا_بريفيو_أساس": "linkpreview.preview.metabase.MetaPreviewBase",
    "لينكبريفيو_بريفيو_ميكروداتا_ميكروداتا": "linkpreview.preview.microdata.Microdata",
    "لينكبريفيو_بريفيو_ميكروداتا_ميكروداتا_جلب_ستشيما": "linkpreview.preview.microdata.Microdata.get_schema",
    "لينكبريفيو_بريفيو_وبينجراف_افتح_جراف": "linkpreview.preview.opengraph.OpenGraph",
    "لينكبريفيو_جرابير_لينك_جرابير": "linkpreview.grabber.LinkGrabber",
    "لينكبريفيو_جرابير_لينك_جرابير_جلب_كونتينت": "linkpreview.grabber.LinkGrabber.get_content",
    "لينكبريفيو_كومبوس_لينك_بريفيو": "linkpreview.compose.link_preview",
    "لينكبريفيو_لينك_لينك": "linkpreview.link.Link",
    "لينكبريفيو_لينك_لينك_انسخ": "linkpreview.link.Link.copy",
    "لينكبريفيو_لينكبريفيو_لينك_بريفيو": "linkpreview.linkpreview.LinkPreview",
    "لينكبريفيو_لينكبريفيو_لينك_بريفيو_إلى_قاموس": "linkpreview.linkpreview.LinkPreview.to_dict",
    "لينكبريفيو_لينكبريفيو_لينك_بريفيو_ابسولوت_فافيكون": "linkpreview.linkpreview.LinkPreview.absolute_favicon",
    "لينكبريفيو_لينكبريفيو_لينك_بريفيو_ابسولوت_يماج": "linkpreview.linkpreview.LinkPreview.absolute_image",
    "لينكبريفيو_لينكبريفيو_لينك_بريفيو_تيتل": "linkpreview.linkpreview.LinkPreview.title",
    "لينكبريفيو_لينكبريفيو_لينك_بريفيو_ديسكريبتيون": "linkpreview.linkpreview.LinkPreview.description",
    "لينكبريفيو_لينكبريفيو_لينك_بريفيو_ساورسيس": "linkpreview.linkpreview.LinkPreview.sources",
    "لينكبريفيو_لينكبريفيو_لينك_بريفيو_سيت_اسم": "linkpreview.linkpreview.LinkPreview.site_name",
    "لينكبريفيو_لينكبريفيو_لينك_بريفيو_فافيكون": "linkpreview.linkpreview.LinkPreview.favicon",
    "لينكبريفيو_لينكبريفيو_لينك_بريفيو_فورك_تيتل": "linkpreview.linkpreview.LinkPreview.force_title",
    "لينكبريفيو_لينكبريفيو_لينك_بريفيو_يماج": "linkpreview.linkpreview.LinkPreview.image",
    "لينكبريفيو_هيديرس_تشروم": "linkpreview.headers.chrome",
    "لينكبريفيو_هيديرس_تويتيربوت": "linkpreview.headers.twitterbot",
    "لينكبريفيو_هيديرس_تيليجرامبوت": "linkpreview.headers.telegrambot",
    "لينكبريفيو_هيديرس_جوجليبوت": "linkpreview.headers.googlebot",
    "لينكبريفيو_هيديرس_فيريفوكس": "linkpreview.headers.firefox",
    "لينكبريفيو_هيديرس_يميساجيبوت": "linkpreview.headers.imessagebot",
    "لينكبريفيو_هيلبيرس_تيتليز": "linkpreview.helpers.titleize",
    "لينكبريفيو_هيلبيرس_كسول_اتريبوت": "linkpreview.helpers.LazyAttribute",
    "لينكبريفيو_يكسيبتيونس_بلوكيد_ادريس_خطأ": "linkpreview.exceptions.BlockedAddressError",
    "لينكبريفيو_يكسيبتيونس_لينك_بريفيو_استثناء": "linkpreview.exceptions.LinkPreviewException",
    "لينكبريفيو_يكسيبتيونس_ماكسيموم_كونتينت_حجم_خطأ": "linkpreview.exceptions.MaximumContentSizeError",
    "لينكبريفيو_يكسيبتيونس_ينفاليد_كونتينت_خطأ": "linkpreview.exceptions.InvalidContentError",
    "لينكبريفيو_يكسيبتيونس_ينفاليد_ميم_نوع_خطأ": "linkpreview.exceptions.InvalidMimeTypeError",
}

LINKPREVIEW_CONSTS = {
    "لينكبريفيو_بريفيو_ستشيماباس_BLOG": "linkpreview.preview.schemabase.BLOG",
    "لينكبريفيو_بريفيو_ستشيماباس_ورجانيزاتيون": "linkpreview.preview.schemabase.ORGANIZATION",
    "لينكبريفيو_بريفيو_ستشيماباس_ويبسيت": "linkpreview.preview.schemabase.WEBSITE",
    "لينكبريفيو_جرابير_CHUNK_SIZE": "linkpreview.grabber.CHUNK_SIZE",
    "لينكبريفيو_جرابير_MAX_ريديريكتس": "linkpreview.grabber.MAX_REDIRECTS",
    "لينكبريفيو_جرابير_أقصى_حجم": "linkpreview.grabber.MAXSIZE",
    "لينكبريفيو_جرابير_ريسيف_مهلة": "linkpreview.grabber.RECEIVE_TIMEOUT",
    "لينكبريفيو_جرابير_ينيتيال_مهلة": "linkpreview.grabber.INITIAL_TIMEOUT",
}

IMPORT_MODULES = ['linkpreview', 'linkpreview.compose', 'linkpreview.exceptions', 'linkpreview.grabber', 'linkpreview.headers', 'linkpreview.helpers', 'linkpreview.link', 'linkpreview.linkpreview', 'linkpreview.preview.base', 'linkpreview.preview.generic', 'linkpreview.preview.jsonld', 'linkpreview.preview.metabase', 'linkpreview.preview.microdata', 'linkpreview.preview.opengraph', 'linkpreview.preview.schemabase', 'linkpreview.preview.twittercard']
IMPORT_CHECK = r"(?<![\w.])(?:linkpreview)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LINKPREVIEW_HELP = [
    "# linkpreview - مكتبة linkpreview للغة APL",
]

_LINKPREVIEW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _linkpreview_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LINKPREVIEW_CONSTS:
        return LINKPREVIEW_CONSTS[word]
    if word in LINKPREVIEW_FUNCS:
        return LINKPREVIEW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LINKPREVIEW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LINKPREVIEW_TOKEN.sub(_linkpreview_replace, text)
