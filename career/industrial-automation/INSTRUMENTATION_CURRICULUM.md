# سرفصل جامع آموزش ابزار دقیق — مسیر آموزشی اختصاصی

**نسخه:** ۱.۰  
**تاریخ:** ۱۴۰۵/۱۰/۰۵ (۲۰۲۶-۱۲-۲۶)  
**روش اجرا:** آموزش مرحله‌ای با دستیار، تمرین محاسباتی، نقشه‌خوانی، تحلیل دیتاشیت و آزمون؛ دوره‌های PIN/INS فقط مرجع مکمل‌اند.

## هدف و مرز ادعا

هدف این سرفصل، رساندن کاربر به پایهٔ کاربردی و قابل دفاع برای موقعیت‌های جونیور/کارشناسی ابزار دقیق و اتوماسیون است. هدف، تبدیل‌شدن به مهندس ارشد ابزار دقیق، طراح مستقل EPC، متخصص SIL یا صاحب تجربهٔ Commissioning کارخانه در چند هفته نیست.

آموزش باید از نظر فنی با دیتاشیت‌ها و راهنماهای سازندگان، اسناد آموزشی معتبر و استانداردهای مرتبط کنترل شود. استانداردهایی مانند ANSI/ISA-5.1 برای نمادها و شناسایی تجهیزات مرجع‌اند؛ متن کامل استانداردهای دارای حق نشر نباید بازنشر یا به‌صورت جزوهٔ کپی‌شده ذخیره شود. از preview عمومی و راهنماهای مجاز برای یادگیری اصول استفاده می‌شود.

## ساختار ثابت هر درس

هر فصل با این الگو تدریس و ثبت می‌شود:

1. کاربرد صنعتی و جایگاه تجهیز در فرایند.
2. اصول فیزیکی اندازه‌گیری یا کنترل.
3. معماری تجهیز و اجزای داخلی در حد نیاز.
4. انواع و معیار انتخاب؛ مزیت‌ها، محدودیت‌ها و موارد عدم کاربرد.
5. پارامترهای دیتاشیت و اصطلاحات سازنده.
6. سیگنال خروجی، تغذیه، اتصال الکتریکی و نصب.
7. مثال عددی با واحدها، فرض‌ها و کنترل ابعادی.
8. نقشه یا شماتیک آموزشی خوانا (نه صرفاً متن).
9. خطاهای رایج، روش تشخیص و مسیر عیب‌یابی.
10. تمرین مستقل، پرسش شفاهی و آزمون کوتاه.
11. خروجی مکتوب/فایل برای پروندهٔ پروژه.
12. منابع مرجع و تاریخ بازبینی.

وضعیت فصل فقط پس از حل تمرین و آزمون مستقل به LEARNED یا PRACTICED تغییر می‌کند؛ دیدن توضیح به‌تنهایی کافی نیست.

## سرفصل ۱۳ ماژولی

### ماژول ۰ — معماری سیستم ابزار دقیق و فرایند

- تفاوت Process، Measurement، Monitoring و Control.
- متغیر فرایندی PV، مقدار مطلوب SP، خروجی کنترلی OP/MV و اغتشاش.
- Sensor، Transducer، Transmitter، Switch، Indicator، Controller و Final Control Element.
- مسیر سیگنال از فرایند تا اتاق کنترل و بازگشت فرمان.
- حلقهٔ باز و حلقهٔ بسته.
- آشنایی با tag number و نمونه‌های سادهٔ FT, PT, LT, TT, FI, PI, LIC, PIC, TIC و LV.
- تفاوت PFD و P&ID در حد کاربرد.

**خروجی:** بلوک‌دیاگرام یک حلقهٔ اندازه‌گیری و کنترل مخزن.

### ماژول ۱ — مبانی اندازه‌گیری و مشخصات ابزار

- Range، Span، LRV، URV و Engineering Unit.
- Accuracy، Precision، Repeatability، Reproducibility، Resolution.
- Linearity، Hysteresis، Dead Band، Drift و Response Time.
- Error، Tolerance، Uncertainty و مفهوم Traceability.
- اثر دما، فشار محیط، چگالی، ویسکوزیته و شرایط نصب بر قرائت.
- تفاوت خطای تجهیز، خطای نصب و خطای فرایند.
- خواندن بخش‌های اصلی datasheet.

