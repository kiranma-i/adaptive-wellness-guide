# Step 42: Health concern directory. Not a diagnostic or triage system.
CATEGORIES = {
    'Digestive health': ['Constipation','Bloating','Heartburn','Gas','Indigestion','Diarrhea','Nausea','Acid reflux','IBS'],
    'Head and neurological health': ['Headache','Migraine','Dizziness','Motion sickness'],
    'Muscles and joints': ['Mild neck pain','Back pain','Knee pain','Shoulder pain','Joint stiffness','Muscle cramps'],
    'Skin health': ['Acne','Dry skin','Oily skin','Pigmentation','Itching','Eczema'],
    'Hair and scalp': ['Hair loss','Dandruff','Dry scalp','Oily scalp','Hair breakage'],
    'Menstrual and reproductive health': ['Period cramps','Irregular periods','PMS','PCOS','Menopause symptoms'],
    'Respiratory health': ['Common cold','Cough','Sneezing','Nasal congestion','Seasonal allergies','Asthma'],
    'Eye health': ['Eye strain','Dry eyes','Eye redness','Screen-related eye discomfort'],
    'Oral health': ['Bad breath','Mouth ulcers','Sensitive teeth','Gum discomfort','Toothache'],
    'Sleep health': ['Sleep difficulty','Disturbed sleep','Daytime sleepiness','Irregular sleep schedule','Snoring'],
    'Mental well-being': ['Stress','Anxiety','Low mood','Overthinking','Burnout'],
    'Weight management': ['Weight gain','Weight loss','Underweight','Obesity'],
    'Nutrition and energy': ['Fatigue','Low energy','Poor appetite','Dehydration','Nutrient deficiency'],
    'Heart and metabolic health': ['High blood pressure','Low blood pressure','High cholesterol','Diabetes','Prediabetes'],
    'Thyroid health': ['Hypothyroidism','Hyperthyroidism'],
    'Kidney and urinary health': ['Frequent urination','Painful urination','Kidney stones','Urinary discomfort'],
    'General health': ['Fever','Body aches','Weakness','Excessive sweating'],
    'Lifestyle and posture': ['Sedentary lifestyle','Poor posture','Excessive screen time','Physical inactivity'],
}
# Step 45: Weakness Follow-up Questions

weakness_questions = {

    "weakness_type": {
        "question": "What kind of weakness are you experiencing?",
        "options": [
            "Feeling tired or low on energy",
            "Difficulty moving or lifting things",
            "Weakness on one side of the body",
            "Not sure"
        ]
    },

    "onset": {
        "question": "How did it start?",
        "options": [
            "Suddenly",
            "Gradually",
            "Not sure"
        ]
    },

    "duration": {
        "question": "How long have you been experiencing it?",
        "options": [
            "Today",
            "A few days",
            "More than a week",
            "Recurring frequently",
            "Not sure"
        ]
    },

    "sleep": {
        "question": "How has your sleep been recently?",
        "options": [
            "Good and refreshing",
            "Insufficient sleep",
            "Frequently disturbed",
            "Not sure"
        ]
    },

    "eating_habits": {
        "question": "How have your eating habits been recently?",
        "options": [
            "Eating regularly",
            "Skipping meals",
            "Reduced appetite",
            "Not sure"
        ]
    },

    "activity": {
        "question": "Have you noticed any recent changes?",
        "options": [
            "Increased physical activity",
            "Long working or studying hours",
            "Increased stress",
            "None of these",
            "Not sure"
        ]
    }
}