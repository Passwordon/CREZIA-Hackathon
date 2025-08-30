import streamlit as st

# Page config
st.set_page_config(
    page_title="Medical Drug Interaction Advisor",
    page_icon="💊",
    layout="wide",
)

# Custom CSS for medicinal background and styling
st.markdown("""
<style>
/* Background image */
[data-testid="stAppViewContainer"] {
    background-image: url('https://images.unsplash.com/photo-1588776814546-8e17cdd7ca3a?auto=format&fit=crop&w=1470&q=80');
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    filter: brightness(0.85);
}

/* Content container */
.block-container {
    background-color: rgba(255,255,255,0.9) !important;
    border-radius: 15px;
    padding: 2rem 3rem;
    box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

/* Hide menu & footer */
#MainMenu, footer {visibility: hidden;}

/* Headings & welcome */
h1, h2, h3 {
    color: #2A5D34;
    text-align: center;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.welcome {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    color: #3E4E3E;
    background-color: #ddecde;
    padding: 20px 30px;
    border-radius: 12px;
    margin-bottom: 25px;
    box-shadow: 3px 3px 10px rgba(0,0,0,0.1);
    font-size: 1.3rem;
    text-align: center;
}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background-color: #e6f2e6;
    padding: 20px;
    border-radius: 15px;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

/* Buttons */
button[kind="primary"] {
    background-color: #3b7a41 !important;
    border-color: #2a5d34 !important;
    color: white !important;
}

button[kind="primary"]:hover {
    background-color: #2a5d34 !important;
}

/* Text info color */
.stInfo {
    color: #3b7a41 !important;
}
</style>
""", unsafe_allow_html=True)

# Welcome Header
st.markdown('<div class="welcome"><h1>Welcome to the Medical Drug Interaction & Dosage Advisor 💊</h1><p>Your trusted assistant to check drug safety and appropriate dosage for all ages.</p></div>', unsafe_allow_html=True)

# Drugs list - common Indian drugs included
DRUGS = [
    "Paracetamol", "Ibuprofen", "Aspirin", "Warfarin", "Amoxicillin",
    "Ciprofloxacin", "Metformin", "Atorvastatin", "Omeprazole", "Salbutamol",
    "Diclofenac", "Azithromycin", "Levocetirizine", "Pantoprazole",
]

# Sidebar form for inputs
with st.sidebar.form("input_form"):
    st.header("Patient & Drug Information 🩺")
    drug1 = st.selectbox("💊 Select Drug 1", DRUGS, index=0)
    drug2 = st.selectbox("💊 Select Drug 2", DRUGS, index=1)
    age = st.slider("👶 Patient Age (years)", 0, 105, 30)
    weight = st.number_input("⚖️ Patient Weight (kg)", min_value=1.0, max_value=500.0, value=70.0, step=0.5, format="%.1f")
    height_cm = st.number_input("📏 Patient Height (cm)", min_value=30, max_value=250, value=170, step=1)
    submit = st.form_submit_button("🩹 Analyze")

def calculate_bmi(weight_kg, height_cm):
    height_m = height_cm / 100
    if height_m > 0:
        return weight_kg / (height_m ** 2)
    else:
        return None

