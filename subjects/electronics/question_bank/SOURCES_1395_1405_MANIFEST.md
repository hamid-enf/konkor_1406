# کاتالوگ منابع دفترچه‌ها — ارشد و دکتری برق ۱۳۹۵ تا ۱۴۰۵

**آخرین به‌روزرسانی:** 2026-12-23
**هدف:** برای هر سال و هر مقطع، لینک مستقیم دفترچهٔ رسمی و کلید؛ وضعیت استخراج متن و باینری صادقانه ثبت شود. هیچ ادعای «PDF در ریپو هست» بدون فایل واقعی و هش آن مجاز نیست.

## وضعیت مسیر دانلود باینری (به‌روزرسانی 2026-12-23)

- دانلود مستقیم sandbox به سایت‌های ایرانی بسته است: `dl.3gaam.com` با `curl` خطای 52 (empty reply) و با Python خطای `RemoteDisconnected` / `SSLZeroReturnError (TLS EOF)` می‌دهد؛ `sanjesh.org` و `konkurstudy.ir` نیز TLS EOF و `dl.mastertest.ir` خطای DNS دارد. `pypi.org` و `github.com` در دسترس‌اند.
- تلاش‌های مکرر با همان مسیرها تکرار نشده‌اند. مسیر باز فعلی:
  1. استخراج متن دفترچه با `fetch_page` (روی PDFهای دیجیتال مثل دفترچه‌های ارشد روی `dl.3gaam.com` جواب می‌دهد؛ اثبات‌شده روی ارشد ۱۳۹۶، ۶ چانک).
  2. برای PDFهای اسکن‌شده (مثل دکتری ۱۴۰۴ روی phdtest) متن قابل استخراج نیست — فقط واترمارک برمی‌گردد.
  3. برای باینری PDFها: یا mirror جدید پیدا شود یا فایل از کاربر دریافت شود. جست‌وجوی mirror روی GitHub در چهار دور کامل انجام شد و آرشیو دفترچه‌های برق پیدا نشد (جزئیات در `PHD_EE_1400_1405_SOURCE_STATUS.md` و سوابق session).
- محدودیت استخراج متن: شکل‌های مدار در متن PDF دیجیتال هم نیامده‌اند؛ سؤال‌های شکل‌محور با برچسب `TEXT_ONLY / FIGURE_MISSING` ثبت می‌شوند و حل مستقل آن‌ها تا دریافت تصویر شکل `PENDING` می‌ماند.

## ارشد مهندسی برق — لینک مستقیم دفترچه و کلید

منبع اصلی: صفحهٔ آرشیو 3گام (لینک‌ها روی `dl.3gaam.com`)؛ برای ۱۴۰۰–۱۴۰۵ همچنین صفحهٔ moshaveranetahsili.

