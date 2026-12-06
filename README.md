# مكتبة delorean للغة APL

مكتبة delorean للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `delorean`.

## التثبيت

```
عمار مكتبة تحميل delorean
```

أو من داخل مشروعك:

```apl
استورد delorean
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `delorean`، فلازم تكون متسطبة:

```
pip install delorean
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 37، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديلورين_تيميزونيس_تيميزون` | `delorean.timezones.timezone` | دالة |
| `ديلورين_داتيس_تاريخ_ووقت_تيميزون` | `delorean.dates.datetime_timezone` | دالة |
| `ديلورين_داتيس_جلب_إجمالي_ثانية` | `delorean.dates.get_total_second` | دالة |
| `ديلورين_داتيس_ديلورين` | `delorean.dates.Delorean` | دالة |
| `ديلورين_داتيس_ديلورين_ترونكات` | `delorean.dates.Delorean.truncate` | دالة |
| `ديلورين_داتيس_ديلورين_ريبلاك` | `delorean.dates.Delorean.replace` | دالة |
| `ديلورين_داتيس_ديلورين_شيفت` | `delorean.dates.Delorean.shift` | دالة |
| `ديلورين_داتيس_ديلورين_فورمات_تاريخ_ووقت` | `delorean.dates.Delorean.format_datetime` | دالة |
| `ديلورين_داتيس_ديلورين_نو` | `delorean.dates.Delorean.now` | دالة |
| `ديلورين_داتيس_ديلورين_هومانيز` | `delorean.dates.Delorean.humanize` | دالة |
| `ديلورين_داتيس_ديلورين_وتكنو` | `delorean.dates.Delorean.utcnow` | دالة |
| `ديلورين_داتيس_لوكاليز` | `delorean.dates.localize` | دالة |
| `ديلورين_داتيس_موف_تاريخ_ووقت_أسبوع` | `delorean.dates.move_datetime_week` | دالة |
| `ديلورين_داتيس_موف_تاريخ_ووقت_ثانية` | `delorean.dates.move_datetime_second` | دالة |
| `ديلورين_داتيس_موف_تاريخ_ووقت_دقيقة` | `delorean.dates.move_datetime_minute` | دالة |
| `ديلورين_داتيس_موف_تاريخ_ووقت_ساعة` | `delorean.dates.move_datetime_hour` | دالة |
| `ديلورين_داتيس_موف_تاريخ_ووقت_سنة` | `delorean.dates.move_datetime_year` | دالة |
| `ديلورين_داتيس_موف_تاريخ_ووقت_شهر` | `delorean.dates.move_datetime_month` | دالة |
| `ديلورين_داتيس_موف_تاريخ_ووقت_ناميدي` | `delorean.dates.move_datetime_namedday` | دالة |
| `ديلورين_داتيس_موف_تاريخ_ووقت_يوم` | `delorean.dates.move_datetime_day` | دالة |
| `ديلورين_داتيس_نورماليز` | `delorean.dates.normalize` | دالة |
| `ديلورين_داتيس_هل_تاريخ_ووقت_نيف` | `delorean.dates.is_datetime_naive` | دالة |
| `ديلورين_داتيس_هل_تاريخ_ووقت_ينستانك` | `delorean.dates.is_datetime_instance` | دالة |
| `ديلورين_يكسيبتيونس_ديلورين_خطأ` | `delorean.exceptions.DeloreanError` | دالة |
| `ديلورين_يكسيبتيونس_ديلورين_ينفاليد_تاريخ_ووقت` | `delorean.exceptions.DeloreanInvalidDatetime` | دالة |
| `ديلورين_يكسيبتيونس_ديلورين_ينفاليد_تيميزون` | `delorean.exceptions.DeloreanInvalidTimezone` | دالة |
| `ديلورين_ينتيرفاك_بارس` | `delorean.interface.parse` | دالة |
| `ديلورين_ينتيرفاك_ستوبس` | `delorean.interface.stops` | دالة |
| `ديلورين_ينتيرفاك_فروم_تيميستامب` | `delorean.interface.from_timestamp` | دالة |
| `ديلورين_ينتيرفاك_فلوكس` | `delorean.interface.flux` | دالة |
| `ديلورين_ينتيرفاك_مدى_ديلي` | `delorean.interface.range_daily` | دالة |
| `ديلورين_ينتيرفاك_مدى_مونثلي` | `delorean.interface.range_monthly` | دالة |
| `ديلورين_ينتيرفاك_مدى_هاورلي` | `delorean.interface.range_hourly` | دالة |
| `ديلورين_ينتيرفاك_مدى_يرلي` | `delorean.interface.range_yearly` | دالة |
| `ديلورين_ينتيرفاك_نو` | `delorean.interface.now` | دالة |
| `ديلورين_ينتيرفاك_وتكنو` | `delorean.interface.utcnow` | دالة |
| `ديلورين_ينتيرفاك_يبوتش` | `delorean.interface.epoch` | دالة |
| `ديلورين_DAILY` | `delorean.DAILY` | ثابت |
| `ديلورين_سيكوندلي` | `delorean.SECONDLY` | ثابت |
| `ديلورين_مونثلي` | `delorean.MONTHLY` | ثابت |
| `ديلورين_مينوتيلي` | `delorean.MINUTELY` | ثابت |
| `ديلورين_هاورلي` | `delorean.HOURLY` | ثابت |
| `ديلورين_ويكلي` | `delorean.WEEKLY` | ثابت |
| `ديلورين_يرلي` | `delorean.YEARLY` | ثابت |
| `ديلورين_ينتيرفاك_DAILY` | `delorean.interface.DAILY` | ثابت |
| `ديلورين_ينتيرفاك_مونثلي` | `delorean.interface.MONTHLY` | ثابت |
| `ديلورين_ينتيرفاك_هاورلي` | `delorean.interface.HOURLY` | ثابت |
| `ديلورين_ينتيرفاك_يرلي` | `delorean.interface.YEARLY` | ثابت |
