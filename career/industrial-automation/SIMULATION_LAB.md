# آزمایشگاه شبیه‌سازی PLC، HMI و نرم‌افزار صنعتی

**بازنگری:** ۱۴۰۵/۱۰/۰۵ — ۲۰۲۶-۱۲-۲۶  
**هدف:** تمرین برنامه‌نویسی و یکپارچه‌سازی صنعتی بدون PLC و سخت‌افزار فیزیکی.

## ۱. پشتهٔ اصلی پیشنهادی

### A. Siemens TIA Portal / STEP 7
- لینک رسمی: https://sieportal.siemens.com/en-gb/products-services/10314843
- برای ایجاد پروژهٔ S7-1200، برنامه‌نویسی LAD/FBD، پیکربندی ماژول‌ها، Tagها، Debug، Diagnostics و ارتباط با HMI.

**قاعدهٔ مهم نسخه:** نسخهٔ TIA Portal دورهٔ ماهر را پیش از نصب مشخص کن. طبق اطلاعات جاری Siemens برای STEP 7 V21.1، مدل ارائهٔ شبیه‌ساز تغییر کرده است: S7-PLCSIM از بستهٔ STEP 7 جدا شده و به‌صورت S7-PLCSIM Advanced قابل دریافت است؛ Standard Mode همان کارکرد پایهٔ PLCSIM نسل‌های پیشین را ارائه می‌کند. نسخه‌ها و مجوزها را از صفحهٔ رسمی روز نصب تطبیق بده:
https://sieportal.siemens.com/en-gb/products-services/10314843

### B. S7-PLCSIM
- راهنمای رسمی: https://docs.tia.siemens.cloud/r/en-us/v3.0/automation-framework/automation-framework-v3.0/13.-simulation/13.1.-overview/13.1.1.-simulating-plc-logic-with-s7-plcsim

کاربرد:
- اجرای منطق CPU مجازی.
- مشاهده و تغییر ورودی‌ها، خروجی‌ها و DB Tags با Simulation Tables.
- ساخت Simulation Sequence برای تغییر ورودی و تست واکنش برنامه.
- بررسی Watch، Trace و Diagnostics.

محدودیت:
- PLCSIM به‌تنهایی کارخانه، ترانسمیتر و دینامیک واقعی فرایند را مدل نمی‌کند. کیفیت تست به مدل فرایندی که تعریف می‌کنی بستگی دارد.
- برای شبیه‌سازی پیچیده‌تر رفتار سیستم/فرایند، Siemens راهکارهای PLCSIM Advanced و SIMIT را معرفی می‌کند؛ برای هدف فعلی لازم نیست.

### C. Factory I/O
- وب‌سایت: https://factoryio.com/
- Siemens Edition: https://factoryio.com/siemens-edition
- Driver راه‌اندازی با S7-PLCSIM: https://docs.factoryio.com/manual/drivers/s7-plcsim/

کاربرد:
- کارخانهٔ سه‌بعدی آموزشی، سنسورها، عملگرها و صحنه‌های صنعتی.
- ورودی/خروجی دیجیتال و آنالوگ در سطح داده.
- اتصال به PLC زیمنس و S7-PLCSIM بر اساس Edition و Driver.

نکات:
- راهنمای فعلی Driver، Siemens Edition یا Ultimate Edition و نسخه‌های پشتیبانی‌شدهٔ PLCSIM را شرط می‌داند.
- برای PLCSIM V13 تا V21 ممکن است Template Project مخصوص Factory I/O لازم باشد؛ دقیقاً راهنمای همان Driver را دنبال کن.
- آزمایش ۳۰ روزه را تا زمان آماده‌بودن PLC فعال نکن.
- Factory I/O جایگزین جریان واقعی 4–20mA یا کالیبراتور فیزیکی نیست؛ مقدار آنالوگ معمولاً به‌شکل دادهٔ ورودی/خروجی شبیه‌سازی می‌شود.
- پیش از خرید، Edition و هزینهٔ جاری را بررسی کن؛ قیمت و شرایط مجوز ثابت فرض نشود.

### D. WinCC Runtime Simulation
- مستندات رسمی V21: https://docs.tia.siemens.cloud/r/en-us/v21/simulate-runtime-rt-unified/simulating-unified-pc-rt-unified/basics-of-simulation-rt-unified
- شبیه‌سازی پروژه: https://docs.tia.siemens.cloud/r/en-us/v21/simulate-runtime-rt-unified/simulating-unified-pc-rt-unified/simulating-a-project-rt-unified

کاربرد:
- تست Navigation و Layout.
- نمایش Tag و وضعیت تجهیز.
- تست صفحات، آلارم‌های داخلی و عملکرد Runtime.
- در صورت تنظیم درست، اتصال پروژهٔ HMI به PLC شبیه‌سازی‌شده.