| سال | دفترچه (لینک مستقیم) | کلید | وضعیت استخراج متن بلوک الکترونیک |
|---:|---|---|---|
| ۱۳۹۵ | http://dl.3gaam.com/dl2/main/1906/x2mzU9TIQES8jsk1OxyHzQ/bargh95-1-q.pdf (دفترچهٔ اول)؛ http://dl.3gaam.com/dl2/main/1906/8UO9k1x3$E2CJlvE-bTXzg/bargh95-2-q.pdf (دوم) | http://dl.3gaam.com/dl2/main/1906/ODrr9pMwIECQ2$f78uiwYw/bargh95-a.pdf | انجام شده (متن دفترچهٔ دوم، Q104–Q115؛ Q112 گم‌شده) + کلید اولیه — `MSC_EE_1395_EXTRACTED.md` |
| ۱۳۹۶ | http://dl.3gaam.com/dl2/main/1906/152L0Md6DUagI9CmNHDFDg/bargh96-q.pdf | http://dl.3gaam.com/dl2/main/1906/WJdv0LvWMUm18oxdMHP2ag/bargh96-a.pdf | انجام شده (متن، بدون شکل) — `MSC_EE_1396_EXTRACTED.md` |
| ۱۳۹۷ | http://dl.3gaam.com/dl2/main/1906/4RLmD-tZo0ulcNbRdgCrhg/bargh97-q.pdf | http://dl.3gaam.com/dl2/main/1906/J31UNo2nbkyrN7tgXKkxSA/bargh97-a.pdf | انجام شده (متن، Q64–Q66 آشفته) + کلید اولیه — `MSC_EE_1397_EXTRACTED.md` |
| ۱۳۹۸ | http://dl.3gaam.com/dl2/main/1906/tMWmGrtYTkS5-DPF4Vo9zQ/927-A(1164)_3gaam.pdf | http://dl.3gaam.com/dl2/main/1906/4YifGVTG4kuAenNrPWiiJQ/کلید_اولیه_آزمون_کارشناسی_ارش..._سال_1398.pdf (URL کامل در صفحهٔ آرشیو 3گام) | انجام شده (متن) + کلید اولیه — `MSC_EE_1398_EXTRACTED.md` |
| ۱۳۹۹ | http://dl.3gaam.com/dl2/main/2008/pRLLFC7HF0WraTr-JcPYQw/دفترچه_سوالا_برق_98.pdf — ⚠️ نام فایل «۹۸» است؛ سال باید روی جلد دفترچهٔ دریافتی راستی‌آزمایی شود | http://dl.3gaam.com/dl2/main/2008/YzkVsi7X8k6JW5heoCLmRA/مشاهده_کلید_اولیه_آزمون_کارشناسی_ارش..._1399.pdf | انجام شده (فقط Q61 تمیز؛ Q62–Q69 آشفته) — `MSC_EE_1399_EXTRACTED.md`؛ سال روی جلد: ۱۳۹۹ ✅ (نام فایل گمراه‌کننده است)؛ کلید با fetch_page نیامد (KEY_FETCH_FAILED) |
| ۱۴۰۰ | http://dl.3gaam.com/dl2/main/2107/OlTO7-PISU-ZNc98pLnq$Q/bargh1400.pdf | http://dl.3gaam.com/dl2/main/2108/7hA3m$T3rkW4QtOE-7Yhmg/pbargh1400.pdf | متن دفترچه استخراج و با فهرست ثانویه مقابله شد (PRIMARY-TEXT-VERIFIED) — `MSC_EE_1400_EXTRACTED.md` |
| ۱۴۰۱ | http://dl.3gaam.com/dl2/main/2205/2wz2YiQSnUOsXy3qv0nCfQ/bargh_s.pdf | http://dl.3gaam.com/dl2/main/2205/A9SJ1fY0w06q498v-fybSA/bargh.pdf | متن دفترچه استخراج و با فهرست ثانویه مقابله شد (PRIMARY-TEXT-VERIFIED؛ اختلاف جزئی Q68) — `MSC_EE_1401_EXTRACTED.md` ⚠️ لینک «سؤالات ۱۴۰۱» در صفحهٔ moshaveranetahsili اشتباهاً به فایل ۱۴۰۲ اشاره می‌کند — استفاده نشود |
| ۱۴۰۲ | `1402.pdf` در ریشهٔ ریپو (آپلود کاربر؛ اسکن mastertest، نوع 835C) — لینک قبلی: http://dl.3gaam.com/dl2/main/2303/hEjOe0L2JkSIJqJlyMhw4Q/835_C.PDF | (از صفحهٔ 3گام) | تطبیق تصویری با دفترچه انجام شد (PRIMARY-IMAGE-VERIFIED، ۹ از ۹) — `MSC_EE_1402_EXTRACTED.md` |
| ۱۴۰۳ | `1403.pdf` در ریشهٔ ریپو (آپلود کاربر؛ اسکن mastertest، نوع 170C) | — | تطبیق تصویری با دفترچه انجام شد (PRIMARY-IMAGE-VERIFIED، ۹ از ۹) — `MSC_EE_1403_EXTRACTED.md` |
| ۱۴۰۴ | `14044.pdf` در ریشهٔ ریپو (آپلود کاربر؛ اسکن mastertest، نوع 535C) — لینک قبلی: https://dl.3gaam.com/dl4/other/4c92/1316563784-925.pdf | (از صفحهٔ 3گام) | تطبیق تصویری با دفترچه انجام شد (PRIMARY-IMAGE-VERIFIED، ۹ از ۹) — `MSC_EE_1404_EXTRACTED.md` |
| ۱۴۰۵ | `14055.pdf` در ریشهٔ ریپو (آپلود کاربر؛ اسکن mastertest، نوع 335A) — الگوی قبلی: moshaveranetahsili (`2026/07`) | الگوی moshaverane | تطبیق تصویری با دفترچه انجام شد (PRIMARY-IMAGE-VERIFIED، ۹ از ۹) — `MSC_EE_1405_EXTRACTED.md` |