**تمرین:** تحلیل چند دیتاشیت نمونه و تشخیص تفاوت accuracy، repeatability و resolution.

### ماژول ۲ — سیگنال‌های استاندارد و حلقهٔ جریان 4–20mA

- مفهوم سیگنال آنالوگ و دیجیتال.
- چرا 4mA به‌عنوان Live Zero استفاده می‌شود.
- حلقهٔ 2-wire، 3-wire و 4-wire؛ نقش منبع تغذیه، ترانسمیتر، بار و ورودی PLC.
- Passive/Active input و source/sink در سطح سیم‌بندی.
- محاسبهٔ بار حلقه، مقاومت ورودی و بودجهٔ ولتاژ.
- رابطهٔ خطی تبدیل PV به جریان:
  
  I_mA = 4 + 16 × (PV − LRV) / (URV − LRV)

- تبدیل جریان به واحد مهندسی و scaling.
- تشخیص مفهومی under-range، over-range، open circuit، short circuit و مقدار نامعتبر؛ مقادیر دقیق fault بر اساس سازنده/پروتکل بررسی شود.
- ایزولاسیون، grounding، shield و اثر نویز.
- تفاوت 4–20mA با 0–10V و سیگنال‌های پالسی/frequency.
- آشنایی با HART به‌عنوان ارتباط دیجیتال روی حلقهٔ 4–20mA.

**تمرین:** حل حداقل ۱۵ محاسبهٔ تبدیل PV/current و رسم سیم‌بندی حلقهٔ 2-wire و 4-wire.

### ماژول ۳ — اندازه‌گیری فشار

- فشار مطلق، گیج، خلأ و اختلاف فشار؛ واحدها و تبدیل‌ها.
- فشار هیدرواستاتیک و رابطهٔ P = ρgh.
- گیج‌های مکانیکی: Bourdon، Diaphragm و Capsule.
- ترانسمیترهای فشار: Piezoresistive، Capacitive و اصول سنجش DP.
- انتخاب رنج، overload، static pressure و wetted materials.
- منیفولدهای 2/3/5-valve در حد کاربرد و ایمنی.
- Impulse Line، محل نصب، شیب، گرفتگی و اثر حباب/رسوب.
- کاربرد DP در اندازه‌گیری فشار، سطح و جریان.
- خطاهای zero shift، plugged impulse line، leakage و drift.

**خروجی:** انتخاب اولیهٔ Pressure Transmitter از روی یک datasheet و تحلیل نصب.

### ماژول ۴ — اندازه‌گیری دما

- تفاوت تماس مستقیم و غیرمستقیم.
- RTD، Pt100/Pt1000، مقاومت و ضریب دمایی.
- سیم‌بندی 2-wire، 3-wire و 4-wire و جبران مقاومت سیم.
- Thermocouple و اثر Seebeck؛ انواع پرکاربرد و محدودهٔ استفاده در حد دیتاشیت.
- Cold Junction Compensation.
- Thermowell، پاسخ زمانی، immersion depth و ملاحظات مکانیکی.
- Temperature Transmitter و ورودی مستقیم PLC.
- انتخاب بین RTD و Thermocouple.

**خروجی:** مقایسهٔ RTD و Thermocouple و انتخاب سناریومحور.

### ماژول ۵ — اندازه‌گیری سطح

- سطح‌سنجی مستقیم و غیرمستقیم.
- Hydrostatic/DP level و اثر چگالی سیال.
- Open tank و closed tank؛ wet leg و dry leg در حد مبانی.
- Displacer و شناوری.
- Capacitance، Ultrasonic و Radar.
- Guided Wave Radar در حد اصل عملکرد.
- اثر بخار، کف، تلاطم، دما و خواص دی‌الکتریک.
- انتخاب تجهیز برای مخزن با شرایط مختلف.
- خطاهای نصب و عیب‌یابی اولیه.

