# 📖 دليل الاستخدام: نظام التحكم المركزي في UI/UX

## 🎯 نظرة عامة

هذا الدليل يشرح كيفية استخدام نظام التحكم المركزي الجديد في UI/UX.

---

## 1️⃣ استخدام Design Tokens

### في ملفات CSS

```css
/* ✅ الطريقة الصحيحة */
.my-component {
    /* Spacing */
    padding: var(--spacing-6);
    margin: var(--spacing-4);
    gap: var(--spacing-3);
    
    /* Typography */
    font-size: var(--font-size-xl);
    font-weight: var(--font-weight-semibold);
    line-height: var(--line-height-normal);
    letter-spacing: var(--letter-spacing-wide);
    
    /* Borders */
    border-radius: var(--border-radius-lg);
    border-width: var(--border-width-thin);
    
    /* Shadows */
    box-shadow: var(--shadow-lg);
    
    /* Transitions */
    transition: var(--transition-base);
}

/* ❌ الطريقة الخاطئة */
.my-component-bad {
    padding: 24px;  /* استخدم var(--spacing-6) */
    font-size: 20px;  /* استخدم var(--font-size-xl) */
    border-radius: 12px;  /* استخدم var(--border-radius-lg) */
}
```

---

## 2️⃣ استخدام Utility Classes

### في القوالب HTML

```html
<!-- ✅ الطريقة الصحيحة -->
<div class="p-6 m-4 rounded-lg shadow-md">
    <h2 class="text-2xl fw-bold mb-3">عنوان</h2>
    <p class="text-base leading-relaxed text-secondary">نص</p>
    <button class="px-6 py-3 rounded-md bg-success text-white fw-semibold">
        زر
    </button>
</div>

<!-- ❌ الطريقة الخاطئة -->
<div style="padding: 24px; margin: 16px; border-radius: 12px;">
    <h2 style="font-size: 24px; font-weight: 700;">عنوان</h2>
    <p style="font-size: 16px; line-height: 1.8;">نص</p>
</div>
```

### قائمة Utilities الشائعة

#### Typography
- `text-xs`, `text-sm`, `text-base`, `text-lg`, `text-xl`, `text-2xl`, `text-3xl`
- `fw-light`, `fw-normal`, `fw-medium`, `fw-semibold`, `fw-bold`
- `leading-tight`, `leading-normal`, `leading-relaxed`
- `tracking-tight`, `tracking-normal`, `tracking-wide`

#### Spacing
- `p-0` إلى `p-24` (padding)
- `m-0` إلى `m-12` (margin)
- `px-*`, `py-*` (padding horizontal/vertical)
- `mx-*`, `my-*` (margin horizontal/vertical)
- `gap-*` (gap for flexbox/grid)

#### Borders
- `rounded-none`, `rounded-sm`, `rounded-md`, `rounded-lg`, `rounded-xl`, `rounded-full`
- `border-thin`, `border-base`, `border-thick`

#### Shadows
- `shadow-none`, `shadow-sm`, `shadow-md`, `shadow-lg`, `shadow-xl`
- `shadow-gold-sm`, `shadow-gold-md`, `shadow-gold-lg`

---

## 3️⃣ إضافة Blueprint جديد

### الخطوة 1: إنشاء CSS File

```bash
# إنشاء ملف CSS للـ Blueprint
touch static/css/pages/my-blueprint.css
```

```css
/* static/css/pages/my-blueprint.css */

.my-blueprint-container {
    padding: var(--spacing-6);
    background: var(--bg-primary);
}

.my-blueprint-card {
    padding: var(--spacing-5);
    border-radius: var(--border-radius-lg);
    box-shadow: var(--shadow-md);
}
```

### الخطوة 2: تسجيل في ui_helpers.py

```python
# utils/ui_helpers.py

def get_blueprint_styles(blueprint_name):
    blueprint_css_map = {
        'dashboard': ['css/pages/dashboard.css'],
        'auth': ['css/pages/auth.css'],
        'pages': ['css/pages/public.css'],
        'my-blueprint': ['css/pages/my-blueprint.css'],  # ✅ إضافة
    }
    return blueprint_css_map.get(blueprint_name, [])
```

