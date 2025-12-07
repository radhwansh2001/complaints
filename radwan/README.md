# موقع الشكاوى والاقتراحات

تطبيق Flask لتقديم الشكاوى والاقتراحات مع نظام إدارة.

## المتطلبات

- Python 3.7+
- Flask 3.1.2
- Werkzeug 3.1.4

## التثبيت والتشغيل

### 1. استنساخ المشروع أو تنزيله

```bash
cd complaints-system
```

### 2. إنشاء بيئة افتراضية (اختياري لكن موصى به)

```bash
python -m venv venv
source venv/bin/activate  # على Linux/Mac
venv\Scripts\activate  # على Windows
```

### 3. تثبيت المكتبات

```bash
pip install -r requirements.txt
```

### 4. تشغيل التطبيق

```bash
python index.py
```

التطبيق سيكون متاحاً على: `http://localhost:5000`

## الهيكل

```
radwan/
├── index.py              # التطبيق الرئيسي
├── requirements.txt      # المكتبات المطلوبة
├── templates/
│   ├── index.html       # صفحة تقديم الشكاوى
│   └── dashboard.html   # لوحة التحكم
├── static/
│   ├── index.css        # التنسيقات
│   ├── index.js         # معالجة النموذج
│   └── dashboard.js     # معالجة لوحة التحكم
├── uploads/             # المجلد لرفع الملفات
└── complaints_data.json # ملف البيانات (ينشأ تلقائياً)
```

## الميزات

✓ تقديم الشكاوى والاقتراحات
✓ رفع صور وفيديوهات
✓ لوحة تحكم لمشاهدة الطلبات
✓ فلترة حسب نوع الطلب
✓ تخزين البيانات في JSON

## الملاحظات الأمنية

⚠️ في بيئة الإنتاج:
- استخدم WSGI server مثل Gunicorn أو uWSGI
- استخدم HTTPS بدلاً من HTTP
- حدث Secret Key إلى قيمة عشوائية قوية
- استخدم قاعدة بيانات بدلاً من JSON

## الترخيص

جميع الحقوق محفوظة
