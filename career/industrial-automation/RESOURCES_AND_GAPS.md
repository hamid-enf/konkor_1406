# منابع، وضعیت دوره‌ها و شکاف‌های آموزشی

**بازنگری:** ۱۴۰۵/۱۰/۰۵ — ۲۰۲۶-۱۲-۲۶

## ۱. اولویت منابع

| اولویت | منبع | تصمیم فعلی | کاربرد |
|---:|---|---|---|
| ۱ | [دورهٔ PLC زیمنس ماهر](https://maher.ir/course/siemens/) | منبع ویدئویی اصلی | TIA Portal، S7، LAD/FBD، AI/AO، بلوک‌ها، HMI و شبکه |
| ۲ | آموزش ابزار دقیق با دستیار + دیتاشیت سازندگان | منبع اصلی ابزار دقیق | فقط Core و Intermediate ضروری، حدود ۲۶–۳۸ ساعت مجموع |
| ۳ | مستندات رسمی Siemens | مرجع فنی و رفع اشکال | نسخه، TIA Portal، PLCSIM، WinCC |
| ۴ | Factory I/O | آزمایشگاه سه‌بعدی | تست PLC و فرایند شبیه‌سازی‌شده؛ Trial را نزدیک زمان یکپارچه‌سازی فعال کن |
| ۵ | WinCC Runtime Simulation | ابزار اصلی HMI | تست صفحات و Runtime؛ قابلیت‌ها وابسته به نوع WinCC است |
| ۶ | Scilab/Xcos | مکمل PID | مدل فرایند و پاسخ حلقه |
| ۷ | QElectroTech | نقشه‌کشی | مدارک و شماتیک، نه شبیه‌ساز |
| ۸ | منابع پروتکل Modbus/OPC UA | در مرحلهٔ یکپارچه‌سازی | ساخت ابزار Client/Logger با C# یا Python |

## ۲. دوره‌های PIN و INS نماتک

کاربر گزارش کرده نسخهٔ در دسترس PIN ناقص و دانلود/نسخهٔ INS نامطمئن یا معیوب است.

تصمیم:
- این دوره‌ها از منبع اصلی حذف شده‌اند.
- اگر فایل/جلسهٔ مشخصی سالم بود، فقط برای مشاهدهٔ تجهیز یا مثال به‌صورت مرجع جانبی استفاده شود.
- هیچ بخشی از محتوای ناقص حدس زده نشود.
- سرفصل آموزشی لازم در INSTRUMENTATION_CURRICULUM.md بازسازی شده و به دورهٔ کامل ۸۸ ساعته وابسته نیست.

## ۳. دوره‌های مکمل موجود

| منبع | وضعیت | تصمیم |
|---|---|---|
| مثلث زرد — مدار فرمان/تجهیزات فرمان | در دسترس یا قابل دسترسی از سوی کاربر، وضعیت مالکیت نامشخص | فقط فصل‌های نقشه‌خوانی، کنتاکتور/رله و مدار فرمان در صورت نیاز |
| مثلث زرد — بریکر و حفاظت فشار ضعیف | فرعی | شناخت MCB/MCCB/MPCB و حفاظت موتور؛ خارج از فوکوس |
| ماهر — برق صنعتی صفر تا صد | فرعی | کل دوره لازم نیست؛ فقط مبانی موردنیاز |
| ماهر — درایو من | مرحلهٔ بعد | پس از PLC و پروژهٔ اصلی |
| ماهر — اتوماسیون تکمیلی | نامشخص | تا تطبیق سرفصل و فناوری هدف متوقف |
| مهندس فرجی — PLC مقدماتی/پیشرفته | مکمل اختیاری | دوره‌های S7-300/400؛ موضوعات مفید مثل Scaling و DB/FC/FB در صورت نیاز |
| برق‌پلاس — PLC زیمنس | جایگزین تأییدنشده | تا بررسی نسخه، سخت‌افزار و تمرین‌ها، با ماهر موازی دیده نشود |

## ۴. شکاف‌های باز

| شکاف | وضعیت | اقدام |
|---|---|---|
| دورهٔ اصلی HMI/SCADA | هنوز انتخاب نشده | بعد از شروع PLC، منابع را ارزیابی و فقط یک مسیر مکمل انتخاب کن |
| نسخهٔ دقیق TIA/PLCSIM | نامشخص | از دورهٔ ماهر استخراج و سپس نصب/سازگاری بررسی شود |
| Factory I/O Edition | هنوز انتخاب/خرید نشده | Driver و Edition سازگار را پیش از Trial بررسی کن |
| Modbus TCP/OPC UA | منابع در برنامه مشخص شده‌اند، دورهٔ اصلی انتخاب نشده | از مستندات رسمی و یک پیاده‌سازی کوچک استفاده کن |
| مدل فرایند برای PLC | هنوز ساخته نشده | ابتدا مدل سادهٔ مخزن؛ بعد Factory I/O/Xcos |
| تجربهٔ فیزیکی کالیبراسیون | بدون سخت‌افزار ممکن نیست | فقط نظریه و simulation؛ در رزومه تجربهٔ عملی ادعا نشود |

## ۵. منابع فنی مرجع

- Siemens TIA Portal: https://sieportal.siemens.com/en-gb/products-services/10314843
- Siemens Automation Framework / PLC Simulation: https://docs.tia.siemens.cloud/r/en-us/v3.0/automation-framework/automation-framework-v3.0/13.-simulation/13.1.-overview/13.1.1.-simulating-plc-logic-with-s7-plcsim
- Siemens WinCC Unified Simulation: https://docs.tia.siemens.cloud/r/en-us/v21/simulate-runtime-rt-unified/simulating-unified-pc-rt-unified/basics-of-simulation-rt-unified
- Factory I/O Siemens Edition: https://factoryio.com/siemens-edition
- Factory I/O Driver for S7-PLCSIM: https://docs.factoryio.com/manual/drivers/s7-plcsim/
- ISA-5.1-2024: https://www.isa.org/standard/isa-5-1
- Emerson Measurement Instrumentation: https://www.emerson.com/en-us/automation/measurement-instrumentation
- Endress+Hauser: https://www.endress.com/
- WIKA: https://www.wika.com/
- Yokogawa: https://www.yokogawa.com/

قیمت، نسخه، قابلیت و شرایط مجوز ابزارها باید هنگام نصب/خرید دوباره از صفحهٔ رسمی بررسی شوند.
