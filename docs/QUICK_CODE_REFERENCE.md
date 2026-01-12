# 📖 دليل الكود السريع
## Quick Code Reference Guide

---

## 1️⃣ استخدام متغيرات الخط

### استيراد الخطوط (بالفعل مضمن في text-clarity.css)
```html
<!-- في رأس الصفحة - موجود بالفعل -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
```

### استخدام متغيرات الخط في CSS
```css
/* جديد في text-clarity.css */
:root {
    --font-main: 'Poppins', Arial, sans-serif;
    --font-light: 300;
    --font-normal: 400;
    --font-medium: 500;
    --font-semibold: 600;
    --font-bold: 700;
    --font-extrabold: 800;
    --font-black: 900;
}

/* الاستخدام */
body {
    font-family: var(--font-main);
    font-weight: var(--font-normal);
}

h1 {
    font-family: var(--font-main);
    font-weight: var(--font-bold);
}

button {
    font-family: var(--font-main);
    font-weight: var(--font-semibold);
}
```

---

## 2️⃣ فئات النصوص الموحدة

### استخدام في HTML

#### النصوص على خلفيات داكنة
```html
<!-- نص أساسي (أبيض 100%) - للعناوين والنصوص الرئيسية -->
<p class="text-on-dark">هذا نص أساسي</p>

<!-- نص ثانوي (أبيض 85%) - للمعلومات الإضافية -->
<p class="text-on-dark-secondary">معلومات إضافية</p>

<!-- نص ثالثي (أبيض 70%) - للمزيد من التفاصيل -->
<p class="text-on-dark-tertiary">تفاصيل إضافية</p>

<!-- نص مخفف (أبيض 60%) - للتلميحات -->
<p class="text-on-dark-muted">تلميح أو مساعدة</p>
```

#### النصوص على خلفيات فاتحة
```html
<!-- نص أساسي على فاتح -->
<p class="text-on-light">هذا نص على خلفية فاتحة</p>

<!-- نص ثانوي على فاتح -->
<p class="text-on-light-secondary">معلومات إضافية</p>
```

### في CSS
```css
.card-title {
    color: #ffffff;
    font-weight: 700;
    /* أو استخدم .text-on-dark */
}

.card-description {
    color: rgba(255, 255, 255, 0.85);
    font-weight: 400;
    /* أو استخدم .text-on-dark-secondary */
}
```

---

## 3️⃣ أنماط الأزرار

### الزر الذهبي الأساسي
```html
<button class="btn btn-gold-gradient">انقر هنا</button>
```

```css
/* في text-clarity.css */
.btn-gold-gradient {
    background: linear-gradient(135deg, #D4AF37 0%, #FFD700 50%, #B8941F 100%);
    color: #000000 !important;
    font-weight: var(--font-bold);
    font-family: var(--font-main);
    padding: 0.75rem 1.5rem;
    border: none;
    border-radius: 4px;
    cursor: pointer;
    transition: all 0.3s ease;
}

.btn-gold-gradient:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(212, 175, 55, 0.4);
}
```

### زر الخطوط الذهبية
```html
<button class="btn btn-outline-gold">خيار بديل</button>
```

```css
.btn-outline-gold {
    background: transparent;
    color: var(--primary-gold, #D4AF37) !important;
    border: 2px solid var(--primary-gold, #D4AF37);
    font-weight: var(--font-semibold);
    padding: 0.75rem 1.5rem;
    border-radius: 4px;
    cursor: pointer;
    transition: all 0.3s ease;
}

.btn-outline-gold:hover {
    background: rgba(212, 175, 55, 0.1);
}
```

### زر النجاح (أخضر)
```html
<button class="btn btn-success">موافق</button>
```

```css
.btn-success {
    background: #10b981 !important;
    color: #ffffff !important;
    font-weight: var(--font-semibold);
}
```

### زر الخطر (أحمر)
```html
<button class="btn btn-danger">حذف</button>
```

```css
.btn-danger {
    background: #ef4444 !important;
    color: #ffffff !important;
    font-weight: var(--font-semibold);
}
```

### زر المعلومات (أزرق)
```html
<button class="btn btn-info">معلومات</button>
```

```css
.btn-info {
    background: #17a2b8 !important;
    color: #ffffff !important;
    font-weight: var(--font-semibold);
}
```

---

## 4️⃣ فئات الوزن

### استخدام في HTML
```html
<!-- وزن خفيف -->
<p class="fw-light">نص خفيف</p>

<!-- وزن عادي -->
<p class="fw-normal">نص عادي</p>

<!-- وزن متوسط -->
<p class="fw-medium">نص متوسط</p>

<!-- وزن شبه غامق -->
<p class="fw-semibold">نص شبه غامق</p>

<!-- وزن غامق -->
<p class="fw-bold">نص غامق</p>

<!-- وزن أسود -->
<p class="fw-black">نص أسود</p>
```

