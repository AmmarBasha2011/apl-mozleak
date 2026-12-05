# مكتبة mozleak للغة APL

مكتبة mozleak للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mozleak`.

## التثبيت

```
عمار مكتبة تحميل mozleak
```

أو من داخل مشروعك:

```apl
استورد mozleak
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mozleak`، فلازم تكون متسطبة:

```
pip install mozleak
```

## الكلمات اللي بتضيفها

**12 عنصراً عربياً** (الدوال: 12، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موزليك_اسان_A_سان_خطأ_بارسير` | `mozleak.asan.ASanErrorParser` | دالة |
| `موزليك_اسان_A_سان_خطأ_بارسير_اتريبوت` | `mozleak.asan.ASanErrorParser.attribute` | دالة |
| `موزليك_اسان_A_سان_خطأ_بارسير_تجاهل` | `mozleak.asan.ASanErrorParser.discard` | دالة |
| `موزليك_اسان_A_سان_خطأ_بارسير_سجل` | `mozleak.asan.ASanErrorParser.log` | دالة |
| `موزليك_اسان_A_سان_خطأ_بارسير_فلوش` | `mozleak.asan.ASanErrorParser.flush` | دالة |
| `موزليك_اسان_A_سان_خطأ_بارسير_مفتاح_من` | `mozleak.asan.ASanErrorParser.key_of` | دالة |
| `موزليك_لسان_LSAN_ليكس` | `mozleak.lsan.LSANLeaks` | دالة |
| `موزليك_لسان_LSAN_ليكس_بروسيس` | `mozleak.lsan.LSANLeaks.process` | دالة |
| `موزليك_لسان_LSAN_ليكس_سجل` | `mozleak.lsan.LSANLeaks.log` | دالة |
| `موزليك_لسان_LSAN_ليكس_ضبط_الويد` | `mozleak.lsan.LSANLeaks.setAllowed` | دالة |
| `موزليك_ليكلوج_بروسيس_سينجل_ليك_ملف` | `mozleak.leaklog.process_single_leak_file` | دالة |
| `موزليك_ليكلوج_بروسيس_ليك_سجل` | `mozleak.leaklog.process_leak_log` | دالة |