### الخطوة 3: الاستخدام في القالب

```html
<!-- templates/my-blueprint/index.html -->
{% extends "base.html" %}

{% block content %}
<div class="my-blueprint-container">
    <div class="my-blueprint-card">
        <!-- المحتوى -->
    </div>
</div>
{% endblock %}
```

**ملاحظة:** الـ CSS سيُحمَّل تلقائيًا!

---

## 4️⃣ إضافة JavaScript خاص بـ Blueprint

### الخطوة 1: إنشاء JS File

```bash
touch static/js/my-blueprint.js
```

```javascript
// static/js/my-blueprint.js

console.log('My Blueprint JS loaded!');

// وظائف خاصة بالـ Blueprint
function myBlueprintFunction() {
    // الكود
}
```

### الخطوة 2: تسجيل في ui_helpers.py

```python
# utils/ui_helpers.py

def get_blueprint_scripts(blueprint_name):
    blueprint_js_map = {
        'dashboard': ['js/dashboard.js'],
        'my-blueprint': ['js/my-blueprint.js'],  # ✅ إضافة
    }
    return blueprint_js_map.get(blueprint_name, [])
```

---

## 5️⃣ تخصيص الألوان (Themes)

### الألوان موجودة في ملفات الثيمات

```
static/themes/
├── luxury-gold.css
├── modern-dark.css
├── clean-light.css
└── ...
```

### إضافة لون جديد للثيم

```css
/* static/themes/luxury-gold.css */

:root[data-portfolio-theme="luxury-gold"] {
    --primary-color: #D4AF37;
    --primary-rgb: 212, 175, 55;
    --text-primary: #111111;
    --bg-primary: #ffffff;
    
    /* ✅ إضافة لون جديد */
    --custom-color: #FF6B6B;
}
```

### استخدام في CSS

```css
.my-element {
    color: var(--custom-color);
}
```

---

## 6️⃣ إنشاء Component جديد

### الخطوة 1: إنشاء CSS للـ Component

```css
/* static/css/components/my-component.css */

.my-component {
    padding: var(--spacing-4);
    border-radius: var(--border-radius-md);
    background: var(--bg-secondary);
    border: var(--border-width-thin) solid var(--border-color);
    transition: var(--transition-base);
}

.my-component:hover {
    box-shadow: var(--shadow-lg);
    transform: translateY(-2px);
}

.my-component-title {
    font-size: var(--font-size-xl);
    font-weight: var(--font-weight-semibold);
    color: var(--text-primary);
    margin-bottom: var(--spacing-3);
}

.my-component-content {
    font-size: var(--font-size-base);
    color: var(--text-secondary);
    line-height: var(--line-height-relaxed);
}
```

### الخطوة 2: إضافة إلى style.css

```css
/* static/css/style.css */

/* ---- COMPONENTS ---- */
@import url('components/buttons.css');
@import url('components/forms.css');
@import url('components/cards.css');
@import url('components/navbar.css');
@import url('components/common-patterns.css');
@import url('components/my-component.css');  /* ✅ إضافة */
```

### الخطوة 3: الاستخدام في القالب

```html
<div class="my-component">
    <h3 class="my-component-title">عنوان</h3>
    <p class="my-component-content">محتوى</p>
</div>
```

---

## 7️⃣ Responsive Design

### استخدام Breakpoints

```css
/* في ملف CSS */

.my-element {
    padding: var(--spacing-6);
}

/* Tablet */
@media (max-width: 768px) {
    .my-element {
        padding: var(--spacing-4);
    }
}

/* Mobile */
@media (max-width: 576px) {
    .my-element {
        padding: var(--spacing-3);
    }
}
```

---

## 8️⃣ أمثلة عملية

### مثال 1: Card Component

```html
<div class="p-6 rounded-lg shadow-md bg-secondary">
    <div class="d-flex justify-between items-center mb-4">
        <h3 class="text-xl fw-semibold">عنوان البطاقة</h3>
        <span class="badge-gold px-3 py-1 rounded-full text-sm">جديد</span>
    </div>
    <p class="text-base leading-relaxed text-secondary mb-4">
        وصف البطاقة هنا
    </p>
    <button class="px-6 py-3 rounded-md bg-success text-white fw-semibold transition-base">
        اقرأ المزيد
    </button>
</div>
```

