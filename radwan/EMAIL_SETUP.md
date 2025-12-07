# كيفية إعداد البريد الإلكتروني في التطبيق

## الخطوات المطلوبة:

### 1. إذا كنت تستخدم Gmail:

#### أ. تفعيل المصادقة ذات العاملين (2FA):
1. اذهب إلى https://myaccount.google.com/
2. اختر "الأمان" من القائمة الجانبية
3. فعّل المصادقة ذات العاملين

#### ب. إنشاء كلمة مرور التطبيق (App Password):
1. اذهب إلى https://myaccount.google.com/apppasswords
2. اختر "Mail" و"Windows Computer"
3. ستحصل على كلمة مرور مكونة من 16 حرف

### 2. تعديل البريد وكلمة المرور في `index.py`:

```python
# في السطرين 26-27:
SENDER_EMAIL = 'your-email@gmail.com'  # بريدك
SENDER_PASSWORD = 'xxxx xxxx xxxx xxxx'  # كلمة المرور من الخطوة 2
```

### 3. إذا كنت تستخدم بريد آخر:

غيّر إعدادات SMTP:
```python
SMTP_SERVER = 'smtp.your-email-provider.com'  # خادم SMTP الخاص بك
SMTP_PORT = 587  # منفذ SMTP
```

## ملاحظات أمان:

⚠️ **لا تضع بيانات البريد مباشرة في الكود**

الطريقة الآمنة الأفضل:
```python
import os
SENDER_EMAIL = os.environ.get('SENDER_EMAIL')
SENDER_PASSWORD = os.environ.get('SENDER_PASSWORD')
```

ثم استخدم متغيرات البيئة.

## ماذا يحدث عند الحذف:

✓ يتم حذف الشكوى/الاقتراح من قاعدة البيانات
✓ يتم إرسال بريد إلكتروني للمرسل يخبره بالحذف
✓ الإرسال يتم في خيط منفصل حتى لا يبطئ التطبيق
