# هل الظهور كفاية؟ .. الذكاء الاصطناعي بيذكرك، والوكيل هو اللي بيختار

> العدد 50: الذكر مش توصية (22.8% ذكر مقابل 14.2% توصية في 113,556 إجابة)، والتعديل العام ما بيحرّك الاقتباس كتير في تجربة معملية، بينما جوجل وAWS وAnthropic بيقرّبوا الوكيل من الدفع، وجلسات الوكلاء لسه نادرًا ما بتنتهي بشراء.

العدد 2026-W50 · ١٢ ديسمبر ٢٠٢٦ · 5 دقائق قراءة

## افتتاحية

أسبوع فيه فجوة واضحة بين «اتذكرت» و«اتختارت» ..

الذكاء الاصطناعي ممكن يذكر اسمك،
ومع كده ما يوصّيش بيك.

وفي نفس الأسبوع،
جوجل وAWS وAnthropic قرّبوا الوكيل من لحظة الدفع.

خريطتنا بتتحرك بالشكل ده:
SEO (تحسين محركات البحث)
← AEO (تحسين محركات الإجابة)
← GEO (تحسين الظهور في المحركات التوليدية)
← AIVO (تحسين الظهور في الذكاء الاصطناعي)
← ADO/ARO.

بالبلدي: الاسم لوحده ما بيبيعش ..
والوكيل بدأ يقفل البيع.

## تحليل الاتجاه

