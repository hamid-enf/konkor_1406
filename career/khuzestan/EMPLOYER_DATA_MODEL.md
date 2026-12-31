# مدل دادهٔ اطلس کارفرمایان و مراکز فنی

**هدف:** نگهداری اطلاعات قابل استخراج، جست‌وجو و ایندکس دربارهٔ شرکت‌ها، کارخانه‌ها، کارگاه‌ها، آزمایشگاه‌ها و سایر مقصدهای بالقوهٔ همکاری. این مدل جایگزین پرونده‌های روایی شهرها نیست؛ استاندارد ثبت و مهاجرت تدریجی داده‌هاست.

## ۱. اصول مدل‌سازی

1. **Employer-first:** هر رکورد نمایندهٔ یک کارفرما/مجموعه یا یک محل فیزیکی مشخص است؛ داشتن آگهی استخدام شرط ایجاد رکورد نیست.
2. **یک محل، یک رکورد مکانی:** دفتر، کارخانه، شعبه، کارگاه و فروشگاه یک شرکت را در صورت تفاوت مکان جدا ثبت کن و با parent_employer_id به سازمان مادر وصل کن.
3. **Vacancy جدا از Employer:** آگهی استخدام جدول/زیررکورد جداست و با employer_id به مجموعه وصل می‌شود.
4. **No guessing:** مقدار نامعلوم null یا UNKNOWN است؛ آدرس یا مختصات ساختگی ممنوع.
5. **Field-level evidence:** برای هر آدرس، تلفن، ایمیل، حوزه فعالیت و وضعیت بهره‌برداری منبع و تاریخ ثبت شود.
6. **History, not overwrite:** تغییر شماره، آدرس یا وضعیت فعالیت باید در change log/تاریخچه نگهداری شود.
7. **Deduplication:** نام تجاری و نام ثبتی یک مجموعه با aliasها ادغام می‌شوند؛ دو شعبه/کارخانهٔ متفاوت یکی نمی‌شوند.

## ۲. شناسهٔ پایدار

فرمت پیشنهادی:

IR-{PROVINCE}-{CITY}-{NNNN}

نمونه: IR-KHZ-AHV-0001، IR-KHZ-GOT-0001، IR-ILM-ILM-0001.

کدهای فعلی:
- استان خوزستان: KHZ
- استان ایلام: ILM
- اهواز: AHV
- گتوند: GOT
- شوشتر: SHU
- شوش: SHS
- دزفول: DEZ
- اندیمشک: AND
- مسجدسلیمان: MSL
- ایلام: ILM

شناسه پس از ایجاد تغییر نمی‌کند و پس از غیرفعال‌شدن نیز دوباره استفاده نمی‌شود.

## ۳. فیلدهای رکورد کارفرما/مکان

| فیلد | نوع پیشنهادی | توضیح |
|---|---|---|
| employer_id | string | شناسه یکتا و ثابت |
| parent_employer_id | string/null | سازمان مادر در صورت شعبه/کارخانه |
| province, province_code | string | استان |
| city, city_code | string | شهر |
| official_name | string/null | نام ثبتی/رسمی |
| brand_name | string/null | نام تجاری |
| aliases | string[] | نام‌های دیگر برای جست‌وجو و حذف تکرار |
| site_type | enum | کارخانه، دفتر، کارگاه، آزمایشگاه، فروشگاه تخصصی، شعبه |
| organization_type | enum | تولیدکننده، پیمانکار، شرکت مهندسی، تعمیرگاه، آزمایشگاه، خدمات‌دهنده، تأمین‌کننده |
| categories | string[] | طبقه‌بندی تخصصی از taxonomy این سند |
| products_services | string[] | محصولات و خدمات مستند |
| technical_profile | string | شرح فنی فعالیت و تجهیزات/فرایندهای مرتبط |
| address | string/null | نشانی دقیق همان محل، نه لزوماً دفتر مرکزی |
| industrial_zone | string/null | شهرک صنعتی/ناحیه |
| district | string/null | محله/منطقه |
| geo.lat, geo.lon | number/null | مختصات WGS84؛ فقط با منبع |
| map_urls | string[] | لینک مستقیم نقشه |
| contacts | object[] | کانال‌های تماس و وضعیت تأیید هرکدام |
| website, email | string/null | وب‌سایت و ایمیل معتبر/منتسب |
| social_links | object[] | شبکه اجتماعی همراه نوع و اصالت لینک |
| operating_status | enum | وضعیت فعالیت |
| location_confidence | enum | اعتبار نشانی/مکان |
| contact_confidence | enum | اعتبار تماس |
| evidence | object[] | منابع و ادعاهای پشتیبانی‌شده |
| fit | object | تناسب فنی با متقاضی |
| hiring_status | enum | وضعیت جذب، مستقل از فعالیت شرکت |
| vacancies | object[] | فرصت‌های شغلی مجزا و تاریخ‌دار |
| contact_history | object[] | تماس/مراجعه و نتیجه |
| first_seen, last_checked | date | اولین مشاهده و آخرین بررسی |
| notes | string[] | ابهام‌ها، هشدارها و نکات پیگیری |

