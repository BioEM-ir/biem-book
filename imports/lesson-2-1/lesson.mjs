(() => {
const extendedRoot = document.querySelector('.cell-lesson');
const extendedFa = {"Equation references": "ارجاع به معادله‌ها", "Displayed equation": "معادله", "Permanent link to Equation": "پیوند مستقیم به معادلهٔ", "Scrollable data table": "جدول دادهٔ پیمایش‌پذیر", "Key equation": "معادلهٔ کلیدی", "Caution": "نکتهٔ احتیاطی", "Worked example": "مثال حل‌شده", "Download this lesson for offline use": "دریافت درس برای مطالعهٔ آفلاین", "Download Python": "دریافت کد پایتون", "Copy code": "کپی کد", "Copy Python": "کپی کد پایتون", "Copied": "کپی شد", "Close": "بستن", "Copy": "کپی", "Original source": "منبع اصلی", "Published figure": "شکل منتشرشده", "Image available at the original source": "تصویر در منبع اصلی در دسترس است", "Original export notes": "یادداشت‌های نسخهٔ اولیه", "Reference material": "منابع تکمیلی", "Original author plot": "نمودار نسخهٔ اصلی درس", "Play time evolution": "پخش تغییرات زمانی", "Pause time evolution": "توقف تغییرات زمانی", "Show animation": "نمایش پویانمایی", "Reset laboratory": "بازنشانی آزمایشگاه", "Reset experiment": "بازنشانی آزمایش", "Reset study progress": "بازنشانی پیشرفت مطالعه", "Submit examination": "ارسال پاسخ‌ها", "Retake examination": "تکرار ارزشیابی", "Copy results for instructor": "کپی پاسخ‌ها برای مدرس", "Correct": "درست", "Correct answer": "پاسخ درست", "Incorrect": "نادرست", "Next chapter": "فصل بعد", "No": "خیر", "Yes": "بله", "Lesson 1.7": "درس ۱٫۷", "Lesson 1.8": "درس ۱٫۸", "Lesson 1.9": "درس ۱٫۹", "Functional relationships among basic cellular systems": "روابط کارکردی میان سیستمهای پایه سلولی", "Plasma membrane · selective exchange": "غشای پلاسمایی · تبادل انتخابی", "Information storage": "ذخیره اطلاعات", "RNA and ribosomes": "RNA و ریبوزوم", "Energy conversion": "تبدیل انرژی", "Transport and structure": "حمل و نقل و ساختار", "Communication": "ارتباطات ارتباطی", "Metabolic reactions": "واکنشهای متابولیکی", "Representative length scales from water to a human oocyte on a logarithmic axis": "مقیاس طول نماینده از آب به یک تخمک انسانی در محور لگاریتمی", "1 nm": "1 نانومتر", "10 nm": "۱۰ نانومتر", "100 nm": "۱۰۰ نانومتر", "Water": "آب", "DNA": "DNA", "Membrane": "غشاء", "Ribosome": "ریبوزوم", "Mitochondrion": "میتوکندری", "Red blood cell": "رده: گلبولهای قرمز", "Mammalian cell": "رده: پستانداران", "Oocyte": "تخمکگذاری", "Bacterial and animal cell structures": "ساختارهای سلولی باکتریایی و حیوانی", "Prokaryotic cell": "سلول پروکاریوتی", "Nucleoid and ribosomes": "نوکلئوید و ریبوزوم", "Animal cell": "سلول های حیوانی", "Nucleus and organelles": "هسته و اندامک", "Cell deforming through a constriction, then recovering shape": "تغییر شکل سلول از طریق یک انقباض، و سپس بهبود شکل", "Approach": "رویکرد", "Deformation": "تغییر شکل", "Recovery": "بازیابی ریکاوری", "DNA to RNA to polypeptide to functional protein": "DNA به RNA به پلی پپتید به پروتئین عملکردی", "RNA": "RNA", "Polypeptide": "پلی پپتید", "Functional protein": "پروتئین عملکردی", "Transcription": "رونویسی", "Translation": "ترجمه و ترجمه", "Folding and processing": "تاشو و پردازش", "Four phases of the cell cycle": "چهار مرحله چرخه سلولی", "G1 phase": "فاز G1", "Growth": "رشد اقتصادی", "S phase": "فاز S", "DNA replication": "تکثیر DNA", "G2 phase": "فاز G2", "Preparation": "آماده سازی آماده سازی", "M phase": "فاز M", "Division": "بخش تقسیمات کشوری", "Conceptual branching schematic of cellular specialization": "شماتیک انشعابی مفهومی از تخصص سلولی", "Stem cells": "رده: سلولهای بنیادی", "Neuron": "نورون", "Muscle cell": "سلول عضلانی", "Blood cell": "سلول های خونی", "Epithelial cell": "رده: اپیتلیال", "Nested dielectric simplifications with magnified membrane thickness": "ساده سازی دی‌الکتریک تودرتو با ضخامت غشای بزرگ", "Homogeneous sphere": "کره همگن", "Single-shell sphere": "کره تک پوسته", "Double-shell sphere": "گوی دو پوسته", "Orange · plasma membrane Green · cytoplasm Violet · nucleus": "نارنجی · غشای پلاسمایی سبز · سیتوپلاسم بنفش · هسته", "Lab 6 — Brownian dynamics with Python": "آزمایشگاه 6 - دینامیک براونی با پایتون", "Lab 7 — Single-cell dielectric spectroscopy": "آزمایشگاه 7 - طیف سنجی دی‌الکتریک تک سلولی", "Lab 8 — Real cellular microscopy data": "آزمایشگاه 8 - داده های میکروسکوپی سلولی واقعی", "Lab 9 — Modeling a biological cell in COMSOL or Lumerical": "آزمایشگاه 9: مدل سازی یک سلول بیولوژیکی در COMSOL یا Lumerical", "Conceptual electric-field domain with a nucleated cell and opposing boundaries": "حوزه میدان الکتریکی مفهومی با یک سلول هسته ای و مرزهای مخالف", "Aqueous surrounding medium": "محیط اطراف آبی", "Driven": "رانده شده", "boundary": "مرز مرزی", "Reference": "مرجع", "Increasing levels of complexity in cellular geometry": "افزایش سطح پیچیدگی در هندسه سلولی", "Nucleated sphere": "رده: کره هستهای", "Ellipsoidal cell": "سلول بیضوی", "Image-derived cell": "سلول مشتق شده از تصویر", "Hypothetical multimodal sensing workflow": "گردش کار سنجش چندوجهی فرضی", "Single cell": "تک سلول", "Phase imaging": "تصویربرداری فازی", "Impedance spectrum": "امپدانس", "Feature fusion": "فیوژن", "Classifier": "ردهبندی", "Lesson mastery progress": "پیشرفت استادی درس", "0 of 27 learning milestones completed": "0 از 27 نقطه عطف یادگیری تکمیل شده", "Fundamental biology": "زیستشناسی بنیادی", "Understand the basic principles of cell theory": "درک اصول اساسی نظریه سلول", "Distinguish prokaryotic and eukaryotic cells": "تمایز سلولهای پروکاریوتی و یوکاریوتی", "Identify and explain major cellular organelles": "شناسایی و توضیح اندامک های سلولی بزرگ", "Understand DNA, RNA and protein synthesis": "درک DNA، RNA و سنتز پروتئین", "Explain cell division, differentiation and cell death": "توضیح تقسیم سلولی، تمایز و مرگ سلولی", "Visual and experimental understanding": "درک بصری و تجربی", "Examine authentic optical and electron micrographs": "میکروگراف های نوری و الکترونی معتبر را بررسی کنید", "Explore the interactive 3D human cell atlas": "اطلس سلول های انسانی 3D تعاملی را کاوش کنید", "Investigate microscopy-based cell division animations": "بررسی انیمیشن های تقسیم سلولی مبتنی بر میکروسکوپ", "Analyze real cellular morphology data": "تحلیل داده های مورفولوژی سلولی واقعی", "Quantitative and physical understanding": "درک کمی و فیزیکی", "Derive cellular area-to-volume scaling": "مقیاسبندی ناحیه به حجم سلولی مشتق شده", "Understand Brownian motion and diffusion": "درک حرکت براونی و انتشار", "Solve the introductory gene-expression model": "حل مدل مقدماتی بیان ژن", "Calculate membrane capacitance": "ظرفیت غشایی را محاسبه کنید", "Understand interfacial polarization": "قطبش بین چهره ای را درک کنید", "Derive and apply the Schwan equation": "مشتق و اعمال معادله شوان", "Understand the coated-sphere model": "مدل کره پوشش داده شده را درک کنید", "Calculate optical phase shifts and diffraction limits": "محاسبه تغییرات فاز نوری و محدودیت پراش", "Computational and research competency": "صلاحیت محاسباتی و پژوهشی", "Complete the interactive physical laboratories": "تکمیل آزمایشگاه های فیزیکی تعاملی", "Implement the Brownian dynamics simulation": "پیاده سازی شبیه‌سازی دینامیک براونی", "Implement the single-shell dielectric model": "اجرای مدل دی‌الکتریک تک پوسته", "Complete an introductory COMSOL or Lumerical cell model": "یک مدل سلولی مقدماتی COMSOL یا Lumerical را تکمیل کنید", "Read the assigned research articles": "مقالات پژوهشی اختصاص داده شده را بخوانید", "Understand the specificity problem in rare-cell detection": "درک مشکل ویژگی در تشخیص سلول های نادر", "Assessment": "ارزیابی", "Achieve at least 10/12 on the conceptual quiz": "دستیابی به حداقل 10/12 در آزمون مفهومی", "Complete the written examination": "تکمیل آزمون کتبی", "Complete the homework assignments": "تکالیف مشق شب رو کامل کن", "Review incorrect answers and unresolved concepts": "بررسی پاسخ های نادرست و مفاهیم حل نشده", "Browser storage is unavailable. Export progress to keep a copy.": "ذخیره‌سازی در مرورگر در دسترس نیست. برای نگه‌داشتن پیشرفت، خروجی بگیرید.", "Clipboard unavailable": "کلیپ بورد در دسترس نیست", "Downloaded": "دریافت شد", "expanded lab position": "موقعیت آزمایشگاه گسترش یافته", "Expand view": "بزرگ‌نمایی", "M'+xp(v)+' '+t+'V'+b+'": "M'+xp(v) + ''+t'V'+b+'", "M'+l+' '+yp(v)+'H'+r+'": "M'+l+' '+yp(v)+'H'+r+'", "Download CSV": "دریافت CSV", "Play": "پخش", "Pause": "مکث", "Restart": "شروع دوباره", "Speed": "سرعت", "Animation speed": "سرعت پویانمایی", "Download .py": "دانلود.py", "Double-click to copy LaTeX": "برای کپی لاتک دوبار کلیک کنید", "Start Cell Biology Lesson - supplied export.txt": "شروع درس زیست شناسی سلولی - عرضه export.txt", "Electromagnetic size explorer": "اکسپلورر اندازه الکترومغناطیسی", "Object diameter": "قطر شی", "Vacuum wavelength": "طول موج خلاء", "Small-particle regime": "رژیم ذرات کوچک", "Intermediate regime": "رژیم میانی", "Large-particle regime": "رژیم ذرات بزرگ", "Size parameter x": "پارامتر اندازه x", "Approximate regime": "رژیم تقریبی", "Human cell": "سلول های بنیادی", "Assumed surrounding refractive index: 1.33. Regime boundaries are approximate; refractive-index contrast also matters.": "ضریب شکست اطراف: 1.33. مرزهای رژیم تقریبی هستند؛ کنتراست ضریب شکست نیز مهم است.", "Reset": "بازنشانی", "Gene expression dynamics": "پویایی بیان ژن", "Apply a step increase in transcription at time zero.": "درخواست افزایش مرحله ای در رونویسی در زمان صفر.", "RNA degradation rate": "نرخ تخریب RNA", "Protein degradation rate": "رده: تخریب پروتئین", "RNA / steady state": "RNA / حالت پایدار", "Protein / steady state": "پروتئین / حالت پایدار", "Time after step (min)": "زمان پس از مرحله (min)", "Fraction of steady state": "کسری از حالت پایدار", "RNA half-life": "نیمه عمر RNA", "Protein half-life": "نیمه عمر پروتئین", "Step response of RNA and protein": "پاسخ مرحله ای از RNA و پروتئین", "Reset parameters": "بازنشانی پارامترها", "Cell geometry and scaling": "هندسه و مقیاس‌گذاری سلول", "Cell radius": "شعاع سلول", "Surface area": "مساحت سطح", "Volume": "حجم", "Surface-to-volume ratio": "نسبت سطح به حجم", "Relative volume (10 µm reference)": "حجم نسبی (10 میکرومتر مرجع)", "Surface area / reference": "سطح منطقه / مرجع", "Volume / reference": "حجم / مرجع", "Both bars are normalized to the larger displayed value or unity.": "هر دو میله به مقدار بزرگتر نمایش داده شده یا وحدت نرمال می شوند.", "Molecular diffusion": "انتشار مولکولی", "Diffusion coefficient": "ضریب انتشار", "Target distance": "فاصله هدف", "Elapsed time": "زمان سپری شده", "Projected diffusion distribution. Target distance": "توزیع انتشار پیش بینی شده فاصله هدف", "3D RMS displacement": "جابجایی 3D RMS", "Characteristic diffusion time": "زمان انتشار مشخصه", "Deterministic projected diffusion distribution": "توزیع پیش بینی شده قطعی", "Blue dots represent a deterministic sampling of a projected diffusion distribution, not individually simulated molecular trajectories. The orange circle marks the target distance.": "نقطه های آبی یک نمونه قطعی از توزیع انتشار پیش بینی شده را نشان می‌دهند، نه مسیرهای مولکولی شبیه‌سازی شده به صورت جداگانه. دایره نارنجی فاصله هدف را مشخص می‌کند.", "Slow diffusion": "انتشار آهسته", "Moderate": "متوسط", "Fast diffusion": "انتشار سریع", "Electromagnetic polarization": "قطبش الکترومغناطیسی", "Applied field amplitude": "دامنه میدان کاربردی", "Frequency": "بسامد", "Membrane polar angle": "زاویه قطبی غشایی", "Normalized induced pole voltage": "ولتاژ قطب القایی نرمال", "Frequency (Hz)": "بسامد (Hz)", "Normalized voltage": "ولتاژ نرمال", "Signed voltage around the cell membrane and selected polar angle": "ولتاژ امضا شده در اطراف غشای سلولی و زاویه قطبی انتخاب شده", "Signed induced voltage at selected angle": "ولتاژ القایی امضا شده در زاویه انتخاب شده", "Maximum pole amplitude": "حداکثر دامنه قطب", "Charging time constant": "زمان شارژ ثابت", "Corner frequency": "بسامد گوشه", "Single isolated spherical cell in a sinusoidal electric field. Schematic of the signed induced membrane voltage along the surface, not a calculated spatial field map.": "سلول کروی تک جدا شده در یک میدان الکتریکی سینوسی. شماتیک ولتاژ غشای القایی امضا شده در امتداد سطح، نه یک نقشه میدان فضایی محاسبه شده.", "Normalized membrane charging response": "پاسخ شارژ غشایی نرمال", "Model parameters: cₘ = 0.01 F/m², σᵢ = 0.5 S/m, σₑ = 1.5 S/m. Educational linear model, not biological exposure dosimetry or a safety assessment.": "پارامترهای مدل: cm = 0.01 F/m²، σi = 0.5 S / m، σe = 1.5 S / m. مدل خطی آموزشی، دزیمتری قرار گرفتن در معرض بیولوژیکی یا ارزیابی ایمنی.", "Reset simulation": "بازنشانی شبیه‌سازی", "Microscopy resolution": "تفکیک‌پذیری میکروسکوپ", "Wavelength": "طول موج", "Numerical aperture": "دیافراگم عددی", "Separation between emitters": "جدایی بین امیترها", "Separation meets criterion": "جدایی با معیار", "Below Rayleigh criterion": "زیر معیار رایلی", "Emitter A": "امیتر آ", "Emitter B": "امیتر بی", "Sum": "سام", "Lateral position (nm)": "موقعیت جانبی (nm)", "Relative intensity": "شدت نسبی", "Rayleigh resolution": "رده: رایلی", "Rayleigh criterion": "معیار رایلی", "Illustrative emitter spot profiles": "پروفایل های نقطه ای امیتر تصویری", "The displayed spot profiles use Gaussian approximations for illustration. The numerical criterion uses the Airy-pattern Rayleigh formula for an ideal circular aperture and incoherent imaging.": "پروفایل های نقطه نمایش داده شده از تقریب های گاوسی برای تصویر سازی استفاده می کنند. معیار عددی از فرمول Airy-pattern Rayleigh برای یک دیافراگم دایره ای ایده آل و تصویربرداری نامنسجم استفاده می‌کند.", "Quantitative phase imaging": "تصویربرداری فاز کمّی", "Spherical cell radius": "شعاع سلول کروی", "Cell refractive index": "ضریب شکست سلولی", "Central phase profile": "پروفایل فاز مرکزی", "Lateral position (µm)": "موقعیت جانبی (μm)", "Projected phase (rad)": "فاز پیش بینی شده (Rad)", "16px system-ui": "16px system-ui", "Phase map": "نقشه فاز", "Diameter": "قطر", "Central phase shift": "تغییر فاز مرکزی", "Central optical path difference": "تفاوت مسیر نوری مرکزی", "Analytical phase map of a homogeneous sphere": "نقشه فاز تحلیلی یک کره همگن", "Quantitative phase central cross-section": "مقطع مرکزی مقطع کمی", "Illustrative phase map and analytically calculated central cross-section for a homogeneous sphere. Surrounding refractive index: 1.33. Map color is normalized to the selected central phase.": "نقشه فاز تصویری و مقطع مرکزی تحلیلی محاسبه شده برای یک کره همگن. ضریب شکست فراگیر: 1.33. رنگ نقشه به فاز مرکزی انتخاب شده نرمال می‌شود.", "Brownian dynamics": "دینامیک براونی", "Number of particles": "تعداد ذرات", "Expected theoretical result": "نتایج نظری مورد انتظار", "Time (s)": "زمان (s)", "Theoretical MSD (µm²)": "MSD نظری (μm2)", "The chart displays the analytical expectations rather than fabricated simulation results.": "نمودار انتظارات تحلیلی را به جای نتایج شبیه‌سازی ساختگی نشان می دهد.", "Elapsed simulation time": "زمان شبیهسازی سپری شده", "Simulated MSD": "MSD شبیه‌سازی شده", "Expected 6Dt": "انتظار می رود 6Dt", "Projected trajectory of one simulated particle": "مسیر پیش بینی شده یک ذره شبیه‌سازی شده", "Simulated Brownian mean-square displacement and analytical prediction": "جابجایی میانگین مربع براونی شبیه‌سازی شده و پیش بینی تحلیلی", "Pseudorandom 3D walk with independent Gaussian increments. The displayed trajectory is its x–y projection. Browser and Python random number generators produce different realizations.": "Pseudorandom 3D پیاده روی با افزایش گاوسی مستقل. مسیر نمایش داده شده طرح X-Y آن است. مرورگر و پایتون مولد اعداد تصادفی تحقق های مختلفی را تولید می کنند.", "Projection of a Brownian trajectory at": "پیش بینی یک مسیر براونی در", "Brownian simulation": "شبیهسازی براون", "Theory 6Dt": "نظریه 6Dt", "Mean-square displacement (µm²)": "جابجایی متوسط مربع (μm2)", "Single-shell dielectric spectroscopy": "طیف‌سنجی دی‌الکتریک تک‌پوسته", "Membrane thickness": "ضخامت غشایی", "Cytoplasmic conductivity": "هدایت سیتوپلاسمی", "Medium conductivity": "رسانایی متوسط", "Real part of K": "بخش واقعی K", "Imaginary part of K": "بخش خیالی K", "No sign change found": "تغییر علامتی یافت نشد", "Clausius–Mossotti factor": "فاکتور کلازیوس-موسوتی", "Sign change of real K within the modeled frequency range": "تغییر علامت K واقعی در محدوده بسامد مدل شده", "Approximate first crossing on the logarithmic sampling grid.": "اولین عبور تقریبی در شبکه نمونه برداری لگاریتمی.", "Single-shell dielectric spectrum, real and imaginary parts": "طیف دی‌الکتریک تک پوسته، قطعات واقعی و خیالی", "Low-conductivity medium": "رسانایی کم", "Conductive medium": "رسانا", "Calculated from the coated-sphere expression. Permittivities and conductivities are treated as frequency independent within each material, so the results are an idealized model rather than experimentally fitted spectra.": "محاسبه شده از بیان کره پوشش داده شده. مجوزها و رسانایی‌ها به‌عنوان بسامد مستقل در هر ماده درمان می شوند، بنابراین نتایج یک مدل ایده آل است نه طیف تجربی.", "Experimental data worksheet": "کاربرگ داده‌های تجربی", "table-wrap worksheet": "جدول بسته بندی برگه", "Enter actual measured volumes in µm³. Blank entries are intentionally left for your experiment.": "حجم واقعی اندازه گیری شده را در μm3 وارد کنید. نوشته های خالی عمدا برای آزمایش شما باقی مانده است.", "Cell '+n+' volume": "سلول '+n+' حجم", "Cell '+n+' nuclear volume": "سلول '+n+' حجم هستهای", "Valid measurements": "اندازه‌گیری‌های معتبر", "Mean nucleus-to-cell volume ratio": "نسبت حجم هسته به سلول", "Mean cell volume": "حجم سلول", "Mean nucleus volume": "حجم هسته", "Sample SD of N/V": "نمونه SD از N / V", "Copy experimental data as CSV": "کپی داده‌های تجربی در قالب CSV", "Reset worksheet": "بازنشانی کاربرگ", "Rare-cell classification": "طبقه‌بندی سلول‌های نادر", "Hypothetical population containing one target cell. Not clinical performance data.": "جمعیت فرضی شامل یک سلول هدف است نه داده های عملکرد بالینی.", "Target prevalence": "شیوع هدف", "Sensitivity": "حساسیت", "Specificity": "ویژگی خاص", "Positive predictive value": "ارزش اخباری مثبت", "Expected false positives": "مثبت‌های کاذب مورد انتظار", "Expected true positives": "مثبت‌های واقعی مورد انتظار", "Proportions among predicted positive events. Counts are expected values, not individual observed events.": "نسبت بین رویدادهای مثبت پیش بینی شده. شمارش‌ها مقادیر مورد انتظار هستند، نه رویدادهای مشاهده شده فردی.", "Interactive 3D cell anatomy atlas": "اطلس آناتومی سلول 3D تعاملی", "Plasma membrane": "غشای پلاسمایی", "Separates the cell from its surroundings and regulates exchange.": "سلول را از محیط اطراف خود جدا می‌کند و مبادله را تنظیم می‌کند.", "Lipid interior and ionic surroundings form a capacitive interface.": "محیط داخلی لیپید و یونی یک رابط خازنی را تشکیل می‌دهند.", "Nucleus": "هسته", "Contains most cellular DNA and provides an organized environment for transcription, genome maintenance and regulation.": "شامل اکثر DNA سلولی و فراهم می‌کند یک محیط سازمان یافته برای رونویسی، نگهداری ژنوم و تنظیم.", "Refractive-index heterogeneity, nuclear geometry and additional dielectric interfaces.": "ناهمگونی شاخص انکساری، هندسه هسته ای و رابط های دی‌الکتریک اضافی.", "Nucleolus": "هستک", "Produces ribosomal RNA and participates in ribosome assembly.": "RNA ریبوزومی تولید میکند و در مونتاژ ریبوزوم شرکت میکند.", "Its composition and packing contribute to nuclear optical contrast.": "ترکیب و بسته بندی آن به کنتراست نوری هسته ای کمک می‌کند.", "Mitochondria": "میتوکندری‌ها", "Double-membrane organelles associated with ATP production and other metabolic functions.": "اندامک های دو غشایی مرتبط با تولید ATP و سایر عملکردهای متابولیکی.", "Internal membranes maintain an electrochemical gradient.": "غشای داخلی یک گرادیان الکتروشیمیایی را حفظ می‌کند.", "Endoplasmic reticulum": "شبکهٔ آندوپلاسمی", "A connected membrane network involved in protein processing, lipid synthesis and calcium storage.": "یک شبکه غشایی متصل درگیر در پردازش پروتئین، سنتز لیپید و ذخیره کلسیم.", "Its extensive membrane surfaces introduce additional dielectric interfaces.": "سطوح غشایی گسترده آن رابط های دی‌الکتریک اضافی را معرفی می کنند.", "Golgi apparatus": "دستگاه گلژی", "Modifies, sorts and routes proteins and lipids.": "اصلاح، مرتب سازی و مسیر پروتئین‌ها و لیپیدها.", "Stacked membrane geometry affects local material organization.": "هندسه غشایی انباشته بر سازمان مواد محلی تأثیر می گذارد.", "Lysosomes": "لیزوزوم‌ها", "Acidic compartments involved in breakdown and recycling of cellular materials.": "بخش های اسیدی درگیر در تجزیه و بازیافت مواد سلولی.", "Ion regulation helps maintain an acidic lumen.": "تنظیم یون به حفظ لومن اسیدی کمک می‌کند.", "Ribosomes": "ریبوزوم‌ها", "Translate messenger RNA into proteins.": "RNA پیام رسان را به پروتئین تبدیل کنید", "These nanometer-scale complexes are small relative to visible wavelengths.": "این کمپلکسهای نانومتری نسبت به طول موجهای مرئی کوچک هستند.", "Cytosol": "سیتوزول", "The aqueous, crowded phase outside the membrane-bound organelles.": "فاز آبی و شلوغ خارج از اندامک های متصل به غشاء", "Ionic conduction and dissolved macromolecules affect dielectric and optical properties.": "هدایت یونی و ماکرومولکول های محلول بر خواص دی‌الکتریک و نوری تأثیر می گذارد.", "Cytoskeleton": "اسکلت سلولی", "Filaments support shape, mechanics and intracellular transport.": "رشته‌ها شکل، مکانیک و حمل و نقل داخل سلولی را پشتیبانی می کنند.", "Organization and stiffness influence mechanical deformation.": "ساختار و سختی بر تغییر شکل مکانیکی تأثیر می گذارد.", "Three-dimensional illustrative anatomy of an animal cell": "طرح سه‌بعدی کالبدشناسی سلول جانوری", "Rotate horizontally": "چرخش افقی", "Rotate vertically": "چرخش عمودی", "Zoom": "بزرگ‌نمایی", "Pan horizontally": "جابه‌جایی افقی", "Pan vertically": "جابه‌جایی عمودی", "Membrane opacity": "کدری غشا", "Show selected structure only": "نمایش اندامک انتخاب‌شده", "Reset view": "بازنشانی نما", "Illustrative 3D animal cell.": "سلول حیوانات 3D تصویری.", "Figure 2.1.4 — Select a structure to highlight it. This is an original schematic, not a reconstruction of a particular cell.": "شکل 2.1.4 - یک ساختار را برای برجسته کردن آن انتخاب کنید. این یک طرح اصلی است، نه بازسازی یک سلول خاص.", "Step": "مرحله گام", "Previous": "قبلی", "Next": "بعدی", "Protein secretion": "ترشح پروتئین", "Rough ER": "شبکهٔ آندوپلاسمی زبر", "A newly synthesized secretory protein enters the ER, where it undergoes folding and early processing.": "یک پروتئین ترشحی تازه سنتز شده وارد ER می‌شود، جایی که تحت تاشو و پردازش اولیه قرار می گیرد.", "ER exit and transport": "خروج اضطراری و حمل و نقل", "Transport vesicles bud from ER exit sites and carry selected cargo toward the Golgi.": "وزیکول های حمل و نقل از سایت های خروجی ER و حمل محموله انتخاب شده به سمت گلگی.", "Golgi processing": "پردازش گلگی", "The Golgi modifies the cargo and sorts it for delivery.": "گلگی محموله رو تغییر میده و برای تحویل مرتبش میکنه", "Secretory vesicle": "وزیکول ترشحی", "A vesicle carrying the sorted cargo approaches the plasma membrane.": "یه وزیکول که محموله مرتب شده رو حمل میکنه به غشای پلاسمایی نزدیک میشه", "Exocytosis": "اگزوسیتوز", "The vesicle fuses with the plasma membrane and releases its cargo outside the cell.": "وزیکول با غشای پلاسمایی ترکیب می‌شود و محموله خود را در خارج از سلول آزاد می‌کند.", "Transport": "حمل و نقل", "Golgi": "گلگگی", "Vesicle": "وسیکول", "Release": "انتشار", "Secretory pathway, current stage '+labels[i]+'": "مسیر مخفی، مرحله فعلی '+ برچسب‌ها [i]+'", "Step-controlled educational visualization of the classical secretory pathway.": "تجسم آموزشی گام کنترل شده از مسیر ترشحی کلاسیک.", "Cell division schematic": "الگو: تقسیم سلولی", "Interphase": "اینترفاز", "The cell grows and replicates its DNA during S phase. The schematic shows a nucleus before mitotic chromosome condensation.": "سلول رشد می‌کند و DNA خود را در مرحله S تکثیر می‌کند. شماتیک یک هسته را قبل از تراکم کروموزوم میتوزی نشان می دهد.", "Prophase": "پروفاز", "Duplicated chromosomes condense and spindle organization begins.": "کروموزوم های تکثیر شده متراکم می شوند و سازماندهی اسپیندل آغاز می‌شود.", "Metaphase": "متافیزیک", "Chromosomes align near the cell equator after attachment to the spindle.": "کروموزومها پس از اتصال به اسپیندل در نزدیکی خط استوا قرار میگیرند.", "Anaphase": "Anapase", "Sister chromatids move toward opposite spindle poles.": "کروماتیدهای خواهر به سمت قطبهای اسپیندل مخالف حرکت میکنند.", "Telophase and cytokinesis": "تلوفاز و سیتوکینسیس", "Nuclear organization is re-established and the cell separates into two daughters.": "سازمان هسته ای دوباره برقرار می‌شود و سلول به دو دختر تقسیم می‌شود.", "Illustrative mitotic stage '+(i+1)+'": "مرحله میتوتیک تصویری '+(i+1)+'", "Edition schematic for the stages of cell division. The separately linked Allen Institute resources use experimental microscopy and reconstruction.": "شماتیک نسخه برای مراحل تقسیم سلولی. منابع موسسه آلن به طور جداگانه مرتبط با استفاده از میکروسکوپ تجربی و بازسازی.", "Which property distinguishes typical eukaryotic cells from prokaryotic cells?": "کدام ویژگی سلول‌های یوکاریوتی معمول را از سلول‌های پروکاریوتی متمایز می‌کند؟", "Presence of a plasma membrane": "حضور یک غشای پلاسمایی", "Presence of DNA": "حضور DNA", "Presence of a membrane-bound nucleus": "وجود هسته‌ای محصور در غشا", "Presence of ribosomes": "وجود ریبوزوم", "The membrane-bound nucleus encloses most eukaryotic DNA. Both types have a membrane, DNA and ribosomes.": "هستهٔ محصور در غشا بیشتر DNA یوکاریوتی را در خود جای می‌دهد. هر دو نوع سلول غشا، DNA و ریبوزوم دارند.", "Why does a living cell continuously exchange matter and energy?": "چرا یک سلول زنده به طور مداوم ماده و انرژی را مبادله می‌کند؟", "To reach thermodynamic equilibrium": "برای رسیدن به تعادل ترمودینامیکی", "To maintain its nonequilibrium organization": "برای حفظ سازمان عدم تعادل خود", "To eliminate entropy production": "برای حذف تولید آنتروپی", "To remove all concentration gradients": "برای حذف تمام گرادیان غلظت", "Consumption of energy and exchange with the surroundings help maintain cellular gradients and organization.": "مصرف انرژی و تبادل با محیط اطراف به حفظ گرادیان های سلولی و سازماندهی کمک می‌کند.", "Which organelle chiefly modifies and sorts proteins arriving from the ER?": "کدام اندامک به طور عمده پروتئین هایی را که از اورژانس وارد می شوند، اصلاح و مرتب می‌کند؟", "Lysosome": "لیزوزوم", "Proteins following the classical secretory pathway are processed and sorted in the Golgi.": "پروتئین هایی که از مسیر ترشحی کلاسیک پیروی می کنند در Golgi پردازش و مرتب می شوند.", "Which structure provides tracks used by many molecular motors?": "کدام ساختار مسیرهای مورد استفاده توسط بسیاری از موتورهای مولکولی را فراهم می‌کند؟", "The phospholipid bilayer": "دولایه فسفولیپید", "The nuclear envelope": "پاکت هسته ای", "Cytoskeletal filaments": "رده: فیلامنتهای اسکلتی", "Chromatin": "کروماتین", "Motor proteins transport cargo along filaments such as microtubules or actin.": "پروتئین های موتور محموله را در امتداد رشته هایی مانند میکروتوبول‌ها یا اکتین حمل می کنند.", "If the radius of a spherical cell doubles, what happens to its surface-to-volume ratio?": "اگر شعاع یک سلول کروی دو برابر شود، چه اتفاقی برای نسبت سطح به حجم آن می افتد؟", "It doubles": "دو برابر میشه", "It stays the same": "مثل قبل میمونه", "It quadruples": "چهار برابر میشه", "It halves": "نصف میشه", "For a sphere, A/V = 3/a. Doubling a reduces this ratio to one half.": "برای یک کره، A / V = 3 / a. دو برابر کردن این نسبت را به نصف کاهش می دهد.", "At fixed D, what happens to the 3D diffusion timescale when target distance triples?": "در D ثابت، چه اتفاقی می افتد به مقیاس زمانی انتشار 3D هنگامی که فاصله هدف سه برابر می‌شود؟", "It triples": "سه برابر میشه", "It increases ninefold": "۹ برابر میشود", "It falls to one third": "به یک سوم کاهش می یابد", "It is unchanged": "بدون تغییره", "The characteristic time is L²/(6D), which grows as the square of the distance.": "زمان مشخصه L²/(6D) است که به‌عنوان مربع فاصله رشد می‌کند.", "In the ideal Schwan model, where does the induced perturbation vanish?": "در مدل ایده آل شوان، اختلال القایی کجا ناپدید می‌شود؟", "At both poles": "در هر دو قطب", "At the equator relative to the field": "در استوا نسبت به میدان", "Only outside the cell": "فقط بیرون سلول", "At a polar angle of 180°": "در یک زاویه قطبی 180 درجه", "The cosine of 90° is zero. At the two poles, the signs are opposite.": "کاسین 90 درجه صفره در دو قطب نشانه‌ها مخالفن", "What sets the membrane charging corner frequency?": "چه چیزی بسامد گوشه شارژ غشاء را تنظیم می‌کند؟", "The reciprocal of 2π times the charging time": "متقابل 2π بار زمان شارژ", "Only the incident optical wavelength": "فقط طول موج نوری حادثه", "The cell's dry mass": "جرم خشک سلول", "The reciprocal of cell volume": "متقابل حجم سلول", "In the first-order charging model, f_c = 1/(2πτₘ).": "در مدل شارژ مرتبه اول، f_c = 1/(2πτm)", "Which change improves the ideal Rayleigh lateral resolution at a fixed vacuum wavelength?": "کدام تغییر وضوح جانبی ایده آل رایلی را در طول موج خلاء ثابت بهبود می بخشد؟", "Decreasing numerical aperture": "کاهش دیافراگم عددی", "Increasing numerical aperture": "افزایش دیافراگم عددی", "Increasing detector count with fixed optics": "افزایش تعداد آشکارسازها با اپتیک ثابت", "Decreasing emitter separation": "کاهش جداسازی امیتر", "The minimum separation given by 0.61λ/NA falls as NA increases.": "حداقل جدایی داده شده توسط 0.61λ / NA کاهش می یابد به‌عنوان NA افزایش می یابد.", "What does a projected quantitative phase image measure under the straight-ray model?": "یک تصویر فاز کمی پیش بینی شده تحت مدل اشعه مستقیم چه اندازه گیری می‌کند؟", "Nuclear volume directly": "حجم هسته ای", "The local refractive index at each depth": "ضریب شکست محلی در هر عمق", "The integrated refractive-index contrast through the specimen": "کنتراست شاخص انکساری یکپارچه از طریق نمونه", "The membrane conductivity": "رسانایی غشاء", "Phase measures optical path difference. Refractive index and thickness can produce the same projection.": "فاز اختلاف مسیر نوری را اندازه گیری می‌کند. ضریب شکست و ضخامت می‌تواند همان طرح ریزی را تولید کند.", "What distinguishes the browser Brownian simulation from the analytical MSD curve?": "چه چیزی شبیه‌سازی مرورگر Brownian را از منحنی MSD تحلیلی متمایز می‌کند؟", "The simulation returns measured microscopy data": "شبیه‌سازی داده های میکروسکوپی اندازه گیری شده را برمی گرداند", "The simulation uses individual pseudorandom paths": "شبیه‌سازی از مسیرهای شبه تصادفی فردی استفاده می‌کند", "The analytical curve depends on the random seed": "منحنی تحلیلی بستگی به دانه تصادفی دارد", "The theory is linear in distance": "نظریه خطی در فاصله", "The simulation estimates ensemble MSD from generated trajectories. The analytical line follows 6Dt.": "شبیه‌سازی تخمین می زند MSD گروه از مسیرهای تولید شده. خط تحلیلی به دنبال 6Dt.", "At one target per million cells, why can false positives dominate even with 99.99% specificity?": "وقتی در هر یک میلیون سلول فقط یک سلول هدف وجود دارد، چرا حتی با ویژگی 99.99% ممکن است مثبت‌های کاذب غالب شوند؟", "There are very many non-target cells": "تعداد بسیار زیادی سلول غیر هدف وجود دارد.", "Sensitivity always equals specificity": "حساسیت همیشه با ویژگی برابر است", "PPV is independent of prevalence": "PPV مستقل از شیوع است", "Nearly all target cells become false positives": "تقریبا تمام سلول های هدف مثبت کاذب می شوند", "A false-positive fraction of 10⁻⁴ still yields about 100 false positives in a million background cells.": "با کسر مثبت کاذب 10⁻⁴، در میان یک میلیون سلول زمینه حدود 100 نتیجهٔ مثبت کاذب خواهیم داشت.", "Conceptual examination": "آزمون مفهومی", "Question 1 is recovered from the export. Questions 2–12 and the feedback are edition additions based on the lesson.": "پرسش ۱ از نسخهٔ اولیه بازیابی شده است. پرسش‌های ۲ تا ۱۲ و بازخوردها در نسخهٔ ارسالی بر اساس درس افزوده شده‌اند.", "Quiz questions answered": "پرسش‌های پاسخ داده‌شده", "Go to question": "برو به سوال", "Next question": "پرسش بعد", "Submit and grade": "ارسال پاسخ‌ها و نمره‌دهی", "Reset quiz": "بازنشانی آزمون", "Score": "امتیاز", "Question": "پرسش و پاسخ", "Correct.": "درست.", "Incorrect.": "نادرست.", "Copy progress record": "کپی گزارش پیشرفت", "Export progress": "دریافت گزارش پیشرفت", "Reset learning progress": "بازنشانی پیشرفت یادگیری", "Clear checklist selections, examination scores, worksheet entries and reading progress?": "انتخاب‌های فهرست وارسی، نمره‌های آزمون، داده‌های کاربرگ و پیشرفت مطالعه پاک شوند؟", "Light": "نور", "Dark": "تاریکی تاریک", "Escape": "فرار", "Chapter 2 — Biological Foundations of Bioelectromagnetics": "فصل ۲ — مبانی زیستی زیست‌الکترومغناطیس", "Academic level": "سطح آموزشی", "Estimated study time": "زمان تقریبی مطالعه", "Prerequisites": "پیش‌نیازها", "Primary focus": "موضوع اصلی", "Foundational to advanced university": "دانشگاهی، از مقدماتی تا پیشرفته", "Electromagnetics, mathematics and basic physics": "الکترومغناطیس، ریاضیات و فیزیک پایه", "Cellular structure, function and biophysics": "ساختار، عملکرد و زیست‌فیزیک سلول", "Start reading": "آغاز مطالعه", "Laboratories": "آزمایشگاه‌ها", "Examination": "آزمون", "Continue reading": "ادامهٔ مطالعه", "Show solution": "نمایش حل", "Zero": "صفر", "Source": "منبع", "Radius": "شعاع", "Diffusion": "انتشار", "Cell diameter": "قطر سلول", "Cell": "سلول", "Cytoplasm": "سیتوپلاسم", "Smooth ER": "شبکهٔ آندوپلاسمی صاف", "Peroxisome": "پراکسی‌زوم", "Actin filaments": "رشته‌های اکتین", "Microtubules": "ریز‌لوله‌ها", "Endoplasmic reticulum (ER)": "شبکهٔ آندوپلاسمی (ER)", "Confocal fluorescence of HeLa cells. Red marks actin and green marks tubulin.": "میکروگراف فلورسانس هم‌کانون سلول‌های HeLa. اکتین به رنگ قرمز و توبولین به رنگ سبز دیده می‌شود.", "Human erythrocytes with biconcave profiles. Scanning electron microscopy.": "گلبول‌های قرمز انسان با شکل مقعر از دو سو. تصویر میکروسکوپ الکترونی روبشی.", "Fluorescence micrograph of a human cell. Nucleus red, tubulin green, and a cytoplasmic protein blue.": "میکروگراف فلورسانس یک سلول انسان. هسته به رنگ قرمز، توبولین به رنگ سبز و یک پروتئین سیتوپلاسمی به رنگ آبی.", "Nucleus volume": "حجم هسته", "Cell volume": "حجم سلول", "Lesson 2.1": "درس ۲٫۱", "Enlarge illustration": "بزرگ‌نمایی شکل"};
const extendedPersian = document.documentElement.lang === "fa";
const normalizeExtended = text => String(text ?? "").trim().replace(/\s+/g, " ");

function extendedLabel(text) {
  if (!extendedPersian) return text;
  const source = normalizeExtended(text);
  if (!source) return text;
  let translation = extendedFa[source];
  if (!translation) {
    const numbered = source.match(/^(\d+\.) (.+)$/);
    const answered = source.match(/^(\d+)\s*\/\s*(\d+) answered$/);
    const completed = source.match(/^(\d+) of (\d+) learning tasks completed$/);
    const score = source.match(/^(?:Score|Your result|Result)\s*[:—]\s*(.+)$/);
    const feedback = source.match(/^(Correct|Incorrect|Correct answer)(?:[. :]|\s+—\s+)\s*(.+)$/);
    if (numbered && extendedFa[numbered[2]]) translation = numbered[1] + " " + extendedFa[numbered[2]];
    if (answered) translation = answered[1] + "/" + answered[2] + " پاسخ داده شده";
    if (completed) translation = completed[1] + " مورد از " + completed[2] + " فعالیت مطالعه انجام شد";
    if (score) translation = "نتیجهٔ ارزشیابی: " + score[1];
    if (feedback) translation = extendedFa[feedback[1]] + " — " + (extendedFa[feedback[2]] || feedback[2]);
  }
  return translation ? text.replace(text.trim(), translation) : text;
}

function labelChart(chart, fallback) {
  if (chart.hasAttribute("aria-label")) {
    chart.setAttribute("aria-label", extendedLabel(chart.getAttribute("aria-label")));
    return;
  }
  const text = [...chart.querySelectorAll("text,title")].map(node => extendedLabel(node.textContent)).join(" · ");
  if (text || fallback) {
    chart.setAttribute("role", "img");
    chart.setAttribute("aria-label", text || fallback);
  }
}

function labelControl(input, widget) {
  const preceding = input.previousElementSibling;
  const labelElement = input.labels?.[0];
  const name = labelElement?.querySelector("span")?.firstChild?.textContent
    || labelElement?.textContent
    || preceding?.querySelector(".label, .ui-label")?.textContent
    || preceding?.firstElementChild?.textContent
    || preceding?.textContent
    || input.closest(".control, .slider, .ui-row, .row, .ui-box")?.querySelector("label, .ui-text, b, strong, small")?.textContent
    || input.parentElement.previousElementSibling?.textContent;
  const fallback = widget.querySelector("[role=heading],h3,h4,.title,.ui-title")?.textContent || widget.id;
  const existing = normalizeExtended(input.getAttribute("aria-label"));
  const label = existing && existing !== "Adjust parameter" && existing !== "Select field"
    ? existing : normalizeExtended(name) || normalizeExtended(fallback) || existing;
  if (label) input.setAttribute("aria-label", extendedLabel(label));
}

function refreshExtendedWidget(widget) {
  for (const title of widget.querySelectorAll(".ui-title, .title")) {
    if (title.closest("p,li,button,label")) continue;
    if (!title.matches("h1,h2,h3,h4")) {
      title.setAttribute("role", "heading");
      title.setAttribute("aria-level", "3");
    }
  }
  for (const chart of widget.querySelectorAll("svg")) {
    const fallback = widget.querySelector("h3,.title,.ui-title")?.textContent || widget.id;
    labelChart(chart, extendedLabel(fallback));
  }
  for (const control of widget.querySelectorAll("input[type=range], select")) labelControl(control, widget);
  if (!extendedPersian) return;
  for (const option of widget.querySelectorAll("option:not([value])")) option.value = option.value;
  const texts = document.createTreeWalker(widget, NodeFilter.SHOW_TEXT, {
    acceptNode: node => node.parentElement.closest("script,style,math,pre,code")
      ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT,
  });
  for (let node = texts.nextNode(); node; node = texts.nextNode()) {
    const translation = extendedLabel(node.nodeValue);
    if (node.nodeValue !== translation) node.nodeValue = translation;
  }
  for (const item of widget.querySelectorAll("[title]")) item.title = extendedLabel(item.title);
}

function watchExtendedWidget(widget) {
  const options = {childList: true, subtree: true, characterData: true};
  const observer = new MutationObserver(() => {
    observer.disconnect();
    refreshExtendedWidget(widget);
    observer.observe(widget, options);
  });
  refreshExtendedWidget(widget);
  observer.observe(widget, options);
}
for (const widget of extendedRoot.querySelectorAll("[data-authored-widget]")) watchExtendedWidget(widget);
for (const chart of extendedRoot.querySelectorAll("svg")) {
  if (!chart.closest("[data-authored-widget]")) {
    labelChart(chart, extendedLabel(chart.closest("figure")?.querySelector("figcaption")?.textContent || ""));
    refreshExtendedWidget(chart);
  }
}
for (const play of extendedRoot.querySelectorAll(".play")) {
  if (!extendedPersian) continue;
  const refresh = () => {
    const translated = extendedLabel(play.textContent);
    if (translated !== play.textContent) play.textContent = translated;
  };
  refresh();
  const observer = new MutationObserver(refresh);
  observer.observe(play, {childList: true, characterData: true});
}

for (const element of extendedRoot.querySelectorAll("[data-math]")) {
  window.katex.render(element.dataset.tex, element, {
    displayMode: element.dataset.math === "block", strict: "ignore", throwOnError: true,
  });
}
extendedRoot.dataset.mathReady = "true";

function revealExtendedEquation() {
  const anchor = location.hash.slice(1);
  const chapter = extendedRoot.dataset.chapter || "1";
  if (!anchor.startsWith(`eq-${chapter}-${extendedRoot.dataset.lesson}-`)) return;
  const equation = document.getElementById(anchor);
  if (!equation) return;
  let opened = false;
  for (let parent = equation.parentElement; parent && parent !== extendedRoot; parent = parent.parentElement) {
    if (parent.matches("details:not([open])")) {
      parent.open = true;
      opened = true;
    }
  }
  if (opened) equation.scrollIntoView({block: "start"});
}
revealExtendedEquation();
window.addEventListener("hashchange", revealExtendedEquation);

const extendedDialog = extendedRoot.querySelector(".extended-copy");
const extendedTextarea = extendedDialog.querySelector("textarea");
const extendedStatus = extendedDialog.querySelector(".status");

async function copyExtendedText(text, button) {
  try {
    await navigator.clipboard.writeText(text);
    const original = button.textContent;
    button.textContent = extendedLabel("Copied");
    setTimeout(() => { button.textContent = original; }, 1200);
  } catch {
    extendedTextarea.value = text;
    if (!extendedDialog.open) extendedDialog.showModal();
    extendedTextarea.select();
  }
}

extendedDialog.querySelector(".copy").addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(extendedTextarea.value);
    extendedStatus.textContent = extendedLabel("Copied");
  } catch {
    extendedTextarea.select();
    if (document.execCommand("copy")) extendedStatus.textContent = extendedLabel("Copied");
  }
});
extendedDialog.addEventListener("close", () => { extendedStatus.textContent = ""; });

