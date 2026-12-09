# دليل الفريق (Team 14) - اقرأه الأول

## المشروع في جملة
تطبيق ويب: الطالب يبلّغ عن عطل، مسؤول الصيانة (الـ Dispatcher) يحدد الأولوية ويعيّن **فني واحد**، والفني يحرّك البلاغ خطوة خطوة لحد Closed.
**الـ Key Rules** (في `src/rules.py`): الحالة تمشي بالترتيب `New → Assigned → In Progress → Fixed → Closed`
ومينفعش تتخطى خطوة (يعني البلاغ مينفعش يتقفل قبل ما يبقى Fixed)، ومين غير الفني المعيّن ميقدرش يغيّرها.
والقاعدة التانية: البلاغ الـ Urgent اللي يعدي عليه أكتر من ساعتين من غير ما يتعيّن له فني بيبقى **Overdue** وبيظهر مميز بالأحمر.

## إيه اللي اتضاف (تحديث المواصفة)
- **الأولوية (Priority)**: كل بلاغ ليه أولوية Low / Normal / Urgent (الافتراضي Normal)، والـ Dispatcher بس هو اللي يقدر يغيّرها من صفحة البلاغ، والقايمة بتترتب Urgent الأول وبعدين Normal وبعدين Low.
- **الـ Overdue**: دالة `is_overdue` في `rules.py` بتحسبها من وقت إنشاء البلاغ (`created_at`)، والبلاغ المتأخر بيظهر بشارة OVERDUE حمرا في القايمة وصفحة البلاغ.
- **صورة العطل**: نموذج البلاغ بقى يقبل صورة اختيارية (JPG/PNG بس، لحد 5MB)، بتتخزن في `data/uploads/` وبتظهر في صفحة البلاغ.
- **المبنى والغرفة**: خانة الـ Location الواحدة اتقسمت لخانتين منفصلين: Building و Room.
- **تعديل أسماء حسب الـ brief**: الحالة `Open` بقت `New`، و`Resolved` بقت `Fixed`، ودور `admin` بقى اسمه `dispatcher` (نفس الصلاحيات: يشوف الكل، يحدد الأولوية، يعيّن الفني).
- **أسماء المستخدمين**: بقت بأسماء أعضاء فريق 14 الحقيقيين بدل الأسماء التجريبية: `mahmoud` (Mahmoud Mohamed — الـ Dispatcher)، `ahmed_ehab` (Ahmed Ehab Makram — فني)، `hisham` (Hisham Magdy — فني)، `mohamed_osama` (Mohamed Osama — Reporter)، `mahmoud_ashour` (Mahmoud Ashour — Reporter).

## مين مسؤول عن إيه (كل واحد لازم يعمل commits + Pull Request باسمه)
| العضو | الدور | يعمل إيه (ملفات يعمل فيها commit بنفسه) |
|---|---|---|
| Mahmoud Mohamed | PO | `docs/project/backlog.md` + vision + الـ Given-When-Then في Jira، `features/report_ticket.feature`، تعديلات صفحة إنشاء البلاغ |
| Ahmed Ehab | SM | Jira كله (sprints، goals، burndown)، `retro-4.md`، `feedback.md`، `ai-log.md`، sprint reviews |
| Mohamed osama | Dev | `features/assign_ticket.feature` + الخطوات + tests الـ assignment (`tests/test_app.py`, `test_rules.py`) |
| Hisham magdy | Dev | `features/status_flow.feature` + tests تغيير الحالة، تحسينات صفحة التذكرة |
| Mahmoud Ashour | CI/CD | `ci.yml`, `Dockerfile`, الـ deploy على Render، tag `v1.0`، الـ README |

> الأفضل كل واحد يضيف **تحسين صغير حقيقي** بإيده (مثلاً فلتر بالحالة US-08، أو رسالة أوضح، أو test جديد)
> علشان يبقى عنده commit يشرحه. اللي معندوش code merged بياخد صفر في Engineering Quality.

## الخطوات بالترتيب
1. **Mahmoud Mohamed**: يعمل repo جديد أو يستخدم الحالي، يفك الـ zip جوه، ويعمل
   `git add . && git commit -m "Add project skeleton"` ثم `git push`. وبعدها يضيف الأعضاء + الدكتورة + التا كـ collaborators.
2. **الكل**: `git clone` + `pip install -r requirements.txt` + تشغيل `pytest` و`behave` عندهم.
3. **Ahmed**: يعمل Jira project (Scrum)، يضيف الدكتورة والتا، ويدخل الـ 19 story من `backlog.md`
   (+ Given-When-Then في الـ description). يعمل Sprints ويسجّل goal لكل واحد، ويحرّك الـ stories بين Done.
4. **كل واحد**: branch جديد باسمه (`git checkout -b feature/اسمك-حاجة`)، تعديل صغير + test،
   `git push`، يفتح **Pull Request** على GitHub، وواحد تاني يعمل review ويـ merge.
5. **Ashour**: يعمل deploy على Render (Web Service → Docker)، ويحط الرابط في README وفي الفورم.
6. **اتنين منكم**: يجرّبوا التطبيق مع **3 ناس حقيقيين** ويكتبوا كلامهم الفعلي في `feedback.md`،
   ويعملوا تغيير واحد على الأقل بسبب الـ feedback (Backlog أو كود).
7. **Ahmed**: retro حقيقي ويكتب `retro-4.md`. **Ashour**: GitHub → Releases → tag `v1.0`.
8. اتمرنوا على الـ demo 10 دقايق، وكل واحد يتكلم.

## تجهيز الأسئلة الفردية (افهم دول)
- **الـ flow**: `webapp.py` فيه الـ routes (تستقبل الطلب)، `rules.py` فيه القواعد (تقرر مسموح ولا لأ)، `db.py` بيتعامل مع SQLite.
- **ليه rules.py منفصل؟** علشان نختبره بـ unit tests من غير Flask (TDD).
- **TDD**: اكتب test بيفشل، اكتب الكود يخلّيه ينجح، حسّن الكود.
- **Gherkin/BDD**: `features/*.feature` بصيغة Given-When-Then، والـ steps في `features/steps/` بتشغّلها (behave).
- **CI**: `ci.yml` بيشغل flake8 (linter) + pytest (coverage ≥ 80%) + behave على كل push وPR.
- **DoD**: ملف `definition-of-done.md`، شرط إن الـ story تتعتبر خلصت.
- **Estimation**: story points بـ Fibonacci، الأصعب = رقم أكبر.
- **استخدام الـ AI**: سجّلوه في `docs/ai-log.md` بصدق.

## تنبيهات
- **متألفوش** feedback ولا تواريخ، الـ commit history وJira بيتراجعوا.
- متعملوش commit واحد كبير في الآخر. اشتغلوا commits صغيرة.
- الـ login بدون password (test data فقط) وده مقصود، وبتقدروا تقولوه في الـ Q&A.
