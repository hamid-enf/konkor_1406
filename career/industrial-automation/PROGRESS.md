# ردیاب پیشرفت — نرم‌افزار صنعتی و اتوماسیون

**وضعیت در ۱۴۰۵/۱۰/۰۸:** جلسهٔ دوم A1 برگزار شد؛ خواندن دیتاشیت یک ترانسمیتر راداری سطح و ارزیابی چهار تمرین انجام شد. هیچ مهارتی هنوز VERIFIED نیست.

## وضعیت کلان

| حوزه | وضعیت | اولویت |
|---|---|---|
| ابزار دقیق Core | IN_PROGRESS | A0 و بخش دیتاشیت A1 آموزش اولیه شده؛ A2 و A3–A9 باقی است |
| ابزار دقیق Intermediate | NOT_STARTED | انتخابی، ۸–۱۴ ساعت |
| ابزار دقیق Advanced | DEFERRED | خارج از مسیر فعلی |
| PLC زیمنس / TIA Portal | NOT_STARTED | اولویت اصلی |
| HMI / WinCC | NOT_STARTED | اولویت بالا |
| SCADA | NOT_STARTED | منبع تکمیلی هنوز انتخاب نشده |
| Factory I/O | NOT_STARTED | شبیه‌سازی یکپارچه |
| Modbus TCP | NOT_STARTED | یکپارچه‌سازی نرم‌افزاری |
| OPC UA | NOT_STARTED | یکپارچه‌سازی نرم‌افزاری |
| PROFINET | NOT_STARTED | شناخت و عیب‌یابی مقدماتی |
| C# / Python Logger | NOT_STARTED | مزیت نرم‌افزاری پروژه |
| PID مقدماتی | NOT_STARTED | تکمیلی |
| DCS | DEFERRED | شناخت معماری |
| VFD | DEFERRED | بعد از PLC |
| پروژهٔ نهایی | NOT_STARTED | خروجی رزومه |

## مهارت‌های ابزار دقیق

| مهارت | وضعیت | شاهد لازم |
|---|---|---|
| معماری حلقهٔ کنترل | LEARNED | توضیح مسیر Process تا PLC Output و تفکیک Measurement/Monitoring/Control/Protection؛ آزمون اولیه انجام شد |
| Range/Span/Accuracy و خواندن دیتاشیت | LEARNED | محاسبات Span/Accuracy و تحلیل دیتاشیت FMR10B؛ محدودیت‌های Range، Accuracy، Resolution، خروجی و بار حلقه بررسی شد |
| سیگنال 4–20mA | IN_PROGRESS | محاسبهٔ جریان و تحلیل جریان خطای 3.5mA و بار 300Ω در مثال FMR10B؛ Live Zero، تشخیص خطا، سیم‌بندی و تمرین‌های بیشتر باقی است |
| فشار و DP | NOT_STARTED | تشخیص اصل کار و انتخاب ساده |
| RTD و Thermocouple | NOT_STARTED | مقایسه و انتخاب سناریومحور |
| Level Measurement | NOT_STARTED | مقایسهٔ روش‌ها |
| Flow Measurement | NOT_STARTED | مقایسهٔ فناوری‌ها و محدودیت‌ها |
| Control Valve/Actuator | NOT_STARTED | شرح نقش و حالت Fail |
| P&ID و I/O List | NOT_STARTED | خواندن نقشهٔ ساده |
| Loop Diagram | NOT_STARTED | دنبال‌کردن مسیر تجهیز تا PLC |
| عیب‌یابی حلقه | NOT_STARTED | تحلیل حداقل ۵ سناریو |

## مهارت‌های نرم‌افزار و اتوماسیون

| مهارت | وضعیت | شاهد لازم |
|---|---|---|
| TIA Portal Project/Device | NOT_STARTED | فایل پروژه |
| LAD/FBD | NOT_STARTED | چند مدار تست‌شده |
| Timer/Counter/Edge | NOT_STARTED | پروژهٔ تست |
| DB/FC/FB | NOT_STARTED | بلوک قابل استفادهٔ مجدد |
| DI/DO | NOT_STARTED | سناریوهای تست |
| AI/AO و Scaling | NOT_STARTED | محاسبات و برنامهٔ اجراشده |
| Interlock/Permissive/Trip | NOT_STARTED | جدول تست |
| Watch/Trace/Diagnostics | NOT_STARTED | گزارش عیب‌یابی |
| WinCC HMI | NOT_STARTED | صفحات Runtime |
| Alarm/Trend | NOT_STARTED | نمایش و تست |
| Factory I/O | NOT_STARTED | صحنهٔ متصل به PLC |
| Modbus TCP یا OPC UA | NOT_STARTED | Client/Logger قابل اجرا |
| PID مقدماتی | NOT_STARTED | مدل Xcos و پاسخ |
| پروژهٔ مخزن | NOT_STARTED | مخزن پروژه و دمو |

## وضعیت‌ها

- NOT_STARTED: شروع نشده
- IN_PROGRESS: در حال مطالعه
- LEARNED: آموزش و تمرین اولیه انجام شده
- PRACTICED: تمرین مستقل و قابل تکرار انجام شده
- VERIFIED: خروجی قابل بازبینی و دفاع فنی وجود دارد
- REVISIT: نیاز به مرور
- DEFERRED: عمداً به مرحلهٔ بعد موکول شده

تغییر وضعیت باید بر اساس عملکرد و شواهد باشد؛ صرف تماشای ویدئو برای VERIFIED کافی نیست.

## فرم ثبت هر جلسه

