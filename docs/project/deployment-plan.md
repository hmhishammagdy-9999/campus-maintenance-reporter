# خطة النشر على PythonAnywhere — Campus Maintenance Reporter
**المسؤول: Mahmoud Ashour (CI/CD) · Team 14 · Sprint 2 — CMR-25**

> تحديث Sprint 2: منصة النشر النهائية هي **PythonAnywhere** (بدل Render).
> الموقع **لايف الآن**: https://mahmoud1425.pythonanywhere.com

## الحالة الحالية (متحقق منها)
- الموقع شغال على حساب PythonAnywhere الخاص بصاحب الريبو (`mahmoud1425`).
- الـ `/health` بيرد `{"status":"ok"}` وصفحة تسجيل الدخول بتفتح (HTTP 200) — تم التحقق في Sprint 2.
- الكود المنشور هو `main` بعد إقفال Sprint 1 (18/18 قصة Done، وCI أخضر).
- قاعدة البيانات SQLite على نظام ملفات PythonAnywhere — البيانات **بتفضل موجودة** بين عمليات إعادة النشر (على عكس حاويات Render).

## إعدادات الويب آب (PythonAnywhere > Web)
| الإعداد | القيمة |
|---|---|
| Source code | `~/campus-maintenance-reporter` (Clone من GitHub) |
| Working directory | `~/campus-maintenance-reporter/src` |
| WSGI configuration file | `/var/www/mahmoud1425_pythonanywhere_com_wsgi.py` |
| Virtualenv | بيئة فيها متطلبات `requirements.txt` (`pip install -r requirements.txt`) |
| Python version | 3.11 |

محتوى ملف الـ WSGI:
```python
import sys

path = "/home/mahmoud1425/campus-maintenance-reporter/src"
if path not in sys.path:
    sys.path.append(path)

from webapp import create_app

application = create_app()
```

## خطوات الإعداد من الصفر (لو اتعمل حساب جديد)
1. من **Consoles > Bash**: `git clone https://github.com/mahmoud1425/campus-maintenance-reporter.git`
2. إنشاء Virtualenv وتثبيت المتطلبات: `pip install -r campus-maintenance-reporter/requirements.txt`
3. من تاب **Web**: Add a new web app > Manual configuration > Python 3.11.
4. ضبط Source code و Working directory و Virtualenv زي الجدول فوق.
5. تعديل ملف الـ WSGI بالمحتوى اللي فوق.
6. **Reload** الويب آب، ثم التحقق: فتح الموقع + `/health` + تسجيل دخول تجريبي.

## إعادة النشر بعد تحديث الكود (Redeploy)
1. التأكد إن CI على `main` أخضر وكل PRs مدموجة.
2. من Bash console: `cd ~/campus-maintenance-reporter && git pull`
3. لو فيه متطلبات جديدة: `pip install -r requirements.txt`
4. من تاب **Web**: دوس **Reload**.
5. التحقق من جديد: `/health` + صفحة الدخول + بلاغ تجريبي.

## إصدار v1.0 (CMR-29)
- بعد التحقق إن الموقع شغال: من GitHub > Releases > Create a new release.
- Tag = `v1.0` على `main`، والعنوان: "Campus Maintenance Reporter v1.0"، والوصف: ملخص قصص الـ MVP (18 قصة Sprint 1) + لينك الموقع اللايف.

## ملاحظات تشغيل
- حسابات PythonAnywhere المجانية: الويب آب ليه تاريخ انتهاء (3 شهور) وبيحتاج تجديد من تاب Web قبل ما يخلص — حط تذكير قبل ميعاد الـ Demo.
- يوم الـ Demo: اعمل Reload وافتح الموقع قبل العرض للتأكد إنه صاحي.
- البيانات تجريبية بس (Test data only) — حسابات الديمو في الـ README.
