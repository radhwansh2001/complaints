# نظام مصادقة Dashboard - دليل التثبيت

## الخطوات المطلوبة:

### 1. إضافة الكود إلى `index.py`

انسخ المحتوى من ملف `AUTH_CODE.py` وأضفه إلى `index.py`:

**الأسطر التي يجب إضافتها في البداية (مع الـ imports):**
```python
from flask import session
from functools import wraps
from datetime import timedelta
```

**بعد إنشاء Flask app مباشرة (بعد السطر 15):**
```python
app.config['SESSION_PERMANENT'] = True
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=24)

ADMINS = {
    'admin': 'password123',  # غيّر كلمة المرور
    'user': 'user123'        # غيّر كلمة المرور
}

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_user' not in session:
            flash('يرجى تسجيل الدخول أولاً', 'warning')
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function
```

**قبل `if __name__ == '__main__'`:**
```python
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username in ADMINS and ADMINS[username] == password:
            session['admin_user'] = username
            session.permanent = True
            flash(f'مرحباً {username}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('اسم المستخدم أو كلمة المرور غير صحيحة', 'danger')
    
    return render_template('admin_login.html')

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_user', None)
    flash('تم تسجيل الخروج بنجاح', 'info')
    return redirect(url_for('index'))
```

### 2. تعديل دالة Dashboard

غيّر دالة Dashboard من:
```python
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')
```

إلى:
```python
@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')
```

### 3. ملف HTML لتسجيل الدخول

تم إنشاء ملف `admin_login.html` في مجلد `templates`

### 4. تعديل بيانات المسؤولين

غيّر بيانات الدخول في `ADMINS`:
```python
ADMINS = {
    'your-username': 'your-password',
    'another-user': 'another-password'
}
```

## الاستخدام:

### الدخول إلى Dashboard:
1. اذهب إلى `http://localhost:5000/admin/login`
2. أدخل اسم المستخدم وكلمة المرور
3. ستُعاد للـ Dashboard

### الخروج من Dashboard:
اضغط على رابط تسجيل الخروج (سيكون موجود في Dashboard)

## ملاحظات أمان:

⚠️ **هذا النظام آمن نسبياً لكن في الإنتاج:**
- استخدم HTTPS بدلاً من HTTP
- خزن كلمات المرور بشكل مشفر (bcrypt أو argon2)
- استخدم قاعدة بيانات للمستخدمين بدلاً من القاموس
- أضف حماية CSRF
- استخدم JWT tokens بدلاً من Sessions

## المسارات الجديدة:

| المسار | الوصف |
|-------|-------|
| `/admin/login` | صفحة تسجيل الدخول |
| `/dashboard` | لوحة التحكم (محمية) |
| `/admin/logout` | تسجيل الخروج |

## مدة جلسة المستخدم:

- مدة الجلسة: 24 ساعة
- يتم حفظها تلقائياً عند تسجيل الدخول

استمتع بـ Dashboard الآمن! 🔒
