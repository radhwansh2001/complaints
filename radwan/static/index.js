document.addEventListener('DOMContentLoaded', function () {
    const form = document.querySelector('.form1');
    const roleSelect = document.getElementById('role');
    const collegeSelect = document.getElementById('college');

    // إخفاء/إظهار الكلية والقسم حسب الصفة
    function toggleCollegeAndDepartment() {
        const collegeGroup = document.querySelector('[data-group="college"]');
        const departmentGroup = document.querySelector('[data-group="department"]');
        
        if (roleSelect.value === 'زائر') {
            collegeGroup.style.display = 'none';
            departmentGroup.style.display = 'none';
            // إزالة الـ required
            collegeGroup.querySelector('select').required = false;
            departmentGroup.querySelector('select').required = false;
        } else {
            collegeGroup.style.display = 'block';
            departmentGroup.style.display = 'block';
            // إضافة الـ required
            collegeGroup.querySelector('select').required = true;
            departmentGroup.querySelector('select').required = true;
        }
        
        // تطبيق قواعد الكلية
        toggleDepartmentByCollege();
    }
    
    // إخفاء/إظهار الأقسام حسب الكلية
    function toggleDepartmentByCollege() {
        const departmentGroup = document.querySelector('[data-group="department"]');
        const departmentSelect = departmentGroup.querySelector('select');
        
        if (collegeSelect.value === 'الطب') {
            departmentGroup.style.display = 'none';
            departmentSelect.required = false;
        } else if (roleSelect.value !== 'زائر') {
            departmentGroup.style.display = 'block';
            departmentSelect.required = true;
        }
    }
    
    // إضافة data attribute للتعريف
    document.querySelectorAll('label').forEach(label => {
        if (label.textContent.includes('اسم الكلية')) {
            label.closest('.form-group').setAttribute('data-group', 'college');
        }
        if (label.textContent.includes('اسم القسم')) {
            label.closest('.form-group').setAttribute('data-group', 'department');
        }
    });
    
    roleSelect.addEventListener('change', toggleCollegeAndDepartment);
    collegeSelect.addEventListener('change', toggleDepartmentByCollege);
    
    // تشغيل الدالة عند تحميل الصفحة
    toggleCollegeAndDepartment();

    form.addEventListener('submit', function (e) {
        // تحقق من الحقول المطلوبة
        const name = document.getElementById('name').value.trim();
        const email = document.getElementById('email').value.trim();
        const message = document.getElementById('message').value.trim();
        const college = document.getElementById('college').value;
        const department = document.getElementById('department').value;
        const role = document.getElementById('role').value;

        // تحقق من الكلية والقسم حسب الشروط
        if (!name || !email || !message || !role) {
            alert('يرجى تعبئة جميع الحقول المطلوبة.');
            e.preventDefault();
            return;
        }

        if (role !== 'زائر' && !college) {
            alert('يرجى تعبئة جميع الحقول المطلوبة.');
            e.preventDefault();
            return;
        }

        if (role !== 'زائر' && college !== 'الطب' && !department) {
            alert('يرجى تعبئة جميع الحقول المطلوبة.');
            e.preventDefault();
            return;
        }

        // تحقق من صيغة البريد الإلكتروني
        const emailPattern = /@gmail.com$/;
        if (!emailPattern.test(email)) {
            alert('يرجى إدخال بريد إلكتروني صحيح.');
            e.preventDefault();
            return;
        }

        // تحقق من حجم الصورة والفيديو (اختياري)
        const imageInput = document.getElementById('image-upload');
        const videoInput = document.getElementById('video-upload');
        if (imageInput.files[0] && imageInput.files[0].size > 5 * 1024 * 1024) {
            alert('حجم الصورة يجب أن لا يتجاوز 5 ميجابايت.');
            e.preventDefault();
            return;
        }
        if (videoInput.files[0] && videoInput.files[0].size > 20 * 1024 * 1024) {
            alert('حجم الفيديو يجب أن لا يتجاوز 20 ميجابايت.');
            e.preventDefault();
            return;
        }
    });
});