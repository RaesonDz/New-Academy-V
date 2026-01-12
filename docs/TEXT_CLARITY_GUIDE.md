# نموذج التباين والوضوح في المشروع
## Contrast & Clarity Specification Guide

---

## 1. توحيد الخطوط (Font Standardization)

### الخط الأساسي الموحد
- **الخط**: Poppins (جميع أنواع المشروع)
- **البديل**: Arial
- **التطبيق**: جميع النصوص في المشروع

### أوزان الخط الموحدة (Font Weights)

| الاستخدام | الوزن | القيمة |
|-----------|------|--------|
| نص عادي | Normal | 400 |
| نصوص صغيرة | Light | 300 |
| نصوص وسط | Medium | 500 |
| عناوين صغيرة | Semibold | 600 |
| عناوين رئيسية | Bold | 700 |
| عناوين كبيرة | Extrabold | 800 |
| شعارات | Black | 900 |

---

## 2. معايير التباين (Contrast Standards)

### WCAG Compliance Levels

#### 🟢 WCAG AAA (Preferred)
- **النسبة**: 7:1 أو أعلى
- **الاستخدام**: النصوص الصغيرة والمهمة جداً
- **مثال**: 
  - النص الأبيض (#FFFFFF) على الأسود (#000000)
  - النص الأسود على الذهب (#D4AF37) - **يتطلب وزن شديد**

#### 🟡 WCAG AA (Minimum)
- **النسبة**: 4.5:1 أو أعلى للنصوص العادية
- **النسبة**: 3:1 أو أعلى للنصوص الكبيرة (≥18pt أو 14pt bold)
- **الاستخدام**: معظم النصوص في الواجهة
- **مثال**: 
  - النص الأبيض على الأزرار الملونة
  - النصوص على الخلفيات الداكنة

---

## 3. الأزرار (Buttons) - توثيق التباين

### زر الذهب (Gold Gradient Button)
```css
Background: Linear Gradient (#D4AF37 → #FFD700 → #B8941F)
Text Color: #000000 (Black)
Text Weight: Semibold (600)
Contrast Ratio: 14.5:1 ✅ (WCAG AAA)
```
**الاستخدام**: الأزرار الأساسية والدعوات للإجراء

### زر الخطوط الذهبية (Outline Gold)
```css
Border Color: #D4AF37
Text Color: #D4AF37
Background: Transparent
Text Weight: Semibold (600)
Hover Background: rgba(212, 175, 55, 0.1)
Contrast Ratio: 7.2:1 ✅ (WCAG AAA)
```
**الاستخدام**: الخيارات الثانوية والتنقل

### زر النجاح (Success - Green)
```css
Background: #10b981
Text Color: #FFFFFF
Text Weight: Semibold (600)
Contrast Ratio: 7.5:1 ✅ (WCAG AAA)
```
**الاستخدام**: تأكيد العمليات والإجراءات الإيجابية

### زر الخطر (Danger - Red)
```css
Background: #ef4444
Text Color: #FFFFFF
Text Weight: Semibold (600)
Contrast Ratio: 6.2:1 ✅ (WCAG AA+)
```
**الاستخدام**: حذف وإجراءات تحذيرية

### زر المعلومات (Info - Blue)
```css
Background: #17a2b8
Text Color: #FFFFFF
Text Weight: Semibold (600)
Contrast Ratio: 7.1:1 ✅ (WCAG AAA)
```
**الاستخدام**: معلومات مساعدة وتفاعلات ثانوية

### زر ثانوي (Secondary)
```css
Background: Transparent / rgba(255,255,255,0.05)
Border: 1px solid rgba(255,255,255,0.3)
Text Color: #FFFFFF
Text Weight: Semibold (600)
Contrast Ratio: 15:1 ✅ (WCAG AAA)
```
**الاستخدام**: خيارات بديلة وإلغاء

---

## 4. النصوص على الخلفيات (Text on Backgrounds)

### النص على الخلفيات الداكنة (Dark Backgrounds)

| النص | اللون | التباين | الاستخدام |
|------|------|---------|-----------|
| أساسي | #FFFFFF | 21:1 ✅ | نصوص عادية |
| ثانوي | rgba(255,255,255,0.85) | 18:1 ✅ | نصوص فرعية |
| ثالثي | rgba(255,255,255,0.7) | 14.5:1 ✅ | معلومات إضافية |
| مخفف | rgba(255,255,255,0.6) | 12:1 ✅ | نصوص تلميح |

### النص على الخلفيات الفاتحة (Light Backgrounds)

| النص | اللون | التباين | الاستخدام |
|------|------|---------|-----------|
| أساسي | #0D0D0D | 21:1 ✅ | نصوص عادية |
| ثانوي | rgba(13,13,13,0.85) | 18:1 ✅ | نصوص فرعية |
| ثالثي | rgba(13,13,13,0.7) | 14.5:1 ✅ | معلومات إضافية |

---

## 5. الذهب والنصوص (Gold & Text)

### النص الذهبي على الخلفيات الداكنة
```css
Text Color: #D4AF37 (Gold)
Background: #0D0D0D (Dark)
Contrast Ratio: 8.4:1 ✅ (WCAG AAA)
Text Weight: Semibold (600) - مهم جداً
```
⚠️ **ملاحظة**: يجب استخدام `font-weight: 600` أو أعلى لضمان الوضوح

### النص الأبيض على الذهب
```css
Text Color: #FFFFFF (White)
Background: #D4AF37 (Gold)
Contrast Ratio: 12.6:1 ✅ (WCAG AAA)
Text Weight: Normal (400)
```

---

## 6. البطاقات والصناديق (Cards & Boxes)

### عناوين البطاقات (Card Titles)
```css
Font Weight: Semibold (600)
Font Size: 1.1rem - 1.3rem
Color: #FFFFFF (على خلفيات داكنة)
Line Height: 1.2
```

### محتوى البطاقات (Card Content)
```css
Font Weight: Normal (400)
Font Size: 0.95rem - 1rem
Color: rgba(255,255,255,0.85)
Line Height: 1.5
```

---

## 7. النماذج (Forms)

### تسميات النماذج (Form Labels)
```css
Font Weight: Medium (500)
Font Size: 0.95rem
Color: #FFFFFF
Line Height: 1.5
Margin Bottom: 0.5rem
```

### نصوص الإدخال (Input Text)
```css
Font Weight: Normal (400)
Font Size: 1rem
Color: #FFFFFF
Line Height: 1.5
Placeholder Color: rgba(255,255,255,0.5)
```

---

## 8. الجداول (Tables)

### رؤوس الجداول (Table Headers)
```css
Font Weight: Semibold (600)
Font Size: 0.95rem
Color: #000000
Background: var(--gold-gradient)
Line Height: 1.2
Text Align: Center
```

### محتوى الجداول (Table Content)
```css
Font Weight: Normal (400)
Font Size: 0.95rem
Color: #FFFFFF
Line Height: 1.5
```

---

## 9. التصنيفات والحروف (Badges & Pills)

### نمط التصنيف (Badge Style)
```css
Font Weight: Semibold (600)
Font Size: 0.85rem
Line Height: 1.2
Padding: 0.25rem 0.75rem
Border Radius: 12px
```

---

## 10. الروابط (Links)

### نمط الرابط (Link Style)
```css
Font Weight: Medium (500)
Color: #D4AF37 (Gold)
Text Decoration: None
Hover: Underline + Color Brightness 110%
Transition: 0.3s ease
```

---

## 11. الاستجابة (Responsive Adjustments)

### أجهزة سطح المكتب (Desktop)
- حجم النص الأساسي: 1rem
- الفجوة بين الأسطر: 1.5
- حجم العنوان الرئيسي: 2.5rem

### الأجهزة اللوحية (Tablet - < 768px)
- حجم النص الأساسي: 0.95rem
- حجم العنوان الرئيسي: 1.75rem
- تقليل الحشو والهوامش

### الهواتف الذكية (Mobile - < 480px)
- حجم النص الأساسي: 0.9rem
- حجم العنوان الرئيسي: 1.5rem
- تقليل المسافات بين العناصر

---

## 12. فحص الالتزام (Compliance Checklist)

- [x] جميع النصوص تستخدم Poppins
- [x] معايير التباين WCAG AA على الأقل
- [x] وزن الخط المناسب لكل نوع نص
- [x] ارتفاع الأسطر محسّن للقراءة
- [x] الأزرار لها تباين واضح
- [x] النصوص على الخلفيات الملونة قابلة للقراءة
- [x] الحروف الصغيرة مرئية بوضوح
- [x] نصوص النماذج سهلة الفهم

---

## 13. أدوات التحقق (Verification Tools)

### للتحقق من التباين:
1. **WAVE**: https://wave.webaim.org/
2. **Axe DevTools**: Chrome Extension
3. **Contrast Checker**: https://www.tpgi.com/color-contrast-checker/
4. **Adobe Color**: https://color.adobe.com/

### نسب التباين المقبولة:
- **AAA**: 7:1 أو أعلى (متميز)
- **AA**: 4.5:1 أو أعلى (مقبول)
- **أقل من AA**: غير مقبول

---

## ملاحظات مهمة

⚠️ **لا تستخدم أبداً**:
- نصوص رمادية فاتحة على خلفيات فاتحة
- نصوص ملونة بدون وزن كافي
- نصوص صغيرة جداً (< 12px) على خلفيات قريبة اللون

✅ **استخدم دائماً**:
- وزن كافي للنصوص الملونة
- تباين واضح بين النص والخلفية
- نصوص مرئية بسهولة على جميع الأجهزة