### في CSS (بديل)
```css
.header {
    font-weight: var(--font-bold);      /* 700 */
}

.label {
    font-weight: var(--font-semibold);  /* 600 */
}

.body-text {
    font-weight: var(--font-normal);    /* 400 */
}

.hint-text {
    font-weight: var(--font-light);     /* 300 */
}
```

---

## 5️⃣ ارتفاعات الأسطر

### استخدام في CSS
```css
/* للعناوين - مضغوط */
h1, h2, h3 {
    line-height: var(--line-height-tight);  /* 1.2 */
}

/* للنصوص العادية - معياري */
p, body {
    line-height: var(--line-height-normal); /* 1.5 */
}

/* للنصوص الطويلة - مرتاح */
.long-text, article {
    line-height: var(--line-height-relaxed); /* 1.8 */
}
```

---

## 6️⃣ تباعد الحروف

### استخدام في CSS
```css
/* للعناوين - محكم قليلاً */
h1, h2 {
    letter-spacing: var(--letter-spacing-tight);  /* -0.02em */
}

/* للنصوص العادية - معياري */
p, body {
    letter-spacing: var(--letter-spacing-normal); /* 0 */
}

/* للنصوص المركزة - واسع */
.emphasized {
    letter-spacing: var(--letter-spacing-wide);   /* 0.05em */
}

/* للنصوص البارزة - واسع جداً */
.heading-caps {
    letter-spacing: var(--letter-spacing-wider);  /* 0.1em */
}
```

---

## 7️⃣ الحروف والشارات

### استخدام في HTML
```html
<!-- حرف ذهبي -->
<span class="badge badge-gold">تصنيف</span>

<!-- حرف أخضر -->
<span class="badge badge-success">نجح</span>

<!-- حرف أحمر -->
<span class="badge badge-danger">خطر</span>

<!-- حرف أزرق -->
<span class="badge badge-info">معلومات</span>
```

### في CSS
```css
.badge {
    display: inline-block;
    padding: 0.25rem 0.75rem;
    border-radius: 12px;
    font-weight: var(--font-semibold);
    font-size: 0.85rem;
    line-height: var(--line-height-tight);
}

.badge-gold {
    background: var(--primary-gold, #D4AF37);
    color: #000000;
}

.badge-success {
    background: #10b981;
    color: #ffffff;
}

.badge-danger {
    background: #ef4444;
    color: #ffffff;
}

.badge-info {
    background: #17a2b8;
    color: #ffffff;
}
```

---

## 8️⃣ النصوص الملونة

### استخدام في HTML
```html
<!-- نص ذهبي -->
<p class="text-gold">هذا نص ذهبي</p>

<!-- نص أخضر -->
<p class="text-success">هذا نص أخضر</p>

<!-- نص أحمر -->
<p class="text-danger">هذا نص أحمر</p>

<!-- نص أزرق -->
<p class="text-info">هذا نص أزرق</p>
```

### في CSS
```css
.text-gold {
    color: var(--primary-gold, #D4AF37) !important;
    font-weight: var(--font-semibold);  /* مهم للتباين */
}

.text-success {
    color: #10b981 !important;
    font-weight: var(--font-semibold);
}

.text-danger {
    color: #ef4444 !important;
    font-weight: var(--font-semibold);
}

.text-info {
    color: #17a2b8 !important;
    font-weight: var(--font-semibold);
}
```

---

## 9️⃣ الجداول

### HTML
```html
<table>
    <thead>
        <tr>
            <th>الاسم</th>
            <th>الحالة</th>
            <th>التاريخ</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>محمد أحمد</td>
            <td><span class="badge badge-success">نشط</span></td>
            <td>2024-01-15</td>
        </tr>
    </tbody>
</table>
```

### في CSS
```css
table {
    width: 100%;
    border-collapse: collapse;
}

thead {
    background: linear-gradient(135deg, #D4AF37 0%, #FFD700 50%, #B8941F 100%);
    color: #000000;
}

th {
    padding: 1rem;
    font-weight: var(--font-semibold);
    text-align: right;
}

tbody tr {
    border-bottom: 1px solid rgba(255,255,255,0.1);
}

tbody td {
    padding: 1rem;
    color: #ffffff;
    font-weight: var(--font-normal);
}

tbody tr:nth-child(even) {
    background: rgba(212, 175, 55, 0.03);
}

tbody tr:hover {
    background: rgba(212, 175, 55, 0.08);
}
```

---

## 🔟 النماذج

### HTML
```html
<form>
    <div class="form-group">
        <label for="name">الاسم</label>
        <input type="text" id="name" placeholder="أدخل اسمك">
    </div>
    
    <button type="submit" class="btn btn-gold-gradient">إرسال</button>
</form>
```