- تاریخ:
- موضوع/ماژول:
- منبع یا لینک:
- زمان واقعی:
- تمرین انجام‌شده:
- نتیجه:
- خطا/ابهام:
- پیوند فایل یا تصویر:
- وضعیت جدید:

## دروازهٔ رزومه

تا پیش از تکمیل پروژه، دانش به‌عنوان آشنایی یا تمرین شبیه‌سازی‌شده معرفی شود. پس از تکمیل:
- فقط پروتکل واقعاً پیاده‌سازی‌شده نام برده شود.
- فقط بخش‌های PLC و HMI که خود کاربر اجرا و عیب‌یابی کرده درج شوند.
- شبیه‌سازی با سابقهٔ راه‌اندازی واقعی اشتباه نشود.


## گزارش جلسات

### جلسه ۱ — A0 و بخش پایه‌ای A1
- تاریخ: ۱۴۰۵/۱۰/۰۶ (۲۰۲۶-۱۲-۲۷)
- موضوع: ساختار حلقهٔ اندازه‌گیری و کنترل؛ Measurement/Monitoring/Control/Protection؛ Open-loop و Closed-loop؛ نقش Sensor، Transmitter، PLC AI، Logic، Output و Actuator؛ Range، LRV، URV، Span، Accuracy، Precision، Repeatability، Resolution، Drift، Linearity، Hysteresis و Response Time.
- منبع/روش: آموزش تعاملی؛ مثال سطح مخزن و محاسبات 4–20mA.
- زمان واقعی: ثبت نشده.
- تمرین‌ها:
  - تبدیل PV=5m در رنج 2–8m به جریان 12mA — صحیح.
  - محاسبهٔ Accuracy برابر ±0.25% از Span=20m؛ فرمول درست نوشته شد و نتیجهٔ نهایی ±0.05m تکمیل شد.
  - تشخیص Repeatability خوب و Accuracy ضعیف‌تر در نمونه‌های 7.10 تا 7.11m با مرجع 7m — مفهوم صحیح؛ تمایز خطای سیستماتیک و پراکندگی توضیح داده شد.
  - تحلیل عدم راه‌اندازی پمپ با وجود نمایش صحیح PV و فعال بودن Q0.0 — مسیر Control Wiring، Relay/Contactor، Protection/Drive، Motor و Pump Mechanics مرور شد.
- نتیجه: مفاهیم پایهٔ حلقه و مشخصات اندازه‌گیری آموزش داده شد؛ پاسخ‌های مفهومی اولیه قابل قبول بود.
- خطا/ابهام: در عیب‌یابی، ابتدا فقط Actuator نام برده شد؛ با راهنمایی، بررسی مسیر فرمان و خود تجهیز نهایی تفکیک شد.
- وضعیت: A0 و مبانی اولیه A1 آموزش داده شدند؛ این بخش هنوز به‌معنای تکمیل کل A0/A1 یا تسلط عملی نیست.
- نقطهٔ شروع جلسهٔ بعد: تکمیل A1 با بررسی ساختار دیتاشیت واقعی یک Level Transmitter (مدل، Range/Calibrated Range، Output، Supply، Process Connection، Wetted Materials، Accuracy و شرایط کاری)، سپس Dead Band و تفاوت خطای تجهیز با خطای نصب/سیم‌کشی. پس از آن ورود به A2 و تمرین‌های بیشتر 4–20mA.


### جلسه ۲ — تکمیل A1: خواندن دیتاشیت ترانسمیتر سطح
- تاریخ: ۱۴۰۵/۱۰/۰۸ (۲۰۲۶-۱۲-۲۹)
- موضوع: بررسی دیتاشیت Endress+Hauser Micropilot FMR10B؛ اصل Free-space Radar، فرکانس 80 GHz، برد اندازه‌گیری، Accuracy، Resolution، خروجی 4–20mA، تغذیه 12–30VDC، مقاومت بار و اتصالات.
- منبع: صفحه و دیتاشیت رسمی سازنده؛ مدل FMR10B.
- تمرین‌ها:
  - انتخاب تجهیز برای مخزن 8m با برد اسمی 10m: کاربر محدودیت بررسی صرفاً عدد برد را تشخیص داد و به خواص سیال، بازتاب رادار و محل نصب اشاره کرد؛ Blocking Distance و Echo مزاحم تکمیل شد.
  - Accuracy در فاصله 4m: ±5mm و بازه 3.995 تا 4.005m — صحیح.
  - بار حلقه: 250Ω ورودی AI + 50Ω سیم = 300Ω؛ کمتر از حد تقریبی 522Ω در 24V — صحیح.
  - جریان 3.5mA: به‌درستی به‌عنوان وضعیت خطا/آلارم و نه PV عادی تشخیص داده شد؛ تفسیر دقیق وابسته به تنظیمات جریان خطای تجهیز و محدوده تشخیصی است.
- نتیجه: A1 در سطح آموزش و تمرین اولیه پوشش داده شد؛ تسلط میدانی یا تأیید عملی ادعا نمی‌شود.
- نکات نیازمند تثبیت: انتخاب رادار با توجه به Dielectric Constant، شرایط سطح، نازل و Blocking Distance؛ تفسیر جریان خطا بر اساس NAMUR NE 43 و تنظیمات سازنده.
- وضعیت: A1 = LEARNED؛ A2 = IN_PROGRESS/آغاز نشده از نظر آموزش کامل.
- نقطهٔ شروع جلسهٔ بعد: A2 — سیگنال‌های صنعتی؛ Analog در برابر Digital، علت Live Zero در 4–20mA، تبدیل جریان به PV و برعکس، حدود عادی/تشخیصی و سپس Active/Passive و حلقهٔ 2-wire.
