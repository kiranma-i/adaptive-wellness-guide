"""Adaptive Wellness Guide — course prototype, not a diagnostic tool.
All questionnaires are informational and run locally.
"""
import time
import streamlit as st

CATEGORIES = {'Digestive health': ['Constipation',
                      'Bloating',
                      'Heartburn',
                      'Gas',
                      'Indigestion',
                      'Diarrhea',
                      'Nausea',
                      'Acid reflux',
                      'IBS'],
 'Head and neurological health': ['Headache', 'Migraine', 'Dizziness', 'Motion sickness'],
 'Muscles and joints': ['Mild neck pain',
                        'Back pain',
                        'Knee pain',
                        'Shoulder pain',
                        'Joint stiffness',
                        'Muscle cramps'],
 'Skin health': ['Acne', 'Dry skin', 'Oily skin', 'Pigmentation', 'Itching', 'Eczema', 'Rash'],
 'Hair and scalp': ['Hair loss', 'Dandruff', 'Dry scalp', 'Oily scalp', 'Hair breakage'],
 'Menstrual and reproductive health': ['Period cramps',
                                       'Irregular periods',
                                       'PMS',
                                       'PCOS',
                                       'Menopause symptoms',
                                       'Missed or delayed periods',
                                       'Heavy periods',
                                       'Light periods',
                                       'Bleeding between periods',
                                       'Bleeding after menopause'],
 'Respiratory health': ['Common cold',
                        'Cough',
                        'Sneezing',
                        'Nasal congestion',
                        'Seasonal allergies',
                        'Asthma'],
 'Eye health': ['Eye strain', 'Dry eyes', 'Eye redness', 'Screen-related eye discomfort'],
 'Oral health': ['Bad breath', 'Mouth ulcers', 'Sensitive teeth', 'Gum discomfort', 'Toothache'],
 'Sleep health': ['Sleep difficulty',
                  'Disturbed sleep',
                  'Daytime sleepiness',
                  'Irregular sleep schedule',
                  'Snoring'],
 'Mental well-being': ['Stress', 'Anxiety', 'Low mood', 'Overthinking', 'Burnout'],
 'Weight management': ['Weight gain', 'Weight loss', 'Underweight', 'Obesity'],
 'Nutrition and energy': ['Fatigue',
                          'Low energy',
                          'Poor appetite',
                          'Dehydration',
                          'Nutrient deficiency'],
 'Heart and metabolic health': ['High blood pressure',
                                'Low blood pressure',
                                'High cholesterol',
                                'Diabetes',
                                'Prediabetes'],
 'Thyroid health': ['Hypothyroidism', 'Hyperthyroidism'],
 'Kidney and urinary health': ['Frequent urination',
                               'Painful urination',
                               'Kidney stones',
                               'Urinary discomfort'],
 'General health': ['Fever', 'Body aches', 'Weakness', 'Excessive sweating'],
 'Lifestyle and posture': ['Sedentary lifestyle',
                           'Poor posture',
                           'Excessive screen time',
                           'Physical inactivity',
                           'General wellness']}

st.set_page_config(page_title="Adaptive Wellness Guide", page_icon="🌿")
st.markdown("""<style>
.stApp {background: #f5f8f4; color: #203e32}
.stApp h1, .stApp h2, .stApp h3, .stApp label p {color: #203e32}
.block-container {max-width: 760px; padding-top: 4rem}
.stButton button {background: #236449; color: white; border-radius: 14px}
[data-testid="stChatInput"], [data-testid="stChatInput"] div, [data-testid="stChatInput"] textarea, [data-testid="stChatMessage"] {background:#fff!important;color:#203e32!important;border-radius:14px}
[data-testid="stChatInput"] textarea {caret-color:#236449;-webkit-text-fill-color:#203e32}
[data-testid="stChatInput"] textarea::placeholder {-webkit-text-fill-color:#63796e}
[data-testid="stBottom"], [data-testid="stBottom"]>div {background:#f5f8f4!important}
[data-testid="stChatInput"] button {background:#236449!important;color:white!important}
[data-testid="stChatMessage"] {border:1px solid #dce8df;padding:16px}
[data-testid="stChatMessage"] :is(p,li,strong,em,h3) {color:#203e32!important}
.stApp table {width:100%;border-collapse:collapse}
.stApp table :is(th,td) {padding:12px;border:1px solid #dce8df!important;background:white!important}
.stApp table tbody tr:nth-child(even) td {background:#f0f6f2!important}
.stApp table tbody tr:hover td {background:#e3f0e7!important}
.stApp table td,.stApp table td * {color:#203e32!important;-webkit-text-fill-color:#203e32!important}
.stApp table thead th,.stApp table thead th * {background:#236449!important;color:white!important;-webkit-text-fill-color:white!important}
</style>""", unsafe_allow_html=True)
st.title("Adaptive Wellness Guide")
st.caption("General wellness guidance only. Not a medical diagnosis.")

