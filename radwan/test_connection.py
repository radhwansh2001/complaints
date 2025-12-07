import mysql.connector
from mysql.connector import Error
import sys

# إعدادات الاتصال
db_host = 'localhost'
db_user = 'root'
db_password = 'qnas'
db_name = 'complaints_db'

print("=" * 60)
print("تشخيص مشكلة الاتصال بقاعدة البيانات")
print("=" * 60)
print()

# الخطوة 1: التحقق من بيانات الاتصال
print("الخطوة 1: بيانات الاتصال:")
print(f"  Host: {db_host}")
print(f"  User: {db_user}")
print(f"  Password: {'*' * len(db_password)}")
print(f"  Database: {db_name}")
print()

# الخطوة 2: محاولة الاتصال بدون قاعدة بيانات
print("الخطوة 2: محاولة الاتصال بـ MySQL Server...")
try:
    conn = mysql.connector.connect(
        host=db_host,
        user=db_user,
        password=db_password,
        connection_timeout=5
    )
    print("✓ نجح الاتصال بـ MySQL Server")
    conn.close()
except Error as e:
    print(f"✗ فشل الاتصال: {e}")
    print(f"   رقم الخطأ: {e.errno}")
    sys.exit(1)

print()

# الخطوة 3: محاولة الاتصال مع قاعدة البيانات
print("الخطوة 3: محاولة الاتصال بقاعدة البيانات...")
try:
    conn = mysql.connector.connect(
        host=db_host,
        user=db_user,
        password=db_password,
        database=db_name,
        connection_timeout=5
    )
    print(f"✓ نجح الاتصال بقاعدة البيانات '{db_name}'")
    
    # التحقق من الجداول
    cursor = conn.cursor()
    cursor.execute("SHOW TABLES")
    tables = cursor.fetchall()
    print(f"  الجداول الموجودة: {[t[0] for t in tables] if tables else 'لا توجد جداول'}")
    
    cursor.close()
    conn.close()
except Error as e:
    print(f"✗ فشل الاتصال: {e}")
    print(f"   رقم الخطأ: {e.errno}")
    
    if e.errno == 1045:
        print("   السبب: بيانات الدخول غير صحيحة (اسم مستخدم أو كلمة مرور)")
    elif e.errno == 2003:
        print("   السبب: لا يمكن الاتصال بخادم MySQL (قد لا يكون مشغلاً)")
    elif e.errno == 1049:
        print("   السبب: قاعدة البيانات غير موجودة")
    
    sys.exit(1)

print()
print("=" * 60)
print("جميع الاختبارات نجحت! ✓")
print("=" * 60)