### في CSS
```css
label {
    display: block;
    margin-bottom: 0.5rem;
    font-weight: var(--font-medium);  /* 500 */
    color: #ffffff;
    font-size: 0.95rem;
}

input, textarea, select {
    width: 100%;
    padding: 0.75rem;
    border: 1px solid rgba(255,255,255,0.2);
    border-radius: 4px;
    background: rgba(255,255,255,0.05);
    color: #ffffff;
    font-family: var(--font-main);
    font-weight: var(--font-normal);
}

input::placeholder, textarea::placeholder {
    color: rgba(255,255,255,0.5);  /* 50% opacity */
}

input:focus, textarea:focus, select:focus {
    outline: none;
    border-color: var(--primary-gold, #D4AF37);
    box-shadow: 0 0 0 3px rgba(212, 175, 55, 0.1);
}
```

---

## 1️⃣1️⃣ الروابط

### HTML
```html
<a href="#" class="text-gold">هذا رابط</a>
```

### في CSS
```css
a {
    color: var(--primary-gold, #D4AF37);
    font-weight: var(--font-medium);
    text-decoration: none;
    transition: all 0.3s ease;
}

a:hover {
    text-decoration: underline;
    filter: brightness(1.1);  /* أبيض أكثر قليلاً */
}

a:visited {
    color: var(--primary-gold, #D4AF37);
    opacity: 0.85;
}
```

---

## 1️⃣2️⃣ البطاقات

### HTML
```html
<div class="card">
    <div class="card-header">عنوان البطاقة</div>
    <div class="card-body">
        محتوى البطاقة
    </div>
</div>
```

### في CSS
```css
.card {
    background: #1a1a1a;
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 8px;
    overflow: hidden;
}

.card-header {
    background: linear-gradient(135deg, #D4AF37 0%, #FFD700 50%, #B8941F 100%);
    color: #000000;
    padding: 1rem;
    font-weight: var(--font-semibold);
    font-size: 1.1rem;
}

.card-body {
    padding: 1.5rem;
    color: rgba(255,255,255,0.85);
    line-height: var(--line-height-normal);
}
```

---

## نصائح مهمة

### ✅ افعل:
```css
/* استخدم متغيرات CSS */
.button {
    font-weight: var(--font-semibold);
    line-height: var(--line-height-normal);
}

/* استخدم الأوزان الموحدة */
h1 { font-weight: var(--font-bold); }
h2 { font-weight: var(--font-bold); }
h3 { font-weight: var(--font-semibold); }
p  { font-weight: var(--font-normal); }

/* استخدم فئات النصوص للخلفيات الداكنة */
<p class="text-on-dark">نص على خلفية داكنة</p>
```

### ❌ لا تفعل:
```css
/* لا تستخدم أوزان مختلفة عن المعايير */
.text { font-weight: 450; } /* ❌ غير قياسي */

/* لا تستخدم inline styles (استخدم الفئات بدلاً من ذلك) */
<p style="font-weight: 600;">نص</p> <!-- ❌ -->

<!-- بدلاً من ذلك: -->
<p class="fw-semibold">نص</p> <!-- ✅ -->

/* لا تمزج بين أنواع الخطوط */
.text {
    font-family: Arial;     /* ❌ */
    font-size: 1rem;
    color: #fff;
}

/* بدلاً من ذلك: */
.text {
    font-family: var(--font-main);  /* ✅ */
    font-size: 1rem;
    color: #fff;
}
```

---

## الخلاصة السريعة

| الحالة | الفئة | الخاصية |
|--------|------|--------|
| **أزرار** | `.btn-gold-gradient` | نص أسود على ذهب |
| **أزرار** | `.btn-outline-gold` | نص ذهبي على شفاف |
| **أزرار** | `.btn-success` | نص أبيض على أخضر |
| **أزرار** | `.btn-danger` | نص أبيض على أحمر |
| **أزرار** | `.btn-info` | نص أبيض على أزرق |
| **نصوص** | `.text-on-dark` | أبيض 100% |
| **نصوص** | `.text-on-dark-secondary` | أبيض 85% |
| **نصوص** | `.text-on-dark-tertiary` | أبيض 70% |
| **نصوص** | `.text-on-dark-muted` | أبيض 60% |
| **ألوان** | `.text-gold` | ذهبي مع وزن 600+ |
| **ألوان** | `.text-success` | أخضر مع وزن 600+ |
| **ألوان** | `.text-danger` | أحمر مع وزن 600+ |
| **أوزان** | `.fw-light` إلى `.fw-black` | 300-900 |
| **أسطر** | `--line-height-tight` | 1.2 |
| **أسطر** | `--line-height-normal` | 1.5 |
| **أسطر** | `--line-height-relaxed` | 1.8 |

---

تم الإنجاز بنجاح! 🎉