extendedRoot.addEventListener("click", (event) => {
  const button = event.target.closest("[data-copy-code]");
  if (button) copyExtendedText(button.closest(".codewrap").querySelector("pre code").textContent, button);
  const offline = event.target.closest("#download-lesson");
  if (offline) {
    const link = document.createElement("a");
    link.href = offline.dataset.originalUrl;
    link.download = offline.dataset.filename;
    offline.after(link);
    link.click();
    link.remove();
  }
});

function cellLabel(text) {
  const translated = extendedLabel(text);
  if (!extendedPersian || translated !== text) return translated;
  const source = normalizeExtended(text);
  const position = source.match(/^Question (\d+) of (\d+) · (\d+) answered$/);
  if (position) {
    return `پرسش ${position[1]} از ${position[2]} · ${position[3]} پاسخ داده شده`;
  }
  const score = source.match(/^Score (\d+) \/ (\d+) · Question (\d+) of (\d+)$/);
  if (score) {
    return `نمره ${score[1]} از ${score[2]} · پرسش ${score[3]} از ${score[4]}`;
  }
  const question = source.match(/^Go to question (\d+)(?: \((answered|unanswered)\))?$/);
  if (question) {
    const status = {answered: " (پاسخ داده شده)", unanswered: " (بی‌پاسخ)"};
    return `رفتن به پرسش ${question[1]}${status[question[2]] || ""}`;
  }
  const milestones = source.match(/^(\d+) of (\d+) learning milestones completed$/);
  if (milestones) {
    return `${milestones[1]} مورد از ${milestones[2]} هدف یادگیری انجام شده است`;
  }
  return text;
}

