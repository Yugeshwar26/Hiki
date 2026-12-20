import streamlit as st
from pathlib import Path
import base64

# ------------------------------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------------------------------
st.set_page_config(
    page_title="For Hikii — 22.26",
    page_icon="🤍",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ------------------------------------------------------------------
# HELPER: SAFE BASE64 IMAGE FOR CUSTOM HTML/CSS FRAMES
# ------------------------------------------------------------------
def get_img_b64(filename: str):
    p = Path(filename)
    if p.exists():
        ext = p.suffix.lower().replace(".", "")
        mime = "jpeg" if ext in ["jpg", "jpeg"] else ext
        return f"data:image/{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"
    return None

# Optional soft watercolor jasmine background accent
jasmine_b64 = get_img_b64("jasmine_bg.jpg")
bg_accent_css = f"""
    .jasmine-bg-layer {{
        position: fixed;
        top: 0;
        right: -40px;
        width: 340px;
        opacity: 0.16;
        pointer-events: none;
        z-index: 0;
        filter: blur(0.4px);
    }}
""" if jasmine_b64 else ""

# ------------------------------------------------------------------
# CUSTOM CSS (Pure White Malligai, Warm Ivory, Gold & Maruthaani)
# ------------------------------------------------------------------
st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,600;0,700;1,400;1,600&family=Inter:wght@300;400;500&display=swap');

    /* Clean pure white-to-ivory canvas */
    .stApp {{
        background: linear-gradient(180deg, #FFFFFF 0%, #FAF8F5 45%, #F4EFE8 100%);
        color: #2C2A29;
        font-family: 'Inter', sans-serif;
    }}

    /* Hide default Streamlit chrome */
    #MainMenu, footer, header {{
        visibility: hidden;
    }}

    {bg_accent_css}

    /* Gentle Floating Jasmine Petals Animation */
    .petal-container {{
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        overflow: hidden;
        z-index: 0;
    }}
    .petal {{
        position: absolute;
        top: -10%;
        width: 12px;
        height: 16px;
        background: radial-gradient(circle at 35% 35%, #FFFFFF 0%, #F5F0E6 75%, #EAE0CE 100%);
        border-radius: 60% 40% 65% 35% / 55% 45% 55% 45%;
        opacity: 0.72;
        box-shadow: 0 2px 6px rgba(191, 168, 136, 0.25);
        animation: fall linear infinite;
    }}
    @keyframes fall {{
        0% {{ transform: translateY(-10vh) rotate(0deg) translateX(0px); opacity: 0; }}
        15% {{ opacity: 0.75; }}
        85% {{ opacity: 0.65; }}
        100% {{ transform: translateY(110vh) rotate(260deg) translateX(40px); opacity: 0; }}
    }}

    /* Smooth Section Fade-Up */
    @keyframes fadeUp {{
        from {{ opacity: 0; transform: translateY(18px); }}
        to {{ opacity: 1; transform: translateY(0); }}
    }}
    .fade-in {{
        animation: fadeUp 0.9s ease-out both;
    }}

    /* Typography */
    .serif {{
        font-family: 'Cormorant Garamond', Georgia, serif;
    }}
    .eyebrow {{
        text-align: center;
        font-size: 0.76rem;
        letter-spacing: 0.25em;
        text-transform: uppercase;
        color: #9E8B6F;
        margin-bottom: 0.5rem;
        font-weight: 500;
    }}
    .hero-title {{
        text-align: center;
        font-family: 'Cormorant Garamond', serif;
        font-size: 3.1rem;
        font-weight: 600;
        color: #1F1E1D;
        line-height: 1.1;
        margin-bottom: 0.45rem;
    }}
    .hero-sub {{
        text-align: center;
        font-family: 'Cormorant Garamond', serif;
        font-style: italic;
        font-size: 1.24rem;
        color: #6E655B;
        margin-bottom: 1.5rem;
    }}
    .clue-text {{
        text-align: center;
        font-family: 'Cormorant Garamond', serif;
        font-style: italic;
        font-size: 1.05rem;
        color: #7A6E61;
        margin-top: 0.4rem;
        margin-bottom: 1rem;
    }}
    .gold-rule {{
        width: 72px;
        height: 1px;
        background: linear-gradient(90deg, transparent, #BFA888, transparent);
        margin: 2.2rem auto;
    }}

    /* Editorial White Cards */
    .paper-card {{
        background: rgba(255, 255, 255, 0.92);
        border: 1px solid #EAE4DC;
        border-radius: 4px;
        padding: 1.9rem 2.1rem;
        margin: 1.1rem 0;
        box-shadow: 0 12px 32px rgba(44, 42, 41, 0.045);
        position: relative;
        z-index: 1;
    }}

    /* Grandfather Sanctuary Card (Warm Glowing Heirloom Frame) */
    .sanctuary-card {{
        background: linear-gradient(180deg, #FFFDF9 0%, #FBF6EE 100%);
        border: 1px solid #E3D6C3;
        border-top: 3px solid #BFA888;
        border-radius: 6px;
        padding: 2rem 1.8rem;
        margin: 1.5rem 0;
        box-shadow: 0 14px 36px rgba(191, 168, 136, 0.14);
        text-align: center;
        position: relative;
        z-index: 1;
    }}
    .sanctuary-frame {{
        border: 6px solid #FFFFFF;
        outline: 1px solid #D8C7AE;
        box-shadow: 0 8px 24px rgba(120, 96, 66, 0.18);
        border-radius: 2px;
        max-width: 340px;
        margin: 0 auto 1.2rem auto;
        overflow: hidden;
    }}

    /* Murugan Blessing Card */
    .blessing-banner {{
        background: #FDFBF7;
        border: 1px solid #E5DACB;
        border-left: 3px solid #BFA888;
        border-radius: 4px;
        padding: 1.3rem 1.6rem;
        margin: 1.5rem 0;
        text-align: center;
    }}
    .murugan-medallion {{
        width: 112px;
        height: 112px;
        border-radius: 50%;
        object-fit: cover;
        border: 3px solid #BFA888;
        box-shadow: 0 0 22px rgba(191, 168, 136, 0.45);
        margin: 0 auto 0.8rem auto;
        display: block;
    }}

    .section-heading {{
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.95rem;
        font-weight: 600;
        color: #1F1E1D;
        text-align: center;
        margin-top: 1.6rem;
        margin-bottom: 0.25rem;
    }}
    .section-sub {{
        text-align: center;
        font-size: 0.88rem;
        color: #8A7F72;
        margin-bottom: 1.4rem;
    }}

    /* Lyric Cards */
    .lyric-box {{
        background: rgba(255, 255, 255, 0.94);
        border: 1px solid #EAE4DC;
        border-top: 3px solid #BFA888;
        border-radius: 2px;
        padding: 1.8rem;
        height: 100%;
        box-shadow: 0 8px 24px rgba(44, 42, 41, 0.03);
    }}
    .lyric-tag {{
        font-size: 0.72rem;
        letter-spacing: 0.18em;
        text-transform: uppercase;
        color: #9E8B6F;
        margin-bottom: 0.3rem;
    }}
    .lyric-title {{
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.5rem;
        font-weight: 600;
        color: #1F1E1D;
        margin-bottom: 1rem;
    }}
    .lyric-lines {{
        font-family: 'Cormorant Garamond', serif;
        font-style: italic;
        font-size: 1.15rem;
        line-height: 1.85;
        color: #3E3A36;
    }}

    /* March 3 Card */
    .march-card {{
        background: rgba(255, 255, 255, 0.94);
        border: 1px solid #EAE4DC;
        border-radius: 4px;
        padding: 1.6rem 2rem;
        margin: 1rem 0 1.4rem 0;
        box-shadow: 0 8px 24px rgba(44, 42, 41, 0.03);
        text-align: center;
    }}
    .date-stamp {{
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.85rem;
        font-weight: 600;
        color: #9E8B6F;
        letter-spacing: 0.12em;
    }}

    /* Vintage Trait Pills */
    .trait-grid {{
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        gap: 0.55rem;
        margin: 1.2rem 0 1.6rem 0;
    }}
    .trait-pill {{
        background: #FFFFFF;
        border: 1px solid #DDD5CA;
        color: #554E46;
        padding: 0.38rem 0.95rem;
        border-radius: 999px;
        font-size: 0.81rem;
        letter-spacing: 0.03em;
    }}

    /* Polaroid Frame Caption */
    .polaroid-caption {{
        font-family: 'Cormorant Garamond', serif;
        font-style: italic;
        font-size: 1.1rem;
        color: #5C5349;
        text-align: center;
        margin-top: 0.55rem;
        margin-bottom: 0.25rem;
    }}

    /* Buttons */
    .stButton > button {{
        background-color: #1F1E1D !important;
        color: #FFFFFF !important;
        border: 1px solid #1F1E1D !important;
        border-radius: 2px !important;
        padding: 0.6rem 2rem !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.84rem !important;
        letter-spacing: 0.14em !important;
        text-transform: uppercase !important;
        transition: all 0.25s ease !important;
        display: block;
        margin: 0 auto;
    }}
    .stButton > button:hover {{
        background-color: #FFFFFF !important;
        color: #1F1E1D !important;
    }}

    /* Letter Styling */
    .letter-body {{
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.22rem;
        line-height: 1.9;
        color: #36322E;
    }}
    .letter-sig {{
        font-family: 'Cormorant Garamond', serif;
        font-style: italic;
        font-size: 1.28rem;
        color: #1F1E1D;
        text-align: right;
        margin-top: 1.5rem;
    }}

    /* FIX: Crisp Dark Text & Placeholder Inside All Input Boxes */
    div[data-testid="stTextInput"] input {{
        text-align: center;
        font-size: 1.12rem;
        letter-spacing: 0.18em;
        background-color: #FFFFFF !important;
        color: #1F1E1D !important;
        -webkit-text-fill-color: #1F1E1D !important;
        caret-color: #1F1E1D !important;
        border: 1px solid #C8BEB0 !important;
        border-radius: 4px !important;
    }}
    div[data-testid="stTextInput"] input::placeholder {{
        color: #8A7F72 !important;
        -webkit-text-fill-color: #8A7F72 !important;
        opacity: 1 !important;
    }}
    div[data-testid="stTextInput"] button {{
        color: #1F1E1D !important;
        background: transparent !important;
    }}

    .footer-note {{
        text-align: center;
        font-size: 0.76rem;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        color: #A69A8C;
        margin-top: 3rem;
        padding-bottom: 1.5rem;
    }}
    </style>

    <!-- Drifting White Jasmine Petals Layer -->
    <div class="petal-container">
        <div class="petal" style="left:8%; animation-duration:13s; animation-delay:0s;"></div>
        <div class="petal" style="left:22%; animation-duration:16s; animation-delay:3s; width:10px; height:14px;"></div>
        <div class="petal" style="left:38%; animation-duration:14s; animation-delay:6s;"></div>
        <div class="petal" style="left:55%; animation-duration:18s; animation-delay:1s; width:11px; height:15px;"></div>
        <div class="petal" style="left:72%; animation-duration:15s; animation-delay:4s;"></div>
        <div class="petal" style="left:88%; animation-duration:17s; animation-delay:2s; width:10px; height:13px;"></div>
    </div>
""", unsafe_allow_html=True)

if jasmine_b64:
    st.markdown(f'<img class="jasmine-bg-layer" src="{jasmine_b64}">', unsafe_allow_html=True)

# ------------------------------------------------------------------
# SESSION STATE FOR PRIVATE UNLOCK GATE (2226)
# ------------------------------------------------------------------
if "unlocked" not in st.session_state:
    st.session_state.unlocked = False

if not st.session_state.unlocked:
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    st.markdown('<div class="eyebrow fade-in">Private Edition • December 22</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-title fade-in">For Hikki</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-sub fade-in">A quiet corner built in white, just for your day.</div>', unsafe_allow_html=True)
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
st.markdown('<div class="eyebrow fade-in">December 22 • Happy Birthday</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title fade-in">Dear Hikki,</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub fade-in">Pure white jasmine, traditional grace, and a soul built like a timeless classic.</div>', unsafe_allow_html=True)

st.markdown("""
<div class="trait-grid fade-in">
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

# Lord Murugan Blessing Medallion
murugan_b64 = get_img_b64("murugan.jpg")
murugan_img_html = f'<img class="murugan-medallion" src="{murugan_b64}">' if murugan_b64 else ""
st.markdown(f"""
<div class="blessing-banner fade-in">
    {murugan_img_html}
    <p class="serif" style="font-size:1.18rem; color:#5C4F3E; margin:0; font-style:italic;">
        "May Lord Murugan bless you with endless peace, quiet strength, and a path filled with grace in every step you take."
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

# 2. A QUIET SANCTUARY FOR HER GRANDFATHER
grandfather_b64 = get_img_b64("grandfather.jpg")
childhood_b64 = get_img_b64("childhood.jpg")

st.markdown('<div class="section-heading">Always Watching Over You</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">A quiet corner for the bond that never fades</div>', unsafe_allow_html=True)

if grandfather_b64:
    st.markdown(f"""
    <div class="sanctuary-card fade-in">
        <div class="sanctuary-frame">
            <img src="{grandfather_b64}" style="width:100%; display:block;">
        </div>
        <p class="serif" style="font-style:italic; font-size:1.22rem; color:#4A3F32; margin:0.6rem auto; max-width:520px; line-height:1.7;">
            "Some bonds never leave—they just become quiet blessings watching over you.<br>
            Even on December 22, his pride and love are right there beside you, Hikki.<br>
            Heaven may have him, but your heart will always hold the best friend you grew up with."
        </p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div class="sanctuary-card fade-in">
        <p class="serif" style="font-style:italic; font-size:1.2rem; color:#4A3F32; margin:0; line-height:1.7;">
            "Some bonds never leave—they just become quiet blessings watching over you.<br>
            Even on December 22, his pride and love are right there beside you, Hikki."
        </p>
    </div>
    """, unsafe_allow_html=True)

if childhood_b64:
    c_l, c_m, c_r = st.columns([1, 1.3, 1])
    with c_m:
        st.image("childhood.jpg", use_container_width=True)
        st.markdown('<div class="polaroid-caption">The same bright smile, carried through every year 🤍</div>', unsafe_allow_html=True)

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

# 3. THE TWO SONGS (LYRICAL DIALOGUE)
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

# 4. HER PORTRAIT GALLERY (ONLY SHOWS PHOTOS YOU UPLOAD)
gallery_items = [
    ("white_dupatta.jpg", "Pure white & morning sunlight"),
    ("white_maruthaani.jpg", "Grace in white, maruthaani on her hands"),
    ("bw_jasmine.jpg", "Vintage soul, malligai & maruthaani"),
    ("red_saree_profile.jpg", "Traditional grace, jasmine & bangles"),
    ("maroon_chin.jpg", "Quiet calm in golden light"),
    ("record_maruthaani.jpg", "Maruthaani & the India Book of Records"),
]
existing_gallery = [(f, cap) for f, cap in gallery_items if Path(f).exists()]

if existing_gallery:
    st.markdown('<div class="section-heading">Pure White, Malligai & Grace</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Little frames that capture who you are</div>', unsafe_allow_html=True)

    for i in range(0, len(existing_gallery), 2):
        g_cols = st.columns(2, gap="medium")
        for j in range(2):
            if i + j < len(existing_gallery):
                fname, caption = existing_gallery[i + j]
                with g_cols[j]:
                    st.markdown('<div class="paper-card" style="padding:1.1rem;">', unsafe_allow_html=True)
                    st.image(fname, use_container_width=True)
                    st.markdown(f'<div class="polaroid-caption">{caption}</div>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)

if Path("eyes_collage.jpg").exists():
    st.markdown('<div class="paper-card" style="padding:1.1rem;">', unsafe_allow_html=True)
    st.image("eyes_collage.jpg", use_container_width=True)
    st.markdown('<div class="polaroid-caption">J\'adore tes yeux 🤍</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

# 5. THREE FROZEN MOMENTS (3.3 COFFEE, CLASSROOM BENCH & STAGE SMILE)
st.markdown('<div class="section-heading">Moments I Will Never Forget</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Ordinary days that quietly became my favorite memories</div>', unsafe_allow_html=True)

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
    st.markdown('<div class="paper-card" style="padding:1.3rem;">', unsafe_allow_html=True)
    if Path("classroom.jpg").exists():
        st.image("classroom.jpg", use_container_width=True)
    st.markdown('<div class="polaroid-caption">The Classroom Bench</div>', unsafe_allow_html=True)
    st.markdown(
        "<p style='text-align:center; font-size:0.88rem; color:#6E655B; line-height:1.6;'>"
        "A quiet spot where time stopped for a few seconds—long eye contact, no words needed, and that blush I'll never forget."
        "</p>",
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

with m_col2:
    st.markdown('<div class="paper-card" style="padding:1.3rem;">', unsafe_allow_html=True)
    if Path("stage_dance.mp4").exists():
        st.video("stage_dance.mp4")
    st.markdown('<div class="polaroid-caption">The Stage Smile</div>', unsafe_allow_html=True)
    st.markdown(
        "<p style='text-align:center; font-size:0.88rem; color:#6E655B; line-height:1.6;'>"
        "In the middle of the lights and the crowd, watching you dance—and catching that one second you looked over and smiled."
        "</p>",
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

# 6. THE LETTER
st.markdown('<div class="section-heading">A Note For December 22</div>', unsafe_allow_html=True)

st.markdown("""
<div class="paper-card">
    <div class="letter-body">
        My dearest Fairy,<br><br>
        I know December hasn't always been the gentlest month to you. Sometimes the days around a birthday feel heavier than they should—especially when you're missing someone as irreplaceable as your grandfather. I made this simple white space for one reason: to remind you that <b>your day deserves to be celebrated like a festival</b>.<br><br>
        There is something timeless about you—the scent of fresh jasmine you wear to college every morning, the warmth of maruthaani on your hands, the effortless way you carry tradition while still loving the roar of a Royal Enfield or an old-school RX 100. Everything about you feels genuine, like a classic built to last.<br><br>
        From sitting side by side over coffee on March 3 with <i>Kannalane</i> in the air, to that classroom bench where you blushed, to watching you own the stage and smile mid-dance—thank you for every quiet, unforgettable memory, Hikki. I didn't build this to ask for anything or add any weight to your heart. Just to honor who you are and wish you calm, happiness, and Lord Murugan's grace in everything ahead.<br><br>
        Ennaalum un ponvaanam naan.
    </div>
    <div class="letter-sig">— Always cheering for you, Yugesh 🤍</div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="gold-rule"></div>', unsafe_allow_html=True)

# 7. INTERACTIVE WISH VAULT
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