if submit:
    bmi = calculate_bmi(weight, height_cm)
    age_cat = "child" if age < 12 else "senior" if age >= 65 else "adult"

    INTERACTIONS = {
        ("Paracetamol", "Ibuprofen"): "Safe",
        ("Warfarin", "Aspirin"): "Increased bleeding risk",
        ("Paracetamol", "Warfarin"): "Monitor INR levels",
        ("Ibuprofen", "Aspirin"): "Increased GI risk",
        ("Amoxicillin", "Warfarin"): "May increase bleeding risk (monitor closely)",
        ("Ciprofloxacin", "Metformin"): "Monitor blood glucose levels",
        ("Atorvastatin", "Omeprazole"): "No significant interaction",
        ("Salbutamol", "Diclofenac"): "Safe",
        ("Azithromycin", "Levocetirizine"): "No known interaction",
    }
    DOSAGES = {
        "Paracetamol": {"child": 250, "adult": 500, "senior": 400},
        "Ibuprofen": {"child": 200, "adult": 400, "senior": 300},
        "Aspirin": {"child": 40, "adult": 300, "senior": 150},
        "Warfarin": {"child": 1, "adult": 5, "senior": 3},
        "Amoxicillin": {"child": 250, "adult": 500, "senior": 500},
        "Ciprofloxacin": {"child": 100, "adult": 500, "senior": 400},
        "Metformin": {"child": 500, "adult": 1000, "senior": 850},
        "Atorvastatin": {"child": 10, "adult": 20, "senior": 10},
        "Omeprazole": {"child": 10, "adult": 20, "senior": 20},
        "Salbutamol": {"child": 100, "adult": 200, "senior": 100},
        "Diclofenac": {"child": 25, "adult": 50, "senior": 50},
        "Azithromycin": {"child": 150, "adult": 500, "senior": 250},
        "Levocetirizine": {"child": 2.5, "adult": 5, "senior": 5},
        "Pantoprazole": {"child": 20, "adult": 40, "senior": 20},
    }
    ALTERNATIVES = {
        "Warfarin": ["Apixaban", "Dabigatran"],
        "Aspirin": ["Clopidogrel", "Dipyridamole"],
        "Metformin": ["Glipizide", "Gliclazide"],
        "Amoxicillin": ["Doxycycline", "Azithromycin"],
    }

    d1, d2 = drug1.capitalize(), drug2.capitalize()
    interaction = INTERACTIONS.get((d1, d2)) or INTERACTIONS.get((d2, d1)) or "No known interaction"
    dose1 = DOSAGES.get(d1, {}).get(age_cat, "Unknown")
    dose2 = DOSAGES.get(d2, {}).get(age_cat, "Unknown")

    # Show patient health info
    st.markdown("## Patient Health Data 🧑‍⚕️")
    st.write(f"- Age: {age} years ({age_cat})")
    st.write(f"- Weight: {weight} kg")
    st.write(f"- Height: {height_cm} cm")
    if bmi:
        st.write(f"- **Body Mass Index (BMI):** {bmi:.2f}")
        if bmi < 18.5:
            st.warning("⚠️ Patient is underweight - dosage adjustments may be needed.")
        elif bmi >= 25:
            st.warning("⚠️ Patient is overweight - monitor dosage and side effects carefully.")
        else:
            st.success("BMI in normal range.")

    # Interaction result
    st.markdown("## Interaction Result 🩺")
    if interaction == "Safe" or interaction == "No significant interaction":
        st.success(f"✅ {d1} and {d2} are safe to use together.")
    elif interaction == "No known interaction":
        st.info(f"ℹ️ No known interactions found between {d1} and {d2}.")
    else:
        st.error(f"⚠️ Interaction Alert: {interaction}")

    st.markdown("---")

    # Dosage recommendations side-by-side
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"### Dosage Recommendation for {d1}")
        st.info(f"{dose1} mg ({age_cat})")
    with col2:
        st.markdown(f"### Dosage Recommendation for {d2}")
        st.info(f"{dose2} mg ({age_cat})")

    st.markdown("---")

    # Alternative medications if interaction detected
    st.markdown("### Alternative Medications 💡")
    if interaction not in ["Safe", "No known interaction", "No significant interaction"]:
        alt1 = ALTERNATIVES.get(d1, [])
        alt2 = ALTERNATIVES.get(d2, [])
        if alt1:
            st.warning(f"Alternatives to {d1}: {', '.join(alt1)}")
        if alt2:
            st.warning(f"Alternatives to {d2}: {', '.join(alt2)}")
    else:
        st.success("No alternatives needed.")

else:
    st.info("Please fill in patient info and select drugs from the sidebar, then click 🩹 Analyze.")

st.caption("© 2025 Hackathon Medical Drug Safety App | Designed with ❤️ and Local Indian Drugs")
