
import streamlit as st

# =====================================
# SALONBOOK — MAIN APPLICATION
# =====================================

st.set_page_config(
    page_title="SalonBook | Book Your Barber",
    page_icon="✂️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================
# DESIGN SYSTEM
# =====================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F5F7F5;
    color: #242A27;
}

header, footer {
    visibility: hidden;
}

.block-container {
    padding-top: 1.5rem;
    max-width: 1200px;
}

.brand {
    font-size: 30px;
    font-weight: 800;
    color: #218653;
    letter-spacing: -1px;
}

.brand span {
    color: #242A27;
}

.tagline {
    color: #707A73;
    font-size: 14px;
    margin-top: -8px;
}

.hero {
    background: #242A27;
    padding: 42px 35px;
    border-radius: 22px;
    color: white;
    margin-top: 20px;
}

.hero h1 {
    color: white;
    font-size: 43px;
    line-height: 1.15;
    font-weight: 800;
}

.hero p {
    color: #D2DAD4;
    font-size: 16px;
    max-width: 550px;
}

.section-title {
    font-size: 25px;
    font-weight: 800;
    margin-top: 35px;
    color: #242A27;
}

.info-card {
    background: white;
    border: 1px solid #E8EDE9;
    padding: 20px;
    border-radius: 16px;
    min-height: 120px;
}

.info-card h3 {
    margin: 0;
    font-size: 18px;
}

.info-card p {
    color: #707A73;
    font-size: 13px;
}

.footer {
    text-align: center;
    color: #89918B;
    font-size: 12px;
    padding: 35px 0 10px;
}

.stButton > button {
    background: #218653;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: 700;
}

.stButton > button:hover {
    background: #176A40;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# HEADER
# =====================================

left, right = st.columns([3, 1])

with left:
    st.markdown(
        '<div class="brand">Salon<span>Book</span> ✂</div>'
        '<div class="tagline">Your style. Your barber. Your time.</div>',
        unsafe_allow_html=True
    )

with right:
    st.write("")
    if st.button("Login / Sign up", use_container_width=True):
        st.session_state.show_login = True


# =====================================
# HERO SECTION
# =====================================

st.markdown("""
<div class="hero">
    <h1>Good Hair.<br>Great Confidence.</h1>
    <p>
        Discover trusted barbers, book your appointment,
        track your waiting time and get your perfect style.
    </p>
</div>
""", unsafe_allow_html=True)

st.write("")

# =====================================
# SEARCH
# =====================================

st.markdown(
    '<div class="section-title">Find your barber</div>',
    unsafe_allow_html=True
)

c1, c2 = st.columns([3, 1])

with c1:
    search = st.text_input(
        "Search",
        placeholder="Search salons or barbers..."
    )

with c2:
    city = st.selectbox(
        "Location",
        ["Nagpur", "Other cities"]
    )

if st.button("Search salons", use_container_width=True):
    st.info("Salon discovery will be connected to the live database in the next stages.")


# =====================================
# FEATURES
# =====================================

st.markdown(
    '<div class="section-title">Everything in one place</div>',
    unsafe_allow_html=True
)

a, b, c = st.columns(3)

with a:
    st.markdown("""
    <div class="info-card">
        <h3>✂️ Find Barbers</h3>
        <p>Discover salons and explore barber profiles.</p>
    </div>
    """, unsafe_allow_html=True)

with b:
    st.markdown("""
    <div class="info-card">
        <h3>🕒 Live Queue</h3>
        <p>See customers waiting and estimated waiting time.</p>
    </div>
    """, unsafe_allow_html=True)

with c:
    st.markdown("""
    <div class="info-card">
        <h3>🔔 Smart Alerts</h3>
        <p>Receive booking confirmations and appointment updates.</p>
    </div>
    """, unsafe_allow_html=True)


# =====================================
# CUSTOMER & BARBER
# =====================================

st.markdown(
    '<div class="section-title">Made for both sides</div>',
    unsafe_allow_html=True
)

x, y = st.columns(2)

with x:
    st.markdown("""
    <div class="info-card">
        <h3>👤 For Customers</h3>
        <p>
        Book appointments, check your queue,
        save favourite hairstyles and access your
        personal haircut gallery.
        </p>
    </div>
    """, unsafe_allow_html=True)

with y:
    st.markdown("""
    <div class="info-card">
        <h3>💈 For Barbers</h3>
        <p>
        Manage bookings, update availability,
        serve customers and track your private earnings.
        </p>
    </div>
    """, unsafe_allow_html=True)


# =====================================
# FOOTER
# =====================================

st.markdown("""
<div class="footer">
    SALONBOOK © 2026<br>
    Find your barber. Book your time. Own your style.
</div>
""", unsafe_allow_html=True)