## ۴. Taxonomy تخصصی

دسته‌ها چندانتخابی هستند:
- electronics_rnd: تحقیق و توسعه الکترونیک
- digital_electronics: الکترونیک دیجیتال و طراحی سیستم
- embedded_firmware: سیستم نهفته، میکروکنترلر و Firmware
- pcb_design: طراحی PCB و نمونه‌سازی
- pcb_repair: تعمیر، عیب‌یابی و مهندسی معکوس برد
- industrial_electronics: الکترونیک صنعتی
- power_electronics: الکترونیک قدرت، UPS، درایو و منابع تغذیه
- industrial_automation: PLC، HMI، SCADA و اتوماسیون
- instrumentation: ابزار دقیق، سنسور و کنترل فرایند
- calibration: کالیبراسیون و آزمون
- medical_electronics: تجهیزات پزشکی الکترونیکی
- industrial_maintenance: تعمیرات و نگهداری برق/کنترل
- electrical_panels: طراحی و ساخت تابلو
- software_it: نرم‌افزار و فناوری اطلاعات
- electronics_supply: تأمین تخصصی قطعات و تجهیزات

## ۵. وضعیت‌ها

### فعالیت مجموعه
- OPERATING_CONFIRMED: فعالیت از منبع رسمی تازه یا تماس مستقیم تأیید شده.
- OPERATING_UNVERIFIED: رکورد/وب‌سایت وجود دارد، اما فعالیت جاری تأیید نشده.
- INACTIVE_CONFIRMED: تعطیلی/توقف فعالیت با منبع معتبر تأیید شده.
- STATUS_CONFLICT: شواهد متناقض‌اند.

### نشانی و مکان
- ADDRESS_OFFICIAL: نشانی در منبع رسمی مجموعه.
- ADDRESS_CONFIRMED_BY_CALL: نشانی با تماس مستقیم تأیید شده.
- ADDRESS_DIRECTORY_ONLY: فقط دایرکتوری/نقشهٔ ثانویه.
- LOCATION_CONFLICT: چند نشانی متعارض.
- CITY_ONLY: فقط شهر معلوم است.
- UNKNOWN: اطلاعات کافی نیست.

### تماس
- CONTACT_OFFICIAL، CONTACT_CONFIRMED_BY_CALL، CONTACT_DIRECTORY_ONLY، CONTACT_INVALID، UNKNOWN.

### استخدام
- OPEN_CONFIRMED: آگهی فعال و باز بودن اقدام تأیید شده.
- POSTED_UNVERIFIED: آگهی قابل مشاهده، اما فعال‌بودن جذب تأیید نشده.
- NO_CURRENT_POSTING_FOUND: در جست‌وجوی ثبت‌شده آگهی فعلی پیدا نشده؛ به معنی نبود استخدام داخلی نیست.
- DIRECT_CONTACT_REQUIRED: باید از شرکت پرس‌وجو شود.
- UNKNOWN: هنوز بررسی نشده.

### تناسب فنی
- fit_score: عدد ۱ تا ۵ همراه با دلیل مشخص.
- fit_categories: دسته‌های مرتبط.
- fit_rationale: دلیل فنی؛ نیاز کارخانه به موتور/درایو/PLC را از وجود vacancy واقعی تفکیک کن.
- entry_roles: نقش‌های محتمل برای استعلام، نه عنوان شغلی قطعی.

## ۶. شواهد و منابع

برای هر منبع:
- source_id
- source_type: OFFICIAL_WEBSITE, COMPANY_SOCIAL, MAP, REGISTRY, DIRECTORY, JOB_BOARD, NEWS, PHONE_CALL, USER_PROVIDED
- url
- accessed_at
- supports: دقیقاً چه فیلد/ادعایی را پشتیبانی می‌کند؟
- reliability: HIGH, MEDIUM, LOW
- notes

منبعی که فقط نام شرکت را نشان می‌دهد، آدرس یا فعالیت صنعتی را اثبات نمی‌کند. برای اطلاعات مهم ترجیحاً دو منبع مستقل به‌کار ببر؛ تماس مستقیم برای شماره و محل مراجعه اولویت دارد.

## ۷. نمونهٔ ساختار JSON

