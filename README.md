Last updated: 2026-12-06

# مكتبة linkpreview للغة APL

مكتبة linkpreview للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `linkpreview`.

## التثبيت

```
عمار مكتبة تحميل linkpreview
```

أو من داخل مشروعك:

```apl
استورد linkpreview
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `linkpreview`، فلازم تكون متسطبة:

```
pip install linkpreview
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 42، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لينكبريفيو_بريفيو_أساس_بريفيو_أساس` | `linkpreview.preview.base.PreviewBase` | دالة |
| `لينكبريفيو_بريفيو_تويتيركارد_تويتير_كارد` | `linkpreview.preview.twittercard.TwitterCard` | دالة |
| `لينكبريفيو_بريفيو_جسونلد_جسون_لد` | `linkpreview.preview.jsonld.JsonLd` | دالة |
| `لينكبريفيو_بريفيو_جسونلد_جسون_لد_جلب_ستشيما` | `linkpreview.preview.jsonld.JsonLd.get_schema` | دالة |
| `لينكبريفيو_بريفيو_جينيريك_جينيريك` | `linkpreview.preview.generic.Generic` | دالة |
| `لينكبريفيو_بريفيو_ستشيماباس_ستشيما_بريفيو_أساس` | `linkpreview.preview.schemabase.SchemaPreviewBase` | دالة |
| `لينكبريفيو_بريفيو_ستشيماباس_ستشيما_بريفيو_أساس_جلب_ستشيما` | `linkpreview.preview.schemabase.SchemaPreviewBase.get_schema` | دالة |
| `لينكبريفيو_بريفيو_ستشيماباس_ستشيما_بريفيو_أساس_ستشيما` | `linkpreview.preview.schemabase.SchemaPreviewBase.schema` | دالة |
| `لينكبريفيو_بريفيو_ستشيماباس_ستشيما_بريفيو_أساس_مرتب_ستشيما` | `linkpreview.preview.schemabase.SchemaPreviewBase.sorted_schema` | دالة |
| `لينكبريفيو_بريفيو_ميتاباس_ميتا_بريفيو_أساس` | `linkpreview.preview.metabase.MetaPreviewBase` | دالة |
| `لينكبريفيو_بريفيو_ميكروداتا_ميكروداتا` | `linkpreview.preview.microdata.Microdata` | دالة |
| `لينكبريفيو_بريفيو_ميكروداتا_ميكروداتا_جلب_ستشيما` | `linkpreview.preview.microdata.Microdata.get_schema` | دالة |
| `لينكبريفيو_بريفيو_وبينجراف_افتح_جراف` | `linkpreview.preview.opengraph.OpenGraph` | دالة |
| `لينكبريفيو_جرابير_لينك_جرابير` | `linkpreview.grabber.LinkGrabber` | دالة |
| `لينكبريفيو_جرابير_لينك_جرابير_جلب_كونتينت` | `linkpreview.grabber.LinkGrabber.get_content` | دالة |
| `لينكبريفيو_كومبوس_لينك_بريفيو` | `linkpreview.compose.link_preview` | دالة |
| `لينكبريفيو_لينك_لينك` | `linkpreview.link.Link` | دالة |
| `لينكبريفيو_لينك_لينك_انسخ` | `linkpreview.link.Link.copy` | دالة |
| `لينكبريفيو_لينكبريفيو_لينك_بريفيو` | `linkpreview.linkpreview.LinkPreview` | دالة |
| `لينكبريفيو_لينكبريفيو_لينك_بريفيو_إلى_قاموس` | `linkpreview.linkpreview.LinkPreview.to_dict` | دالة |
| `لينكبريفيو_لينكبريفيو_لينك_بريفيو_ابسولوت_فافيكون` | `linkpreview.linkpreview.LinkPreview.absolute_favicon` | دالة |
| `لينكبريفيو_لينكبريفيو_لينك_بريفيو_ابسولوت_يماج` | `linkpreview.linkpreview.LinkPreview.absolute_image` | دالة |
| `لينكبريفيو_لينكبريفيو_لينك_بريفيو_تيتل` | `linkpreview.linkpreview.LinkPreview.title` | دالة |
| `لينكبريفيو_لينكبريفيو_لينك_بريفيو_ديسكريبتيون` | `linkpreview.linkpreview.LinkPreview.description` | دالة |
| `لينكبريفيو_لينكبريفيو_لينك_بريفيو_ساورسيس` | `linkpreview.linkpreview.LinkPreview.sources` | دالة |
| `لينكبريفيو_لينكبريفيو_لينك_بريفيو_سيت_اسم` | `linkpreview.linkpreview.LinkPreview.site_name` | دالة |
| `لينكبريفيو_لينكبريفيو_لينك_بريفيو_فافيكون` | `linkpreview.linkpreview.LinkPreview.favicon` | دالة |
| `لينكبريفيو_لينكبريفيو_لينك_بريفيو_فورك_تيتل` | `linkpreview.linkpreview.LinkPreview.force_title` | دالة |
| `لينكبريفيو_لينكبريفيو_لينك_بريفيو_يماج` | `linkpreview.linkpreview.LinkPreview.image` | دالة |
| `لينكبريفيو_هيديرس_تشروم` | `linkpreview.headers.chrome` | دالة |
| `لينكبريفيو_هيديرس_تويتيربوت` | `linkpreview.headers.twitterbot` | دالة |
| `لينكبريفيو_هيديرس_تيليجرامبوت` | `linkpreview.headers.telegrambot` | دالة |
| `لينكبريفيو_هيديرس_جوجليبوت` | `linkpreview.headers.googlebot` | دالة |
| `لينكبريفيو_هيديرس_فيريفوكس` | `linkpreview.headers.firefox` | دالة |
| `لينكبريفيو_هيديرس_يميساجيبوت` | `linkpreview.headers.imessagebot` | دالة |
| `لينكبريفيو_هيلبيرس_تيتليز` | `linkpreview.helpers.titleize` | دالة |
| `لينكبريفيو_هيلبيرس_كسول_اتريبوت` | `linkpreview.helpers.LazyAttribute` | دالة |
| `لينكبريفيو_يكسيبتيونس_بلوكيد_ادريس_خطأ` | `linkpreview.exceptions.BlockedAddressError` | دالة |
| `لينكبريفيو_يكسيبتيونس_لينك_بريفيو_استثناء` | `linkpreview.exceptions.LinkPreviewException` | دالة |
| `لينكبريفيو_يكسيبتيونس_ماكسيموم_كونتينت_حجم_خطأ` | `linkpreview.exceptions.MaximumContentSizeError` | دالة |
| `لينكبريفيو_يكسيبتيونس_ينفاليد_كونتينت_خطأ` | `linkpreview.exceptions.InvalidContentError` | دالة |
| `لينكبريفيو_يكسيبتيونس_ينفاليد_ميم_نوع_خطأ` | `linkpreview.exceptions.InvalidMimeTypeError` | دالة |
| `لينكبريفيو_بريفيو_ستشيماباس_BLOG` | `linkpreview.preview.schemabase.BLOG` | ثابت |
| `لينكبريفيو_بريفيو_ستشيماباس_ورجانيزاتيون` | `linkpreview.preview.schemabase.ORGANIZATION` | ثابت |
| `لينكبريفيو_بريفيو_ستشيماباس_ويبسيت` | `linkpreview.preview.schemabase.WEBSITE` | ثابت |
| `لينكبريفيو_جرابير_CHUNK_SIZE` | `linkpreview.grabber.CHUNK_SIZE` | ثابت |
| `لينكبريفيو_جرابير_MAX_ريديريكتس` | `linkpreview.grabber.MAX_REDIRECTS` | ثابت |
| `لينكبريفيو_جرابير_أقصى_حجم` | `linkpreview.grabber.MAXSIZE` | ثابت |
| `لينكبريفيو_جرابير_ريسيف_مهلة` | `linkpreview.grabber.RECEIVE_TIMEOUT` | ثابت |
| `لينكبريفيو_جرابير_ينيتيال_مهلة` | `linkpreview.grabber.INITIAL_TIMEOUT` | ثابت |