**خروجی:** ماتریس انتخاب سطح‌سنج برای حداقل چهار سناریو.

### ماژول ۶ — اندازه‌گیری دبی

- دبی حجمی و جرمی، سرعت سیال و واحدها.
- Differential Pressure Flow: Orifice، Venturi و Flow Nozzle.
- Magnetic Flowmeter و محدودیت رسانایی سیال.
- Vortex، Turbine، Coriolis و Ultrasonic.
- تفاوت اندازه‌گیری جرمی و حجمی.
- اثر پروفایل جریان، طول مستقیم لوله، دما، فشار و خواص سیال.
- مفهوم K-factor، turndown و pressure drop در حد انتخاب.
- محدودیت هر فناوری و خطاهای رایج.

**خروجی:** جدول مقایسهٔ فلومترها و انتخاب برای سیال‌های نمونه.

### ماژول ۷ — کالیبراسیون و HART

- تفاوت Calibration، Verification، Adjustment و Trim.
- As-found / As-left و ثبت نتایج.
- Zero، Span، multi-point test و ascending/descending points.
- خطای درصد Span در برابر درصد Reading.
- Reference Standard، عدم قطعیت و مفهوم گواهی کالیبراسیون.
- Pressure Calibrator، Dead Weight Tester، Multifunction Process Calibrator و Loop Calibrator.
- شبیه‌سازی ورودی/خروجی 4–20mA و تست جریان.
- HART Communicator: مشاهدهٔ PV، تنظیم LRV/URV، diagnostics و trim در حد مفهومی.
- الزامات ایمنی و ایزوله‌کردن فرایند قبل از کالیبراسیون.

**خروجی:** روش اجرایی کالیبراسیون آموزشی و فرم as-found/as-left با دادهٔ فرضی و برچسب simulation.

### ماژول ۸ — شیر کنترل و عملگرها

- نقش Final Control Element.
- شیرهای Globe، Ball، Butterfly و کاربردهای عمومی.
- Linear، Equal Percentage و Quick Opening characteristics.
- مفهوم Cv/Kv و اثر افت فشار؛ محاسبهٔ انتخاب اولیه فقط با فرض‌های روشن.
- Pneumatic، Electric و Hydraulic Actuator.
- Spring-return و Fail Open/Fail Closed/Fail-in-place.
- Positioner، I/P Converter، Solenoid Valve، Limit Switch و Air Filter Regulator.
- Split-range و valve feedback در حد مبانی.
- علل hunting، stiction، hysteresis، leakage و sizing نامناسب.

**خروجی:** شرح یک Control Valve کامل در یک حلقهٔ کنترل سطح.

### ماژول ۹ — نقشه‌ها و مدارک مهندسی

- استاندارد ISA-5.1 و منطق شناسایی حروف/تگ‌ها؛ بدون بازتولید متن استاندارد.
- خواندن P&ID و نمادهای رایج.
- Instrument Index و Instrument Datasheet.
- I/O List و تفکیک AI/AO/DI/DO.
- Loop Diagram و Wiring Diagram.
- Junction Box، Terminal Plan و Cable Schedule.
- Hook-up drawing و جزئیات نصب.
- Cause & Effect و Functional Description در سطح مقدماتی.
- ارتباط اسناد با PLC، HMI و DCS.

**خروجی:** بستهٔ مدارک یک مخزن نمونه شامل P&ID، instrument index، I/O list، datasheet و loop diagram.

### ماژول ۱۰ — نصب، کابل‌کشی و راه‌اندازی

- انتخاب محل نصب و دسترسی نگهداری.
- نصب ترانسمیتر فشار و DP؛ impulse line و manifold.
- نصب RTD/thermocouple و thermowell.
- جهت و محل نصب فلومتر و محدودیت‌های مسیر لوله.
- Cable gland، shielding، grounding و segregation کابل‌ها.
- Junction Box و ترمینال‌بندی.
- تفاوت سیگنال‌های IS و NIS و مفهوم hazardous area؛ طبقه‌بندی ناحیه باید از اسناد رسمی سایت گرفته شود.
- Loop Check، continuity، polarity و point-to-point checks.
- تفاوت Pre-commissioning، Commissioning و Start-up.