function trackCellReading() {
  const headings = [...extendedRoot.querySelectorAll("[data-section][id]")];
  const resume = extendedRoot.querySelector("#resume");
  let pending = false;
  let saveTimer;

  function showResume() {
    const section = headings.find(heading => heading.id === state.lastHeading);
    resume.hidden = !section;
    if (section) resume.href = "#" + section.id;
  }

  function update() {
    pending = false;
    if (scrollY <= 100) return;
    const distance = document.documentElement.scrollHeight - innerHeight;
    if (distance > 0) state.read = Math.max(state.read, Math.min(100, Math.round(100 * scrollY / distance)));
    const current = headings.findLast(heading => heading.getBoundingClientRect().top <= 104);
    if (current) state.lastHeading = current.id;
    showResume();
    clearTimeout(saveTimer);
    saveTimer = setTimeout(save, 180);
  }

  addEventListener("scroll", () => {
    if (pending) return;
    pending = true;
    requestAnimationFrame(update);
  }, {passive: true});
  addEventListener("pagehide", save);
  showResume();
  if (!persisted) {
    $("#storage-status").textContent = cellLabel("Browser storage is unavailable. Export progress to keep a copy.");
  }
}

"use strict";

const $ = (selector, root = extendedRoot) => root.querySelector(selector);
const $$ = (selector, root = extendedRoot) => [...root.querySelectorAll(selector)];
const esc = value => String(value).replace(/[&<>"']/g, char => ({
  "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
})[char]);
const fmt = (n, digits = 2) => Number(n).toLocaleString("en-US", {
  minimumFractionDigits: digits, maximumFractionDigits: digits
});
const color = {green:"#07816d", blue:"#4d83d0", violet:"#be68a5", orange:"#e18c46", grey:"#86908c"};
const stateKey = "bioem-lesson-2-1-edition-v1";
const defaults = () => ({checks:{}, answers:{}, graded:false, worksheet:{}, read:0, lastHeading:null});
let persisted = true;
let state = defaults();
try { state = {...state, ...JSON.parse(localStorage.getItem(stateKey) || "{}")}; }
catch { persisted = false; }

