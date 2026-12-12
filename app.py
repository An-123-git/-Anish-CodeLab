from pathlib import Path
import base64
import streamlit as st
from html import escape

ROOT = Path(__file__).resolve().parent

st.set_page_config(
    page_title="Anish CodeLab | Learn. Build. Innovate.",
    page_icon=str(ROOT / "images/logo.jpeg"),
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==============================
# IMAGE CONFIGURATION
# ==============================

def image(name, mime):
    return (
        f"data:{mime};base64,"
        + base64.b64encode(
            (ROOT / "images" / name).read_bytes()
        ).decode("ascii")
    )

logo = image("logo.jpeg", "image/jpeg")
hero = image("agentic-ai.png", "image/png")
portrait = image("anish.webp", "image/webp")
certificate = image("certificate.png", "image/png")

# ==============================
# WHATSAPP BUSINESS
# ==============================

WHATSAPP_NUMBER = "919390812042"
AGENT_URL = "https://agents-123.app.n8n.cloud/webhook/4e7f6d08-9aea-4b6d-88a6-1074ec9b133d/chat"

contact = f"https://wa.me/{WHATSAPP_NUMBER}"

contact_button = f"""
<a class="cta"
   href="{escape(contact, quote=True)}"
   target="_blank"
   rel="noopener noreferrer">
   Get a Quote on WhatsApp ↗
</a>
"""

# ==============================
# WEBSITE DESIGN
# ==============================

st.html("""
<style>

.stApp {
    background: #060b14;
    color: #eaf4ff;
}

.block-container {
    max-width: 1240px;
    padding: 2rem 2rem 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

html {
    scroll-behavior: smooth;
}

.site {
    font-family: system-ui, sans-serif;
    color: #eaf4ff;
}

.site * {
    box-sizing: border-box;
}

.site a {
    text-decoration: none;
}

.nav {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
    flex-wrap: wrap;
    padding: 12px 0 24px;
    border-bottom: 1px solid #20364c;
}

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    font-weight: 800;
    letter-spacing: 1px;
}

.brand img {
    width: 66px;
    height: auto;
}

.links {
    display: flex;
    gap: 22px;
    flex-wrap: wrap;
}

.links a {
    color: #b7cce1;
    font-size: 14px;
}

.links a:hover {
    color: #41d9ff;
}

.hero {
    padding: 68px 0 40px;
    display: grid;
    grid-template-columns: 1fr 1.15fr;
    gap: 36px;
    align-items: center;
}

.eyebrow {
    color: #41d9ff;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.site h1 {
    font-size: clamp(38px, 5vw, 72px);
    line-height: 1.05;
    letter-spacing: -2px;
    margin: 16px 0;
    color: #f2f7ff;
}

.accent {
    color: #41d9ff;
}

.site p {
    color: #b5c6d9;
    line-height: 1.75;
    font-size: 16px;
}

.cta {
    display: inline-block;
    background: #42d9ff;
    color: #04121f !important;
    padding: 14px 22px;
    border-radius: 9px;
    font-weight: 800;
    margin: 12px 10px 0 0;
}

.secondary {
    background: transparent;
    border: 1px solid #365a75;
    color: #eaf4ff !important;
}

.photo {
    width: 100%;
    height: auto;
    display: block;
    border-radius: 16px;
    border: 1px solid #284e69;
}

.hero .photo {
    box-shadow: 0 0 40px #008dff22;
}

.strip {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    padding: 20px 0;
    border-top: 1px solid #20364c;
    border-bottom: 1px solid #20364c;
}

.chip {
    border: 1px solid #28445d;
    border-radius: 30px;
    padding: 8px 16px;
    color: #bdeaff;
    font-size: 13px;
}

.section {
    padding: 58px 0 12px;
    scroll-margin-top: 24px;
}

.site h2 {
    font-size: clamp(27px, 3vw, 40px);
    color: #f2f7ff;
    margin: 10px 0 20px;
    letter-spacing: -1px;
}

.grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 16px;
}

.tile {
    background: linear-gradient(145deg, #101e30, #0a1320);
    border: 1px solid #243e57;
    border-radius: 15px;
    padding: 24px;
}

.tile:hover {
    border-color: #41d9ff;
}

.tile h3 {
    color: #edf7ff;
    font-size: 20px;
    margin: 10px 0;
}

.tile p {
    font-size: 14px;
    margin: 0;
}

.num {
    color: #41d9ff;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 2px;
}

.about {
    display: grid;
    grid-template-columns: minmax(0, 300px) 1fr;
    gap: 40px;
    align-items: center;
}

.contact {
    background: linear-gradient(120deg, #102b42, #0b1728);
    border: 1px solid #28516d;
    border-radius: 20px;
    padding: 36px;
    margin-top: 55px;
}

.foot {
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
    border-top: 1px solid #20364c;
    margin-top: 48px;
    padding: 24px 0;
    color: #91a8bf;
    font-size: 13px;
}

/* Mobile Responsive Design */

@media(max-width: 760px) {

    .block-container {
        padding: 1rem;
    }

    .hero, .about {
        grid-template-columns: 1fr;
        gap: 22px;
    }

    .hero {
        padding-top: 36px;
    }

    .grid {
        grid-template-columns: 1fr;
    }

    .about .photo {
        max-width: 320px;
    }

    .links {
        gap: 14px;
    }

    .contact {
        padding: 22px;
    }
}

</style>
""")

# ==============================
# SERVICE AND PROJECT CARDS
# ==============================

def tiles(items):
    return "".join(
        f"""
        <article class="tile">
            <span class="num">
                {i:02d} / {escape(tag)}
            </span>
            <h3>{escape(title)}</h3>
            <p>{escape(desc)}</p>
        </article>
        """
        for i, (tag, title, desc) in enumerate(items, 1)
    )

# ==============================
# OUR PROFESSIONAL SERVICES
# ==============================

services = tiles([

    (
        "APPLICATIONS",
        "Personalised Apps",
        "Purpose-built applications for everyday needs, "
        "tailored to individuals and businesses."
    ),

    (
        "AGENTS",
        "Custom AI Agents",
        "Intelligent assistants designed to support "
        "specific tasks and workflows."
    ),

    (
        "AUTOMATION",
        "Business Automation",
        "Simplify repetitive tasks and streamline "
        "daily business operations."
    ),

    (
        "ASSISTANTS",
        "Personalised AI Assistants",
        "Digital assistants tailored to your daily "
        "tasks and requirements."
    ),

    (
        "CUSTOM SOLUTIONS",
        "Custom Business Solutions",
        "Purpose-built digital solutions for your "
        "unique business challenges."
    ),

    (
        "CUSTOM DEVELOPMENT",
        "On-Demand Development",
        "Share your requirements and request a "
        "solution tailored to your needs."
    )

])

# ==============================
# OUR PRODUCTS AND SOLUTIONS
# ==============================

projects = tiles([

    (
        "DOCUMENT AI",
        "SmartBill AI",
        "Extract and organise bill information "
        "to simplify expense management."
    ),

    (
        "AI ASSISTANT",
        "Jarvis AI Assistant",
        "A digital assistant designed to coordinate "
        "tasks and simplify everyday workflows."
    ),

    (
        "RESTAURANT TECH",
        "QR Table Ordering Agent",
        "Simplify restaurant ordering with "
        "table-specific QR codes."
    ),

    (
        "CONTENT",
        "Social Post Agent",
        "Simplify social media content "
        "creation and planning."
    ),

    (
        "PERSONAL AI",
        "Gym Helper AI Assistant",
        "Personalised digital assistance for "
        "fitness routines and goals."
    ),

    (
        "CONVERSATIONAL AI",
        "Nova AI Chatbot",
        "Conversational assistance tailored to "
        "interactive customer and personal needs."
    )

])

# ==============================
# COMPLETE LANDING PAGE
# ==============================

st.html(f"""

<main class="site" id="home">

    <!-- NAVIGATION BAR -->

    <nav class="nav" aria-label="Main navigation">

        <div class="brand">

            <img src="{logo}"
                 alt="Original Anish CodeLab logo">

            <span>
                ANISH <span class="accent">CODELAB</span>
            </span>

        </div>

        <div class="links">

            <a href="#home">Home</a>
            <a href="#about">About</a>
            <a href="#services">Services</a>
            <a href="#projects">Projects</a>
            <a href="#contact">Contact</a>

        </div>

    </nav>

    <!-- HERO SECTION -->

    <section class="hero">

        <div>

            <div class="eyebrow">
                Custom solutions for individuals &amp; businesses
            </div>

            <h1>
                Your ideas.<br>
                <span class="accent">Our solutions.</span>
            </h1>

            <p>
                We develop personalised applications,
                custom AI agents and intelligent automation
                solutions tailored to your unique requirements.
                Turn your ideas into powerful digital solutions.
            </p>

            <a class="cta" href="#projects">
                Explore our solutions
            </a>

            <a class="cta secondary" href="#contact">
                Request a quote
            </a>

        </div>

        <img class="photo"
             src="{hero}"
             alt="Original Agentic AI illustration">

    </section>

    <!-- SERVICE HIGHLIGHTS -->

    <div class="strip">

        <span class="chip">Personalised Apps</span>
        <span class="chip">Custom AI Agents</span>
        <span class="chip">Business Automation</span>
        <span class="chip">AI Assistants</span>
        <span class="chip">Custom Solutions</span>

    </div>

    <!-- ABOUT ANISH -->

    <section class="section" id="about">

        <div class="about">

            <div style="width:100%; min-width:0;">

    <img class="photo"
         src="{portrait}"
         alt="Anish - Creator of Anish CodeLab">

    <div style="margin-top:20px;">

        <div class="eyebrow"
             style="text-align:center; margin-bottom:12px;">
            Microsoft Certified
        </div>

        <img class="photo"
             src="{certificate}"
             alt="Microsoft Certification"
             style="width:100%; height:auto;
                    object-fit:contain;
                    border-radius:8px;">

    </div>

</div>

            <div>

                <div class="eyebrow">
                    Meet the creator
                </div>

                <h2>Hi, I'm Anish.</h2>

                <p>
                    I'm the creator of Anish CodeLab,
                    specialising in personalised applications,
                    custom AI agents and intelligent business
                    solutions.
                </p>

                <p>
                    My focus is on understanding client
                    requirements and delivering customised
                    digital solutions that simplify operations,
                    enhance productivity and bring innovative
                    ideas to life.
                </p>

                <div class="eyebrow">
                    Learn • Build • Innovate
                </div>

            </div>

        </div>

    </section>

    <!-- PROFESSIONAL SERVICES -->

    <section class="section" id="services">

        <div class="eyebrow">
            Our professional services
        </div>

        <h2>
            Intelligent solutions, made personal.
        </h2>

        <div class="grid">
            {services}
        </div>

    </section>

    <!-- PROJECT PORTFOLIO -->

    <section class="section" id="projects">

        <div class="eyebrow">
            Our portfolio
        </div>

        <h2>
            Solutions designed for real-world needs.
        </h2>

        <div class="grid">
            {projects}
        </div>

    </section>

    <!-- CUSTOMER CONTACT -->

    <section class="contact" id="contact">

        <div class="eyebrow">
            Start your project
        </div>

        <h2>
            Need a custom app or AI agent?
        </h2>

        <p>
            Share your requirements with us.
            Contact us on WhatsApp to discuss your
            project and request a personalised quote.
        </p>

        {contact_button}

    </section>

    <!-- FOOTER -->

    <div class="foot">

        <span>
            © Anish CodeLab
        </span>

        <span>
            Learn • Build • Innovate
        </span>

    </div>

</main>

""")


st.html(f"""
<style>
.ai-concierge {{
    position: fixed;
    bottom: 25px;
    right: 25px;
    z-index: 99999;
    background: linear-gradient(135deg, #007bff, #41d9ff);
    color: #ffffff !important;
    padding: 14px 22px;
    border-radius: 50px;
    font-size: 15px;
    font-weight: 700;
    text-decoration: none !important;
    box-shadow: 0 0 25px #008cff66;
    transition: all 0.3s ease;
}}

.ai-concierge:hover {{
    transform: translateY(-4px);
    box-shadow: 0 0 35px #41d9ff99;
}}

@media(max-width: 760px) {{
    .ai-concierge {{
        bottom: 15px;
        right: 15px;
        padding: 12px 18px;
        font-size: 13px;
    }}
}}
</style>

<a class="ai-concierge"
   href="{AGENT_URL}"
   target="_blank"
   rel="noopener noreferrer">
   ✨ Anish AI Concierge
</a>
""")
