# آزمایش‌های مکانیزم SIGN

طرح اصلی در [بخش طرح ۳۰ آزمایش](../reports/baselines/SIGN_METHODS_NOVELTY.md#طرح-۳۰-آزمایش) است. دستورها را از ریشهٔ مخزن اجرا کنید.

```powershell
python -m scripts.sign_experiments --list
```

طبق طرح، مقایسهٔ backbone روی هر سه دیتاست پیش‌نیاز اجرای کامل است. وضعیت آن در [tracker مقایسهٔ backbone](../reports/baselines/llama11b-gnn-backbones/EXPERIMENT_TRACKER.md) ثبت می‌شود.

## مراحل اجرا

```powershell
python -m scripts.sign_experiments --experiments D01 D02 D03 C01 C02 C03 C04 A01 A02 A03 A04 A05
python -m scripts.sign_experiments --experiments D04 D05 D06 D07 C05 C06 C07 A06
python -m scripts.sign_experiments --experiments D08 D09 C08 C09 A07 A08 A09
python -m scripts.sign_experiments --experiments D10 C10 A10
```

- بدون `--experiments` دو مرحلهٔ اول اجرا می‌شوند. `--datasets` مرحلهٔ اکتشافی یا انتقال را به دیتاست‌های خواسته‌شده محدود می‌کند.
- تنظیم پیش‌فرض ۱۲ گزینه، ۳۵ epoch غربال، ۸۰ epoch برای سه گزینه با seedهای ۱۷۳ و ۱۷۴ و ۱۵۰ epoch برای تنظیم منتخب است. مقایسهٔ اکتشافی با seedهای ۴۲ تا ۴۴ انجام می‌شود. در ablationها تنظیم مرجع خانواده ثابت است. SIGN-Ensemble مشترک جداگانه با همان سقف تیون می‌شود.
- تنظیم‌ها و seedهای تمام‌شده از SQLite بازیابی می‌شوند. خروجی پیش‌فرض `reports/baselines/sign-mechanisms` است. JSON هر دیتاست شامل نتایج هر بازو، هزینه، اختلاف جفت‌شده و آمار مکانیزم است. زیرپوشه‌های `predictions` و `diagnostics` خروجی‌های CPU و checkpointها را نگه می‌دارند. هنگام تغییر بودجه، نسخهٔ کد یا دستگاه، یک `--output` تازه انتخاب کنید.
- کنترل تصادفی D02 نرم هر سطر را با دو کنترل دیگر برابر می‌گیرد. در D08 ضریب مقایسه ۰٫۱ است و برای جریمه حداکثر ۵۱۲ گره از train به‌صورت قطعی نمونه‌گیری می‌شوند. D09 از پنج fold روی train برای gate استفاده می‌کند.
- در C09 و A09 الگوی پوشاندن برای هر دیتاست، seed و مدالیته بین بازوها مشترک است. عملگر مدالیتهٔ پوشانده‌شده با شباهت کسینوسی صفر برای یالی که یک سر آن دادهٔ مدالیته ندارد بازسازی می‌شود. در A09 بازوها به‌ترتیب ورودی سالم، پوشاندن ۱۰٪ متن train و ۳۰٪ تصویر train را تکرار می‌کنند.
- مرحلهٔ انتقال به نتایج validation سه دیتاست و جفت embeddingهای Qwen نیاز دارد. هر encoder با بودجهٔ یکسان تیون می‌شود. وضعیت پوشش داده و تغییر اثر در `TRANSFER.json` ثبت می‌شود.

## آزمون کوتاه و تأیید

```powershell
python -m scripts.sign_experiments --datasets Movies --experiments C02 --candidates 1 --shortlist 1 --short-epochs 1 --search-epochs 1 --epochs 1 --output reports/baselines/sign-smoke
```

برای تأیید، فایل JSON باید برای هر سه کلید `Movies`، `Toys` و `Grocery` آرایه‌های شناسهٔ ردیف `train`، `val` و `test` را داشته باشد. ردیف‌های test باید از قبل برای تأیید کنار گذاشته شده باشند. رانر اندازه و افراز را بررسی می‌کند و test هم‌پوشان با test اکتشافی را رد می‌کند. منشأ و سابقهٔ استفاده از برچسب‌های split بر عهدهٔ تهیه‌کنندهٔ فایل است.

```powershell
python -m scripts.sign_experiments --confirm-from reports/baselines/sign-mechanisms --confirm-splits heldout.json --output reports/baselines/sign-confirmation
```

فینالیست هر خانواده با validation سه دیتاست انتخاب می‌شود. در فاصلهٔ ۰٫۲۵ واحد درصد، ابتدا حافظه و سپس زمان اجرای سرد معیار انتخاب است. فینالیست‌ها و SIGN مشترک با seedهای ۱۰۱ تا ۱۱۰ اجرا می‌شوند. `CONFIRMATION.json` رتبه و اختلاف جفت‌شده را با وزن برابر برای هر دیتاست گزارش می‌کند.
