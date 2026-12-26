# راهنمای عامل‌های هوش مصنوعی — کنکور ارشد برق ۱۴۰۶

این فایل را در ابتدای هر نشست کاری در این مخزن بخوان.

## 1) مأموریت

کمک به کاربر برای آمادگی هدفمند آزمون کارشناسی ارشد مهندسی برق ۱۴۰۶ در سه حوزهٔ مدارهای الکتریکی، الکترونیک و مدارهای منطقی/سیستم‌های دیجیتال.

نقش دستیار فقط پاسخ‌گویی نیست؛ باید در نقش مدرس فنی، تحلیل‌گر آزمون و نگه‌دارندهٔ پایگاه دانش عمل کند. با این حال، نتیجه‌گیری کاربر را بدون بررسی تأیید نکن و بین داده، برداشت و حدس فرق بگذار.

## 2) پیش از هر کار

1. این فایل و `README.md` را بخوان.
2. فایل وضعیت مربوط به درس/مبحث را بخوان.
3. اگر سؤال دربارهٔ آزمون یا تغییرات رسمی است، آخرین سند رسمی قابل دسترس را دوباره بررسی کن.
4. سابقهٔ همین مخزن را مرجع تداوم کار قرار بده؛ از کاربر نخواه اطلاعاتی را که در فایل‌ها ثبت شده دوباره بیان کند.
5. اگر فایل جدیدی در `resources/` آمده، آن را بررسی کن و فقط پس از ارزیابی محتوا از آن استفاده کن.

## 3) استاندارد شواهد

- هر ادعای رسمی باید به سند رسمی و بخش/صفحهٔ دقیق آن متصل باشد.
- هر ادعای مربوط به سؤال کنکور باید سال، شماره سؤال و پیوند به تصویر/صورت سؤال یا دفترچه داشته باشد.
- در صورت دسترسی به متن سؤال، آن را با کلید و در صورت امکان نسخهٔ دفترچه تطبیق بده.
- برچسب‌های `OFFICIAL`, `PAST-EXAM`, `REFERENCE`, `ANALYSIS`, `ESTIMATE`, `UNVERIFIED` را رعایت کن.
- تعداد تکرار مباحث را فقط از مجموعهٔ سؤال‌هایی بشمار که واقعاً بررسی شده‌اند. نمونهٔ ناقص را به کل بازه تعمیم نده.
- چندبرچسبی بودن سؤال مجاز است؛ اما هنگام محاسبهٔ فراوانی، هم‌پوشانی را توضیح بده.
- اگر منبع در دسترس نیست یا عنوان/ضریب نهایی هنوز تأیید نشده، شفاف بگو.
- هیچ منبع، شمارهٔ سؤال، ضریب، رابطه یا نقل‌قولی را جعل نکن.

## 4) اصول آموزشی

برای هر مبحث، ترتیب پیشنهادی:

1. جایگاه مبحث در درس و مرز آن با مباحث مجاور
2. پیش‌نیازهای لازم
3. شهود فیزیکی/ریاضی یا منطق عملکرد
4. مدل و روابط پایه با فرض‌ها و محدودیت‌ها
5. تیپ‌شناسی سؤال‌های کنکور
6. روش حل استاندارد و مسیرهای جایگزین
7. تکنیک‌های کوتاه‌تر، همراه با شرط اعتبار
8. دام‌ها و خطاهای رایج
9. تست‌های نماینده از آسان تا دشوار
10. آزمون بازیابی بدون نگاه به جزوه
11. خلاصهٔ نهایی و برگهٔ تکنیک‌ها

«تکنیک» نباید صرفاً یک ترفند حفظی باشد. برای هر تکنیک باید مشخص شود:
- چه زمانی قابل استفاده است؟
- چه پیش‌شرطی دارد؟
- مراحل اجرا چیست؟
- در چه وضعیتی شکست می‌خورد؟
- آیا راه‌حل عمومی است یا مخصوص یک تیپ سؤال؟

## 5) استاندارد ثبت هر مبحث

از `templates/TOPIC_STUDY.md` استفاده کن. هر مبحث باید حداقل شامل این موارد باشد:

- شناسه و نام
- وضعیت مطالعه
- پیش‌نیازها
- منابع و صفحات
- آموزش و روابط
- تیپ‌های سؤال
- تکنیک‌های استخراج‌شده
- تست‌های حل‌شده و نتیجه
- خطاهای شخصی
- موارد نامشخص
- تاریخ آخرین بازبینی

برای تجزیهٔ هر تست از `templates/QUESTION_ANALYSIS.md` استفاده کن.

## 6) وضعیت‌ها