function save() {
  if (!persisted) return;
  try { localStorage.setItem(stateKey, JSON.stringify(state)); }
  catch {
    persisted = false;
    $("#storage-status").textContent = "Browser storage is unavailable. Export progress to keep a copy.";
  }
}
function download(name, data, mime = "text/plain;charset=utf-8") {
  const blob = data instanceof Blob ? data : new Blob([data], {type:mime});
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url; a.download = name;
  document.body.append(a);
  a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
async function copyText(value, button) {
  const original = button.textContent;
  try {
    if (navigator.clipboard?.writeText) await navigator.clipboard.writeText(value);
    else throw new Error("Clipboard unavailable");
  } catch {
    const field = document.createElement("textarea");
    field.value = value;
    field.style.position = "fixed";
    field.style.left = "-9999px";
    (button.closest("dialog") || document.body).append(field);
    field.select();
    const ok = document.execCommand("copy");
    field.remove();
    if (!ok) {
      download("lesson-selection.txt", value);
      button.textContent = "Downloaded";
      setTimeout(() => button.textContent = original, 1800);
      return;
    }
  }
  if (button instanceof HTMLButtonElement) button.focus();
  button.textContent = "Copied";
  setTimeout(() => button.textContent = original, 1300);
}
function button(label, fn, parent, cls = "") {
  const el = document.createElement("button");
  el.type = "button"; el.textContent = cellLabel(label);
  if (cls) el.className = cls;
  el.addEventListener("click", fn);
  parent.append(el);
  return el;
}
function toolbar(parent) {
  const el = document.createElement("div");
  el.className = "tools";
  parent.append(el);
  return el;
}
const dialog = $("#expanded");
let moved = null;
let returnFocus = null;
function showExpanded(element, label, trigger) {
  returnFocus = trigger;
  dialog.setAttribute("aria-label", cellLabel(label));
  const body = $("#expanded-body");
  if (element.classList.contains("lab")) {
    const anchor = document.createComment("expanded lab position");
    element.before(anchor);
    moved = {anchor, element};
    body.append(element);
  } else body.append(element);
  dialog.showModal();
  $("#expand-close").focus();
}
$("#expand-close").addEventListener("click", () => dialog.close());
dialog.addEventListener("click", event => { if (event.target === dialog) dialog.close(); });
dialog.addEventListener("close", () => {
  if (moved) { moved.anchor.replaceWith(moved.element); moved = null; }
  $("#expanded-body").replaceChildren();
  returnFocus?.focus();
});
function lab(id, label) {
  const element = $("#lab-" + id);
  const main = document.createElement("div");
  main.className = "lab-content";
  element.append(main);
  const actions = toolbar(element);
  button("Expand view", event => {
    if (dialog.open) dialog.close();
    else showExpanded(element, label, event.currentTarget);
  }, actions);
  return {element, main, actions};
}
function sliders(parent, config, update) {
  const panel = document.createElement("div");
  panel.className = "controls";
  parent.append(panel);
  const values = {};
  const inputs = {};
  const updateOne = (setting, input, display) => {
    const value = Number(input.value);
    values[setting.id] = value;
    display.value = setting.format ? setting.format(value) : value + (setting.unit ? " " + setting.unit : "");
  };
  for (const setting of config) {
    const row = document.createElement("div");
    row.className = "control";
    const id = parent.closest(".lab").id + "-" + setting.id;
    row.innerHTML = '<label></label><input type="range"><div class="ticks" aria-hidden="true"></div>';
    const label = $("label", row);
    label.setAttribute("for", id);
    label.append(document.createTextNode(cellLabel(setting.label)));
    const display = document.createElement("output");
    display.htmlFor = id;
    label.append(display);
    const input = $("input", row);
    Object.assign(input,{id, min:setting.min, max:setting.max, step:setting.step, value:setting.value});
    input.setAttribute("aria-label", cellLabel(setting.label));
    input.addEventListener("input", () => { updateOne(setting, input, display); update(values); });
    inputs[setting.id] = {input, display, setting};
    $(".ticks", row).innerHTML = (setting.ticks || []).map(label => "<span>"+esc(label)+"</span>").join("");
    panel.append(row);
    updateOne(setting, input, display);
  }
  return {
    values,
    set(next = Object.fromEntries(config.map(setting => [setting.id, setting.value]))) {
      for (const [id, value] of Object.entries(next)) {
        const {input, display, setting} = inputs[id];
        input.value = value;
        updateOne(setting, input, display);
      }
      update(values);
    }
  };
}
function metrics(parent, entries) {
  const el = document.createElement("div");
  el.className = "metrics";
  el.innerHTML = entries.map(([id,label]) => '<div class="metric"><span>'+esc(label)+'</span><strong data-metric="'+id+'">—</strong></div>').join("");
  parent.append(el);
  return Object.fromEntries(entries.map(([id]) => [id, $('[data-metric="'+id+'"]',el)]));
}
function note(parent,text) {
  const el = document.createElement("p");
  el.className = "note";
  el.textContent = text;
  parent.append(el);
}
function canvas(parent, label, width=680, height=270) {
  const frame = document.createElement("div");
  frame.className = "canvas-frame";
  const c = document.createElement("canvas");
  c.width=width; c.height=height;
  c.setAttribute("role","img"); c.setAttribute("aria-label",cellLabel(label));
  frame.append(c); parent.append(frame);
  return c;
}
function svgPlot(parent,label) {
  const div = document.createElement("div");
  div.setAttribute("data-plot", cellLabel(label));
  parent.append(div);
  return div;
}
function plot(el,{series,x=[0,1],y=[0,1],xt=[],yt=[],log=false,xLabel="",yLabel="",point=null}) {
  const l=65,r=620,t=19,b=214;
  const display = val => Math.abs(val) < 1e-10 ? "0" : String(Number(val.toPrecision(3)));
  const xMapped = v => log ? Math.log10(v) : v;
  const xp = v => l+(r-l)*(xMapped(v)-xMapped(x[0]))/(xMapped(x[1])-xMapped(x[0]));
  const yp = v => b-(b-t)*(v-y[0])/(y[1]-y[0]);
  const xTicks = xt.length ? xt : Array.from({length:5},(_,i)=>x[0]+(x[1]-x[0])*i/4);
  const yTicks = yt.length ? yt : Array.from({length:5},(_,i)=>y[0]+(y[1]-y[0])*i/4);
  const xLines = xTicks.map(v => '<path class="grid" d="M'+xp(v)+' '+t+'V'+b+'"/><text x="'+xp(v)+'" y="235" text-anchor="middle">'+(log?'10^'+Math.round(Math.log10(v)):display(v))+'</text>').join("");
  const yLines = yTicks.map(v => '<path class="grid" d="M'+l+' '+yp(v)+'H'+r+'"/><text x="58" y="'+(yp(v)+4)+'" text-anchor="end">'+display(v)+'</text>').join("");
  let lines = series.map(s => {
    const points = s.data.filter(p=>Number.isFinite(p[0])&&Number.isFinite(p[1]));
    return '<polyline fill="none" stroke="'+s.color+'" stroke-width="2.6" '+(s.dash?'stroke-dasharray="6 4" ':'')+'points="'+points.map(([a,b])=>xp(a).toFixed(2)+','+yp(b).toFixed(2)).join(" ")+'"/>';
  }).join("");
  if(point) lines+='<circle cx="'+xp(point[0])+'" cy="'+yp(point[1])+'" r="4.5" fill="'+color.orange+'" stroke="#2a4035"/>';
  el.innerHTML = '<svg class="chart" viewBox="0 0 640 265" role="img" aria-label="'+esc(el.dataset.plot)+'">'+
    xLines+yLines+'<path class="axis" fill="none" d="M'+l+' '+t+'V'+b+'H'+r+'"/>'+lines+
    '<text x="342" y="258" text-anchor="middle">'+esc(cellLabel(xLabel))+'</text><text x="16" y="116" text-anchor="middle" transform="rotate(-90 16 116)">'+esc(cellLabel(yLabel))+'</text></svg>'+
    '<div class="legend">'+series.map(s=>'<span><i style="--color:'+s.color+'"></i>'+esc(cellLabel(s.name))+'</span>').join("")+'</div>';
}
const sample = (num, min, max, fn) => Array.from({length:num}, (_,i) => {
  const x = min+(max-min)*i/(num-1);
  return [x,fn(x)];
});
function exportSeries(actions, name, headers, rows) {
  button("Download CSV", () => download(name, headers.join(",")+"\n"+rows().map(row=>row.join(",")).join("\n")+"\n","text/csv;charset=utf-8"), actions);
}
function animationControls(parent, {update, reset, label="Play", speed=true}) {
  const tools = toolbar(parent);
  let frame=0, last=null, rate=1, active=false;
  const play = button(label, () => {
    if (active) stop();
    else {
      active=true; play.textContent="Pause"; play.setAttribute("aria-pressed","true");
      frame=requestAnimationFrame(tick);
    }
  },tools);
  function stop() {
    active=false; cancelAnimationFrame(frame); last=null;
    play.textContent=label; play.setAttribute("aria-pressed","false");
  }
  function tick(now) {
    const elapsed=Math.min((now-(last??now))/1000,.1)*rate;
    last=now;
    if (update(elapsed)===false) stop();
    else frame=requestAnimationFrame(tick);
  }
  button("Restart", () => {stop(); reset();},tools);
  if(speed) {
    const holder=document.createElement("label");
    holder.textContent="Speed ";
    const selector=document.createElement("select");
    selector.setAttribute("aria-label","Animation speed");
    selector.innerHTML='<option value=".5">0.5×</option><option value="1" selected>1×</option><option value="2">2×</option>';
    selector.addEventListener("change",()=>rate=Number(selector.value));
    holder.append(selector); tools.append(holder);
  }
  return {stop};
}

for (const imageButton of $$(".image-button")) {
  imageButton.addEventListener("click", () => {
    const large = document.createElement("div");
    const picture = $("img",imageButton).cloneNode();
    picture.loading = "eager";
    large.append(picture, $("figcaption",imageButton.closest("figure")).cloneNode(true));
    showExpanded(large,picture.alt,imageButton);
  });
}
for (const figureButton of $$("[data-expand-figure]")) {
  figureButton.addEventListener("click", () => {
    const figure = figureButton.closest("figure");
    showExpanded(figure.cloneNode(true), $("figcaption",figure).textContent, figureButton);
    $$("button",$("#expanded-body")).forEach(control=>control.remove());
  });
}
for (const eq of $$("[data-math=block]")) {
  eq.title=cellLabel("Double-click to copy LaTeX");
  eq.addEventListener("dblclick", () => copyExtendedText(eq.dataset.tex,$("#copy-status")));
}
const setting = (id,label,min,max,step,value,unit="",ticks=[],format=null) =>
  ({id,label,min,max,step,value,unit,ticks,format});

const models = {
  size(diameter,wavelength) { return Math.PI*1.33*diameter*1000/wavelength; },
  sphere(a) { return {area:4*Math.PI*a*a, volume:4*Math.PI*a*a*a/3, ratio:3/a}; },
  diffusion(D,L,t) { return {rms:Math.sqrt(6*D*t), time:L*L/(6*D)}; },
  schwan(a,E,f,theta) {
    const radius=a*1e-6, tau=radius*.01*(1/.5+1/(2*1.5));
    const corner=1/(2*Math.PI*tau);
    const pole=1.5*radius*E*1000/Math.hypot(1,f/corner);
    const cos=Math.cos(theta*Math.PI/180);
    return {tau,corner,pole,signed:Math.abs(cos)<1e-12 ? 0 : pole*cos};
  },
  gene(gm,gp,t) {
    const m=-Math.expm1(-gm*t);
    const p=Math.abs(gm-gp)<1e-7 ? 1-(1+gm*t)*Math.exp(-gm*t) :
      1-(gp*Math.exp(-gm*t)-gm*Math.exp(-gp*t))/(gp-gm);
    return [m,p];
  },
  phase(a,n,w,r=0) { const opd=2*Math.sqrt(Math.max(0,a*a-r*r))*(n-1.33)*1000; return [2*Math.PI*opd/w,opd]; },
  rayleigh(w,na) { return .61*w/na; },
  rare(logN,se,logFpr) {
    const N=10**logN, fpr=10**(-logFpr), tp=se/100, fp=(N-1)*fpr;
    return {N,fpr,tp,fp,ppv:100*tp/(tp+fp)};
  }
};
window.lessonCalculations=models;

{
  const {main,actions}=lab("size","Electromagnetic size explorer");
  let outputs;
  const controls=sliders(main,[
    setting("d","Object diameter",-3,2,.05,1,"",["1 nm","10 nm","100 nm","1 µm","10 µm","100 µm"],x=>10**x<1?fmt(10**(x+3),1)+" nm":fmt(10**x,1)+" µm"),
    setting("w","Vacuum wavelength",400,1600,1,633,"nm",["400","1000","1600 nm"])
  ],({d,w})=>{
    const x=models.size(10**d,w);
    outputs.x.textContent=fmt(x,x<1?4:2);
    outputs.regime.textContent=x<.1?"Small-particle regime":x<10?"Intermediate regime":"Large-particle regime";
  });
  outputs=metrics(main,[["x","Size parameter x"],["regime","Approximate regime"]]);
  const presets=toolbar(main);
  for(const [label,diam] of [["DNA",.002],["Ribosome",.025],["Mitochondrion",1],["Red blood cell",7.5],["Human cell",20]]) {
    button(label,()=>controls.set({d:Math.log10(diam)}),presets);
  }
  note(main,"Assumed surrounding refractive index: 1.33. Regime boundaries are approximate; refractive-index contrast also matters.");
  button("Reset",()=>controls.set(),actions); controls.set();
}
{
  const {main,actions}=lab("gene","Gene expression dynamics");
  let outputs,chart,rows;
  note(main,"Apply a step increase in transcription at time zero.");
  const controls=sliders(main,[
    setting("gm","RNA degradation rate",.02,.6,.01,.2,"",[],v=>fmt(v,2)+" min⁻¹"),
    setting("gp","Protein degradation rate",.02,.6,.01,.07,"",[],v=>fmt(v,2)+" min⁻¹"),
  ],({gm,gp})=>{
    outputs.rna.textContent=fmt(Math.LN2/gm,1)+" min";
    outputs.protein.textContent=fmt(Math.LN2/gp,1)+" min";
    rows=sample(161,0,Math.max(60,5/Math.min(gm,gp)),t=>models.gene(gm,gp,t)).map(([t,[m,p]])=>[t,m,p]);
    plot(chart,{series:[{name:"RNA / steady state",color:color.green,data:rows.map(([t,m])=>[t,m])},{name:"Protein / steady state",color:color.violet,data:rows.map(([t,m,p])=>[t,p])}],x:[0,rows.at(-1)[0]],xLabel:"Time after step (min)",yLabel:"Fraction of steady state"});
  });
  outputs=metrics(main,[["rna","RNA half-life"],["protein","Protein half-life"]]);
  chart=svgPlot(main,"Step response of RNA and protein");
  button("Reset parameters",()=>controls.set(),actions);
  exportSeries(actions,"gene-expression.csv",["time_min","rna_fraction","protein_fraction"],()=>rows);
  controls.set();
}
{
  const {main,actions}=lab("geometry","Cell geometry and scaling");
  let outputs, bars;
  const controls=sliders(main,[setting("r","Cell radius",1,50,1,10,"µm",["1","25","50 µm"])],({r})=>{
    const {area,volume,ratio}=models.sphere(r);
    const relative=[(r/10)**2,(r/10)**3];
    outputs.a.textContent=fmt(area,1)+" µm²";
    outputs.v.textContent=fmt(volume,1)+" µm³";
    outputs.av.textContent=fmt(ratio,3)+" µm⁻¹";
    outputs.rel.textContent=fmt(relative[1],2)+"×";
    bars.forEach((bar,i)=>{
      $(".relative",bar).textContent=fmt(relative[i],2)+"×";
      $("i",bar).style.width=100*relative[i]/Math.max(1,...relative)+"%";
    });
  });
  outputs=metrics(main,[["a","Surface area"],["v","Volume"],["av","Surface-to-volume ratio"],["rel","Relative volume (10 µm reference)"]]);
  bars=["Surface area / reference","Volume / reference"].map((n,i)=>{
    const el=document.createElement("div");
    el.innerHTML=esc(n)+' · <span class="relative"></span><div class="swatch-bar"><i style="background:'+(i?color.violet:color.green)+'"></i></div>';
    main.append(el);return el;
  });
  note(main,"Both bars are normalized to the larger displayed value or unity.");
  button("Reset",()=>controls.set(),actions); controls.set();
}
function randomSource(seed) {
  let s=seed>>>0;
  return () => {s=(Math.imul(s,1664525)+1013904223)>>>0;return (s+.5)/4294967296;};
}
function gauss(rng) { return Math.sqrt(-2*Math.log(rng()))*Math.cos(2*Math.PI*rng()); }
{
  const {main,actions}=lab("diffusion","Molecular diffusion");
  let outputs,c;
  const rng=randomSource(642);
  const points=Array.from({length:220},()=>[gauss(rng),gauss(rng)]);
  const controls=sliders(main,[
    setting("d","Diffusion coefficient",.1,100,.1,10,"µm²/s",[],v=>Number(v.toFixed(1))+" µm²/s"),
    setting("l","Target distance",1,50,1,10,"µm"),
    setting("t","Elapsed time",0,10,.05,.5,"",[],v=>fmt(v,2)+" s")
  ],({d,l,t})=>{
    const result=models.diffusion(d,l,t);
    outputs.rms.textContent=fmt(result.rms,2)+" µm"; outputs.time.textContent=fmt(result.time,3)+" s";
    const ctx=c.getContext("2d"), x=c.width/2,y=c.height/2;
    const spread=Math.sqrt(2*d*t), scale=(y-18)/Math.max(l,3.8*spread,1);
    ctx.clearRect(0,0,c.width,c.height);ctx.strokeStyle=color.orange;ctx.lineWidth=2;
    ctx.beginPath();ctx.arc(x,y,l*scale,0,2*Math.PI);ctx.stroke();
    ctx.fillStyle=color.blue;
    ctx.beginPath();
    for(const [px,py] of points){ const u=x+px*spread*scale,v=y+py*spread*scale;ctx.moveTo(u+2,v);ctx.arc(u,v,2,0,2*Math.PI); }
    ctx.fill();
    c.setAttribute("aria-label","Projected diffusion distribution. Target distance "+l+" µm and RMS "+fmt(result.rms,2)+" µm.");
  });
  outputs=metrics(main,[["rms","3D RMS displacement"],["time","Characteristic diffusion time"]]);
  c=canvas(main,"Deterministic projected diffusion distribution");
  note(main,"Blue dots represent a deterministic sampling of a projected diffusion distribution, not individually simulated molecular trajectories. The orange circle marks the target distance.");
  for(const [label,d] of [["Slow diffusion",1],["Moderate",10],["Fast diffusion",50]])button(label,()=>controls.set({d}),actions);
  button("Reset",()=>controls.set(),actions); controls.set();
}
{
  const {main,actions}=lab("schwan","Electromagnetic polarization");
  let outputs,chart,schematic,rows;
  const controls=sliders(main,[
    setting("a","Cell radius",1,50,1,10,"µm"),
    setting("e","Applied field amplitude",0,5000,10,1000,"V/m"),
    setting("f","Frequency",2,7,.01,5,"",["100 Hz","10 kHz","1 MHz","10 MHz"],v=>freq(10**v)),
    setting("theta","Membrane polar angle",0,180,1,0,"°",["0°","90°","180°"])
  ],({a,e,f,theta})=>{
    const frequency=10**f, result=models.schwan(a,e,frequency,theta);
    outputs.signed.textContent=fmt(result.signed,2)+" mV";
    outputs.pole.textContent=fmt(result.pole,2)+" mV";
    outputs.tau.textContent=fmt(result.tau*1e6,3)+" µs";
    outputs.corner.textContent=freq(result.corner);
    rows=sample(151,2,7,q=>1/Math.hypot(1,10**q/result.corner)).map(([q,v])=>[10**q,v]);
    plot(chart,{series:[{name:"Normalized induced pole voltage",color:color.green,data:rows}],x:[100,1e7],xt:[100,1e3,1e4,1e5,1e6,1e7],log:true,xLabel:"Frequency (Hz)",yLabel:"Normalized voltage",point:[frequency,1/Math.hypot(1,frequency/result.corner)]});
    const angle=theta*Math.PI/180;
    schematic.innerHTML='<svg class="chart" viewBox="0 0 640 174" role="img" aria-label="Signed voltage around the cell membrane and selected polar angle"><text x="44" y="29">Applied field E₀</text><path d="M56 77H141l-12-8m12 8l-12 8" stroke="'+color.green+'" stroke-width="3" fill="none"/><circle cx="320" cy="82" r="52" fill="var(--soft)" stroke="var(--line)"/>'+
      Array.from({length:32},(_,i)=>{const a=i*Math.PI/16, cs=Math.cos(a);return '<circle cx="'+(320+52*cs)+'" cy="'+(82-52*Math.sin(a))+'" r="'+(2+4*Math.abs(cs))+'" fill="'+(cs<0?color.blue:color.orange)+'"/>';}).join("")+
      '<line x1="320" y1="82" x2="'+(320+52*Math.cos(angle))+'" y2="'+(82-52*Math.sin(angle))+'" stroke="currentColor"/><text x="387" y="88">+ pole</text><text x="210" y="88">− pole</text><text x="320" y="165" text-anchor="middle">Selected angle '+theta+'°</text></svg>';
  });
  outputs=metrics(main,[["signed","Signed induced voltage at selected angle"],["pole","Maximum pole amplitude"],["tau","Charging time constant"],["corner","Corner frequency"]]);
  schematic=document.createElement("div"); main.append(schematic);
  note(main,"Single isolated spherical cell in a sinusoidal electric field. Schematic of the signed induced membrane voltage along the surface, not a calculated spatial field map.");
  chart=svgPlot(main,"Normalized membrane charging response");
  note(main,"Model parameters: cₘ = 0.01 F/m², σᵢ = 0.5 S/m, σₑ = 1.5 S/m. Educational linear model, not biological exposure dosimetry or a safety assessment.");
  button("Reset simulation",()=>controls.set(),actions);
  exportSeries(actions,"membrane-response.csv",["frequency_Hz","normalized_pole_voltage"],()=>rows);
  controls.set();
}
function freq(f) {return f>=1e6?Number((f/1e6).toFixed(2))+" MHz":f>=1000?Number((f/1000).toFixed(1))+" kHz":fmt(f,0)+" Hz";}
{
  const {main,actions}=lab("resolution","Microscopy resolution");
  let outputs,chart,rows;
  const controls=sliders(main,[
    setting("w","Wavelength",400,1000,1,550,"nm"),
    setting("na","Numerical aperture",.1,1.49,.01,1,"",[],v=>fmt(v,2)),
    setting("d","Separation between emitters",0,1400,1,400,"nm"),
  ],({w,na,d})=>{
    const criterion=models.rayleigh(w,na),sigma=.51*w/na/2.35482,range=Math.max(700,d*.6+3*sigma);
    outputs.delta.textContent=fmt(criterion,0)+" nm";
    outputs.test.textContent=d>=criterion?"Separation meets criterion":"Below Rayleigh criterion";
    rows=sample(201,-range,range,x=>[Math.exp(-.5*((x+d/2)/sigma)**2),Math.exp(-.5*((x-d/2)/sigma)**2)]).map(([x,[a,b]])=>[x,a,b,a+b]);
    plot(chart,{series:[{name:"Emitter A",color:color.blue,data:rows.map(r=>[r[0],r[1]])},{name:"Emitter B",color:color.violet,data:rows.map(r=>[r[0],r[2]])},{name:"Sum",color:color.green,data:rows.map(r=>[r[0],r[3]])}],x:[-range,range],y:[0,2],xLabel:"Lateral position (nm)",yLabel:"Relative intensity"});
  });
  outputs=metrics(main,[["delta","Rayleigh resolution"],["test","Rayleigh criterion"]]);
  chart=svgPlot(main,"Illustrative emitter spot profiles");
  note(main,"The displayed spot profiles use Gaussian approximations for illustration. The numerical criterion uses the Airy-pattern Rayleigh formula for an ideal circular aperture and incoherent imaging.");
  button("Reset",()=>controls.set(),actions);
  exportSeries(actions,"microscopy-resolution.csv",["position_nm","emitter_a","emitter_b","sum"],()=>rows);
  controls.set();
}
{
  const {main,actions}=lab("phase","Quantitative phase imaging");
  let outputs,chart,c,rows;
  const controls=sliders(main,[
    setting("a","Spherical cell radius",1,30,1,10,"µm"),
    setting("n","Cell refractive index",1.3,1.5,.001,1.37,"",[],v=>fmt(v,3)),
    setting("w","Wavelength",400,1000,1,633,"nm")
  ],({a,n,w})=>{
    const [phi,opd]=models.phase(a,n,w);
    outputs.phi.textContent=fmt(phi,3)+" rad"; outputs.opd.textContent=fmt(opd,1)+" nm";
    rows=sample(161,-a,a,r=>models.phase(a,n,w,r)[0]);
    const lim=Math.max(Math.abs(phi),.001);
    plot(chart,{series:[{name:"Central phase profile",color:color.green,data:rows}],x:[-a,a],y:phi>=0?[0,lim]:[-lim,0],xLabel:"Lateral position (µm)",yLabel:"Projected phase (rad)"});
    const ctx=c.getContext("2d"), pixels=ctx.createImageData(c.width,c.height), center=c.width/2;
    for(let i=0;i<c.width*c.height;i++){
      const radius=Math.hypot(i%c.width-center,Math.floor(i/c.width)-center)/(.43*c.width);
      const mix=Math.abs(phi)<1e-12?0:Math.sqrt(Math.max(0,1-radius*radius));
      pixels.data.set([15+(phi>=0?58:177)*mix,38+124*mix,50+90*mix,255],i*4);
    }
    ctx.putImageData(pixels,0,0);
    ctx.fillStyle="#fff";ctx.font="16px system-ui";ctx.fillText("Phase map",12,24);
    ctx.fillText("Diameter "+2*a+" µm",10,c.height-10);
  });
  outputs=metrics(main,[["phi","Central phase shift"],["opd","Central optical path difference"]]);
  const split=document.createElement("div");split.className="visual-split";main.append(split);
  c=canvas(split,"Analytical phase map of a homogeneous sphere",340,340);
  chart=svgPlot(split,"Quantitative phase central cross-section");
  note(main,"Illustrative phase map and analytically calculated central cross-section for a homogeneous sphere. Surrounding refractive index: 1.33. Map color is normalized to the selected central phase.");
  button("Reset",()=>controls.set(),actions);
  exportSeries(actions,"phase-profile.csv",["position_um","phase_rad"],()=>rows);
  controls.set();
}


{
  const {main,actions}=lab("brownian","Brownian dynamics");
  let graph,modelChart,frames,c,output,elapsed=0,simulation;
  const controls=sliders(main,[
    setting("d","Diffusion coefficient",1,50,1,10,"µm²/s"),
    setting("n","Number of particles",100,5000,100,5000),
  ],()=>{animation.stop(); run();});
  const theoretical=svgPlot(main,"Expected theoretical result");
  plot(theoretical,{series:[1,10,50].map((d,i)=>({name:"D = "+d+" µm²/s",color:[color.blue,color.green,color.violet][i],data:[[0,0],[1,6*d]]})),x:[0,1],y:[0,340],xt:[0,.25,.5,.75,1],yt:[0,85,170,255,340],xLabel:"Time (s)",yLabel:"Theoretical MSD (µm²)"});
  note(main,"The chart displays the analytical expectations rather than fabricated simulation results.");
  output=metrics(main,[["t","Elapsed simulation time"],["msd","Simulated MSD"],["theory","Expected 6Dt"]]);
  c=canvas(main,"Projected trajectory of one simulated particle",680,190);
  graph=svgPlot(main,"Simulated Brownian mean-square displacement and analytical prediction");
  note(main,"Pseudorandom 3D walk with independent Gaussian increments. The displayed trajectory is its x–y projection. Browser and Python random number generators produce different realizations.");
  function run() {
    const {d,n}=controls.values, dt=.001, steps=1000, std=Math.sqrt(2*d*dt);
    const rng=randomSource(42), xyz=new Float64Array(3*n);
    let spare=null;
    const normal=()=>{
      if(spare!==null){const value=spare;spare=null;return value;}
      const r=Math.sqrt(-2*Math.log(rng())), angle=2*Math.PI*rng();
      spare=r*Math.sin(angle);return r*Math.cos(angle);
    };
    frames=[[0,0,0,0,0]];
    for(let i=1;i<=steps;i++){
      let summed=0;
      for(let j=0;j<xyz.length;j++){
        xyz[j]+=std*normal();
        summed+=xyz[j]*xyz[j];
      }
      frames.push([i*dt,summed/n,xyz[0],xyz[1],xyz[2]]);
    }
    elapsed=0;
    simulation=frames;
    draw();
  }
  function draw() {
    const {d}=controls.values, i=Math.min(frames.length-1,Math.round(elapsed*1000));
    const [t,msd]=frames[i];
    output.t.textContent=fmt(t,3)+" s";
    output.msd.textContent=fmt(msd,2)+" µm²";
    output.theory.textContent=fmt(6*d*t,2)+" µm²";
    const ctx=c.getContext("2d"), x=c.width/2,y=c.height/2;
    const max=Math.max(1,...frames.map(row=>Math.max(Math.abs(row[2]),Math.abs(row[3]))));
    const scale=(y-16)/max;
    ctx.clearRect(0,0,c.width,c.height);ctx.strokeStyle=color.blue;
    ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(x,y);
    for(let j=0;j<=i;j++)ctx.lineTo(x+frames[j][2]*scale,y-frames[j][3]*scale);
    ctx.stroke();ctx.fillStyle=color.orange;ctx.beginPath();ctx.arc(x+frames[i][2]*scale,y-frames[i][3]*scale,4,0,Math.PI*2);ctx.fill();
    c.setAttribute("aria-label","Projection of a Brownian trajectory at "+fmt(t,3)+" seconds");
    modelChart=frames.slice(0,i+1).filter((row,j)=>j%5===0||j===i).map(row=>row.slice(0,2));
    plot(graph,{series:[{name:"Brownian simulation",color:color.green,data:modelChart},{name:"Theory 6Dt",color:color.orange,dash:true,data:[[0,0],[1,6*d]]}],y:[0,Math.max(1,6*d*1.12)],xLabel:"Time (s)",yLabel:"Mean-square displacement (µm²)"});
  }
  let since=0;
  const animation=animationControls(main,{
    update(delta){if(elapsed>=1){elapsed=0;} elapsed=Math.min(1,elapsed+delta/3);since+=delta;if(since>=.05||elapsed>=1){draw();since=0;}return elapsed<1;},
    reset(){elapsed=0;draw();}
  });
  button("Reset parameters",()=>controls.set(),actions);
  exportSeries(actions,"brownian-dynamics.csv",["time_s","msd_um2","x_particle1_um","y_particle1_um","z_particle1_um"],()=>simulation);
  run();
}
const complex = {
  add:([a,b],[c,d])=>[a+c,b+d],
  sub:([a,b],[c,d])=>[a-c,b-d],
  scale:([a,b],n)=>[a*n,b*n],
  mul:([a,b],[c,d])=>[a*c-b*d,a*d+b*c],
  div:([a,b],[c,d])=>[(a*c+b*d)/(c*c+d*d),(b*c-a*d)/(c*c+d*d)]
};
function dielectricFactor(a,d,si,se,f){
  const g=complex, e0=8.8541878128e-12,w=2*Math.PI*f;
  const ei=[60*e0,-si/w],ee=[80*e0,-se/w],es=[5.65*e0,-1e-7/w];
  const volume=(1-d/(1000*a))**3, base=g.add(ei,g.scale(es,2)), delta=g.scale(g.sub(ei,es),volume);
  const ec=g.mul(es,g.div(g.add(base,g.scale(delta,2)),g.sub(base,delta)));
  return g.div(g.sub(ec,ee),g.add(ec,g.scale(ee,2)));
}
models.dielectric=dielectricFactor;
{
  const {main,actions}=lab("dielectric","Single-shell dielectric spectroscopy");
  let outputs, chart, rows;
  const controls=sliders(main,[
    setting("a","Cell radius",1,30,1,10,"µm"),
    setting("d","Membrane thickness",2,20,.5,5,"nm"),
    setting("si","Cytoplasmic conductivity",.05,2,.01,.5,"",[],v=>fmt(v,2)+" S/m"),
    setting("se","Medium conductivity",.01,2,.01,1.5,"",[],v=>fmt(v,2)+" S/m"),
  ],({a,d,si,se})=>{
    rows=sample(1200,2,8,x=>dielectricFactor(a,d,si,se,10**x)).map(([x,[r,i]])=>[10**x,r,i]);
    const crossing=rows.findIndex((p,i)=>i>0 && (p[1]===0||p[1]*rows[i-1][1]<0));
    const series=[{name:"Real part of K",color:color.green,data:rows.map(r=>[r[0],r[1]])},{name:"Imaginary part of K",color:color.violet,data:rows.map(r=>[r[0],r[2]])}];
    const vals=rows.flatMap(([,r,i])=>[r,i,0]);
    const lo=Math.min(-.05,...vals),hi=Math.max(.05,...vals), pad=.08*(hi-lo);
    outputs.cross.textContent=crossing<0?"No sign change found":freq(rows[crossing][0]);
    plot(chart,{series,x:[100,1e8],xt:[100,1e3,1e4,1e5,1e6,1e7,1e8],y:[lo-pad,hi+pad],log:true,xLabel:"Frequency (Hz)",yLabel:"Clausius–Mossotti factor",point:crossing<0?null:[rows[crossing][0],rows[crossing][1]]});
  });
  outputs=metrics(main,[["cross","Sign change of real K within the modeled frequency range"]]);
  note(main,"Approximate first crossing on the logarithmic sampling grid.");
  chart=svgPlot(main,"Single-shell dielectric spectrum, real and imaginary parts");
  button("Low-conductivity medium",()=>controls.set({se:.01}),actions);
  button("Conductive medium",()=>controls.set({se:1.5}),actions);
  button("Reset",()=>controls.set(),actions);
  exportSeries(actions,"dielectric-spectrum.csv",["frequency_Hz","real_K","imaginary_K"],()=>rows);
  note(main,"Calculated from the coated-sphere expression. Permittivities and conductivities are treated as frequency independent within each material, so the results are an idealized model rather than experimentally fitted spectra.");
  controls.set();
}
{
  const {main,actions}=lab("worksheet","Experimental data worksheet");
  const frame=document.createElement("div");frame.className="table-wrap worksheet";
  frame.innerHTML='<table><thead><tr><th>Cell</th><th>Cell volume</th><th>Nucleus volume</th><th>N/V</th></tr></thead><tbody></tbody></table>';
  note(main,"Enter actual measured volumes in µm³. Blank entries are intentionally left for your experiment.");
  main.append(frame);
  const rows=Array.from({length:10},(_,i)=>{
    const row=document.createElement("tr"), n=i+1;
    row.innerHTML='<th scope="row">'+n+'</th><td><input type="number" step="any" min="0" aria-label="Cell '+n+' volume"></td><td><input type="number" step="any" min="0" aria-label="Cell '+n+' nuclear volume"></td><td><output>—</output></td>';
    $("tbody",frame).append(row);
    return {row, fields:$$("input",row), result:$("output",row)};
  });
  const outputs=metrics(main,[["count","Valid measurements"],["ratio","Mean nucleus-to-cell volume ratio"],["cell","Mean cell volume"],["nucleus","Mean nucleus volume"],["sd","Sample SD of N/V"]]);
  let csv;
  function refresh() {
    const valid=[];
    csv=rows.map(({fields:[a,b],result},i)=>{
      const x=a.valueAsNumber, y=b.valueAsNumber;
      const good=Number.isFinite(x)&&Number.isFinite(y)&&x>0&&y>0&&y<=x;
      a.setAttribute("aria-invalid",String(a.value!==""&&!(x>0)));
      b.setAttribute("aria-invalid",String(b.value!==""&&(!(y>0)||(x>0&&y>x))));
      if(good) valid.push([x,y,y/x]);
      result.value=good?fmt(y/x,4):"—";
      return [i+1,a.value,b.value,good?y/x:""];
    });
    const length=valid.length;
    const mean=i=>valid.reduce((s,row)=>s+row[i],0)/length;
    outputs.count.textContent=length+" / 10";
    outputs.ratio.textContent=length?fmt(mean(2),4):"—";
    outputs.cell.textContent=length?fmt(mean(0),2)+" µm³":"—";
    outputs.nucleus.textContent=length?fmt(mean(1),2)+" µm³":"—";
    outputs.sd.textContent=length>1?fmt(Math.sqrt(valid.reduce((s,row)=>s+(row[2]-mean(2))**2,0)/(length-1)),4):"—";
  }
  const headers=["cell","cell_volume_um3","nuclear_volume_um3","ratio"];
  button("Copy experimental data as CSV",e=>copyText(headers.join(",")+"\n"+csv.map(r=>r.join(",")).join("\n"),e.currentTarget),actions);
  exportSeries(actions,"cell-microscopy-worksheet.csv",headers,()=>csv);
  button("Reset worksheet",()=>{state.worksheet={}; rows.forEach(({fields})=>fields.forEach(f=>f.value=""));refresh();save();},actions);
  rows.forEach(({fields},i)=>fields.forEach((f,j)=>{
    f.value=state.worksheet[i+"-"+j]||"";
    f.addEventListener("input",()=>{state.worksheet[i+"-"+j]=f.value;refresh();save();});
  }));
  refresh();
}
{
  const {main,actions}=lab("rare","Rare-cell classification");
  let outputs,bar;
  note(main,"Hypothetical population containing one target cell. Not clinical performance data.");
  const controls=sliders(main,[
    setting("n","Target prevalence",3,9,.05,6,"",["10³","10⁶","10⁹"],v=>"1 in "+fmt(10**v,0)),
    setting("se","Sensitivity",0,100,.1,95,"%"),
    setting("sp","Specificity",2,10,.05,4,"",["99%","99.9999%","≈100%"],v=>Number((100*(1-10**(-v))).toFixed(8))+"%")
  ],({n,se,sp})=>{
    const {ppv,fp,tp}=models.rare(n,se,sp);
    outputs.ppv.textContent=fmt(ppv,3)+"%";
    outputs.fp.textContent=fp>=1?fmt(fp,0):fmt(fp,4);
    outputs.tp.textContent=fmt(tp,3);
    $("i",bar).style.width=ppv+"%";
    $("i+i",bar).style.width=(100-ppv)+"%";
    bar.setAttribute("aria-label",fmt(ppv,3)+" percent predicted positives are expected true positives");
  });
  outputs=metrics(main,[["ppv","Positive predictive value"],["fp","Expected false positives"],["tp","Expected true positives"]]);
  main.insertAdjacentHTML("beforeend",'<div class="swatch-bar" role="img"><i style="background:'+color.green+'"></i><i style="background:'+color.orange+'"></i></div><div class="legend"><span><i style="--color:'+color.green+'"></i>True positives</span><span><i style="--color:'+color.orange+'"></i>False positives</span></div>');
  bar=$(".swatch-bar",main);
  note(main,"Proportions among predicted positive events. Counts are expected values, not individual observed events.");
  button("Reset",()=>controls.set(),actions); controls.set();
}


{
  const {main,actions}=lab("atlas","Interactive 3D cell anatomy atlas");
  const anatomical = [
    ["Plasma membrane","#438c72","Separates the cell from its surroundings and regulates exchange.","Lipid interior and ionic surroundings form a capacitive interface."],
    ["Nucleus","#7d79c7","Contains most cellular DNA and provides an organized environment for transcription, genome maintenance and regulation.","Refractive-index heterogeneity, nuclear geometry and additional dielectric interfaces."],
    ["Nucleolus","#c05b91","Produces ribosomal RNA and participates in ribosome assembly.","Its composition and packing contribute to nuclear optical contrast."],
    ["Mitochondria","#ef9860","Double-membrane organelles associated with ATP production and other metabolic functions.","Internal membranes maintain an electrochemical gradient."],
    ["Endoplasmic reticulum","#559fde","A connected membrane network involved in protein processing, lipid synthesis and calcium storage.","Its extensive membrane surfaces introduce additional dielectric interfaces."],
    ["Golgi apparatus","#dc6a96","Modifies, sorts and routes proteins and lipids.","Stacked membrane geometry affects local material organization."],
    ["Lysosomes","#e7c04e","Acidic compartments involved in breakdown and recycling of cellular materials.","Ion regulation helps maintain an acidic lumen."],
    ["Ribosomes","#b69c45","Translate messenger RNA into proteins.","These nanometer-scale complexes are small relative to visible wavelengths."],
    ["Cytosol","#77bcba","The aqueous, crowded phase outside the membrane-bound organelles.","Ionic conduction and dissolved macromolecules affect dielectric and optical properties."],
    ["Cytoskeleton","#42a271","Filaments support shape, mechanics and intracellular transport.","Organization and stiffness influence mechanical deformation."]
  ];
  let selected=1, angleX=-18, angleY=27, zoom=1, panX=0,panY=0;
  let curr={opacity:28,zoom:1,panx:0,pany:0,rx:27,ry:-18};
  const tools=toolbar(main);
  const items=anatomical.map(([name],i)=>button(name,()=>{selected=i;update();},tools));
  const split=document.createElement("div");split.className="canvas-frame";main.append(split);
  const c=document.createElement("canvas");c.width=760;c.height=380;
  c.setAttribute("role","img");c.setAttribute("aria-label","Three-dimensional illustrative anatomy of an animal cell");split.append(c);
  const details=document.createElement("div");main.append(details);
  const view=sliders(main,[
    setting("rx","Rotate horizontally",-180,180,1,27,"°"),
    setting("ry","Rotate vertically",-90,90,1,-18,"°"),
    setting("zoom","Zoom",.55,1.8,.01,1,"×"),
    setting("panx","Pan horizontally",-180,180,1,0),
    setting("pany","Pan vertically",-130,130,1,0),
    setting("opacity","Membrane opacity",0,100,1,28,"%")
  ],value=>{curr=value;angleY=value.rx;angleX=value.ry;zoom=value.zoom;panX=value.panx;panY=value.pany;paint();});
  const visibility=document.createElement("label");
  const show=document.createElement("input");show.type="checkbox";
  visibility.append(show," Show selected structure only");actions.prepend(visibility);
  show.addEventListener("change",paint);
  button("Reset view",()=>{selected=1;show.checked=false;view.set();update();},actions);
  const objects=[];
  function ell(id,x,y,z,rx,ry,rz) {objects.push({id,p:[x,y,z],r:[rx,ry,rz]});}
  function path(id,verts,width) { objects.push({id,p:verts[Math.floor(verts.length/2)],verts,width}); }
  ell(1,-29,0,2,47,37,35); ell(2,-28,-8,24,17,14,12);
  for(const [x,y,z,w] of [[-89,27,17,31],[66,51,2,29],[71,-26,18,28],[12,-53,-31,26]]) {
    ell(3,x,y,z,w,12,10);
    path(3,Array.from({length:31},(_,i)=>[x-w*.8+i*w*1.6/30,y+7*Math.sin(i*.65),z+8]),2);
  }
  for(let k=0;k<6;k++)path(4,Array.from({length:28},(_,i)=>[-39+53*Math.cos(i/27*4+.4)+k*5,-29+31*Math.sin(i/27*4+.4)-k*5,12-3*k]),4);
  for(let k=0;k<5;k++)path(5,Array.from({length:18},(_,i)=>[34+i*3-k*3,5+k*6+13*Math.sin(i/17*Math.PI),37+k*2]),4);
  for(const p of [[-62,53,24],[53,-53,43],[85,5,-12],[4,56,40]])ell(6,...p,8,7,7);
  const rng=randomSource(218);
  for(let i=0;i<34;i++){
    const a=2*Math.PI*rng(),rr=48+48*rng();
    ell(7,rr*Math.cos(a),rr*.7*Math.sin(a),rng()*66-31,2,2,2);
  }
  for(let k=0;k<11;k++)path(9,[[26,12,-9],[55*Math.cos(k),43*Math.sin(k),33*Math.sin(k/2)],[110*Math.cos(k),70*Math.sin(k),44*Math.cos(k/2)]],1.6);
  function paint() {
    const context=c.getContext("2d");
    context.clearRect(0,0,c.width,c.height);
    const rad=Math.PI/180, ca=Math.cos(angleX*rad),sa=Math.sin(angleX*rad),cb=Math.cos(angleY*rad),sb=Math.sin(angleY*rad);
    const matrix=[[cb,0,sb],[sa*sb,ca,-sa*cb],[-ca*sb,sa,ca*cb]];
    const mul=(v,row)=>v.reduce((sum,k,i)=>sum+k*row[i],0);
    const scale=2.26*zoom;
    const project=p=>[c.width/2+panX+scale*mul(p,matrix[0]),c.height/2+panY+scale*mul(p,matrix[1]),mul(p,matrix[2])];
    function ellipse(item,fill,alpha,stroke="#395f54") {
      const [x,y]=project(item.p);
      const [xx,xy,yy]=[[0,0],[0,1],[1,1]].map(([j,k])=>item.r.reduce((s,r,i)=>s+r*r*matrix[j][i]*matrix[k][i],0));
      const root=Math.hypot(xx-yy,2*xy);
      const major=Math.sqrt((xx+yy+root)/2)*scale,minor=Math.sqrt((xx+yy-root)/2)*scale;
      const theta=.5*Math.atan2(2*xy,xx-yy);
      context.save();context.beginPath();context.ellipse(x,y,major,minor,theta,0,2*Math.PI);
      context.globalAlpha=alpha;context.fillStyle=fill;context.fill();
      context.globalAlpha=Math.min(1,alpha+.3);context.lineWidth=1.5;context.strokeStyle=stroke;context.stroke();context.restore();
    }
    const cell={p:[0,0,0],r:[136,75,63]};
    if(!show.checked||selected===8)ellipse(cell,anatomical[8][1],selected===8?.35:.12);
    const visible=objects.filter(o=>!show.checked||o.id===selected).sort((a,b)=>project(a.p)[2]-project(b.p)[2]);
    for(const item of visible){
      const on=item.id===selected,fill=anatomical[item.id][1];
      if(item.verts){
        context.save();context.beginPath();let first=true;
        for(const v of item.verts){const [x,y]=project(v);if(first)context.moveTo(x,y);else context.lineTo(x,y);first=false;}
        context.globalAlpha=on?1:item.id===9?.42:.72;context.lineWidth=item.width*(on?1.6:1);
        context.strokeStyle=item.id===3?"#8e4d32":fill;context.lineCap="round";context.stroke();context.restore();
      }else ellipse(item,fill,on?.94:.60,on?"#214737":"#395f54");
    }
    if(!show.checked||selected===0)ellipse(cell,anatomical[0][1],curr.opacity/250,selected===0?"#1a694a":"#4d8875");
    const [label]=anatomical[selected];
    c.setAttribute("aria-label","Illustrative 3D animal cell. "+label+" highlighted.");
  }
  function update(){
    items.forEach((b,i)=>b.setAttribute("aria-pressed",i===selected));
    const [name,,summary,physical]=anatomical[selected];
    details.innerHTML="<h4>"+esc(name)+"</h4><p>"+esc(summary)+"</p><p><strong>Physical connection:</strong> "+esc(physical)+"</p>";
    paint();
  }
  let drag=null;
  c.addEventListener("pointerdown",e=>{drag=[e.clientX,e.clientY,curr.rx,curr.ry];c.setPointerCapture(e.pointerId);});
  c.addEventListener("pointermove",e=>{
    if(!drag)return;
    const [x,y,rx,ry]=drag;
    const next=((rx+(e.clientX-x)*.65+180)%360+360)%360-180;
    view.set({rx:next,ry:Math.max(-90,Math.min(90,ry+(e.clientY-y)*.65))});
  });
  const stop=()=>drag=null;
  c.addEventListener("pointerup",stop);c.addEventListener("pointercancel",stop);
  note(main,"Figure 2.1.4 — Select a structure to highlight it. This is an original schematic, not a reconstruction of a particular cell.");
  update();
}
function processPlayer(id, label, steps, draw, footer) {
  const {main,actions}=lab(id,label);
  let index=0,partial=0;
  const tabs=toolbar(main);
  const selectors=steps.map(([name],i)=>button(String(i+1),()=>{animation.stop();index=i;partial=0;update();},tabs));
  selectors.forEach((b,i)=>b.setAttribute("aria-label","Step "+(i+1)+" "+steps[i][0]));
  const diagram=document.createElement("div");main.append(diagram);
  const context=document.createElement("div");context.setAttribute("aria-live","polite");main.append(context);
  const nav=toolbar(main);
  const prev=button("Previous",()=>go(-1),nav);
  const next=button("Next",()=>go(1),nav);
  function go(dir){animation.stop();partial=0;index=Math.max(0,Math.min(steps.length-1,index+dir));update();}
  function update(){
    const [name,desc]=steps[index];
    selectors.forEach((b,i)=>b.setAttribute("aria-pressed",i===index));
    prev.disabled=index===0;next.disabled=index===steps.length-1;
    context.innerHTML="<h4>"+esc(name)+"</h4><p>"+(index+1)+" / "+steps.length+"</p><p>"+esc(desc)+"</p>";
    diagram.innerHTML=draw(index);
  }
  const animation=animationControls(actions,{
    update(delta){partial+=delta;if(partial>=1.8){partial=0;index=(index+1)%steps.length;update();}},
    reset(){index=0;partial=0;update();}
  });
  note(main,footer);update();
}
processPlayer("secretion","Protein secretion",[
  ["Rough ER","A newly synthesized secretory protein enters the ER, where it undergoes folding and early processing."],
  ["ER exit and transport","Transport vesicles bud from ER exit sites and carry selected cargo toward the Golgi."],
  ["Golgi processing","The Golgi modifies the cargo and sorts it for delivery."],
  ["Secretory vesicle","A vesicle carrying the sorted cargo approaches the plasma membrane."],
  ["Exocytosis","The vesicle fuses with the plasma membrane and releases its cargo outside the cell."]
], i => {
  const labels=["Rough ER","Transport","Golgi","Vesicle","Release"];
  const xs=[74,190,306,422,554],ys=[82,94,83,94,77];
  const art=[
    '<path d="M37 67q39 20 74 0m-74 13q39 20 74 0m-74 13q39 20 74 0" fill="none" stroke="#4293c4" stroke-width="5"/>',
    '<circle cx="190" cy="94" r="20" fill="#bedbd6" stroke="#338779" stroke-width="3"/>',
    '<path d="M269 67q37 28 70 0m-70 11q37 28 70 0m-70 11q37 28 70 0m-70 11q37 28 70 0" fill="none" stroke="#bd668c" stroke-width="4"/>',
    '<circle cx="422" cy="94" r="22" fill="#bedbd6" stroke="#338779" stroke-width="3"/>',
    '<path d="M535 32v38q34 13 0 34v35m10-107v35q34 16 0 40v32" fill="none" stroke="#338779" stroke-width="3"/>'
  ];
  return '<svg class="chart" viewBox="0 0 620 174" role="img" aria-label="Secretory pathway, current stage '+labels[i]+'"><path d="M49 94H596" stroke="var(--line)" stroke-width="2" stroke-dasharray="6 4"/>'+
    art.join("")+'<circle cx="'+xs[i]+'" cy="'+ys[i]+'" r="7" fill="#e08e3c" stroke="#653919" stroke-width="1.5"/>'+
    labels.map((n,k)=>'<text x="'+xs[k]+'" y="158" text-anchor="middle" font-weight="'+(k===i?750:400)+'">'+n+'</text>').join("")+'</svg>';
},"Step-controlled educational visualization of the classical secretory pathway.");
processPlayer("mitosis","Cell division schematic",[
  ["Interphase","The cell grows and replicates its DNA during S phase. The schematic shows a nucleus before mitotic chromosome condensation."],
  ["Prophase","Duplicated chromosomes condense and spindle organization begins."],
  ["Metaphase","Chromosomes align near the cell equator after attachment to the spindle."],
  ["Anaphase","Sister chromatids move toward opposite spindle poles."],
  ["Telophase and cytokinesis","Nuclear organization is re-established and the cell separates into two daughters."]
], i => {
  const outlines=i===4?'<ellipse cx="237" cy="104" rx="74" ry="70"/><ellipse cx="393" cy="104" rx="74" ry="70"/>':'<ellipse cx="315" cy="103" rx="150" ry="74"/>';
  const nuclei=i===4?'<circle cx="244" cy="105" r="28"/><circle cx="386" cy="105" r="28"/>':i===0?'<circle cx="315" cy="103" r="43"/>':"";
  let chromosomes="";
  for(let j=0;j<4;j++){
    const y=70+j*20;
    if(i===1||i===2){const x=i===2?315:292+(j%2)*37;chromosomes+='<path d="M'+(x-8)+' '+(y-5)+'l16 10m-16 0l16-10"/>';}
    if(i===3)chromosomes+='<path d="M263 '+(y-4)+'l-9 4 9 4M367 '+(y-4)+'l9 4-9 4"/>';
  }
  const spindle=i>0&&i<4?[71,91,111,131].map(y=>'<path d="M199 101L315 '+y+'L431 101"/>').join(""):"";
  return '<svg class="chart" viewBox="0 0 630 204" role="img" aria-label="Illustrative mitotic stage '+(i+1)+'"><g fill="var(--soft)" stroke="#429378" stroke-width="2.5">'+outlines+'</g><g fill="#847fd0" opacity=".8">'+nuclei+'</g><g fill="none" stroke="#529bd2" opacity=".5">'+spindle+'</g><g fill="none" stroke="#d1699e" stroke-width="4" stroke-linecap="round">'+chromosomes+'</g></svg>';
},"Edition schematic for the stages of cell division. The separately linked Allen Institute resources use experimental microscopy and reconstruction.");


const quizQuestions = [
  ["Which property distinguishes typical eukaryotic cells from prokaryotic cells?",["Presence of a plasma membrane","Presence of DNA","Presence of a membrane-bound nucleus","Presence of ribosomes"],2,"The membrane-bound nucleus encloses most eukaryotic DNA. Both types have a membrane, DNA and ribosomes."],
  ["Why does a living cell continuously exchange matter and energy?",["To reach thermodynamic equilibrium","To maintain its nonequilibrium organization","To eliminate entropy production","To remove all concentration gradients"],1,"Consumption of energy and exchange with the surroundings help maintain cellular gradients and organization."],
  ["Which organelle chiefly modifies and sorts proteins arriving from the ER?",["Golgi apparatus","Lysosome","Nucleolus","Mitochondrion"],0,"Proteins following the classical secretory pathway are processed and sorted in the Golgi."],
  ["Which structure provides tracks used by many molecular motors?",["The phospholipid bilayer","The nuclear envelope","Cytoskeletal filaments","Chromatin"],2,"Motor proteins transport cargo along filaments such as microtubules or actin."],
  ["If the radius of a spherical cell doubles, what happens to its surface-to-volume ratio?",["It doubles","It stays the same","It quadruples","It halves"],3,"For a sphere, A/V = 3/a. Doubling a reduces this ratio to one half."],
  ["At fixed D, what happens to the 3D diffusion timescale when target distance triples?",["It triples","It increases ninefold","It falls to one third","It is unchanged"],1,"The characteristic time is L²/(6D), which grows as the square of the distance."],
  ["In the ideal Schwan model, where does the induced perturbation vanish?",["At both poles","At the equator relative to the field","Only outside the cell","At a polar angle of 180°"],1,"The cosine of 90° is zero. At the two poles, the signs are opposite."],
  ["What sets the membrane charging corner frequency?",["The reciprocal of 2π times the charging time","Only the incident optical wavelength","The cell's dry mass","The reciprocal of cell volume"],0,"In the first-order charging model, f_c = 1/(2πτₘ)."],
  ["Which change improves the ideal Rayleigh lateral resolution at a fixed vacuum wavelength?",["Decreasing numerical aperture","Increasing numerical aperture","Increasing detector count with fixed optics","Decreasing emitter separation"],1,"The minimum separation given by 0.61λ/NA falls as NA increases."],
  ["What does a projected quantitative phase image measure under the straight-ray model?",["Nuclear volume directly","The local refractive index at each depth","The integrated refractive-index contrast through the specimen","The membrane conductivity"],2,"Phase measures optical path difference. Refractive index and thickness can produce the same projection."],
  ["What distinguishes the browser Brownian simulation from the analytical MSD curve?",["The simulation returns measured microscopy data","The simulation uses individual pseudorandom paths","The analytical curve depends on the random seed","The theory is linear in distance"],1,"The simulation estimates ensemble MSD from generated trajectories. The analytical line follows 6Dt."],
  ["At one target per million cells, why can false positives dominate even with 99.99% specificity?",["There are very many non-target cells","Sensitivity always equals specificity","PPV is independent of prevalence","Nearly all target cells become false positives"],0,"A false-positive fraction of 10⁻⁴ still yields about 100 false positives in a million background cells."]
];
{
  const {main,actions}=lab("quiz","Conceptual examination");
  let index=0;
  const status=document.createElement("p");status.setAttribute("aria-live","polite");main.append(status);
  note(main,"Question 1 is recovered from the export. Questions 2–12 and the feedback are edition additions based on the lesson.");
  const progress=document.createElement("progress");progress.max=12;progress.setAttribute("aria-label","Quiz questions answered");main.append(progress);
  const tabs=toolbar(main);
  const jump=quizQuestions.map((_,i)=>button(String(i+1),()=>{index=i;render();},tabs));
  jump.forEach((b,i)=>b.setAttribute("aria-label","Go to question "+(i+1)));
  const panel=document.createElement("div");main.append(panel);
  const nav=toolbar(main);
  const previous=button("Previous",()=>{index--;render();},nav);
  const next=button("Next question",()=>{index++;render();},nav);
  const submit=button("Submit and grade",()=>{
    if(Object.keys(state.answers).length!==12)return;
    state.graded=true;save();render();
  },nav,"primary");
  button("Reset quiz",()=>{
    index=0;state.answers={};state.graded=false;save();render();
  },actions);
  const score=()=>quizQuestions.filter((question,i)=>state.answers[i]===question[2]).length;
  function render() {
    const [question,options,correct,why]=quizQuestions[index], answer=state.answers[index], count=Object.keys(state.answers).length;
    status.textContent=cellLabel(state.graded?"Score "+score()+" / 12 · Question "+(index+1)+" of 12":"Question "+(index+1)+" of 12 · "+count+" answered");
    progress.value=count;previous.disabled=index===0;next.disabled=index===11;submit.disabled=state.graded||count!==12;
    jump.forEach((b,i)=>{
      b.setAttribute("aria-pressed",i===index);
      b.setAttribute("aria-label",cellLabel("Go to question "+(i+1)+(state.answers[i]===undefined?" (unanswered)":" (answered)")));
    });
    panel.innerHTML="<fieldset><legend>"+esc(question)+"</legend>"+options.map((op,i)=>'<label class="choice"><input name="quiz-option" type="radio" value="'+i+'" '+(answer===i?"checked ":"")+(state.graded?"disabled":"")+"><span>"+esc(op)+"</span></label>").join("")+"</fieldset>";
    $$("input",panel).forEach(i=>i.addEventListener("change",()=>{
      state.answers[index]=Number(i.value);save();render();$('input:checked',panel)?.focus();
    }));
    if(state.graded)panel.insertAdjacentHTML("beforeend",'<p class="feedback '+(answer===correct?"":"incorrect")+'"><strong>'+(answer===correct?"Correct.":"Incorrect.")+"</strong> "+esc(why)+"</p>");
  }
  window.lessonScore=()=>state.graded?score():null;
  render();
}
{
  const groups = $$(".check-group");
  const count = $$("[data-milestone]").length;
  function refresh() {
    let checked=0;
    for(const group of groups){
      const tasks=$$("input",group);
      const n=tasks.filter(input=>input.checked).length;
      $("[data-group-count]",group).textContent=n+"/"+tasks.length;
      checked+=n;
    }
    const percent=Math.round(100*checked/count);
    $("#mastery-value").textContent=percent+"%";
    $("#mastery-count").textContent=cellLabel(checked+" of "+count+" learning milestones completed");
    $("#mastery-progress").max=count;
    $("#mastery-progress").value=checked;
  }
  for(const item of $$("[data-milestone]")){
    item.checked=Boolean(state.checks[item.dataset.milestone]);
    item.addEventListener("change",()=>{state.checks[item.dataset.milestone]=item.checked;save();refresh();});
  }
  function record() {
    return {
      lesson:"2.1", exportedAt:new Date().toISOString(),
      readingPercent:state.read,
      lastSection:state.lastHeading,
      theme:document.documentElement.dataset.theme, fontPixels:parseFloat(getComputedStyle(extendedRoot).fontSize),
      milestones:$$("[data-milestone]").map(input=>({label:input.closest("label").textContent.trim(),complete:input.checked})),
      quizAnswers:state.answers, quizScore:window.lessonScore(),
      worksheet:state.worksheet
    };
  }
  const actions=$("#progress-actions");
  button("Copy progress record",event=>copyText(JSON.stringify(record(),null,2),event.currentTarget),actions);
  button("Export progress",()=>download("lesson-2-1-progress.json",JSON.stringify(record(),null,2),"application/json;charset=utf-8"),actions);
  button("Reset learning progress",()=>{
    if(!confirm(cellLabel("Clear checklist selections, examination scores, worksheet entries and reading progress?")))return;
    state=defaults();
    save();
    history.replaceState(null,"",location.href.split("#")[0]+"#cell-lesson-start");
    location.reload();
  },actions);
  refresh();
}

trackCellReading();
})();