~~~json
{
  "employer_id": "IR-KHZ-AHV-0001",
  "parent_employer_id": null,
  "province": "خوزستان",
  "province_code": "KHZ",
  "city": "اهواز",
  "city_code": "AHV",
  "official_name": null,
  "brand_name": "نمونه شرکت",
  "aliases": [],
  "site_type": "FACTORY",
  "organization_type": "MANUFACTURER",
  "categories": ["industrial_electronics", "embedded_firmware"],
  "products_services": [],
  "technical_profile": "",
  "address": null,
  "industrial_zone": null,
  "district": null,
  "geo": {"lat": null, "lon": null, "crs": "EPSG:4326"},
  "map_urls": [],
  "contacts": [],
  "website": null,
  "email": null,
  "social_links": [],
  "operating_status": "OPERATING_UNVERIFIED",
  "location_confidence": "UNKNOWN",
  "contact_confidence": "UNKNOWN",
  "evidence": [],
  "fit": {
    "fit_score": null,
    "fit_categories": [],
    "fit_rationale": "",
    "entry_roles": []
  },
  "hiring_status": "UNKNOWN",
  "vacancies": [],
  "contact_history": [],
  "first_seen": "2026-12-31",
  "last_checked": "2026-12-31",
  "notes": []
}
~~~

این فقط قالب است؛ مقادیر نمونه نباید به‌عنوان دادهٔ واقعی وارد بانک شوند.

## ۸. خروجی‌های آینده برای استخراج و ایندکس

- JSON/JSONL: منبع دادهٔ ساختاریافته برای پردازش و ingestion.
- CSV: فهرست تماس و فیلتر ساده.
- GeoJSON: نمایش مکانی؛ هر Feature به یک محل فیزیکی با مختصات معتبر مربوط است.
- Markdown شهر: شرح و تحلیل و منابع انسانی‌خوانا.
- تا پیش از مهاجرت و اعتبارسنجی ساختاریافته، فایل Markdown شهرها مرجع محتوایی است؛ خروجی‌های مشتق‌شده نباید منبع حقیقت موازی بسازند.


## ۹. موجودی‌های خام دایرکتوری و سرنخ‌های هنوز بررسی‌نشده

گاهی یک دایرکتوری یک فهرست تجمیعی از شرکت‌ها/واحدهای تولیدی شهر ارائه می‌کند. این فهرست باید حفظ شود، اما نباید هر نام آن را بدون بررسی به‌عنوان کارفرمای تأییدشده وارد `records` کرد.

در فایل JSON شهر می‌توان این فیلدهای سطح‌بالا را نگهداری کرد:

- `record_count`: تعداد رکوردهای کامل کارفرما/محل در `records`.
- `directory_inventory_count`: تعداد نام‌های موجودی خام.
- `directory_inventory_source`: منبع صفحهٔ فهرست، تاریخ دسترسی و درجهٔ اعتبار.
- `directory_inventory[]`: نام خام، صنعت/گروه، وضعیت بررسی و شناسه رکورد کامل در صورت ارتقا.

وضعیت‌های پیشنهادی برای هر نام خام:
- `UNREVIEWED_CANDIDATE`: نام فهرست شده اما جزئیات باز نشده.
- `REVIEWED`: برای آن رکورد کامل جداگانه ایجاد شده؛ `promoted_to_record_id` باید مقدار داشته باشد.
- `POSSIBLE_DUPLICATE`: احتمال تکرار/هم‌پوشانی با رکورد دیگر؛ ادغام تا تأیید انجام نشود.
- `OUTSIDE_CORE_CITY_REVIEW_REQUIRED`: محدودهٔ شهرستانی یا حومه‌ای که باید از هستهٔ شهر جدا بماند.
- `COUNTY_ROADSIDE_CANDIDATE`: واحد کنار جاده/محور بیرونی شهرستان؛ فاصله و مرز مکانی نیازمند بازبینی.
- `INSUFFICIENT_IDENTITY`: نام یا هویت حقوقی برای ایجاد رکورد کامل کافی نیست.

**قاعده شمارش:** تعداد `directory_inventory` هیچ‌وقت به تعداد `records` یا تعداد کارفرمایان فعال اضافه نمی‌شود. اگر یک نام به رکورد کامل ارتقا یافت، همان نام با `promoted_to_record_id` به آن متصل می‌شود و در inventory باقی می‌ماند تا سابقهٔ منشأ داده حفظ شود.

## ۱۰. تاریخچه و تغییرات مکانی

برای تغییر آدرس/شماره/نام، مقدار قبلی حذف نشود؛ در `notes` یا تاریخچهٔ تغییر ثبت شود. اگر یک شرکت دفتر، کارخانه و کارگاه‌های جدا دارد، محل‌ها با شناسه‌های مستقل ذخیره و با `parent_employer_id` به سازمان مادر متصل شوند. تیم سیار کالیبراسیون/تعمیرات را می‌توان با `site_type=MOBILE_CALIBRATION_SERVICE` یا نوع مشابه ثبت کرد؛ آدرس ثابتِ نامعلوم را حدس نزن.
