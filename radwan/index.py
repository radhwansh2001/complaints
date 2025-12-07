from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, send_from_directory
from werkzeug.utils import secure_filename
import os
import threading
import time
import json
from datetime import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# سنستخدم JSON للتخزين فقط
DB_TYPE = 'json'

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# إعداد مجلد الرفع
UPLOAD_FOLDER = 'uploads'
ALLOWED_IMAGE_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
ALLOWED_VIDEO_EXTENSIONS = {'mp4', 'avi', 'mov', 'webm'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# إعدادات الاتصال بالسيرفر (قديمة - لا تُستخدم)
db_host = 'localhost'
db_user = 'root'
db_password = 'qnas'
db_name = 'complaints_db'

# ملف JSON للتخزين
DATA_FILE = 'complaints_data.json'

# إعدادات البريد الإلكتروني
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587
SENDER_EMAIL = 'your-email@gmail.com'  # غيّر هذا لبريدك
SENDER_PASSWORD = 'your-app-password'  # استخدم App Password من Gmail

def load_complaints_from_json():
    """تحميل البيانات من ملف JSON"""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []

def save_complaints_to_json(data):
    """حفظ البيانات في ملف JSON"""
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except:
        return False

def send_deletion_email(recipient_email, complaint_type, complaint_id):
    """إرسال رسالة بريد إلكترونية عند حذف الشكوى أو الاقتراح"""
    try:
        # إنشاء الرسالة
        subject = f"تم حذف {complaint_type}"
        
        body = f"""
        <html>
        <body dir="rtl">
            <h2>تنبيه: تم حذف {complaint_type}</h2>
            <p>السلام عليكم ورحمة الله وبركاته،</p>
            <p>نود إبلاغك بأنه تم حذف {complaint_type} الخاص بك من النظام.</p>
            <p><strong>رقم الطلب:</strong> {complaint_id}</p>
            <p>إذا كان لديك أي استفسارات، يرجى التواصل معنا.</p>
            <br>
            <p>مع أطيب التحيات،</p>
            <p><strong>فريق موقع الشكاوى والاقتراحات</strong></p>
            <p>جامعة الموصل</p>
        </body>
        </html>
        """
        
        # إنشاء رسالة البريد
        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From'] = SENDER_EMAIL
        msg['To'] = recipient_email
        
        # إضافة المحتوى
        part = MIMEText(body, 'html', 'utf-8')
        msg.attach(part)
        
        # إرسال البريد
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)
        
        print(f"Email sent successfully to {recipient_email}")
        return True
        
    except Exception as e:
        print(f"Error sending email: {e}")
        return False

def get_db_connection():
    """This function is not used - we use JSON storage"""
    return None

def initialize_database():
    """Initialize using JSON file storage"""
    print("Using JSON file storage for complaints")
    if not os.path.exists(DATA_FILE):
        save_complaints_to_json([])
    return True