الگوی moshaveranetahsili برای ۱۴۰۰–۱۴۰۵: `https://moshaveranetahsili.com/wp-content/uploads/<ماه>/<نام>.pdf` با نام‌های `سوالات-ارشد-برق-YYYY.pdf` و `کلید-سوالات-ارشد-برق-YYYY.pdf`؛ مسیر ماه: ۱۴۰۰–۱۴۰۳ و کلید ۱۴۰۱ در `2025/01`، هر دو فایل ۱۴۰۴ در `2025/02`، هر دو فایل ۱۴۰۵ در `2026/07`. صفحهٔ آرشیو: https://moshaveranetahsili.com/سوالات-و-کلید-سوالات-ارشد-برق/

## دکتری مهندسی برق — دفترچهٔ تخصصی کد ۲۳۰۱

الگوی لینک phdtest: سال‌های ۱۴۰۰–۱۴۰۵ با `soalat/<سال>/2301.pdf`؛ سال‌های ۱۳۹۵–۱۳۹۹ با `soalat/<دو رقم سال>/2301.pdf` (۹۵، ۹۶، ۹۷، ۹۸، ۹۹). کلید تصویری `2301.jpg` در همان مسیر.

| سال | لینک دفترچه | وضعیت |
|---:|---|---|
| ۱۳۹۵ | https://phdtest.ir/wp-content/uploads/soalat/95/2301.pdf ✅ (نوع 133D)؛ کلید: soalat/95/2301.jpg | مدارها Q21–Q40 خوانده شد؛ بلوک الکترونیک تصویرمحور، TEXT_FETCH_FAILED — `PHD_EE_1395_EXTRACTED.md` |
| ۱۳۹۶ | https://phdtest.ir/wp-content/uploads/soalat/96/2301.pdf ✅ (نوع 285F)؛ کلید: soalat/96/2301.jpg | استخراج متن بلوک الکترونیک Q31–Q45 انجام شد (Q36–Q38 OCR آشفته) — `PHD_EE_1396_EXTRACTED.md` |
| ۱۳۹۷ | https://phdtest.ir/wp-content/uploads/soalat/97/2301.pdf ✅ (نوع 287E)؛ کلید: soalat/97/2301.jpg | استخراج متن بلوک الکترونیک Q31–Q45 انجام شد — `PHD_EE_1397_EXTRACTED.md` |
| ۱۳۹۸ | https://phdtest.ir/wp-content/uploads/soalat/98/2301.pdf ✅ (نوع 686A)؛ کلید: soalat/98/2301.jpg | استخراج متن بلوک الکترونیک Q31–Q45 انجام شد — `PHD_EE_1398_EXTRACTED.md` |
| ۱۳۹۹ | https://phdtest.ir/wp-content/uploads/soalat/99/2301.pdf ✅؛ کلید: soalat/99/2301.jpg | PDF اسکن تصویری — فقط واترمارک؛ استخراج متن ممکن نیست (TEXT_FETCH_FAILED) |
| ۱۴۰۰ | https://phdtest.ir/wp-content/uploads/soalat/1400/2301.pdf ✅ روی صفحهٔ سالانه تأیید شد؛ کلید: https://phdtest.ir/wp-content/uploads/soalat/1400/2301.jpg | لینک تأییدشده؛ استخراج متن انجام نشده |
| ۱۴۰۱ | https://phdtest.ir/wp-content/uploads/soalat/1401/2301.pdf ✅ وجود فایل تست شد (روز 2026-12-23؛ PDF اسکن تصویری، فقط واترمارک) | لینک تأییدشده؛ استخراج متن ممکن نیست |
| ۱۴۰۲ | https://phdtest.ir/wp-content/uploads/soalat/1402/2301.pdf ✅ روی صفحهٔ سالانه تأیید شد؛ کلید: https://phdtest.ir/wp-content/uploads/soalat/1402/2301.jpg | لینک تأییدشده |
| ۱۴۰۳ | دفترچه در ریشهٔ ریپو (آپلود کاربر): `دفترچه-سوالات-کنکور-دکتری-1403-مهندسی-برق-کد-2301-پی-اچ-دی-تست.pdf` (سربرگ 694C، ۲۸ص)؛ کلید در ریشهٔ ریپو: `د1403.jpg` (PhDTest، کد ۲۳۰۱) — لینک قبلی: https://phdtest.ir/wp-content/uploads/soalat/1403/2301.jpg | استخراج تصویری بلوک الکترونیک Q36–Q55 انجام شد (PRIMARY-IMAGE-VERIFIED) — `PHD_EE_1403_EXTRACTED.md` |
| ۱۴۰۴ | دفترچه در ریشهٔ ریپو (آپلود کاربر): `د14044.pdf` (سربرگ 894A، ۳۲ص)؛ کلید در ریشهٔ ریپو: `د1404.jpg` — لینک قبلی: https://phdtest.ir/wp-content/uploads/soalat/1404/2301.pdf | استخراج تصویری بلوک الکترونیک Q36–Q55 انجام شد (PRIMARY-IMAGE-VERIFIED) — `PHD_EE_1404_EXTRACTED.md` |
| ۱۴۰۵ | دفترچه در ریشهٔ ریپو (آپلود کاربر): `د14055.pdf` (سربرگ 695A، ۲۸ص)؛ کلید در ریشهٔ ریپو: `د1405.jpg` — لینک قبلی: http://phdtest.ir/wp-content/uploads/soalat/1405/2301.pdf | استخراج تصویری بلوک الکترونیک Q36–Q55 انجام شد (PRIMARY-IMAGE-VERIFIED) — `PHD_EE_1405_EXTRACTED.md`؛ Q47 اختلافی (DISPUTED) |

