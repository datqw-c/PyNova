PyNova Android - نسخه اولیه موبایل
==================================

این پروژه بر اساس فایل PyNova-v1.2 شما بازنویسی شده است؛ نسخه دسکتاپ از Tkinter استفاده می‌کرد و مستقیماً روی Android اجرا نمی‌شود، بنابراین رابط موبایل با Kivy ساخته شده است.

امکانات این نسخه:
- رابط عمودی مناسب گوشی با رنگ‌بندی بنفش تیره، زرشکی و کرم
- Python → APK: انتخاب فایل .py یا پوشه و تشخیص Kivy / BeeWare
- Icon Studio: انتخاب تصویر، برش مربعی مرکزی بدون کشیدگی و خروجی PNG با اندازه 1024×1024

محدودیت‌های مهم:
- این نسخه APK پروژه‌های Python را خودش نمی‌سازد؛ فقط چارچوب پروژه را بررسی می‌کند.
- ساخت واقعی APK از پروژه PyNova نیازمند Buildozer، Android SDK/NDK، Java و محیط Linux یا WSL2 است.
- Python → EXE مخصوص Windows است و در نسخه Android قرار نگرفته است.
- انتخاب فایل در این نسخه از مرورگر فایل Kivy استفاده می‌کند. دسترسی به فایل‌های خارج از فضای قابل‌دسترسی برنامه ممکن است به مجوزها/انتخابگر فایل سیستم‌عامل وابسته باشد.
- خروجی PNG در پوشه خصوصی برنامه (user_data_dir/PyNova-Icons) ذخیره می‌شود.
- خروجی ICO در Android ارائه نشده، چون فرمت اصلی آیکون Android PNG است.

ساخت APK در Ubuntu / WSL2:
1) نصب Python 3، Java JDK و وابستگی‌های Buildozer طبق راهنمای رسمی.
2) در پوشه پروژه اجرا کن:
   pip install --user buildozer
   buildozer android debug
3) اولین build ممکن است زمان‌بر باشد و Android SDK/NDK را دریافت کند.
4) خروجی معمولاً در پوشه bin ساخته می‌شود.

منابع رسمی:
https://github.com/kivy/buildozer
https://kivy.org/doc/stable/guide/packaging-android.html
