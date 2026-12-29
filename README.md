Last updated: 2026-12-05

# مكتبة prometheus_async للغة APL

مكتبة prometheus_async للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `prometheus_async`.

## التثبيت

```
عمار مكتبة تحميل prometheus_async
```

أو من داخل مشروعك:

```apl
استورد prometheus_async
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `prometheus_async`، فلازم تكون متسطبة:

```
pip install prometheus-async
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 20، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بروميثيوس_اسينك_أنواع_سيرفيك_ديسكوفيري` | `prometheus_async.types.ServiceDiscovery` | دالة |
| `بروميثيوس_اسينك_أنواع_سيرفيك_ديسكوفيري_ريجيستير` | `prometheus_async.types.ServiceDiscovery.register` | دالة |
| `بروميثيوس_اسينك_أنواع_وبسيرفير` | `prometheus_async.types.Observer` | دالة |
| `بروميثيوس_اسينك_أنواع_وبسيرفير_وبسيرف` | `prometheus_async.types.Observer.observe` | دالة |
| `بروميثيوس_اسينك_أنواع_ينك_ديكريمينتير` | `prometheus_async.types.IncDecrementer` | دالة |
| `بروميثيوس_اسينك_أنواع_ينك_ديكريمينتير_ديك` | `prometheus_async.types.IncDecrementer.dec` | دالة |
| `بروميثيوس_اسينك_أنواع_ينك_ديكريمينتير_ينك` | `prometheus_async.types.IncDecrementer.inc` | دالة |
| `بروميثيوس_اسينك_أنواع_ينكريمينتير` | `prometheus_async.types.Incrementer` | دالة |
| `بروميثيوس_اسينك_أنواع_ينكريمينتير_ينك` | `prometheus_async.types.Incrementer.inc` | دالة |
| `بروميثيوس_اسينك_يو_سد_كونسول_اجينت` | `prometheus_async.aio.sd.ConsulAgent` | دالة |
| `بروميثيوس_اسينك_يو_سد_كونسول_اجينت_ريجيستير` | `prometheus_async.aio.sd.ConsulAgent.register` | دالة |
| `بروميثيوس_اسينك_يو_ويب_بدء_هتب_سيرفير` | `prometheus_async.aio.web.start_http_server` | دالة |
| `بروميثيوس_اسينك_يو_ويب_بدء_هتب_سيرفير_ين_ثريد` | `prometheus_async.aio.web.start_http_server_in_thread` | دالة |
| `بروميثيوس_اسينك_يو_ويب_ثريديد_ميتريكس_HTTP_سيرفير` | `prometheus_async.aio.web.ThreadedMetricsHTTPServer` | دالة |
| `بروميثيوس_اسينك_يو_ويب_ثريديد_ميتريكس_HTTP_سيرفير_أغلق` | `prometheus_async.aio.web.ThreadedMetricsHTTPServer.close` | دالة |
| `بروميثيوس_اسينك_يو_ويب_سوكيت` | `prometheus_async.aio.web.Socket` | دالة |
| `بروميثيوس_اسينك_يو_ويب_سيرفير_إحصاءات` | `prometheus_async.aio.web.server_stats` | دالة |
| `بروميثيوس_اسينك_يو_ويب_ميتريكس_HTTP_سيرفير` | `prometheus_async.aio.web.MetricsHTTPServer` | دالة |
| `بروميثيوس_اسينك_يو_ويب_ميتريكس_HTTP_سيرفير_أغلق` | `prometheus_async.aio.web.MetricsHTTPServer.close` | دالة |
| `بروميثيوس_اسينك_يو_ويب_ميتريكس_HTTP_سيرفير_فروم_سيرفير` | `prometheus_async.aio.web.MetricsHTTPServer.from_server` | دالة |
| `بروميثيوس_اسينك_أنواع_TYPE_تشيكينج` | `prometheus_async.types.TYPE_CHECKING` | ثابت |
| `بروميثيوس_اسينك_يو_سد_TYPE_تشيكينج` | `prometheus_async.aio.sd.TYPE_CHECKING` | ثابت |
| `بروميثيوس_اسينك_يو_ويب_TYPE_تشيكينج` | `prometheus_async.aio.web.TYPE_CHECKING` | ثابت |
| `بروميثيوس_اسينك_يو_ويب_كونتينت_TYPE_لاتيست` | `prometheus_async.aio.web.CONTENT_TYPE_LATEST` | ثابت |
