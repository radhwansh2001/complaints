document.addEventListener('DOMContentLoaded', function () {
    const tableBody = document.getElementById('requests-table-body');
    const filterType = document.getElementById('filter-type');

    function renderTable(requests, filter) {
        tableBody.innerHTML = '';
        requests.filter(r => filter === 'all' || r.type === filter)
            .forEach(r => {
                const tr = document.createElement('tr');
                tr.innerHTML = `
                    <td>${r.id}</td>
                    <td>${r.type}</td>
                    <td>${r.name}</td>
                    <td>${r.college}</td>
                    <td>${r.department}</td>
                    <td>${r.role}</td>
                    <td>${r.email}</td>
                    <td>${r.message}</td>
                    <td>${r.image ? `<img src="${r.image}" alt="صورة">` : '-'}</td>
                    <td>${r.video ? `<video src="${r.video}" controls></video>` : '-'}</td>
                    <td>${r.created_at}</td>
                    <td>
                        <button class="action-btn delete-btn" data-id="${r.id}">حذف</button>
                    </td>
                `;
                tableBody.appendChild(tr);
            });
        
        // إضافة مستمع الأحداث لأزرار الحذف
        document.querySelectorAll('.delete-btn').forEach(btn => {
            btn.addEventListener('click', function() {
                const id = this.getAttribute('data-id');
                deleteRequest(id);
            });
        });
    }

    // دالة حذف الشكوى أو الاقتراح
    function deleteRequest(id) {
        if (confirm('هل أنت متأكد من حذف هذا الطلب؟')) {
            fetch(`/api/delete/${id}`, {
                method: 'DELETE',
                headers: {
                    'Content-Type': 'application/json'
                }
            })
            .then(res => res.json())
            .then(data => {
                if (data.success) {
                    alert('تم حذف الطلب بنجاح');
                    fetchRequests(); // إعادة تحميل البيانات
                } else {
                    alert('فشل حذف الطلب: ' + data.message);
                }
            })
            .catch(error => {
                console.error('Error:', error);
                alert('حدث خطأ أثناء حذف الطلب');
            });
        }
    }

    let requestsData = [];
    function fetchRequests() {
        fetch('/api/requests')
            .then(res => res.json())
            .then(data => {
                requestsData = data;
                renderTable(requestsData, filterType.value);
            });
    }

    filterType.addEventListener('change', function () {
        renderTable(requestsData, this.value);
    });

    fetchRequests();
});