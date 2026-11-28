import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Student Result Predictor", page_icon="🎓")

model = joblib.load("student_model.pkl")

FEATURES = [
    "school", "sex", "age", "address", "Medu", "Fedu", "Mjob", "Fjob",
    "traveltime", "studytime", "failures", "schoolsup", "famsup", "paid",
    "activities", "internet", "famrel", "absences",
]

# LabelEncoder alphabetical order mapping (same as the notebook)
SCHOOL = {"Gabriel Pereira (GP)": 0, "Mousinho da Silveira (MS)": 1}
SEX = {"Female": 0, "Male": 1}
ADDRESS = {"Rural": 0, "Urban": 1}
JOB = {"At home": 0, "Health": 1, "Other": 2, "Services": 3, "Teacher": 4}
YESNO = {"No": 0, "Yes": 1}
EDU = {
    "0 - None": 0,
    "1 - Primary (4th grade)": 1,
    "2 - 5th to 9th grade": 2,
    "3 - Secondary": 3,
    "4 - Higher education": 4,
}
TRAVEL = {"< 15 min": 1, "15-30 min": 2, "30 min - 1 hour": 3, "> 1 hour": 4}
STUDY = {"< 2 hours": 1, "2-5 hours": 2, "5-10 hours": 3, "> 10 hours": 4}

st.title("🎓 Student Pass/Fail Predictor")
st.caption(
    "Predicts whether a student will pass (final grade >= 10) in Portuguese.")

col1, col2 = st.columns(2)
with col1:
    school = st.selectbox("School", list(SCHOOL))
    sex = st.selectbox("Sex", list(SEX))
    age = st.slider("Age", 15, 22, 17)
    address = st.selectbox("Address", list(ADDRESS))
    medu = st.selectbox("Mother's education", list(EDU), index=2)
    fedu = st.selectbox("Father's education", list(EDU), index=2)
    mjob = st.selectbox("Mother's job", list(JOB), index=2)
    fjob = st.selectbox("Father's job", list(JOB), index=2)
    traveltime = st.selectbox("Travel time to school", list(TRAVEL))
with col2:
    studytime = st.selectbox("Weekly study time", list(STUDY), index=1)
    failures = st.number_input("Past class failures", 0, 3, 0)
    schoolsup = st.selectbox("Extra school support", list(YESNO))
    famsup = st.selectbox("Family educational support", list(YESNO), index=1)
    paid = st.selectbox("Extra paid classes", list(YESNO))
    activities = st.selectbox("Extra-curricular activities", list(YESNO))
    internet = st.selectbox("Internet at home", list(YESNO), index=1)
    famrel = st.slider(
        "Family relationship quality (1 bad - 5 excellent)", 1, 5, 4)
    absences = st.number_input("Absences", 0, 93, 2)

if st.button("Predict"):
    row = pd.DataFrame([{
        "school": SCHOOL[school],
        "sex": SEX[sex],
        "age": age,
        "address": ADDRESS[address],
        "Medu": EDU[medu],
        "Fedu": EDU[fedu],
        "Mjob": JOB[mjob],
        "Fjob": JOB[fjob],
        "traveltime": TRAVEL[traveltime],
        "studytime": STUDY[studytime],
        "failures": failures,
        "schoolsup": YESNO[schoolsup],
        "famsup": YESNO[famsup],
        "paid": YESNO[paid],
        "activities": YESNO[activities],
        "internet": YESNO[internet],
        "famrel": famrel,
        "absences": absences,
    }])[FEATURES]

    proba = dict(zip(model.classes_, model.predict_proba(row)[0]))
    p_pass, p_fail = proba["Pass"], proba["Fail"]

    if p_pass >= 0.5:
        st.success(f"Likely to PASS ({p_pass:.0%} chance)")
    else:
        st.error(f"At risk of FAILING ({p_fail:.0%} chance)")
    st.progress(float(p_pass), text=f"Pass probability: {p_pass:.0%}")
    st.caption(
        "This model is only moderately accurate, especially for the Fail class. "
        "Use it as an early-warning hint, not a final decision."
    )