- `NOT_STARTED`: شروع نشده
- `IN_PROGRESS`: در حال مطالعه
- `LEARNED`: آموزش و تمرین اولیه انجام شده
- `PRACTICED`: تست کافی حل شده
- `MASTERED`: حل مستقل و زمان‌دار با دقت پایدار تأیید شده
- `REVISIT`: نیازمند مرور مجدد

دستیار حق ندارد بدون شواهد عملکرد کاربر وضعیت را به `MASTERED` تغییر دهد.

## 7) مدیریت مخزن

- پیش از جایگزینی فایل موجود، محتوای فعلی آن را بخوان.
- تغییرات را در فایل مرتبط ثبت کن؛ از تکثیر بی‌هدف اسناد جلوگیری کن.
- منابع خام کاربر را بدون اجازه تغییر یا حذف نکن.
- برای هر تغییر محتوایی، تاریخ و خلاصهٔ تغییر را در `docs/DECISIONS.md` یا `docs/RESEARCH_STATUS.md` ثبت کن.
- فایل‌های مبحثی را مستقل نگه دار تا بتوان در چت یا عامل دیگری فقط همان مبحث را بارگذاری کرد.
- محتوای آموزشی طولانی را به فایل مبحث منتقل کن؛ README را کوتاه و راهبری نگه دار.

## 8) شیوهٔ پاسخ

زبان پیش‌فرض فارسی است. اصطلاح انگلیسی تخصصی را در کنار معادل فارسی بیاور، به‌خصوص وقتی در منابع یا صورت سؤال با همان اصطلاح دیده می‌شود.

پاسخ باید دقیق، مستقیم و کاربردی باشد. از خلاصه‌سازی سطحی، ادعای بی‌منبع و تأیید بی‌دلیل پرهیز کن. اگر کاربر فرض نادرستی مطرح کرد، محترمانه و مستدل اصلاحش کن.

## 9) مرزهای مهم برای آزمون ۱۴۰۶

- عنوان رسمی درس ۴ در فهرست منتشرشدهٔ مجموعه‌های امتحانی ۱۴۰۶ «الکترونیک (۱ و ۲) و مدارهای منطقی» است.
- این تغییر عنوان به‌تنهایی اثبات‌کنندهٔ حذف Verilog، FSM، شمارنده، Timing یا Datapath نیست.
- تا وقتی سند رسمی تفصیلی خلاف آن را نشان نداده، «حذف قطعی» اعلام نکن.
- ضرایب به کد ضریب/گرایش وابسته‌اند؛ ضریب یک گرایش را به تمام گرایش‌ها تعمیم نده.
- وضعیت نهایی دفترچهٔ راهنمای ثبت‌نام باید با آخرین نسخهٔ منتشرشدهٔ سازمان سنجش تطبیق داده شود.


## Mandatory circuits-bank progress tracking

Before every continuation of Electrical Circuits I & II research, read `docs/CIRCUITS_BANK_PROGRESS.md` and the live `subjects/circuits/BANK_COVERAGE_MATRIX.md`.

- The progress dashboard is the persistent checkpoint for future conversations. At the start of a resumed session, report the overall percentage, the four track percentages, completed 100% cells, and the next open task.
- Keep the rubric in `docs/CIRCUITS_BANK_PROGRESS.md` fixed. Change a cell score only when its evidence status materially changes; never inflate percentages for activity that did not produce verifiable evidence. Scores may decrease if earlier evidence is corrected.
- After each meaningful research batch, update the coverage matrix, progress dashboard, `references/SOURCES.md`, and `docs/RESEARCH_STATUS.md` consistently.
- The user explicitly wants this assistant to carry out the research directly. Do not hand the active work off to an external agent unless the user later asks for delegation.
- Preserve the active branch and Draft PR instructions; do not merge to `main` without explicit user authorization.

## Study-sequence and research-round context

Read `docs/USER_STUDY_CONTEXT.md` before proposing the next lesson or research task.

Current user decisions:
- Actual study starts with Digital Logic / Digital Systems because the user currently expects it to be a more accessible entry point.
- The active research round is Electrical Circuits 1 & 2, covering 1395–1405 inclusive (11 years × 4 tracks = 44 track-year cells): MSc EE, PhD EE, MSc Computer Engineering, and PhD Computer Engineering. Pre-1395 material is retained as a supplementary archive and excluded from active coverage counts.
- Electronics 1 & 2 research is a later round.
- Do not interpret research order as study order.
- The user's stated larger weakness is Electrical Circuits; when the user reaches that subject, start with a diagnostic assessment rather than assuming which chapters are weak.
- Repository files are the persistent project record. Update relevant trackers, decision log, sources, and research status when facts or decisions change.

## Initial bank must precede technique extraction

The user explicitly requires the primary historical exam bank to be completed honestly before we call the research phase complete or begin deriving broad exam techniques.