def allowed_file(filename, allowed_exts):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_exts

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        try:
            type_ = request.form.get('type')
            name = request.form.get('name')
            college = request.form.get('college')
            department = request.form.get('department')
            role = request.form.get('role')
            email = request.form.get('email')
            message = request.form.get('message')

            image = request.files.get('image-upload')
            video = request.files.get('video-upload')

            image_filename = None
            video_filename = None

            if image and allowed_file(image.filename, ALLOWED_IMAGE_EXTENSIONS):
                image_filename = secure_filename(image.filename)
                image.save(os.path.join(app.config['UPLOAD_FOLDER'], image_filename))

            if video and allowed_file(video.filename, ALLOWED_VIDEO_EXTENSIONS):
                video_filename = secure_filename(video.filename)
                video.save(os.path.join(app.config['UPLOAD_FOLDER'], video_filename))

            if DB_TYPE == 'mysql':
                conn = get_db_connection()
                if conn:
                    cursor = conn.cursor()
                    query = """
                        INSERT INTO complaints 
                        (type, name, college, department, role, email, message, image_filename, video_filename, created_at)
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
                    """
                    cursor.execute(query, (type_, name, college, department, role, email, message, image_filename, video_filename))
                    conn.commit()
                    cursor.close()
                    conn.close()
                    flash('تم إرسال الطلب بنجاح!', 'success')
                else:
                    flash('خطأ في الاتصال بقاعدة البيانات.', 'danger')
            else:
                # حفظ في JSON
                from datetime import datetime
                data = load_complaints_from_json()
                new_complaint = {
                    'id': len(data) + 1,
                    'type': type_,
                    'name': name,
                    'college': college,
                    'department': department,
                    'role': role,
                    'email': email,
                    'message': message,
                    'image_filename': image_filename,
                    'video_filename': video_filename,
                    'created_at': datetime.now().isoformat()
                }
                data.append(new_complaint)
                if save_complaints_to_json(data):
                    flash('تم إرسال الطلب بنجاح!', 'success')
                else:
                    flash('خطأ في حفظ البيانات.', 'danger')
                
        except Exception as e:
            print(f"Error: {e}") 
            flash('حدث خطأ أثناء حفظ البيانات.', 'danger')

        return redirect(url_for('index'))

    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/requests')
def api_requests():
    try:
        if DB_TYPE == 'mysql':
            conn = get_db_connection()
            if not conn:
                return jsonify([])
                
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM complaints ORDER BY created_at DESC")
            requests = cursor.fetchall()
            cursor.close()
            conn.close()
        else:
            requests = load_complaints_from_json()
            requests.reverse()  # ترتيب عكسي حسب التاريخ
        
        # تنسيق مسارات الصور لتعمل في الفرونت إند
        for r in requests:
            if r.get('image_filename'):
                r['image'] = url_for('uploaded_file', filename=r['image_filename'])
            else:
                r['image'] = None
                
            if r.get('video_filename'):
                r['video'] = url_for('uploaded_file', filename=r['video_filename'])
            else:
                r['video'] = None
                
        return jsonify(requests)
    except Exception as e:
        print(f"Database Error: {e}")
        return jsonify([])

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/api/delete/<int:request_id>', methods=['DELETE'])
def delete_request(request_id):
    """حذف شكوى أو اقتراح من البيانات وإرسال بريد إلكتروني للمستخدم"""
    try:
        data = load_complaints_from_json()
        
        # البحث عن الطلب
        complaint_to_delete = None
        for r in data:
            if r['id'] == request_id:
                complaint_to_delete = r
                break
        
        if complaint_to_delete:
            # حذف الطلب
            data = [r for r in data if r['id'] != request_id]
            
            if save_complaints_to_json(data):
                # إرسال البريد الإلكتروني في خيط منفصل حتى لا يؤخر الرد
                email_thread = threading.Thread(
                    target=send_deletion_email,
                    args=(complaint_to_delete['email'], complaint_to_delete['type'], request_id)
                )
                email_thread.daemon = True
                email_thread.start()
                
                return jsonify({'success': True, 'message': 'تم حذف الطلب بنجاح وإرسال بريد للمستخدم'})
            else:
                return jsonify({'success': False, 'message': 'فشل في حفظ البيانات'}), 500
        else:
            return jsonify({'success': False, 'message': 'الطلب غير موجود'}), 404
            
    except Exception as e:
        print(f"Delete Error: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500

if __name__ == '__main__':
    # استدعاء دالة تهيئة قاعدة البيانات قبل تشغيل السيرفر
    print("=" * 60)
    print("Flask Application Starting")
    print("=" * 60)
    
    print("Initializing database...")
    db_initialized = initialize_database()
    if db_initialized:
        print("Database initialized successfully")
    else:
        print("Database initialization failed - app will run without database")
    
    print()
    print("Starting Flask server...")
    print("Application available at: http://127.0.0.1:5000")
    print("-" * 60)
    app.run(debug=True, host='127.0.0.1', port=5000, use_reloader=False)