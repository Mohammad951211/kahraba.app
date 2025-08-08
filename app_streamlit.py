# app_streamlit.py - تطبيق حساب الفاتورة باستخدام Streamlit

import streamlit as st

# =================== 1. منطق الحساب (نفس الدالة السابقة) ===================
def calculate_bill(consumption_kwh):
    # ----- التحقق من أن القيمة ليست سالبة -----
    if consumption_kwh < 0:
        return "خطأ: لا يمكن أن يكون الاستهلاك قيمة سالبة.", None

    # ----- تعريف الثوابت -----
    TIER1_RATE = 0.050
    TIER2_RATE = 0.100
    TIER3_RATE = 0.200
    TOTAL_FIXED_FEES = 2.568

    # ----- الحساب المتدرج -----
    consumption_bill = 0
    if consumption_kwh <= 300:
        consumption_bill = consumption_kwh * TIER1_RATE
    elif consumption_kwh <= 600:
        consumption_bill = (300 * TIER1_RATE) + ((consumption_kwh - 300) * TIER2_RATE)
    else:
        consumption_bill = (300 * TIER1_RATE) + (300 * TIER2_RATE) + ((consumption_kwh - 600) * TIER3_RATE)

    final_bill = consumption_bill + TOTAL_FIXED_FEES

    # ----- إنشاء نص النتائج -----
    result_details = {
        "consumption_bill": consumption_bill,
        "fixed_fees": TOTAL_FIXED_FEES,
        "final_bill": final_bill
    }
    return None, result_details

# =================== 2. بناء واجهة المستخدم في Streamlit ===================

# st.title يضع عنواناً كبيراً للتطبيق
st.title("💡 حاسبة فاتورة الكهرباء الأردنية")

# st.number_input لإنشاء مربع إدخال يقبل الأرقام فقط
# وهو أفضل من مربع النص العادي لهذه المهمة
consumption = st.number_input(
    "أدخل استهلاكك الشهري بالكيلوواط/ساعة (kWh):", 
    min_value=0.0,  # أقل قيمة مسموحة هي صفر
    format="%.2f"    # تنسيق الرقم ليقبل خانتين عشريتين
)

# st.button لإنشاء زر. الكود داخل جملة if لا يعمل إلا عند الضغط على الزر
if st.button("احسب الفاتورة"):
    error, results = calculate_bill(consumption)
    
    if error:
        # st.error لعرض رسالة خطأ بشكل أنيق
        st.error(error)
    else:
        # st.subheader لعرض عنوان فرعي
        st.subheader("📄 تفاصيل الفاتورة:")
        
        # st.metric لعرض الأرقام المهمة بشكل مميز
        col1, col2 = st.columns(2) # تقسيم المساحة لعمودين
        col1.metric("قيمة الاستهلاك", f"{results['consumption_bill']:.3f} دينار")
        col2.metric("الرسوم الثابتة", f"{results['fixed_fees']:.3f} دينار")
        
        # st.success لعرض النتيجة النهائية بلون أخضر
        st.success(f"💰 المبلغ الإجمالي للدفع: {results['final_bill']:.3f} دينار أردني")

# إضافة ملاحظة في الأسفل
st.write("---")
st.info("هذا التطبيق يستخدم التعرفة الكهربائية المدعومة والرسوم الثابتة المعلنة لغايات التوضيح.")