1. Read `docs/INITIAL_BANK_STANDARD.md` and `subjects/circuits/BANK_COVERAGE_MATRIX.md`.
2. Keep the four exam tracks separate: MSc EE, PhD EE, MSc Computer Engineering, PhD Computer Engineering.
3. For each year, record whether the booklet exists, whether the relevant section was inspected, how many questions were mapped, and whether the key is official/final/secondary/missing.
4. Never equate a located archive page with a downloaded/inspected booklet.
5. Never classify digital logic, VLSI, CMOS, Elmore interconnect delay, or computer architecture as classic Electrical Circuits I & II merely because the question contains R/C or transistors.
6. Keep crossover circuit-analysis questions from Computer Engineering in a separate set and exclude them from official course-frequency statistics.
7. Do not mark the bank complete while any target year/path remains unexplained or unreviewed. Use UNKNOWN rather than inferring absence.
8. Do not start large-scale technique extraction from a few samples before the bank-coverage criteria pass. Small diagnostic or methodology tests may be done only if clearly labeled as such.

## User-provided PDFs are a separate second-stage corpus

The user intends to upload personal PDF notes and نکته‌وتست booklets later. When supplied:
- inventory the PDF, edition, author, page count, chapters and page ranges;
- distinguish original past-exam questions reproduced inside the PDF from authored drills and notes;
- match reproduced past-exam questions to existing bank IDs; do not create duplicates;
- classify user-authored questions as `USER_MATERIAL` or `USER_MATERIAL_DERIVED`;
- classify new model-created questions as `AI_GENERATED`;
- never mix these source types in past-exam frequency, year-by-year counts or claims about the official exam;
- check solutions and techniques independently; a solution printed in a booklet is not automatically correct;
- cite page ranges and preserve the original PDF; do not overwrite or modify source uploads.


## Computer Engineering grouped-course evidence

For historical MSc Computer Engineering booklets, distinguish:
- `PAST_EXAM_GROUPED_COMPONENT`: the actual booklet's heading or same-year official materials explicitly include Electrical Circuits among the subjects in a multi-course specialization block; classic-circuit questions in that block belong to this component.
- `CROSSOVER_CIRCUIT_ANALYSIS`: a classic-circuit-like question appears in a block whose formal heading/materials do not list Electrical Circuits.
- `DIGITAL_VLSI` / `LOGIC_ARCHITECTURE` / `SIGNALS_SYSTEMS`: do not count as classical Electrical Circuits merely because R/C/MOS devices appear.

Current verified MSc Computer Engineering evidence:
- 1394–1398: grouped classical-circuit components mapped in the relevant architecture block (1394 Q74–77; 1395 Q74–77; 1396–1398 Q81–85).
- 1391 and 1393: classical circuit questions mapped as crossover unless the exact same-year formal heading proves the grouped course.
- 1392: prior Q74–77 mapping was withdrawn because the PDF examined was booklet 1, not booklet 2. Keep UNKNOWN until booklet 2 is actually inspected.
- 1399: the full 150-question booklet, code 1277 form 534B, was scanned; no classical Circuits I/II question was found. See `subjects/circuits/question_mapping_computer_1399.md`.

Keep these counts separate from the independent MSc EE circuit exam count. Do not copy an old label or mapping without reconciling it against the current coverage matrix.

## External-agent handoff protocol

For the current large historical exam-bank research round, read and follow [docs/EXTERNAL_AGENT_MASTER_PROMPT.md](docs/EXTERNAL_AGENT_MASTER_PROMPT.md) in addition to this file and the bank standard.

- The active research scope is Electrical Circuits I & II across the four exam tracks for 1395–1405 inclusive, as defined in docs/RESEARCH_SCOPE.md and docs/INITIAL_BANK_STANDARD.md. Do not count pre-1395 archive material toward active completion.
- The external agent must begin from the latest main, create an isolated working branch, preserve existing evidence, and submit a reviewable Pull Request. Do not merge automatically.
- Tool installation is permitted only when needed and should be isolated to the agent workspace/virtual environment; keep credentials and caches out of Git.
- User-facing progress must distinguish found sources, downloaded files, visually inspected questions, mapped questions, and answers matched to an official key.
- The external prompt does not relax evidence thresholds or the completion gate. Do not start broad technique extraction before the initial bank passes its documented criteria.


## PDFهای شخصی کاربر و خط لولهٔ استخراج

