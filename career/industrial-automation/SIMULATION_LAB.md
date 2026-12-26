# آزمایشگاه شبیه‌سازی ابزار دقیق و اتوماسیون

**هدف:** انجام بیشترین تمرین عملی ممکن بدون خرید PLC، سنسور، ترانسمیتر، HMI یا کیت آموزشی فیزیکی.

**تاریخ بررسی منابع نرم‌افزاری:** ۱۴۰۵/۱۰/۰۵ (۲۰۲۶-۱۲-۲۶).

## ۱. ترکیب اصلی پیشنهادی

### A. TIA Portal + S7-PLCSIM — شبیه‌سازی PLC زیمنس

- [Siemens STEP 7 / TIA Portal](https://sieportal.siemens.com/en-gb/products-services/10314843)
- [راهنمای رسمی S7-PLCSIM](https://support.industry.siemens.com/cs/attachments/109976975/S7-PLCSIM_Help_en-US.pdf)
- [مستندات S7-PLCSIM](https://docs.tia.siemens.cloud/)

کاربرد:
- ساخت پروژهٔ S7-1200 و پیکربندی سخت‌افزار/ماژول‌ها.
- دانلود برنامه به CPU مجازی.
- اجرای PLC، Watch Table، Program Status، Diagnostics و تست منطق.
- تغییر ورودی‌های شبیه‌سازی و بررسی خروجی‌ها.
- تست منطق interlock، timer، counter، alarm و scaling.

محدودیت:
- S7-PLCSIM معمولی برای اعتبارسنجی منطق PLC و تغییر/مشاهدهٔ تگ‌ها و I/O مجازی مناسب است؛ به‌تنهایی یک کارخانه یا ترانسمیتر واقعی را مدل نمی‌کند.
- Siemens در مستندات جدید، شبیه‌سازی دقیق‌تر رفتار سیستم/پریفرال و فرایند را به ترکیب S7-PLCSIM Advanced و SIMIT نسبت می‌دهد؛ این سطح به نرم‌افزار و مجوز جداگانه نیاز دارد و برای برنامهٔ فعلی الزام نیست. [مقایسهٔ رویکردهای رسمی شبیه‌سازی](https://docs.tia.siemens.cloud/r/en-us/v2.2/automation-framework/automation-framework-v2.2/16.-simulation/16.1.-overview).
- نسخهٔ نرم‌افزار باید با نسخهٔ دورهٔ ماهر و CPU انتخابی سازگار باشد. جدیدترین نسخه را صرفاً به دلیل جدیدتر بودن نصب نکن.
- نکتهٔ نسخه‌ای مهم: در مستندات جاری Siemens برای STEP 7 Basic V21.1، شبیه‌ساز دیگر داخل بستهٔ STEP 7 نیست و S7-PLCSIM Advanced به‌صورت دانلود جداگانه ارائه می‌شود. در نسخه‌های قدیمی‌تر بسته‌بندی متفاوت بوده است. بنابراین تا زمانی که نسخهٔ دقیق TIA Portal دورهٔ ماهر و مدل CPU مشخص نشده، هیچ نسخه‌ای را نصب یا خریداری نکن. [توضیح رسمی Siemens دربارهٔ STEP 7 Basic V21.1](https://sieportal.siemens.com/en-eg/products-services/10314828).

### B. Factory I/O — کارخانهٔ سه‌بعدی

- [وب‌سایت رسمی](https://factoryio.com/)
- [امکانات و I/O آنالوگ/دیجیتال](https://factoryio.com/features)
- [راهنمای اتصال PLC شبیه‌سازی‌شده](https://support.factoryio.com/article/28-do-i-need-to-have-a-plc-to-use-factory-i-o)
- [آزمایش ۳۰ روزه](https://factoryio.com/start-trial)

کاربرد:
- ساخت/اجرای سناریوهای صنعتی سه‌بعدی.
- مشاهدهٔ واکنش سنسورها و عملگرها.
- ورودی و خروجی دیجیتال و آنالوگ در سطح داده.
- اتصال به S7-PLCSIM/PLCSIM Advanced، PLC واقعی، OPC UA یا Modbus TCP بر اساس Edition/Driver.
- تزریق برخی خرابی‌های سنسور و عملگر برای تمرین عیب‌یابی.

پیشنهاد استفاده:
- دورهٔ آزمایشی ۳۰ روزه را زود فعال نکن. آن را برای هفته‌های ۱۴ و ۱۵ نگه دار، زمانی که برنامهٔ PLC آمادهٔ اتصال است.
- ابتدا سناریوی آمادهٔ Filling Tank را بررسی کن و سپس یک سناریوی مخزن ساده بساز.
- بعد از اتصال، حالت‌های Low Level، High Level، توقف پمپ، خرابی سنسور و خطای عملگر را تست کن.

هزینه/محدودیت:
- نسخهٔ کامل آزمایشی ۳۰ روزه دارد؛ پس از پایان آزمایش رایگان دائمی نیست و Editionها/Driverها متفاوت‌اند. قیمت رسمی و Edition موردنیاز را در روز استفاده دوباره بررسی کن.
- Factory I/O مدل سه‌بعدی ماشین/فرایند آموزشی است، نه شبیه‌ساز دقیق کارخانهٔ الیاف یا یک DCS.
- مقدار آنالوگ در نرم‌افزار، دادهٔ مهندسی/PLC است؛ لزوماً جریان الکتریکی واقعی 4–20mA را در سیم فیزیکی تولید نمی‌کند.

### C. WinCC Runtime Simulation — شبیه‌سازی HMI

- [مستندات رسمی WinCC Unified Simulation](https://docs.tia.siemens.cloud/r/en-us/v21/simulate-runtime-rt-unified/simulating-unified-pc-rt-unified/basics-of-simulation-rt-unified)
- [راهنمای اجرای پروژهٔ WinCC Runtime](https://docs.tia.siemens.cloud/r/en-us/v21/simulate-runtime-rt-unified/simulating-unified-pc-rt-unified/simulating-a-project-rt-unified)

کاربرد:
- تست Layout و Navigation صفحه‌ها.
- نمایش Tagها، وضعیت تجهیزات، آلارم‌ها و Trend.
- تست HMI با PLC شبیه‌سازی‌شده در پروژهٔ یکپارچه.

محدودیت:
- قابلیت‌های قابل شبیه‌سازی به نوع WinCC و Runtime نصب‌شده وابسته‌اند.
- شبیه‌سازی HMI بدون PLC واقعی یا PLCSIM ممکن است فقط تگ‌های داخلی و برخی آلارم‌ها را پوشش دهد؛ برای تست end-to-end، مسیر PLC و HMI باید درست پیکربندی شود.

## ۲. ابزارهای رایگان یا کم‌هزینهٔ مکمل

### D. CODESYS Development System — تمرین IEC 61131-3 بدون PLC

- [دانلود رسمی CODESYS Development System](https://store.codesys.com/en/codesys.html)
- [راهنمای Simulation Mode](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_testing_in_simulation_mode.html)

مزایا:
- محیط توسعهٔ CODESYS رایگان است.
- می‌توان برنامه را روی simulated device اجرا و debug کرد.
- برای تمرین Ladder، Function Block و Structured Text بدون سخت‌افزار مفید است.

محدودیت کلیدی:
- طبق مستندات CODESYS، Simulation Mode داخلی، I/O و field deviceها را شبیه‌سازی نمی‌کند و fieldbus/I/O را از simulation جدا می‌کند.
- بنابراین جایگزین Factory I/O یا شبیه‌ساز فرایند نیست و جایگزین PLC زیمنس هم نیست.
- از آن به‌عنوان محیط مکمل IEC 61131-3 استفاده کن، نه مسیر اصلی یادگیری S7-1200.

### E. Scilab + Xcos — مدل‌سازی فرایند و PID

- [Scilab](https://www.scilab.org/)
- [Xcos](https://www.scilab.org/software/xcos)

مزایا:
- Xcos رایگان و همراه Scilab است.
- برای مدل‌سازی سیستم‌های پیوسته/گسسته، سیستم‌های دینامیکی، هیدرولیک و کنترل مناسب است.
- می‌توان مدل سطح مخزن، ثابت زمانی، تأخیر، اغتشاش و کنترل‌کنندهٔ PID را ساخت و پاسخ را رسم کرد.

محدودیت:
- Xcos خودش PLC زیمنس یا کارخانهٔ سه‌بعدی را شبیه‌سازی نمی‌کند.
- اتصال مستقیم به PLC مجازی به رابط/پل ارتباطی اضافی نیاز دارد؛ برای شروع، مدل فرایند و PID را مستقل تمرین کن.

### F. QElectroTech — نقشه‌کشی، نه شبیه‌سازی

- [وب‌سایت رسمی](https://qelectrotech.org/test/lang-en/about.php)

کاربرد:
- ترسیم شماتیک برق، مدار فرمان، پنوماتیک/هیدرولیک و برخی مدارک حوزهٔ فرایند.
- آماده‌کردن نقشهٔ آموزشی Loop و سیم‌بندی.

محدودیت:
- QElectroTech قابلیت شبیه‌سازی یا محاسبهٔ مدار را ارائه نمی‌کند. آن را برای مستندسازی استفاده کن، نه اجرای منطق یا مدل فرایند.

### G. OpenModelica — گزینهٔ پیشرفته‌تر برای مدل فرایند

- [OpenModelica](https://openmodelica.org/)
- [ابزارهای OpenModelica](https://openmodelica.org/useresresources/tools/)

کاربرد:
- مدل‌سازی معادلاتی و فیزیکی سیستم‌ها.
- شبیه‌سازی دینامیک و co-simulation مبتنی بر FMI/SSP.
- گزینهٔ توسعه‌ای برای زمانی که Xcos یا مدل سادهٔ مخزن کافی نباشد.

تصمیم:
- در پنج ماه اول اجباری نیست. Xcos را اول یاد بگیر؛ به OpenModelica فقط در صورت نیاز واقعی برو.

### H. Ignition Maker Edition — SCADA مکمل، اختیاری

- [مستندات رسمی Maker Edition](https://docs.inductiveautomation.com/docs/8.3/other-editions/ignition-maker-edition)

کاربرد:
- تمرین طراحی صفحات مانیتورینگ، Data Tagها و ساختار SCADA در محیط آموزشی شخصی.

محدودیت:
- رایگان است اما طبق مستندات رسمی، فقط برای استفادهٔ شخصی و آموزشی غیرتجاری مجاز است.
- برای رزومه، ابتدا WinCC را یاد بگیر؛ Ignition در این افق زمانی اختیاری است و جای پروژهٔ WinCC را نمی‌گیرد.

### I. FluidSIM — پنوماتیک/هیدرولیک و مدار فرمان

- [Festo FluidSIM](https://www.festo.com/us/en/e/technical-education/digital-learning/virtual-simulation-and-modeling/fluidsim-id_1663056)

کاربرد:
- طراحی و شبیه‌سازی مدار پنوماتیک، هیدرولیک، الکتروپنوماتیک و مدارهای الکتریکی.

تصمیم:
- برای عملگرهای پنوماتیکی و شناخت شیرها می‌تواند مفید باشد، اما نرم‌افزار اصلی ابزار دقیق/PLC نیست و در برنامهٔ پنج‌ماهه اولویت پایین دارد. وضعیت قیمت و مجوز آن باید جداگانه بررسی شود.

## ۳. تمرینگاه‌های تحت وب برای شروع سریع

- [ControlByte PLC Simulator](https://controlbyte.tech/plc-simulator/) — تمرین Ladder و Structured Text و سناریوهای مجازی، از جمله پروفایل آموزشی S7-1200.
- [Studomate](https://studomate.com/en) — تمرین Ladder و GRAFCET همراه HMI و صحنهٔ سه‌بعدی.
- [TryPLC](https://tryplc.com/plc-simulator) — تمرین آنلاین Ladder و Structured Text و تست متغیرها.

این ابزارها برای تمرین سریع مفیدند؛ اما نباید آن‌ها را معادل TIA Portal یا firmware واقعی Siemens تلقی کرد. خروجی آن‌ها مدرک تسلط بر S7-1200 نیست.

## ۴. معماری آزمایشگاه مجازی پیشنهادی

### معماری اصلی پروژه

1. **Process/Plant:** مدل مخزن در Factory I/O یا Xcos.
2. **Measurement:** مقدار سطح/فشار به‌صورت یک PV شبیه‌سازی‌شده.
3. **Transmitter:** نگاشت مقدار فرایند به بازهٔ 4–20mA در سطح داده.
4. **PLC:** S7-1200 مجازی در S7-PLCSIM؛ دریافت AI، Scaling، تشخیص fault و منطق کنترل.
5. **Actuator:** فرمان پمپ/شیر به مدل فرایند.
6. **HMI:** WinCC برای نمایش PV، SP، خروجی، وضعیت پمپ، آلارم و Trend.
7. **Test:** تزریق خرابی و ثبت نتیجه.

### آزمایش‌های اجباری

- سطح زیر حد پایین.
- سطح بالاتر از حد بالا.
- قطع/خرابی سیگنال اندازه‌گیری.
- ثابت‌ماندن مقدار PV.
- روشن‌نشدن پمپ با وجود فرمان.
- فعال‌شدن interlock.
- تغییر حالت Manual/Auto.
- قطع ارتباط HMI یا خطای ارتباطی در حد امکان شبیه‌ساز.
- تغییر Setpoint و مشاهدهٔ پاسخ فرایند.
- افزودن اغتشاش و بررسی رفتار On/Off و PID.

## ۵. چه چیزی بدون سخت‌افزار قابل اثبات نیست؟

| موضوع | شبیه‌سازی چه چیزی را نشان می‌دهد؟ | چه چیزی را اثبات نمی‌کند؟ |
|---|---|---|
| 4–20mA | scaling، محدوده و منطق fault | جریان واقعی حلقه، نویز، افت ولتاژ و سیم‌بندی فیزیکی |
| کالیبراسیون | روش، محاسبه و برگهٔ ثبت | دقت واقعی تجهیز و کار با کالیبراتور |
| HART | مفهوم و تنظیمات نرم‌افزاری در حد دسترسی | ارتباط واقعی با دستگاه فیلد |
| Control Valve | منطق فرمان و مدل رفتار | سایزینگ/نصب/تنظیم واقعی ولو |
| PLC | اجرای منطق و Debug مجازی | رفتار I/O واقعی، نویز و wiring faults |
| HMI/SCADA | نمایش، Alarm و Trend مجازی | عملکرد در شبکه و Runtime تولیدی واقعی |
| Commissioning | چک‌لیست و سناریوی تست | تجربهٔ راه‌اندازی کارخانه |

برای حلقهٔ جریان واقعی و کالیبراسیون عملی، در نهایت به منبع جریان/کالیبراتور، مولتی‌متر، تغذیهٔ مناسب و تجهیز واقعی نیاز است. تا آن زمان، نتیجهٔ کار باید «شبیه‌سازی آموزشی» برچسب بخورد.

## ۶. ترتیب نصب/فعال‌سازی

1. ابتدا نسخهٔ سازگار TIA Portal و S7-PLCSIM را بر اساس دورهٔ ماهر مشخص کن.
2. برنامه‌های سادهٔ PLC را با S7-PLCSIM تست کن.
3. WinCC Runtime Simulation را به همان پروژه اضافه کن.
4. پیش از شروع ماه چهارم، Factory I/O را نصب و دورهٔ ۳۰ روزه را فعال کن.
5. Xcos را برای مدل مستقل مخزن و PID نصب کن.
6. QElectroTech را برای نقشه‌ها و مستندات پروژه به کار بگیر.
7. ابزارهای اختیاری CODESYS، OpenModelica، Ignition و FluidSIM فقط در صورت وجود زمان/نیاز اضافه شوند.

## ۷. منابع رسمی بررسی‌شده

- Siemens STEP 7 / TIA Portal: https://sieportal.siemens.com/en-gb/products-services/10314843
- Siemens S7-PLCSIM Help: https://support.industry.siemens.com/cs/attachments/109976975/S7-PLCSIM_Help_en-US.pdf
- Factory I/O Features: https://factoryio.com/features
- Factory I/O Simulator FAQ: https://support.factoryio.com/article/28-do-i-need-to-have-a-plc-to-use-factory-i-o
- CODESYS Simulation: https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_testing_in_simulation_mode.html
- Scilab Xcos: https://www.scilab.org/software/xcos
- QElectroTech: https://qelectrotech.org/test/lang-en/about.php
- OpenModelica: https://openmodelica.org/
- Ignition Maker Edition: https://docs.inductiveautomation.com/docs/8.3/other-editions/ignition-maker-edition

هر لینک و وضعیت مجوز پیش از نصب/استفاده باید دوباره بررسی شود؛ نسخه و شرایط نرم‌افزار ممکن است تغییر کنند.
