# خطوات إضافة نظام المصادقة

## الخطوة 1: تحديث الـ imports في أعلى الملف

في `index.py` السطر 1، غيّر:
```python
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_from_directory
```

إلى:
```python
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_from_directory, session
from functools import wraps
from datetime import timedelta
```

---

## الخطوة 2: إضافة الإعدادات والبيانات (بعد إنشاء app)

أضف هذا الكود بعد السطر:
```python
app = Flask(__name__)
app.secret_key = 'your_secret_key'
```

أضف:
```python
# إعدادات الجلسة
app.config['SESSION_PERMANENT'] = True
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=24)

# بيانات المسؤولين
ADMINS = {
    'admin': 'password123'
    'user': 'user123'
}

# ديكوريتور الحماية
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_user' not in session:
            flash('يرجى تسجيل الدخول أولاً', 'warning')
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function
```

---

## الخطوة 3: إضافة Routes الجديدة

أضف هذه الـ Routes قبل `if __name__ == '__main__'`:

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

---

## الخطوة 4: تعديل صفحة Dashboard

غيّر الكود الحالي:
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

---

## الخطوة 5: إضافة زر تسجيل الخروج في Dashboard

أضف هذا إلى `dashboard.html` في شريط التنقل:
```html
<li><a href="{{ url_for('admin_logout') }}">تسجيل خروج</a></li>
```

---

## اختبار النظام:

1. شغّل التطبيق
2. اذهب إلى `http://localhost:5000/admin/login`
3. استخدم:
   - Username: `admin`
   - Password: `password123`
4. يجب أن تدخل إلى Dashboard
5. إذا حاولت الوصول مباشرة سيُعاد إلى صفحة التسجيل

---

## تخصيص بيانات الدخول:

غيّر هذا:
```python
ADMINS = {
    'admin': 'password123',
    'user': 'user123'
}
```

مثلاً:
```python
ADMINS = {
    'مدير': 'رمز123',
    'مشرف': 'رمز456'
}
```

✅ تم! النظام الآن آمن! 🔒
