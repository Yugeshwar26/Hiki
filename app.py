import streamlit as st
from pathlib import Path

# ------------------------------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------------------------------
st.set_page_config(
    page_title="For Hikki — 22.26",
    page_icon="🤍",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ------------------------------------------------------------------
# CUSTOM CSS (Pure White Malligai, Warm Ivory & Champagne Gold)
# ------------------------------------------------------------------
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,600;0,700;1,400;1,600&family=Inter:wght@300;400;500&display=swap');

    /* Clean pure white-to-ivory canvas (inspired by Malligai & her white aesthetic) */
    .stApp {
        background: linear-gradient(180deg, #FFFFFF 0%, #FAF8F5 45%, #F4EFE8 100%);
        color: #2C2A29;
        font-family: 'Inter', sans-serif;
    }

    /* Hide default Streamlit chrome for an editorial keepsake feel */
    #MainMenu, footer, header {
        visibility: hidden;
    }

    .serif {
        font-family: 'Cormorant Garamond', Georgia, serif;
    }
    .eyebrow {
        text-align: center;
        font-size: 0.76rem;
        letter-spacing: 0.25em;
        text-transform: uppercase;
        color: #9E8B6F;
        margin-bottom: 0.6rem;
        font-weight: 500;
    }
    .hero-title {
        text-align: center;
        font-family: 'Cormorant Garamond', serif;
        font-size: 3.1rem;
        font-weight: 600;
        color: #1F1E1D;
        line-height: 1.1;
        margin-bottom: 0.5rem;
    }
    .hero-sub {
        text-align: center;
        font-family: 'Cormorant Garamond', serif;
        font-style: italic;
        font-size: 1.25rem;
        color: #6E655B;
        margin-bottom: 1.6rem;
    }
    .clue-text {
        text-align: center;
        font-family: 'Cormorant Garamond', serif;
        font-style: italic;
        font-size: 1.05rem;
        color: #8A7F72;
        margin-top: 0.4rem;
        margin-bottom: 1.2rem;
    }
    .gold-rule {
        width: 64px;
        height: 1px;
        background: linear-gradient(90deg, transparent, #BFA888, transparent);
        margin: 2rem auto;
    }

    /* Editorial White Cards */
    .paper-card {
        background: #FFFFFF;
        border: 1px solid #EAE4DC;
        border-radius: 4px;
        padding: 2rem 2.2rem;
        margin: 1.2rem 0;
        box-shadow: 0 12px 32px rgba(44, 42, 41, 0.04);
    }
    .blessing-banner {
        background: #FDFBF7;
        border: 1px solid #E5DACB;
        border-left: 3px solid #BFA888;
        border-radius: 3px;
        padding: 1.2rem 1.6rem;
        margin: 1.5rem 0;
        text-align: center;
    }
    .section-heading {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.9rem;
        font-weight: 600;
        color: #1F1E1D;
        text-align: center;
        margin-top: 1.8rem;
        margin-bottom: 0.25rem;
    }
    .section-sub {
        text-align: center;
        font-size: 0.88rem;
        color: #8A7F72;
        margin-bottom: 1.5rem;
    }

    /* Lyric Cards */
    .lyric-box {
        background: #FFFFFF;
        border: 1px solid #EAE4DC;
        border-top: 3px solid #BFA888;
        border-radius: 2px;
        padding: 1.8rem;
        height: 100%;
        box-shadow: 0 8px 24px rgba(44, 42, 41, 0.03);
    }
    .lyric-tag {
        font-size: 0.72rem;
        letter-spacing: 0.18em;
        text-transform: uppercase;
        color: #9E8B6F;
        margin-bottom: 0.3rem;
    }
    .lyric-title {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.5rem;
        font-weight: 600;
        color: #1F1E1D;
        margin-bottom: 1rem;
    }
    .lyric-lines {
        font-family: 'Cormorant Garamond', serif;
        font-style: italic;
        font-size: 1.16rem;
        line-height: 1.85;
        color: #3E3A36;
    }

    /* Memory Mini-Banner for March 3 */
    .march-card {
        background: #FFFFFF;
        border: 1px solid #EAE4DC;
        border-radius: 4px;
        padding: 1.6rem 2rem;
        margin: 1rem 0 1.4rem 0;
        box-shadow: 0 8px 24px rgba(44, 42, 41, 0.03);
        text-align: center;
    }
    .date-stamp {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.8rem;
        font-weight: 600;
        color: #9E8B6F;
        letter-spacing: 0.1em;
    }

    /* Vintage Trait Badges */
    .trait-grid {
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        gap: 0.55rem;
        margin: 1.2rem 0 1.6rem 0;
    }
    .trait-pill {
        background: #FFFFFF;
        border: 1px solid #DDD5CA;
        color: #554E46;
        padding: 0.38rem 0.95rem;
        border-radius: 999px;
        font-size: 0.81rem;
        letter-spacing: 0.03em;
    }

    /* Polaroid Frame Caption */
    .polaroid-caption {
        font-family: 'Cormorant Garamond', serif;
        font-style: italic;
        font-size: 1.1rem;
        color: #5C5349;
        text-align: center;
        margin-top: 0.65rem;
        margin-bottom: 0.25rem;
    }

    /* Buttons */
    .stButton > button {
        background-color: #1F1E1D;
        color: #FFFFFF;
        border: 1px solid #1F1E1D;
        border-radius: 2px;
        padding: 0.6rem 2rem;
        font-family: 'Inter', sans-serif;
        font-size: 0.84rem;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        transition: all 0.25s ease;
        display: block;
        margin: 0 auto;
    }
    .stButton > button:hover {
        background-color: #FFFFFF;
        color: #1F1E1D;
        border: 1px solid #1F1E1D;
    }

    /* Letter Styling */
    .letter-body {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.22rem;
        line-height: 1.9;
        color: #36322E;
    }
    .letter-sig {
        font-family: 'Cormorant Garamond', serif;
        font-style: italic;
        font-size: 1.28rem;
        color: #1F1E1D;
        text-align: right;
        margin-top: 1.5rem;
    }

    /* Lock Screen Input */
    div[data-testid="stTextInput"] input {
        text-align: center;
        font-size: 1.15rem;
        letter-spacing: 0.28em;
        background: #FFFFFF;
        border: 1px solid #D8CFC3;
        border-radius: 2px;
    }

    .footer-note {
        text-align: center;
        font-size: 0.76rem;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        color: #A69A8C;
        margin-top: 3rem;
        padding-bottom: 1.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------------
# SESSION STATE FOR PRIVATE UNLOCK GATE (2226)
# ------------------------------------------------------------------
if "unlocked" not in st.session_state:
    st.session_state.unlocked = False

if not st.session_state.unlocked:
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    st.markdown('<div class="eyebrow">Private Edition • December 22</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-title">For Hikki</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-sub">A quiet corner built in white, just for your day.</div>', unsafe_allow_html=True)
    st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.4, 1])
    with col2:
        st.markdown('<div class="clue-text">Clue: Your day beside mine — two dates, side by side.</div>', unsafe_allow_html=True)
        code = st.text_input(
            "Enter the 4-digit key",
            type="password",
            placeholder="••••",
            label_visibility="collapsed",
            max_chars=4
        )
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Unlock"):
            if code.strip() == "2226":
                st.session_state.unlocked = True
                st.rerun()
            else:
                st.error("Not quite—try your birthday date followed by mine (4 digits).")
    st.stop()

# ------------------------------------------------------------------
# MAIN EXPERIENCE
# ------------------------------------------------------------------

# 1. HERO SECTION
st.markdown('<div class="eyebrow">December 22 • Happy Birthday</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">Dear Hikki,</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">Pure white jasmine, traditional grace, and a soul built like a timeless classic.</div>', unsafe_allow_html=True)

st.markdown("""
<div class="trait-grid">
    <span class="trait-pill">🤍 Pure White</span>
    <span class="trait-pill">🌼 Malligai & Maruthaani</span>
    <span class="trait-pill">🏍️ RX 100 & Royal Enfield</span>
    <span class="trait-pill">🏎️ Car Girl</span>
    <span class="trait-pill">🙏 Lord Murugan</span>
    <span class="trait-pill">🧚 Fairy</span>
</div>
""", unsafe_allow_html=True)

if st.button("Ignite the Celebration"):
    st.balloons()
    st.success("Happy Birthday, Fairy. May December 22 always feel like a festival. 🤍")

# Subtle Murugan Blessing
st.markdown("""
<div class="blessing-banner">
    <p class="serif" style="font-size:1.18rem; color:#5C4F3E; margin:0; font-style:italic;">
        "May Lord Murugan bless you with endless peace, quiet strength, and a path filled with grace in every step you take."
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

# 2. THE TWO SONGS (LYRICAL DIALOGUE)
st.markdown('<div class="section-heading">Our Unspoken Dialogue</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Two songs that say what words sometimes cannot</div>', unsafe_allow_html=True)

col_a, col_b = st.columns(2, gap="medium")

with col_a:
    st.markdown("""
    <div class="lyric-box">
        <div class="lyric-tag">What you dedicated to me</div>
        <div class="lyric-title">Nenjodu Kalanthidu</div>
        <div class="lyric-lines">
            "Oru paarvai paarthu naan nindraal<br>
            Siru poovaaga nee malarvaaye<br>
            Oru vaarthai ingu naan sonnaal<br>
            Vali poagum yen anbae anbae<br><br>
            Nenjodu kalanthidu uravaaley<br>
            Kaalangal maranthidu anbae<br>
            Nilavoadu thendralum varum vaelai<br>
            Kaayangal maranthidu anbae..."
        </div>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div class="lyric-box">
        <div class="lyric-tag">What I always send back</div>
        <div class="lyric-title">Nilaave Vaa</div>
        <div class="lyric-lines">
            "Orae oru paarvai thandhaal enna thaenae<br>
            Orae oru vaarthai sonnaal enna maanae<br>
            Aghaayam thaangaadha megam yaedhu kannae<br><br>
            Nilaavae vaa, sellaadhae vaa<br>
            Ennaalum un ponvaanam naan<br>
            Enai needhaan pirindhaalum<br>
            Ninaivaalae anaippaen"
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

# 3. THREE FROZEN MOMENTS (3.3 COFFEE, CLASSROOM BENCH & STAGE SMILE)
st.markdown('<div class="section-heading">Moments I Will Never Forget</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Ordinary days that quietly became my favorite memories</div>', unsafe_allow_html=True)

# March 3 Feature Card
st.markdown("""
<div class="march-card">
    <div class="date-stamp">3 • 3</div>
    <p class="serif" style="font-style:italic; font-size:1.18rem; color:#4A423A; margin:0.4rem 0;">
        March 3 — Coffee, sitting side by side, and <b>Kannalane</b> playing in the background.
    </p>
    <p style="font-size:0.86rem; color:#8A7F72; margin:0;">
        Some dates stay etched in memory simply because of how calm and right the moment felt.
    </p>
</div>
""", unsafe_allow_html=True)

m_col1, m_col2 = st.columns(2, gap="medium")

with m_col1:
    st.markdown('<div class="paper-card">', unsafe_allow_html=True)
    if Path("classroom.jpg").exists():
        st.image("classroom.jpg", use_container_width=True)
    else:
        st.info("Add your photo as `classroom.jpg` in this GitHub folder to display it here.")
    st.markdown('<div class="polaroid-caption">The Classroom Bench</div>', unsafe_allow_html=True)
    st.markdown(
        "<p style='text-align:center; font-size:0.88rem; color:#6E655B; line-height:1.6;'>"
        "A quiet spot where time stopped for a few seconds—long eye contact, no words needed, and that blush I'll never forget."
        "</p>",
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

with m_col2:
    st.markdown('<div class="paper-card">', unsafe_allow_html=True)
    if Path("stage_dance.mp4").exists():
        st.video("stage_dance.mp4")
    else:
        st.info("Add your video as `stage_dance.mp4` in this GitHub folder to play it here.")
    st.markdown('<div class="polaroid-caption">The Stage Smile</div>', unsafe_allow_html=True)
    st.markdown(
        "<p style='text-align:center; font-size:0.88rem; color:#6E655B; line-height:1.6;'>"
        "In the middle of the lights and the crowd, watching you dance—and catching that one second you looked over and smiled."
        "</p>",
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

# 4. THE LETTER
st.markdown('<div class="section-heading">A Note For December 22</div>', unsafe_allow_html=True)

st.markdown("""
<div class="paper-card">
    <div class="letter-body">
        My dearest Fairy,<br><br>
        I know December hasn't always been the gentlest month to you. Sometimes the days around a birthday feel heavier than they should. I made this simple white space for one reason: to remind you that <b>your day deserves to be celebrated like a festival</b>.<br><br>
        There is something timeless about you—the scent of fresh jasmine you wear to college every morning, the warmth of maruthaani on your hands, the effortless way you carry tradition while still loving the roar of a Royal Enfield or an old-school RX 100. Everything about you feels genuine, like a classic built to last.<br><br>
        From sitting side by side over coffee on March 3 with <i>Kannalane</i> in the air, to that classroom bench where you blushed, to watching you own the stage and smile mid-dance—thank you for every quiet, unforgettable memory, Hikki. I didn't build this to ask for anything or add any weight to your heart. Just to honor who you are and wish you calm, happiness, and Lord Murugan's grace in everything ahead.<br><br>
        Ennaalum un ponvaanam naan.
    </div>
    <div class="letter-sig">— Always cheering for you, Yugesh 🤍</div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

# 5. INTERACTIVE WISH VAULT
st.markdown('<div class="section-heading">Leave a Birthday Wish</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Write one thing you hope for this new year—just for you</div>', unsafe_allow_html=True)

wish = st.text_input("Your wish", placeholder="For this new year, I wish...", label_visibility="collapsed")
if st.button("Lock In This Wish"):
    if wish.strip():
        st.snow()
        st.markdown(f"""
        <div class="paper-card" style="text-align:center;">
            <p class="serif" style="font-size:1.35rem; color:#1F1E1D; margin-bottom:0.4rem;">Wish sealed for 2026–2027 🤍</p>
            <p class="serif" style="font-style:italic; font-size:1.15rem; color:#7A6D5E;">"{wish}"</p>
            <p style="font-size:0.84rem; color:#9E8B6F;">May Lord Murugan guide every quiet hope you carry, Hikki.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("Type a wish first before sealing it.")

st.markdown('<div class="footer-note">Built for Hikki • Malligai, White & Vintage Grace • 22 • 26</div>', unsafe_allow_html=True)
