# Translations for TriageAI Pro

T = {
    "app_title": {"English": "TriageAI Pro", "Arabic": "نظام الفرز الطبي الذكي"},
    "app_subtitle": {"English": "Advanced AI-Powered Patient Triage System", "Arabic": "نظام فرز المرضى المتقدم بالذكاء الاصطناعي"},
    "title": {"English": "Patient Triage Prediction", "Arabic": "نظام تصنيف حالة المريض"},
    "gender": {"English": "👨‍⚕️ Gender", "Arabic": "👨‍⚕️ النوع"},
    "chest pain type": {"English": "❤️ Chest Pain Type", "Arabic": "❤️ نوع ألم الصدر"},
    "exercise angina": {"English": "🏃‍♂️ Exercise Angina", "Arabic": "🏃‍♂️ الذبحة الصدرية من المجهود"},
    "hypertension": {"English": "🔳 Hypertension", "Arabic": "🔳 ارتفاع ضغط الدم"},
    "heart_disease": {"English": "❤️ Heart Disease", "Arabic": "❤️ أمراض القلب"},
    "smoking_status": {"English": "🚬 Smoking Status", "Arabic": "🚬 حالة التدخين"},
    "blood pressure": {"English": "⏰ Blood Pressure", "Arabic": "⏰ ضغط الدم"},
    "cholesterol": {"English": "🧃 Cholesterol", "Arabic": "🧃 الكوليسترول"},
    "max heart rate": {"English": "❤️ Max Heart Rate", "Arabic": "❤️ أقصى معدل لضربات القلب"},
    "plasma glucose": {"English": "☕ Plasma Glucose", "Arabic": "☕ جلوكوز البلازما"},
    "skin_thickness": {"English": "🦼 Skin Thickness", "Arabic": "🦼 سمك الجلد"},
    "insulin": {"English": "📊 Insulin", "Arabic": "📊 الأنسولين"},
    "bmi": {"English": "🏋️ BMI", "Arabic": "🏋️ مؤشر كتلة الجسم"},
    "diabetes_pedigree": {"English": "👥 Diabetes Pedigree", "Arabic": "👥 تاريخ العائلة مع السكري"},
    "age": {"English": "⏳ Age", "Arabic": "⏳ العمر"},
    "predict": {"English": "🔮 Predict Triage Level", "Arabic": "🔮 تنبؤ بمستوى الطوارئ"},
    "confidence": {"English": "🔢 Confidence Levels", "Arabic": "🔢 مستويات الثقة"},
    "explanation": {"English": "📄 Explanation Report", "Arabic": "📄 تقرير التفسير"},
    "patient_data": {"English": "📈 Patient Input Data", "Arabic": "📈 بيانات المريض"},
    "tab_predict": {"English": "🏥 Triage Prediction", "Arabic": "🏥 تصنيف الحالة"},
    "tab_analytics": {"English": "📊 Analytics", "Arabic": "📊 التحليلات"},
    "tab_compare": {"English": "🔬 Model Comparison", "Arabic": "🔬 مقارنة النماذج"},
    "tab_history": {"English": "📋 Patient History", "Arabic": "📋 سجل المرضى"},
    "vital_signs": {"English": "Vital Signs Overview", "Arabic": "نظرة عامة على العلامات الحيوية"},
    "risk_profile": {"English": "Risk Factor Profile", "Arabic": "ملف عوامل الخطر"},
    "run_all": {"English": "🚀 Run All Models", "Arabic": "🚀 تشغيل جميع النماذج"},
    "model_agreement": {"English": "Model Agreement", "Arabic": "اتفاق النماذج"},
    "no_history": {"English": "No predictions yet. Go to Triage Prediction tab.", "Arabic": "لا توجد تنبؤات بعد. انتقل إلى تبويب التصنيف."},
    "export_history": {"English": "⬇️ Export History", "Arabic": "⬇️ تصدير السجل"},
    "clear_history": {"English": "🗑️ Clear History", "Arabic": "🗑️ مسح السجل"},
}

VALUE_TRANSLATIONS = {
    "Male": "ذكر", "Female": "أنثى",
    "typical": "نموذجي", "atypical": "غير نمطي", "non-anginal": "غير صدري", "asymptomatic": "بدون أعراض",
    "Yes": "نعم", "No": "لا",
    "never smoked": "لم يدخن أبدًا", "formerly smoked": "كان يدخن سابقًا", "smokes": "يدخن", "Unknown": "غير معروف"
}

PREDICTION_TRANSLATIONS = {
    "Low": "منخفض", "Medium": "متوسط", "High": "مرتفع", "Critical": "حرج"
}

REVERSE_TRANSLATIONS = {v: k for k, v in VALUE_TRANSLATIONS.items()}

TRIAGE_COLORS = {
    "Critical": "#ff3860", "High": "#ff8c42", "Medium": "#ffd166", "Low": "#06d6a0",
    "red": "#ff3860", "orange": "#ff8c42", "yellow": "#ffd166", "green": "#06d6a0"
}

TRIAGE_BADGES = {
    "Critical": "badge-critical", "High": "badge-high", "Medium": "badge-medium", "Low": "badge-low"
}

COLOR_TO_LEVEL = {"yellow": "Medium", "red": "Critical", "green": "Low", "orange": "High"}