محدودیت:
- قابلیت دقیق Simulation به نوع WinCC و Runtime بستگی دارد.
- طبق مستندات V21، برای شبیه‌سازی یکپارچه باید PLC و HMI Compile شده باشند و Runtime مورد نیاز نصب باشد؛ ترتیب راه‌اندازی ذکرشده در مستندات را رعایت کن.
- بعضی توابع فقط با PLC/PLCSIM قابل تست‌اند و برخی امکانات مستقل HMI محدودترند.

## ۲. ابزارهای مکمل

### E. Scilab / Xcos
- https://www.scilab.org/
- https://www.scilab.org/software/xcos

برای مدل سادهٔ مخزن، رفتار دینامیکی، ثابت زمانی، اغتشاش و PID. رایگان و مستقل از PLC.

### F. QElectroTech
- https://qelectrotech.org/

برای رسم مدار، بلوک‌دیاگرام و مستندات؛ شبیه‌ساز نیست.

### G. CODESYS
- https://store.codesys.com/en/codesys.html
- https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_testing_in_simulation_mode.html

محیط مکمل برای تمرین IEC 61131-3؛ مسیر اصلی کاربر همچنان Siemens/TIA Portal است.

### H. ابزارهای نرم‌افزاری ارتباطات
- Modbus TCP: یک شبیه‌ساز Client/Server و در ادامه کتابخانهٔ مناسب C# یا Python.
- OPC UA: سرور/کلاینت آزمایشی و کتابخانهٔ استاندارد؛ هدف، Browse/Read/Write/Subscription و مدیریت اتصال است.
- Wireshark: برای مشاهده و تحلیل بسته‌های Modbus TCP و ترافیک شبکه در محیط آزمایشگاهی.

انتخاب محصول/نسخهٔ دقیق برای Modbus و OPC UA هنگام رسیدن به هفتهٔ ۱۶ انجام می‌شود تا ابزار زودتر از نیاز نصب نشود.

## ۳. معماری آزمایشگاه نهایی

1. Plant: صحنهٔ مخزن در Factory I/O یا مدل ساده در Xcos.
2. Measurement: مقدار سطح/فشار به‌صورت Process Variable.
3. Transmitter Model: نگاشت PV به مقدار 4–20mA در سطح داده.
4. PLC: S7-1200 مجازی؛ Scaling، Alarm، Interlock و Control Logic.
5. HMI: WinCC برای Overview، PV, SP، Pump/Valve status، Alarm و Trend.
6. Software Client: در مرحلهٔ اختیاری، خواندن تگ‌ها با Modbus TCP یا OPC UA و ذخیرهٔ داده.
7. Test: تزریق خطا و ثبت نتیجه.

## ۴. سناریوهای تست اجباری

- سطح پایین و بالا.
- قطع یا نامعتبر شدن سیگنال.
- ثابت‌ماندن PV.
- فرمان پمپ بدون تأیید وضعیت.
- فعال‌شدن Interlock.
- Manual/Auto.
- تغییر Setpoint.
- قطع ارتباط Client/HMI در حدی که شبیه‌ساز اجازه می‌دهد.
- ثبت Trend و رویدادهای Alarm.

## ۵. مرز شبیه‌سازی و کار واقعی

| حوزه | با شبیه‌سازی قابل تمرین | بدون سخت‌افزار اثبات نمی‌شود |
|---|---|---|
| PLC | منطق، بلوک‌ها، Tag، Timer، Interlock، Debug | رفتار واقعی ماژول، نویز و خطای Wiring |
| ابزار دقیق | اصول، محاسبات، Scaling، Fault Logic | جریان واقعی حلقه، کالیبراسیون و نصب |
| HMI | Layout، Alarm، Trend، تعامل | عملکرد Runtime تولیدی و شبکهٔ سایت |
| ارتباطات | Client/Server و دادهٔ مجازی | سازگاری/پایداری در شبکهٔ واقعی کارخانه |
| Factory I/O | منطق فرایند و ورودی/خروجی شبیه‌سازی‌شده | عملکرد فیزیکی ماشین و فرآیند واقعی |
| PID | پاسخ مدل و تنظیم آموزشی | کیفیت حلقهٔ واقعی با سنسور، ولو و فرایند واقعی |

## ۶. ترتیب نصب و مصرف منابع

1. نسخهٔ دورهٔ ماهر و سازگاری TIA را مشخص کن.
2. TIA Portal را نصب و فقط پروژهٔ پایه بساز.
3. PLCSIM سازگار را نصب و یک برنامهٔ ساده را اجرا کن.
4. WinCC را فقط مطابق نسخه و Runtime موجود فعال کن.
5. نزدیک هفته‌های ۱۴–۱۵، Factory I/O Trial را فعال کن.
6. Xcos را برای PID نصب/استفاده کن.
7. Modbus/OPC UA tools و Wireshark را در فاز ارتباطات اضافه کن.
8. CODESYS و OpenModelica فقط در صورت نیاز؛ اجباری نیستند.

**اصل:** قبل از تطبیق نسخهٔ دورهٔ ماهر، TIA/PLCSIM یا Factory I/O را خریداری نکن.