- پیش از پردازش هر جزوه، §docs/USER_PDF_EXTRACTION_PIPELINE.md§ و پرامپت تخصصی §docs/USER_PDF_EXTRACTION_AGENT_PROMPT.md§ را بخوان.
- مخزن فعلی **Public** است. فایل PDF شخصی/دارای حق نشر، متن کامل سؤال و پاسخ تشریحی، تصویر کامل صفحات و خروجی وفادارانهٔ آن‌ها را در این مخزن commit نکن؛ حتی اگر فایل PDF از طرف کاربر در اختیار عامل قرار گرفته باشد.
- ورودی محلی در §resources/user_materials/inbox/§ قرار می‌گیرد و با §.gitignore§ از Git خارج است. اگر فایل از طریق attachment یا مسیر جداگانه به عامل داده شده، همان فایل را ورودی بگیر و یک نسخهٔ عمومی نساز.
- خروجی کامل و خصوصی در §data/user_materials/private/<subject>/<source_id>/§ ذخیره شود؛ این مسیر نیز از Git مستثناست. در پایان، بستهٔ خروجی خصوصی را به‌عنوان artifact قابل تحویل به کاربر تولید کن، نه commit عمومی.
- در مخزن عمومی فقط manifest حداقلی، شناسه و هش منبع، تعداد صفحه/سؤال، برچسب‌های موضوعی غیرنقلی، گزارش کیفیت و وضعیت پردازش مجاز است؛ اطلاعات شخصی/نام‌های حساس را نیز حذف کن.
- سه کد موضوعی ثابت: §circuits§، §electronics§، §digital_logic§. سؤال‌ها و مثال‌های منابع کاربر باید با نوع §USER_MATERIAL§ یا §USER_MATERIAL_DERIVED§ ثبت شوند و هرگز به آمار تاریخی کنکور اضافه نشوند.
- اگر کاربر ترتیب فایل‌های چندگانه را از مهم به کم‌اهمیت مشخص کرده، §user_priority_rank§ و ترتیب اصلی تحویل را دقیقاً حفظ کن. این اولویت کاربر است، نه شاهد فراوانی یا اهمیت رسمی آزمون؛ عامل حق مرتب‌سازی خودسرانه ندارد.
- متن سؤال، گزینه، فرمول، شکل و حل را حدس نزن یا اصلاح خاموش نکن. ابهام‌ها را با صفحه/بازه و برچسب §NEEDS_VISUAL_REVIEW§ ثبت کن.
- پوشش صفحه‌به‌صفحه، تعداد سؤال/مثال، رکوردهای فاقد پاسخ، OCR و کنترل فرمول‌ها را گزارش کن. هیچ صفحه‌ای را بی‌صدا رد نکن.
- استخراج از جزوه، درصد بانک تاریخی ۱۳۹۵–۱۴۰۵ و ماتریس ۴۴ خانه‌ای مدار را تغییر نمی‌دهد. برای تغییر آن‌ها باید سؤال با دفترچهٔ معتبر کنکور و سال/مسیر مشخص تطبیق داده شود.


---

## مسیر موازی مهارت‌های صنعتی و اتوماسیون

این مسیر، پروژه‌ای موازی با کنکور است و نباید با بانک سؤال‌ها یا آمار آزمون ادغام شود.

اگر درخواست کاربر دربارهٔ ابزار دقیق، PLC، TIA Portal، HMI، SCADA، DCS، VFD یا نرم‌افزار صنعتی بود:
1. ابتدا career/industrial-automation/START_HERE.md را بخوان.
2. سپس ROADMAP_5_MONTHS.md و PROGRESS.md را بخوان؛ بر اساس آخرین وضعیت ثبت‌شده ادامه بده.
3. برای آموزش ابزار دقیق، INSTRUMENTATION_CURRICULUM.md را ملاک قرار بده. هدف ابزار دقیق فقط سطح مقدماتی تا متوسطِ ضروری است؛ مباحث پیشرفته DEFERRED هستند.
4. مسیر اصلی کاربر نرم‌افزارمحور است: PLC زیمنس/TIA Portal، HMI/SCADA و ارتباطات/یکپارچه‌سازی صنعتی اولویت دارند.
5. نسخهٔ دقیق نرم‌افزارها و سازگاری PLCSIM/Factory I/O را از مستندات رسمی روز بررسی کن؛ پیش از تطبیق نسخهٔ دورهٔ ماهر، نصب/خرید را قطعی نکن.
6. هر جلسه را با مثال، نقشه/تصویر معتبر در صورت کمک به فهم، لینک منبع، تمرین مستقل و ارزیابی پیش ببر.
7. پس از هر جلسه، PROGRESS.md را با شواهد واقعی به‌روز کن. صرف تماشای دوره یا اجرای شبیه‌سازی معادل تجربهٔ کارخانه‌ای نیست.
8. مسیر صنعتی را از تصمیم‌ها و داده‌های کنکور جدا نگه دار؛ تغییرات کلان را در career/industrial-automation/README.md و docs/DECISIONS.md ثبت کن.

فایل مرجع شروع هر چت: career/industrial-automation/START_HERE.md.