### مثال 2: Form

```html
<form class="p-8 rounded-xl shadow-lg bg-secondary">
    <div class="mb-6">
        <label class="d-block text-sm fw-medium mb-2 tracking-wide">
            البريد الإلكتروني
        </label>
        <input 
            type="email" 
            class="w-full px-4 py-3 rounded-md border-thin"
            placeholder="email@example.com"
        >
    </div>
    
    <div class="mb-6">
        <label class="d-block text-sm fw-medium mb-2 tracking-wide">
            الرسالة
        </label>
        <textarea 
            class="w-full px-4 py-3 rounded-md border-thin"
            rows="5"
        ></textarea>
    </div>
    
    <button class="w-full px-6 py-4 rounded-md bg-success text-white fw-semibold text-lg transition-base">
        إرسال
    </button>
</form>
```

### مثال 3: Grid Layout

```html
<div class="grid gap-6" style="grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));">
    <div class="p-6 rounded-lg shadow-md">بطاقة 1</div>
    <div class="p-6 rounded-lg shadow-md">بطاقة 2</div>
    <div class="p-6 rounded-lg shadow-md">بطاقة 3</div>
</div>
```

---

## 9️⃣ أفضل الممارسات

### ✅ افعل

1. **استخدم Design Tokens دائمًا**
   ```css
   padding: var(--spacing-4);  /* ✅ */
   ```

2. **استخدم Utility Classes للأنماط البسيطة**
   ```html
   <div class="p-4 m-2 rounded-md">  <!-- ✅ -->
   ```

3. **أنشئ Components للأنماط المعقدة**
   ```css
   .my-complex-component { ... }  /* ✅ */
   ```

4. **استخدم Semantic Colors**
   ```css
   color: var(--color-success);  /* ✅ */
   ```

### ❌ لا تفعل

1. **لا تستخدم قيم ثابتة**
   ```css
   padding: 24px;  /* ❌ */
   ```

2. **لا تستخدم أنماط داخلية**
   ```html
   <div style="padding: 24px;">  <!-- ❌ -->
   ```

3. **لا تكرر الأنماط**
   ```css
   /* ❌ نفس الأنماط في أماكن متعددة */
   ```

4. **لا تستخدم ألوان مباشرة**
   ```css
   color: #FF6B6B;  /* ❌ */
   ```

---

## 🔟 استكشاف الأخطاء

### المشكلة: الأنماط لا تظهر

**الحل:**
1. تأكد من استيراد `style.css` في القالب
2. تأكد من ترتيب الاستيراد (design-tokens أولاً)
3. افحص Developer Tools في المتصفح

### المشكلة: Blueprint CSS لا يُحمَّل

**الحل:**
1. تأكد من تسجيل Blueprint في `ui_helpers.py`
2. تأكد من وجود الملف في المسار الصحيح
3. تحقق من اسم Blueprint في `request.blueprint`

### المشكلة: Design Token لا يعمل

**الحل:**
1. تأكد من استيراد `design-tokens.css` أولاً
2. تحقق من اسم المتغير (case-sensitive)
3. استخدم `var()` للوصول للمتغير

---

## 📚 مراجع سريعة

### Design Tokens الشائعة

```css
/* Spacing */
--spacing-1: 4px
--spacing-2: 8px
--spacing-4: 16px
--spacing-6: 24px
--spacing-8: 32px

/* Font Sizes */
--font-size-sm: 14px
--font-size-base: 16px
--font-size-lg: 18px
--font-size-xl: 20px
--font-size-2xl: 24px

/* Border Radius */
--border-radius-sm: 4px
--border-radius-md: 8px
--border-radius-lg: 12px
--border-radius-xl: 16px

/* Shadows */
--shadow-sm
--shadow-md
--shadow-lg
--shadow-xl
```

---

**تم إنشاء هذا الدليل في:** 11 يناير 2026
**الحالة:** جاهز للاستخدام ✅
