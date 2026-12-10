# خطة النشر على Render — Campus Maintenance Reporter
**المسؤول: Mahmoud Ashour (CI/CD) · Team 14 · الإصدار المستهدف: v1.0 — نهاية Sprint 1 / Sprint 4**

## الحالة الحالية (10 ديسمبر 2026)
- التطبيق جاهز للنشر: `Dockerfile` موجود في جذر الريبو وشغال (gunicorn على `0.0.0.0:${PORT}`، والـ `/health` بيرد `{"status":"ok"}` — تم التحقق محليًا).
- CI أخضر على `main` (اختبارات + Lint + Behave).
- حساب Render اتعمل واتسجل دخوله بـ GitHub، وفورم الخدمة اتظبطت بالكامل مرة — **لكن النشر واقف على خطوة واحدة**: Render بيطلب إضافة كارت بنكي للتحقق حتى على الخطة المجانية (تعليق مؤقت 1$ بيتحرر فورًا، والخدمة المجانية مش بتتخصم).
- القرار المطلوب من التيم/صاحب الحساب قبل النشر: إضافة الكارت، أو الاكتفاء بالـ Dockerised deployment (الـ Brief بيقبل "deployed **or** Dockerised").

## إعدادات الخدمة (متجربة ومتظبطة)
| الإعداد | القيمة |
|---|---|
| Service type | Web Service |
| Source | GitHub repo: `mahmoud1425/campus-maintenance-reporter` (أو Fork الناشر) |
| Branch | `main` (بعد دمج كل PRs الـ Sprint) |
| Runtime | Docker (بيتكشف تلقائيًا من الـ Dockerfile) |
| Instance type | Free — 0.1 CPU / 512 MB |
| Environment variables | لا شيء إجباري (`SECRET_KEY` و `DATABASE` ليهم قيم افتراضية في الكود) |
| Health check path | `/health` |

## خطوات النشر (يوم الإصدار)
1. التأكد إن CI على `main` أخضر وكل PRs الـ Sprint مدموجة.
2. Render Dashboard > New > Web Service > اختيار الريبو والـ Branch = `main`.
3. تأكيد Runtime = Docker والخطة Free، وإضافة الكارت لو اتطلب للتحقق.
4. Deploy ومتابعة الـ Build log لحد ما الحالة تبقى **Live**.
5. التحقق: فتح اللينك العام، ثم `/health`، ثم تسجيل الدخول بحساب تجريبي وعمل بلاغ ومتابعته لحد Fixed (نفس رحلة الـ Demo).
6. تحديث سطر **Live app** في `README.md` باللينك العام (PR منفصل باسم Mahmoud Ashour).
7. إصدار **v1.0**: من GitHub > Releases > Create release — Tag = `v1.0` على `main` بعد خطوة 5، وعنوانه "Campus Maintenance Reporter v1.0" مع ملخص قصص الـ MVP اللي دخلت.
8. تحديث Jira: ربط لينك النشر بتعليق على قصص الـ Sprint وإعلان اللينك في جروب التيم.

## ملاحظات تشغيل
- الخطة المجانية بتنام بعد الخمول — أول فتح بعد النوم بياخد لحد دقيقة. يوم الـ Demo: افتح اللينك قبل العرض بـ 5 دقائق.
- قاعدة البيانات SQLite محلية جوه الحاوية — البيانات بتتصفر مع كل إعادة نشر. دي نسخة Demo ببيانات تجريبية بس، فده مقبول ومذكور في الـ README.
- الرجوع (Rollback): من Render > الخدمة > Deploys > اختار آخر Deploy ناجح واعمل Rollback، أو أعد نشر آخر Commit أخضر على `main`.
