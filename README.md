# car-data-analysis
4 Real-World Data Analysis Projects using Python, Pandas,  | HR Data Cleaning, Sales Dashboard, Car Market Analysis
# E-commerce Revenue Analysis 📊

تحليل مبيعات متجر إلكتروني باستخدام Python عشان نعرف أي فئة منتجات نركز عليها.

## 🎯 المشكلة
المدير يبي يعرف: 
1. أي فئة سعرية تجيب أعلى إيرادات؟
2. هل البيانات Skewed وتحتاج تنظيف قبل الـ ML؟
3. وين فيه فرص لمنتجات جديدة؟

## 🔍 الإنسايتس الرئيسية
1. **فئة Premium + High**: تشكل 85% من المخزون بس `medium` و `low` شبه معدومة → فيه Gap في السوق
2. **Log Transformation**: البيانات كانت Skewed، بعد التحويل صار التوزيع طبيعي وجاهز للموديل
3. **الفرصة**: فيه مساحة بين High و Premium نقدر ندخل بمنتج جديد

## 🛠️ التقنيات المستخدمة
- Python: Pandas, NumPy, Matplotlib
- Jupyter Notebook للتحليل التفاعلي
- Data Cleaning: Log Transformation, Outlier Detection

## 📈 النتائج البصرية
![Log Transformed Price](images/log_price.png)
*توزيع الأسعار بعد التحويل اللوغاريتمي*

![Count by Category](images/category.png)  
*عدد المنتجات حسب الفئة السعرية*

## 🚀 كيف تشغل المشروع
1. `pip install pandas matplotlib numpy`
2. افتح `ecommerce_analysis.ipynb` في Jupyter
3. شغل الخلايا من فوق لتحت

## 📁 هيكل الملفات