# Rotate general tips without making any AI calls.
tips = [
    "🌤️ Morning daylight helps regulate your sleep schedule.",
    "🚶 Try a short walk at a comfortable pace.",
    "🌳 Enjoy a quiet outdoor break when air quality is good.",
    "🧘 Try a minute of quiet meditation.",
    "🌬️ Breathe slowly without forcing or holding your breath.",
    "🥣 Dal provides both protein and fiber.",
    "🍎 Choose whole fruit for more fiber than juice.",
    "🥚 Eggs are a convenient source of protein.",
    "🥬 Add leafy greens to dal for extra variety.",
    "🍋 Lemon with dal can help you absorb plant iron.",
    "🌙 Keep a regular bedtime and wake-up time.",
    "💻 Relax your shoulders during screen breaks.",
    "💧 Keep drinking water within easy reach.",
    "🥕 Add grated carrots to your usual upma.",
    "🫘 Try roasted chana as a crunchy snack.",
    "🍳 Measure cooking oil with a spoon instead of pouring freely.",
    "🥜 If tolerated, nuts provide unsaturated fats.",
    "🍗 Cook chicken thoroughly before serving.",
    "🥞 Pesarattu is a protein-rich breakfast option.",
    "👀 Look into the distance during screen breaks.",
    "🎵 Take a quiet break with music you enjoy.",
    "☕ Late caffeine can make falling asleep harder.",
    "🥒 Add a vegetable you enjoy to lunch.",
    "🌻 If tolerated, sprinkle seeds over breakfast.",
]