ایندکس کلی phdtest: https://phdtest.ir/دانلود-رایگان-سوالات-تست-آزمون-دکتری-91-92-93/

## صف کار بعدی

1. تطبیق دفترچهٔ رسمی ۱۴۰۲–۱۴۰۵ فقط با دریافت تصویر/اسکن صفحات ممکن است (متن fetch_page در دسترس نیست)؛ استخراج متنی ۱۳۹۵–۱۴۰۱ کامل و با منبع ثانویه مقابله شده است با `fetch_page` چانک‌به‌چانک (هر چانک ممکن است بار اول fail شود؛ retry لازم است). شکل‌ها در متن نمی‌آیند → برچسب `FIGURE_MISSING`.
2. استخراج متن دکتری ۱۳۹۶، ۱۳۹۷، ۱۳۹۸ انجام شد (فایل‌های PHD_EE_1396/1397/1398_EXTRACTED.md)؛ ۱۳۹۵ و ۱۳۹۹ و ۱۴۰۰–۱۴۰۵ تصویرمحورند. کلیدهای تصویری دکتری (2301.jpg) با fetch_page قابل OCR نیستند → PENDING-KEY.
3. استخراج کلید ارشد ۱۳۹۹ (با fetch_page نیامد؛ نیازمند تصویر)؛ ابهام‌های MOSFET (Q33/Q54/Q67/Q99/چاپی ۸۹–۹۶) با بازبینی تصویری اسکن mosfet.pdf رفع شدند (۲۰۲۶-۱۲-۲۳).
4. باینری PDFها: منتظر mirror یا فایل کاربر؛ پس از دریافت، سال/کد دفترچه/تعداد صفحه راستی‌آزمایی و هش (SHA-256) در همین manifest ثبت شود.