**خروجی:** چک‌لیست نصب و Loop Check شبیه‌سازی‌شده؛ نه ادعای اجرای میدانی.

### ماژول ۱۱ — عیب‌یابی سیستم ابزار دقیق

- خروجی صفر، ثابت، اشباع یا نوسانی.
- قطع حلقه، اتصال کوتاه، polarity اشتباه و افت ولتاژ.
- خرابی سنسور در برابر خرابی ترانسمیتر، کابل، کارت AI و نرم‌افزار.
- noise، ground loop، shielding و EMC.
- plugged impulse line، نشتی، حباب، رسوب و چگالی اشتباه.
- خطاهای RTD/TC و سیم‌بندی.
- خطاهای فلومتر و شیر کنترل.
- استفاده از trend، alarm، diagnostics و مقایسهٔ PV محلی با مقدار اتاق کنترل.
- روش منطقی fault isolation و ثبت گزارش تعمیر.

**خروجی:** تحلیل حداقل ۱۲ سناریوی خطا با فرضیه، تست تشخیصی و اقدام اصلاحی.

### ماژول ۱۲ — پروژهٔ یکپارچه و ارزیابی نهایی

سناریو: کنترل سطح یک مخزن با ترانسمیتر 4–20mA، PLC زیمنس، پمپ، شیر و HMI.

خروجی‌ها:
1. شرح فرایند و Control Narrative.
2. P&ID و Instrument Index.
3. I/O List و datasheet.
4. Loop Diagram و wiring sketch.
5. محاسبات scaling و fault thresholds با توجه به فرضیات انتخاب‌شده.
6. جدول تست Normal/Alarm/Trip/Sensor Fault.
7. پیاده‌سازی PLC و HMI در محیط شبیه‌سازی.
8. گزارش محدودیت‌ها و تفاوت simulation با hardware.
9. آزمون شفاهی و کتبی.

## تخمین زمان

| بخش | زمان هدف |
|---|---:|
| ماژول‌های ۰ تا ۲ | ۸–۱۰ ساعت |
| فشار و دما | ۷–۹ ساعت |
| سطح و دبی | ۸–۱۰ ساعت |
| کالیبراسیون و HART | ۵–۷ ساعت |
| شیر کنترل | ۴–۵ ساعت |
| مدارک مهندسی | ۸–۱۰ ساعت |
| نصب و عیب‌یابی | ۶–۸ ساعت |
| پروژه و ارزیابی | ۶–۱۰ ساعت |
| **کل** | **۵۲–۶۹ ساعت** |

این زمان برای پایهٔ کاربردی و پروژهٔ آموزشی است. برای مطالعهٔ سریع، می‌توان بخش‌های کم‌اولویت را فشرده کرد؛ اما تمرین 4–20mA، نقشه‌خوانی، کالیبراسیون مفهومی و عیب‌یابی حذف نشوند.

## منابع مرجع پیشنهادی برای تدریس

منابع هر فصل با توجه به نوع تجهیز انتخاب شوند؛ منبع اصلی باید سازنده/استاندارد/راهنمای فنی معتبر باشد:

- [Emerson Rosemount — reference manuals and product documentation](https://www.emerson.com/en-us/automation/measurement-instrumentation)
- [Endress+Hauser — measurement instrumentation and technical documentation](https://www.endress.com/)
- [WIKA — pressure and temperature measurement](https://www.wika.com/)
- [Yokogawa — measurement and control](https://www.yokogawa.com/)
- [International Society of Automation — ISA-5.1](https://www.isa.org/standard/isa-5-1)
- [ISA-5 series](https://www.isa.org/standards/isa-5-series-of-standards)

هر درس باید به سند/دیتاشیت مشخص و نسخهٔ قابل دسترس ارجاع دهد. از ذکر شمارهٔ صفحه یا نقل قولی که واقعاً بررسی نشده اجتناب شود.