@st.fragment(run_every=10)
def show_tip():
    # Keep the same tip during ordinary form reruns.
    start = st.session_state.setdefault("tip_start", time.monotonic())
    tip = tips[int((time.monotonic()-start)//10) % len(tips)]
    emoji, message = tip.split(" ", 1)
    st.markdown(f"""
    <style>
    .wellness-note {{
        position:fixed; right:max(24px, calc(50% - 630px)); top:32vh; z-index:50;
        box-sizing:border-box; width:208px; height:208px; padding:16px;
        background:#fffaf0; border:1px solid #dedcc7; border-radius:20px;
        box-shadow:0 6px 22px #254b3212; color:#234835; text-align:center;
        display:flex; flex-direction:column; justify-content:center; gap:9px;
        font-size:15px; line-height:1.35; overflow:auto;
    }}
    @media(max-width:1280px), (max-height:520px) {{
        .wellness-note {{position:static; margin:8px auto;}}
    }}
    </style>
    <aside class="wellness-note"><strong>Wellness Tip</strong>
    <span style="font-size:32px">{emoji}</span><span>{message}</span></aside>
    """, unsafe_allow_html=True)

# Each concern has its own follow-up question. The shared engine adds
# duration, impact, and category-specific warning prompts when relevant.
# "|" separates answer options to keep this directory easy to maintain.
DETAILS = {
    # Digestive health
    "Constipation": ("What changed recently?", "Less fiber|Less movement|Change in usual food or routine|New medicine"),
    "Bloating": ("When do you notice bloating?", "After meals|After fizzy drinks|Throughout the day|Around my period"),
    "Heartburn": ("When does the burning discomfort occur?", "After eating|When lying down|At night|During activity"),
    "Gas": ("When is gas most noticeable?", "After a particular food|After meals|Throughout the day|With a change in bowel habits"),
    "Indigestion": ("What do you notice most?", "Fullness after meals|Burning discomfort|Belching|Feeling sick"),
    "Diarrhea": ("What has changed?", "Loose stools|More frequent stools|Recent travel or food change|New medicine"),
    "Nausea": ("When does nausea occur?", "After eating|During travel|In the morning|At other times"),
    "Acid reflux": ("When is reflux most noticeable?", "After meals|When lying down|At night|During activity"),
    "IBS": ("Which issue is most troublesome?", "Constipation|Diarrhea|Bloating|Alternating bowel habits"),
    # Head and neurological health
    "Headache": ("Which pattern best describes the headache?", "New headache|Repeated headaches|After screen use|After poor sleep"),
    "Migraine": ("What is most troubling?", "Head pain|Sensitivity to light or sound|Nausea|Visual symptoms"),
    "Dizziness": ("What does the dizziness feel like?", "Spinning|Lightheadedness|Unsteadiness|Near fainting"),
    "Motion sickness": ("When do you notice it?", "Car or bus travel|Boat travel|Air travel|Other movement"),
    # Muscles and joints
    "Mild neck pain": ("When did you notice it?", "After screen time|After sleeping|After usual activity|No clear trigger"),
    "Back pain": ("Where is the discomfort?", "Lower back|Upper back|Middle back|Pain extending into a leg"),
    "Knee pain": ("When is it most noticeable?", "Walking|Climbing stairs|Bending|At rest"),
    "Shoulder pain": ("When is discomfort most noticeable?", "Reaching overhead|Lifting|Lying on the shoulder|At rest"),
    "Joint stiffness": ("When is stiffness most noticeable?", "On waking|After sitting|After activity|Throughout the day"),
    "Muscle cramps": ("When do cramps occur?", "During activity|After activity|At night|At rest"),
    # Skin health
    "Acne": ("What is your main concern?", "Pimples|Blackheads or whiteheads|Painful spots|Marks after acne"),
    "Dry skin": ("Where or when is dryness noticeable?", "Face|Hands|Body|After washing"),
    "Oily skin": ("When do you notice excess oil?", "Morning|Later in the day|After applying a product|Most of the time"),
    "Pigmentation": ("What kind of change have you noticed?", "Dark spots|Uneven tone|A lighter patch|A changing or new mark"),
    "Itching": ("Where do you notice itching?", "A small area|Several areas|Most of the body|After a new product"),
    "Eczema": ("What is most bothersome?", "Dryness|Itching|Cracked skin|Red or irritated patches"),
    "Rash": ("What does the rash look or feel like?", "Red patches|Raised bumps|Itchy areas|Painful or blistering areas"),
    # Hair and scalp
    "Hair loss": ("What pattern have you noticed?", "Gradual thinning|More shedding|Sudden hair loss|Bald patches"),
    "Dandruff": ("What do you notice on your scalp?", "Dry flakes|Oily flakes|Itching|Redness"),
    "Dry scalp": ("When is dryness noticeable?", "After washing|In cold weather|After a product change|All the time"),
    "Oily scalp": ("When does your scalp feel oily?", "Soon after washing|Next day|After exercise|All the time"),
    "Hair breakage": ("What change have you noticed?", "Split ends|Short broken strands|After heat styling|After chemical treatment"),
    # Menstrual and reproductive health
    "Period cramps": ("When do cramps occur?", "Before bleeding starts|During the first days of bleeding|Throughout the period|Between periods"),
    "Irregular periods": ("What has changed in your cycle?", "Periods come earlier|Periods come later|Skipped cycles|Timing varies"),
    "PMS": ("Which change bothers you most before your period?", "Mood changes|Bloating|Breast tenderness|Headache or tiredness"),
    "PCOS": ("What would you like to discuss?", "Cycle changes|Skin changes|Hair changes|A previously diagnosed condition"),
    "Menopause symptoms": ("Which change is most noticeable?", "Hot flushes|Night sweats|Sleep changes|Vaginal dryness or cycle changes"),
    "Missed or delayed periods": ("How has your period changed?", "One period is late|One period was missed|Several periods were missed|Not tracking cycles"),
    "Heavy periods": ("What change have you noticed?", "More bleeding than usual|Longer bleeding|Clots|Bleeding affects daily activities"),
    "Light periods": ("What change have you noticed?", "Less bleeding than usual|Shorter period|Only spotting|New pattern after contraception"),
    "Bleeding between periods": ("When do you notice bleeding?", "Between usual periods|After sex|After starting contraception|Unclear timing"),
    "Bleeding after menopause": ("What have you noticed?", "Spotting|Light bleeding|Heavier bleeding|Repeated episodes"),
    # Respiratory health
    "Common cold": ("Which symptom is most troublesome?", "Runny nose|Blocked nose|Sore throat|Cough"),
    "Cough": ("What type of cough is it?", "Dry|With mucus|Mostly at night|Triggered by activity"),
    "Sneezing": ("When is sneezing most noticeable?", "Around dust|Outdoors|After waking|Along with a cold"),
    "Nasal congestion": ("What pattern do you notice?", "One side|Both sides|At night|Around allergens"),
    "Seasonal allergies": ("Which exposures seem relevant?", "Pollen|Dust|Pets|Weather change"),
    "Asthma": ("What would you like to discuss?", "Cough|Wheeze|Symptoms with activity|Previously diagnosed asthma management"),
    # Eye health
    "Eye strain": ("When do your eyes feel strained?", "After screen time|While reading|Driving|At the end of the day"),
    "Dry eyes": ("What do you notice most?", "Gritty feeling|Dryness|Watery eyes|Discomfort with contact lenses"),
    "Eye redness": ("What accompanies redness?", "Itching|Watering|Discharge|Discomfort"),
    "Screen-related eye discomfort": ("When does discomfort begin?", "After prolonged screen use|During reading|In bright light|At the end of the day"),
    # Oral health
    "Bad breath": ("When do you notice it?", "On waking|After certain foods|Throughout the day|Along with mouth dryness"),
    "Mouth ulcers": ("What pattern have you noticed?", "One ulcer|Several ulcers|Repeated ulcers|An ulcer that has not healed"),
    "Sensitive teeth": ("What triggers sensitivity?", "Cold drinks|Hot drinks|Sweet foods|Brushing"),
    "Gum discomfort": ("What do you notice?", "Tenderness|Bleeding during brushing|Swelling|A change in gum appearance"),
    "Toothache": ("When do you notice pain?", "When biting|With hot or cold foods|At rest|At night"),
    # Sleep health
    "Sleep difficulty": ("What is most difficult?", "Falling asleep|Staying asleep|Waking early|Irregular bedtime"),
    "Disturbed sleep": ("What interrupts your sleep?", "Noise|Frequent awakenings|Discomfort|Gasping or choking"),
    "Daytime sleepiness": ("When do you feel sleepy?", "On waking|During work or study|While driving|Throughout the day"),
    "Irregular sleep schedule": ("What affects your schedule?", "Shift work|Late-night screens|Changing wake times|Travel"),
    "Snoring": ("What have you or someone else noticed?", "Occasional snoring|Frequent loud snoring|Gasping or pauses in breathing|Daytime tiredness"),
    # Mental well-being
    "Stress": ("What would you like support with?", "Work or study|Relationships|Daily responsibilities|No clear trigger"),
    "Anxiety": ("When do you notice anxiety?", "Specific situations|Social situations|Before sleep|Throughout the day"),
    "Low mood": ("Which change is most noticeable?", "Reduced interest|Feeling sad|Changes in sleep|Difficulty concentrating"),
    "Overthinking": ("When is it most noticeable?", "Before decisions|About past events|Before sleep|During work or study"),
    "Burnout": ("Which difficulty is most noticeable?", "Exhaustion|Difficulty concentrating|Feeling overwhelmed|Reduced motivation"),
    # Weight management: no diets, calorie targets, or weight-loss advice.
    "Weight gain": ("What would you like to discuss?", "Recent unexpected change|Gradual change|Changes in routine|General health questions"),
    "Weight loss": ("What would you like support with?", "Unintentional weight change|Questions about body image|General health goals|Discussing nutrition with a clinician"),
    "Underweight": ("What is your concern?", "Change in weight|Poor appetite|Energy levels|Nutrition assessment"),
    "Obesity": ("What would you like support with?", "General health|Mobility or comfort|Sleep concerns|Discussing care options"),
    # Nutrition and energy
    "Fatigue": ("When is fatigue most noticeable?", "On waking|After activity|During the day|Throughout the day"),
    "Low energy": ("When do you feel low on energy?", "Morning|Afternoon|After activity|All day"),
    "Poor appetite": ("What change have you noticed?", "Eating less than usual|Feeling full quickly|Food is less appealing|Nausea with meals"),
    "Dehydration": ("What are you concerned about?", "Thirst|Darker urine|Reduced fluid intake|Recent illness or sweating"),
    "Nutrient deficiency": ("What is the concern based on?", "A test result|Clinician's advice|Symptoms I am concerned about|General nutrition questions"),
    # Heart and metabolic health
    "High blood pressure": ("What prompted your concern?", "Recent blood pressure reading|Clinician diagnosis|Questions about follow-up|Symptoms I am concerned about"),
    "Low blood pressure": ("What prompted your concern?", "Blood pressure reading|Lightheadedness|Standing up|Clinician diagnosis"),
    "High cholesterol": ("What prompted your concern?", "Recent test result|Clinician diagnosis|Family history|Understanding follow-up"),
    "Diabetes": ("What would you like to discuss?", "Recent test result|Previously diagnosed diabetes|Glucose readings|A new concern"),
    "Prediabetes": ("What prompted your concern?", "Recent test result|Clinician advice|Family history|General questions"),
    # Thyroid health
    "Hypothyroidism": ("What would you like to discuss?", "Test result|Previously diagnosed condition|Energy or temperature changes|Follow-up questions"),
    "Hyperthyroidism": ("What would you like to discuss?", "Test result|Previously diagnosed condition|Heartbeat or heat-related changes|Follow-up questions"),
    # Kidney and urinary health
    "Frequent urination": ("When is it most noticeable?", "During the day|At night|After fluids|New frequent urge"),
    "Painful urination": ("What accompanies the discomfort?", "Frequent urge|Burning|Lower tummy discomfort|No other change"),
    "Kidney stones": ("What prompted your concern?", "Previous diagnosis|Recent scan|Side or back discomfort|Questions about follow-up"),
    "Urinary discomfort": ("What do you notice?", "Burning|Pressure|Frequent urge|Changes in urine"),
    # General health
    "Fever": ("What have you noticed?", "Measured temperature|Feeling hot or shivery|Fever returning|Other symptoms"),
    "Body aches": ("Where do you notice discomfort?", "Several muscles|One area|Joints|After usual activity"),
    "Weakness": ("What best describes the concern?", "Tired or low on energy|General loss of strength|Weakness in one limb or one side|Not sure"),
    "Excessive sweating": ("When do you notice sweating?", "During activity|At rest|At night|Around stress"),
    # Lifestyle and posture
    "Sedentary lifestyle": ("What would you like to improve?", "Breaks from sitting|Comfort while working|Everyday movement|General habits"),
    "Poor posture": ("When is posture a concern?", "Working at a desk|Using a phone|Standing|While sitting"),
    "Excessive screen time": ("Which change would you like to make?", "Take more breaks|Reduce late screen use|Improve workstation comfort|Balance activities"),
    "Physical inactivity": ("What would you like to discuss?", "Building a comfortable routine|Movement at work|Time constraints|Barriers to activity"),
    "General wellness": ("Which area interests you most?", "Sleep habits|Everyday movement|Relaxation|Balanced meals"),
    "Other / Not listed": ("What best describes your goal?", "Understand a new concern|Discuss a diagnosed condition|General wellness|Prepare for an appointment"),
}

# Prompts focus on relevant warning signs, not a single general checklist.
# These are examples, not an exhaustive clinical assessment.
WARNINGS = {
    "Digestive health": "Severe or sudden abdominal pain, blood in vomit or stool, repeated vomiting, or inability to pass stool or gas with swelling",
    "Head and neurological health": "A sudden extremely painful headache, new weakness on one side, speech difficulty, sudden vision loss, fainting, or confusion",
    "Muscles and joints": "Major injury, new loss of strength or sensation, or new bladder/bowel control changes or numbness around the groin with back pain",
    "Skin health": "A rapidly worsening painful rash, blistering or peeling skin, rash with fever, or sudden swelling of the lips, tongue or throat",
    "Hair and scalp": "A rapidly worsening painful or infected-looking scalp, fever with a scalp rash, or sudden swelling of the lips, tongue or throat",
    "Menstrual and reproductive health": "Severe or sudden pelvic pain, heavy bleeding with dizziness or faintness, or possible pregnancy with pain or bleeding",
    "Respiratory health": "Difficulty breathing, chest pain, coughing up blood, or rapidly worsening breathing symptoms",
    "Eye health": "Sudden sight changes, severe eye pain, eye injury, or a painful red eye (especially with contact lenses)",
    "Oral health": "Swelling near the eye or neck, difficulty swallowing or breathing, or rapidly increasing facial swelling",
    "Sleep health": "Repeated gasping or pauses in breathing during sleep, or sudden dangerous sleepiness such as while driving",
    "Mental well-being": "Feeling unable to stay safe, thoughts of self-harm or suicide, or a mental health crisis",
    "Weight management": "Fainting, severe weakness, or sudden unexplained weight changes accompanied by feeling very unwell",
    "Nutrition and energy": "Confusion, fainting, inability to keep fluids down, or severe weakness",
    "Heart and metabolic health": "Chest pain, severe breathlessness, fainting, confusion, or feeling very unwell with abnormal glucose readings",
    "Thyroid health": "Chest pain, fainting, confusion, or a racing heartbeat with severe illness",
    "Kidney and urinary health": "Blood in urine, inability to urinate, severe side or back pain, fever with urinary symptoms, or vomiting with side pain",
    "General health": "Sudden one-sided weakness, confusion, fainting, a severe headache with fever and stiff neck, or rapidly worsening illness",
    "Other": "Severe or rapidly worsening symptoms, sudden weakness, chest pain, fainting, or trouble breathing",
}
# Lifestyle concerns are goals, not symptoms. No irrelevant warning quiz.
REFERRAL = {
    "Menstrual and reproductive health": "a primary-care clinician or gynecologist",
    "Eye health": "an eye-care professional",
    "Oral health": "a dentist",
    "Mental well-being": "a mental-health professional or primary-care clinician",
    "Weight management": "a clinician or registered dietitian",
    "Nutrition and energy": "a clinician or registered dietitian",
    "Skin health": "a clinician or dermatologist",
    "Hair and scalp": "a clinician or dermatologist",
}
# Educational reference links are not generated by the LLM.
RESOURCES = {
    "Menstrual and reproductive health": ("NHS: periods and menstrual health", "https://www.nhs.uk/conditions/periods/"),
    "Sleep health": ("NHS: sleep difficulties", "https://www.nhs.uk/conditions/insomnia/"),
    "Digestive health": ("NHS: abdominal symptoms", "https://www.nhs.uk/symptoms/stomach-ache/"),
    "Mental well-being": ("NHS: mental health", "https://www.nhs.uk/mental-health/"),
    "Other": ("MedlinePlus: health topics", "https://medlineplus.gov/healthtopics.html"),
}

AI_CONCERNS = {"Constipation", "Bloating", "Mild neck pain", "Sleep difficulty"}
CONCERN_CATEGORY = {c: group for group, items in CATEGORIES.items() for c in items}
CONCERN_CATEGORY["Other / Not listed"] = "Other"
CYCLE_CONCERNS = set(CATEGORIES["Menstrual and reproductive health"])
URGENT_CHOICES = {
    "Weakness": {"Weakness in one limb or one side"},
    "Rash": {"Painful or blistering areas"},
    "Dizziness": {"Near fainting"},
}
REVIEW_CHOICES = {
    "Hair loss": {"Sudden hair loss", "Bald patches"},
    "Pigmentation": {"A changing or new mark"},
    "Mouth ulcers": {"An ulcer that has not healed"},
    "Disturbed sleep": {"Gasping or choking"},
    "Daytime sleepiness": {"While driving"},
    "Snoring": {"Gasping or pauses in breathing"},
    "Heartburn": {"During activity"},
    "Acid reflux": {"During activity"},
}

def followup_fields(concern):
    """Return the selected concern's questions without any UI or API calls."""
    group = CONCERN_CATEGORY[concern]
    label, raw_options = DETAILS[concern]
    options = list(dict.fromkeys(raw_options.split("|") + ["None of these", "Not sure"]))
    fields = [("detail", label, options)]
    if concern in CYCLE_CONCERNS:
        if concern not in {"Menopause symptoms", "Bleeding after menopause"}:
            fields.append(("pregnancy", "Could you be pregnant?",
                           ["Yes", "No", "Not sure", "Prefer not to answer"]))
        fields.append(("cycle_change", "Is this a new change from your usual pattern?",
                       ["Yes", "No", "Not sure", "Not applicable"]))
        fields.append(("cycle_context", "Any recent change you want to note?",
                       ["Stress or sleep", "Contraception or medicine", "Recent pregnancy or birth",
                        "Illness or routine change", "None of these", "Not sure", "Prefer not to answer"]))
    elif group == "Lifestyle and posture":
        fields.append(("barrier", "What makes this habit difficult?",
                       ["Time", "Work or study", "Comfort or access", "None of these", "Not sure"]))
    elif group in {"Skin health", "Hair and scalp"}:
        fields.append(("recent_change", "Any new product or routine change?",
                       ["Yes", "No", "Not sure"]))
    elif group in {"Heart and metabolic health", "Thyroid health"}:
        fields.append(("diagnosis", "Has a clinician evaluated this concern?",
                       ["Yes", "No", "Not sure"]))
    if group != "Lifestyle and posture":
        fields.append(("duration", "How long has this been happening?",
                       ["Today", "A few days", "Several weeks or months", "Longer or recurring", "Not sure"]))
        if concern not in AI_CONCERNS:
            fields.append(("impact", "How much does this affect your daily life?",
                           ["A little", "Somewhat", "A lot", "Not sure", "Not applicable"]))
    return fields

def safety_route(concern, risk, answers):
    """Conservative routing for demo purposes; not medical clearance."""
    group = CONCERN_CATEGORY[concern]
    if answers.get("detail") in URGENT_CHOICES.get(concern, set()):
        return "urgent"
    if group in WARNINGS:
        if risk == "Yes":
            return "urgent"
        if risk == "Not sure":
            return "uncertain"
        if risk != "None of these":
            return "incomplete"
    if any(answers.get(key) is None for key, _, _ in followup_fields(concern)):
        return "incomplete"
    if answers.get("detail") in REVIEW_CHOICES.get(concern, set()):
        return "review"
    if concern in {"Bleeding after menopause", "Bleeding between periods"}:
        return "review"
    if concern in CYCLE_CONCERNS and answers.get("pregnancy") in {
        "Yes", "Not sure", "Prefer not to answer"
    }:
        return "pregnancy_review"
    if concern == "Diarrhea" and answers.get("duration") in {"Several weeks or months", "Longer or recurring", "Not sure"}:
        return "review"
    if concern not in AI_CONCERNS:
        return "notes"
    if answers.get("stable") is None or answers.get("medical_context") is None:
        return "incomplete"
    if answers.get("stable") != "Yes" or answers.get("medical_context") != "No":
        return "review"
    if answers.get("duration") not in {"Today", "A few days"}:
        return "review"
    return "ai"

def show_summary(group, concern, age, fields, answers, notice=None):
    """No network calls. Produce a useful summary for every listed topic."""
    st.subheader("3. Your concern summary")
    if notice:
        st.info(notice)
    rows = [f"Concern: {concern}", f"Age: {age}"]
    for key, label, _ in fields:
        if answers.get(key) is not None:
            rows.append(f"{label} {answers[key]}")
    summary = "\n".join(rows + ["", "These notes do not establish a diagnosis."])
    st.write(f"**{concern}**")
    for key, label, _ in fields:
        if answers.get(key) is not None:
            st.write(f"**{label}** {answers[key]}")
    if group == "Menstrual and reproductive health":
        st.write("**What to discuss:** Your usual cycle, changes in timing or bleeding, pain, medicines or contraception, and whether pregnancy is possible.")
    elif group == "Skin health" or group == "Hair and scalp":
        st.write("**What to discuss:** The affected area, changes in appearance, timing, and recent products or treatments.")
    elif group == "Heart and metabolic health" or group == "Thyroid health":
        st.write("**What to discuss:** Recent readings or test results, any new symptoms, current medicines and follow-up.")
    elif group == "Oral health":
        st.write("**What to discuss:** The affected tooth or area, discomfort triggers, and any recent dental work.")
    elif group == "Eye health":
        st.write("**What to discuss:** Which eye is affected, any vision changes, contact lens use and timing.")
    elif group == "Mental well-being":
        st.write("**What to discuss:** Changes in mood, sleep, daily functioning and support needs.")
    if group == "Lifestyle and posture":
        st.caption("Use this summary to reflect on your habits or discuss achievable goals with a qualified professional. It is not an exercise prescription.")
    else:
        st.write("**Your next step:** Discuss this information with " + REFERRAL.get(group, "a healthcare professional") + ".")
        st.caption("These answers cannot establish a diagnosis. Seek professional advice for persistent, unexplained or worsening symptoms.")
    st.download_button("Save my summary", summary, file_name="wellness_summary.txt", mime="text/plain")
    label, url = (("NHS: diarrhea and vomiting", "https://www.nhs.uk/symptoms/diarrhoea-and-vomiting/")
                  if concern == "Diarrhea" else RESOURCES.get(group, RESOURCES["Other"]))
    st.markdown(f"[{label}]({url})")

def main():
    state = st.session_state
    # Important: don't carry a previous guide or conversation into a new concern.
    st.subheader("1. Tell us about yourself")
    st.caption("Choose a concern to see relevant questions. Answers stay in this session unless you consent to AI processing.")
    age = st.number_input("Age in years ", min_value=1, max_value=120, value=None, step=1)
    category = st.selectbox("Health category", list(CATEGORIES), index=None, placeholder="All categories")
    choices = CATEGORIES[category] if category else [c for group in CATEGORIES.values() for c in group]
    concern = st.selectbox("What would you like help with?", choices + ["Other / Not listed"], index=None,
                           key=f"concern_{category or 'all'}")
    if st.button("Start over"):
        state.clear()
        st.rerun()
    # An emergency message stays visible even if the selected topic changes.
    if state.get("blocked"):
        st.error(state.get("block_message", "Seek urgent medical assessment. If symptoms are severe or sudden, call local emergency services now."))
        st.stop()
    st.caption("If you have severe trouble breathing, chest pain, sudden weakness, or another emergency, call local emergency services now; do not use this app.")
    selection = (age, category, concern)
    if state.get("started") != selection:
        state.update(guide=None, history=[], profile=None)
    if st.button("Continue", type="primary"):
        if age is None or concern is None:
            st.warning("Enter your age and select a concern to continue.")
        else:
            # Fresh questionnaire state on each deliberate Continue.
            state["form_version"] = state.get("form_version", 0) + 1
            state.update(started=selection, guide=None, history=[], profile=None)
    if age is not None and age < 18:
        st.warning("This guide is for adults only. Ask a trusted adult and a pediatric clinician for help.")
        st.stop()
    if age is None or concern is None or state.get("started") != selection:
        show_tip()
        st.stop()

    group = CONCERN_CATEGORY[concern]
    prefix = f"q_{state.get('form_version', 0)}"
    st.subheader(f"2. {concern} — follow-up questions")
    if concern not in AI_CONCERNS:
        st.caption("Complete the questions to get a summary and open the wellness chatbot.")
    risk = "Not applicable"
    if group in WARNINGS:
        # Keep warning questions short and relevant. No clinical guarantee.
        st.caption("Example warning signs (not a complete list): " + WARNINGS[group] + ".")
        risk = st.radio("Are any of these present?", ["Yes", "Not sure", "None of these"],
                        index=None, key=f"{prefix}_risk")
        if risk == "Yes":
            state.update(blocked=True, block_message="Please seek prompt medical assessment now. For severe or sudden symptoms, difficulty breathing, or immediate danger, call local emergency services. Do not continue with the wellness guide.")
            st.rerun()
        if risk == "Not sure":
            state.update(profile=None, guide=None, history=[])
            st.warning("Contact a healthcare professional promptly to clarify these warning signs. For severe or sudden symptoms, call local emergency services now.")
            st.stop()

    fields = followup_fields(concern)
    answers = {}
    for key, label, options in fields:
        answers[key] = st.radio(label, options, index=None, key=f"{prefix}_{key}")

    if concern in AI_CONCERNS:
        answers["stable"] = st.radio("Are your symptoms mild and stable?", ["Yes", "No", "Not sure"],
                                     index=None, key=f"{prefix}_stable")
        answers["medical_context"] = st.radio(
            "Are you pregnant or possibly pregnant, recently postpartum, or managing a medical condition or medicine that could affect this concern?",
            ["Yes", "No", "Not sure", "Prefer not to answer"], index=None, key=f"{prefix}_medical_context")

    route = safety_route(concern, risk, answers)
    if route == "urgent":
        msg = ("Call local emergency services now for sudden or new one-sided weakness, even if it improves."
               if concern == "Weakness" else "Seek urgent medical assessment. For severe or sudden symptoms, call local emergency services now.")
        state.update(blocked=True, block_message=msg)
        st.rerun()
    if route in {"incomplete", "uncertain"}:
        state.update(profile=None, guide=None, history=[])
        st.caption("Select an answer for each question to continue.")
        st.stop()

    # Each completed questionnaire reaches the SAME summary and chat flow.
    # Medical review routes provide education, never a personal treatment plan.
    notice = None
    if route == "review":
        notice = ("Arrange a medical review for bleeding after menopause, even once."
                  if concern == "Bleeding after menopause" else
                  "Arrange a healthcare review for this concern. The app cannot establish whether self-care is appropriate.")
        if concern == "Diarrhea":
            notice = "Persistent diarrhea needs medical assessment promptly. Do not delay seeking care while using the chatbot."
        if concern == "Daytime sleepiness" and answers.get("detail") == "While driving":
            notice = "Do not drive when sleepy. Arrange a medical review."
    elif route == "pregnancy_review":
        notice = ("If pregnancy is possible, speak with a healthcare professional about assessment. "
                  "If you have pain or bleeding with possible pregnancy, seek urgent assessment rather than using this app.")
    show_summary(group, concern, age, fields, answers, notice)
    show_tip()

    # Only the original four mild concerns receive general wellness suggestions.
    # All other concerns have educational guides and educational chat.
    mode = "wellness" if route == "ai" else "education"
    diet, restrictions = "", ""
    if mode == "wellness" and concern in {"Bloating", "Constipation"}:
        diet = st.selectbox("Food preference", ["Vegetarian", "Non-vegetarian", "Vegan", "No preference"])
        restrictions = st.text_input("Food allergies or restrictions (optional; omit identifying details)")
    data = dict(
        age=age, concern=concern, category=group, route=route, mode=mode,
        red_flags=risk, duration=answers.get("duration", "Not applicable"),
        mild_and_stable=answers.get("stable", "Not applicable"),
        recent_changes=answers.get("detail", "Not provided"),
        medical_context=answers.get("medical_context", "Not applicable"),
        responses={label: answers[key] for key, label, _ in fields},
        answers_complete=True
    )
    if diet:
        data.update(food_preference=diet, food_restrictions=restrictions.strip() or "Not provided")
    if state.get("profile") != data:
        state.update(profile=data, guide=None, history=[],
                     profile_version=state.get("profile_version", 0) + 1)
    consent_key = f"{prefix}_consent_{state.get('profile_version', 0)}"

    st.subheader("4. AI guide and wellness chatbot")
    if mode == "education":
        st.caption("Ask about the concern, medical terms, and what to discuss with a clinician. The assistant does not diagnose or give individualized treatment.")
    else:
        st.caption("Ask about general wellness suggestions or generate an optional guide.")
    consent = st.checkbox(
        "I agree to send my age, health answers, diet details, generated guide and chat messages "
        "to Groq for AI processing. Do not enter identifying details.",
        key=consent_key)
    if not consent:
        state.update(guide=None, history=[])
        st.caption("Enable AI processing above to start chatting.")
        st.chat_input("Ask about your concern…", disabled=True)
        return

    # The backend is imported only after consent; it initializes the LLM lazily.
    try:
        from wellness import generate_wellness_guide, ask_chatbot
    except ImportError:
        st.error("Could not load wellness.py. Check your files and installed dependencies.")
        st.chat_input("Chat unavailable", disabled=True)
        return

    # Generating a guide is OPTIONAL. It no longer gates the chat.
    if not state.get("guide"):
        button_label = "Get wellness suggestions" if mode == "wellness" else "Get general information"
        if st.button(button_label, type="primary"):
            try:
                with st.spinner("Preparing your guide..."):
                    guide = generate_wellness_guide(data)
                if guide.startswith("STOP:"):
                    state.update(blocked=True, block_message=guide.removeprefix("STOP:").strip())
                elif guide.strip():
                    state.guide = guide
                else:
                    st.warning("No guide was returned. Try again.")
            except Exception:
                st.error("Guide unavailable. Check GROQ_API_KEY, connection and Groq usage limits.")
            if state.get("blocked"):
                st.rerun()
    if state.get("guide"):
        st.subheader("Your wellness guide" if mode == "wellness" else "About your concern")
        st.markdown(state.guide)
        st.info("AI-generated information may be inaccurate. It does not replace medical care.")

    st.subheader("Ask your wellness chatbot")
    st.caption(f"Chat context: {concern}. For new or worsening symptoms, seek medical advice.")
    if not state.history:
        st.chat_message("assistant").write(
            f"Hi! I can explain general information about {concern.lower()} "
            "and help you prepare questions for a healthcare professional. What would you like to know?")
    for item in state.history:
        role = "user" if item.type == "human" else "assistant"
        st.chat_message(role).write(item.content)

    message = st.chat_input(f"Ask about {concern.lower()}…", max_chars=1500)
    if message and message.strip():
        st.chat_message("user").write(message)
        try:
            with st.spinner("Preparing a reply..."):
                reply, blocked = ask_chatbot(message.strip(), data, state.get("guide") or "",
                                             state.history, state.get("blocked", False))
        except Exception:
            st.error("Chat unavailable. Check GROQ_API_KEY, connection and Groq usage limits.")
            return
        if blocked:
            state.update(blocked=True, block_message=reply)
            st.rerun()
        st.chat_message("assistant").write(reply)

if __name__ == "__main__":
    main()