**١. SEO: الكليك العادي بيقل، وكليك الـAI لسه صغير.**
[Kevin Indig في Search Engine Land (9 ديسمبر)](https://searchengineland.com/ai-clicks-google-everything-503915)
حلّل 9 مواقع على Search Console، من 18 مايو لـ29 نوفمبر.
الكليكات العادية (بالتقدير) نزلت 16.7%،
وكليكات الـAI زادت 6.8%،
والإجمالي نزل 14.6%.
وحصة الـAI من كليكات الويب طلعت من 8.9% لـ11.1%.

وزن الأرقام: عينة 9 مواقع مش متوسط الصناعة،
والكاتب نفسه بيقول إن طرح كليكات الـAI من كليكات الويب بيفشل في صفوف كتير لما نقسم بالدولة أو الجهاز.
(المصدر الأصلي: نفس المقال.)

قراءتي: الـAI ما عوّضش اللي ضاع من البحث العادي ..
بس كمان ما بقاش حاجة تتجاهلها.

**٢. AEO: الـSchema بيغذّي كيانات جوجل، مش بيتقرأ لحظة السؤال.**
شريحة من Search Central Live في زيورخ (4 ديسمبر)
بتقول إن AI Mode ما بيقراش JSON-LD الخام وقت السؤال،
والـmarkup بيتنظّف الأول ويدخل «كيانات» مفهرسة.
ودليل جوجل بيقول إن البيانات المنظمة «مش مطلوبة» لبحث الـAI التوليدي.
والشريحة ظهرت من [صورة نشرتها Aleyda Solis على X](https://www.searchenginejournal.com/google-shows-how-structured-data-reaches-ai-mode-answers/600308/)
ولم يُذكر اسم المتحدث، فده عرض مش وثيقة رسمية.

قراءتي: الـSchema قاعدة بيانات بتحافظ عليها صح ..
مش زرار اقتباس.

**٣. GEO: التعديل العام ما بيحرّكش الاقتباس، والتشخيص بيحرّكه.**
دراسة من Virginia Tech وZhejiang University
([الورقة على arXiv](https://arxiv.org/abs/2603.09296)، و[تقرير SEJ بتاريخ 7 ديسمبر](https://www.searchenginejournal.com/adding-stats-quotes-barely-moved-ai-citations-study-finds/600401/)):
الصفحات من غير تعديل اتقتبست في نحو 57% من أسئلة الاختبار،
ومع إضافة إحصائيات أو اقتباسات أو مصادر: من 59% لـ61%.
ونظام AgentGEO بتاعهم وصّلها لنحو 80%.
وفي اختبار ChatGPT على 160 سؤال:
48% للصفحات المعدّلة مقابل 39% للأصلية.
وحوالي ثلثين من 949 زوج صفحات:
الصفحة غير المقتبسة ما جاوبتش على السؤال المطلوب.

وزن الأرقام: تجربة معملية بمحرك بحث محاكى (GPT-4.1-mini)،
والنظام تبع الباحثين أنفسهم.

قراءتي: قبل ما تضيف رقم أو اقتباس ..
اسأل: ليه الصفحة دي ما جاوبتش السؤال؟

**٤. AIVO: اتذكرت مش يعني اتوصّى بيك.**
[GrackerAI (8 ديسمبر)](https://gracker.ai/reports/ai-brand-mentions-vs-recommendations-study-grackerai.pdf):
113,556 إجابة عن برمجيات B2B، من 11 مايو لـ26 نوفمبر.
العلامة اتذكرت في 22.8% من الإجابات،
واتوصّى بيها في 14.2% بس.
ولما السؤال نفسه فيه اسم العلامة: 99.0% ذكر، و83.9% توصية.
ومن غير الاسم في السؤال: 15.4% ذكر، و7.5% توصية.
و[Omniscient (3 ديسمبر)](https://beomniscient.com/blog/aeo-conditional-recommendations/)
على 44,003 ذكر لعلامات:
18.8% توصية مباشرة، و23.3% توصية بشرط، و53.6% محايد، و4.4% نصيحة بالابتعاد.

وزن الأرقام: دراستين من شركات أدوات،
وتصنيف الأدوار في دراسة Gracker بتم بمصنِّف آلي ومفيش إنسان راجع التصنيف.

قراءتي: الذكر أول الطريق بس ..
والتوصية شرطها تفاصيل العميل.

**٥. ADO/ARO (Agent Discovery Optimization / Agent Recommendation Optimization): الدفع بيدخل جوه الوكيل.**
[جوجل (10 ديسمبر)](https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/):
الدفع المباشر عبر UCP في إعلانات YouTube بأمريكا،
وShopify بتوسّعه لكل التجار المؤهلين في أمريكا وكندا وأستراليا.
و[AWS (9 ديسمبر)](https://aws.amazon.com/blogs/machine-learning/agentcore-payments-now-supports-agentic-commerce-with-stripe-paypal-and-amazon-pay/):
AgentCore payments بيدعم الدفع جوه المحادثة مع Stripe وPayPal وAmazon Pay،
والمشتري بيوافق على كل خصم.
و[Anthropic (10 ديسمبر)](https://claude.com/changelog/claude-duet-out-of-research-preview)
فتحت Claude Duet من غير قائمة انتظار (ما عدا المنطقة الاقتصادية الأوروبية وبريطانيا وسويسرا، وبأكتر من 150 دولة [حسب 9to5Mac](https://www.9to5mac.com/2026/12/10/claude-duet-drops-waitlist-expands-to-more-than-150-countries/))،
وبيراجع معاك قبل خطوات مهمة زي الشراء، لكن مش دايمًا.

وفي المقابل،
[Clarity (3 ديسمبر)](https://clarity.microsoft.com/blog/ai-agents-black-friday-cyber-monday/):
حوالي جلسة من كل 500 جلسة وكلاء فيها شراء مرصود،
وممكن تشمل تسليم لإنسان.
ومن جهة تانية،
[robots.txt الخاص بأمازون](https://www.amazon.com/robots.txt)
وقت الفحص (12 ديسمبر) فيه Disallow: / لـChatGPT-User وClaude-User وPerplexity-User وGoogleAgent-Shopping.
وتاريخ إضافتها غير معروف لنا.

قراءتي: الوكيل بيتفرج أكتر ما بيشتري ..
بس طريق الدفع اتفتح،
والمواقع بدأت تختار تفتح الباب ولا تقفله.

## الخريطة

SEO ← AEO ← GEO ← AIVO ← ADO/ARO

1. **SEO**: [Indig](https://searchengineland.com/ai-clicks-google-everything-503915): في 9 مواقع الكليكات العادية نزلت 16.7% (تقدير) وكليكات الـAI زادت 6.8%، فالقناة العادية بتتآكل.
2. **AEO**: شريحة جوجل في زيورخ (4 ديسمبر): AI Mode ما بيقراش JSON-LD الخام وقت السؤال، فالـSchema يغذّي الكيانات المفهرسة بس.
3. **GEO**: AgentGEO: التعديل العام (إحصائيات واقتباسات) رفع الاقتباس من 57% لـ59-61% فقط في اختبار معملي، والتشخيص وصّل لنحو 80%.
4. **AIVO**: [GrackerAI](https://gracker.ai/reports/ai-brand-mentions-vs-recommendations-study-grackerai.pdf): العلامة اتذكرت في 22.8% واتوصّى بيها في 14.2% من 113,556 إجابة، فالظهور في النموذج ليس توصية.
5. **AIVO**: [Omniscient](https://beomniscient.com/blog/aeo-conditional-recommendations/): 23.3% من ذكر العلامات توصية بشرط، فتفاصيل المشتري بتغيّر الحكم.
6. **ADO/ARO**: [Google UCP في YouTube](https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/) و[AWS AgentCore payments](https://aws.amazon.com/blogs/machine-learning/agentcore-payments-now-supports-agentic-commerce-with-stripe-paypal-and-amazon-pay/): الدفع بيدخل جوه الإعلان وجوه المحادثة.
7. **ADO/ARO**: [Claude Duet](https://claude.com/changelog/claude-duet-out-of-research-preview) خرج من المعاينة (أكتر من 150 دولة [حسب 9to5Mac](https://www.9to5mac.com/2026/12/10/claude-duet-drops-waitlist-expands-to-more-than-150-countries/)): وكيل استباقي بيراجع معاك قبل الشراء.
8. **ADO/ARO**: [Clarity](https://clarity.microsoft.com/blog/ai-agents-black-friday-cyber-monday/): جلسة من كل 500 جلسة وكلاء فيها شراء مرصود، فالوكيل بيتفرج أكتر ما بيشتري.
9. **ADO/ARO**: [robots.txt لأمازون](https://www.amazon.com/robots.txt) (فحص 12 ديسمبر) بيمنع Disallow: / وكلاء ChatGPT وClaude وPerplexity وGoogleAgent-Shopping: بعض المواقع بتقفل الباب.

## إلى أين تتحرك الخريطة

مركز ثقل الأسبوع اتحرك من «اتقتبست؟» لـ«اتوصّى بيك؟».
وبعده «اتنفّذ؟».

قراءتي (وليست رقمًا منشورًا):
القياس الجاي هيفرّق بين الذكر والتوصية والتنفيذ،
وأي لوحة بتقيس الظهور بس هتبقى ناقصة.

ما أفعله هذا الأسبوع لو كنت مكانك:

- قِس «ذكر ولا توصية»، مش «ذكر» بس.
- شخّص ليه صفحة ما بتتقتبسش قبل ما تعدّلها.
- حافظ على بيانات المنتج والأسعار والإرجاع صح ومتسقة.
- قرّر موقفك من الوكلاء: تفتح ولا تقفل، واختبر الاتنين.

## تحديث المعلومة

**الأصل:** يوم 28 نوفمبر نشرت [New York Post](https://nypost.com/2026/11/28/us-news/congress-demands-pentagon-stop-stonewalling-on-release-of-ufo-files-including-mysterious-flying-triangles/) خطابين بتاريخ 20 نوفمبر.
خمسة نواب طلبوا من وكالة استخبارات الدفاع (DIA) ستة تقارير استخباراتية عن أجسام غامضة،
وحددوا 4 ديسمبر للرد.

**الجديد:** الموعد عدّى،
ولحد 11 ديسمبر [Center for Anomalous Research](https://centerforanomalousresearch.com/briefing-4-december-11-2026/) ما لقيش أي رد علني من DIA ([تقريرهم يوم 5 ديسمبر](https://centerforanomalousresearch.com/dia-deadline-passed-in-silence-december-5-2026/)).
وهم نفسهم بيقولوا إن رد خاص للنواب ممكن يكون حصل.
وفي 11 ديسمبر [وزارة الحرب](https://www.war.gov/News/Releases/Release/Article/4673706/department-of-war-publishes-ninth-release-of-unidentified-anomalous-phenomena-f/) نشرت الدفعة التاسعة من ملفات UAP، و[CBS](https://www.cbsnews.com/news/ufo-files-9th-release-pentagon/) بتقول إنها 81 ملف.
بيان الوزارة ما بيذكرش التقارير الستة،
وما فحصناش ملفات الدفعة واحد واحد.
الحالة: لسه مفتوحة، ومفيش رد رسمي معلن.

**السؤال المفتوح:** هل هتظهر التقارير الستة في دفعة جاية، ولا هييجي رد علني يشرح ليه لأ؟
بين نشر دفعات وطلب لسه من غير رد ..
محتاجين نفصل الاتنين في الحكم.

المصدر: [New York Post (28 نوفمبر 2026)](https://nypost.com/2026/11/28/us-news/congress-demands-pentagon-stop-stonewalling-on-release-of-ufo-files-including-mysterious-flying-triangles/)، [Center for Anomalous Research (5 ديسمبر 2026)](https://centerforanomalousresearch.com/dia-deadline-passed-in-silence-december-5-2026/)، [Center for Anomalous Research، Briefing #4 (11 ديسمبر 2026)](https://centerforanomalousresearch.com/briefing-4-december-11-2026/)، [U.S. Department of War (11 ديسمبر 2026)](https://www.war.gov/News/Releases/Release/Article/4673706/department-of-war-publishes-ninth-release-of-unidentified-anomalous-phenomena-f/)، [CBS News (11 ديسمبر 2026)](https://www.cbsnews.com/news/ufo-files-9th-release-pentagon/)

[وقد نجدها في ملف الخوارق؟](https://akramghander.github.io/ar/books/anomaly-files/)

## المصادر

- [Search Engine Land: Kevin Indig، Everything we ever wanted to know about AI clicks on Google (9 ديسمبر 2026)](https://searchengineland.com/ai-clicks-google-everything-503915)
- [Search Engine Journal: Google Explains Where Structured Data Fits In AI Mode (4 ديسمبر 2026)](https://www.searchenginejournal.com/google-shows-how-structured-data-reaches-ai-mode-answers/600308/)
- [arXiv: Diagnosing and Repairing Citation Failures in Generative Engine Optimization](https://arxiv.org/abs/2603.09296)
- [Search Engine Journal: Three GEO Edits Did Little For AI Citations (7 ديسمبر 2026)](https://www.searchenginejournal.com/adding-stats-quotes-barely-moved-ai-citations-study-finds/600401/)
- [GrackerAI Research: Being named is not the same as being recommended (8 ديسمبر 2026)](https://gracker.ai/reports/ai-brand-mentions-vs-recommendations-study-grackerai.pdf)
- [Omniscient Digital: Recommended, If... (3 ديسمبر 2026)](https://beomniscient.com/blog/aeo-conditional-recommendations/)
- [Google: Bringing UCP direct checkout to YouTube Ads and beyond (10 ديسمبر 2026)](https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/)
- [AWS: AgentCore payments now supports agentic commerce (9 ديسمبر 2026)](https://aws.amazon.com/blogs/machine-learning/agentcore-payments-now-supports-agentic-commerce-with-stripe-paypal-and-amazon-pay/)
- [Claude: Claude Duet is out of research preview (10 ديسمبر 2026)](https://claude.com/changelog/claude-duet-out-of-research-preview)
- [Microsoft Clarity: What AI Agents Did on Black Friday and Cyber Monday 2026 (3 ديسمبر 2026)](https://clarity.microsoft.com/blog/ai-agents-black-friday-cyber-monday/)
- [amazon.com/robots.txt (فُحص 12 ديسمبر 2026)](https://www.amazon.com/robots.txt)
- [9to5Mac: Claude Duet drops waitlist, expands to more than 150 countries (10 ديسمبر 2026)](https://www.9to5mac.com/2026/12/10/claude-duet-drops-waitlist-expands-to-more-than-150-countries/)

أ.غ — أرشيف NWM
