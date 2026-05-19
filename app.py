import io
from datetime import date
import streamlit as st
from openai import OpenAI
from docx import Document

# 1. Premium Page Configuration (Must be the very first command)
st.set_page_config(
    page_title="Helix Humanizer Engine", 
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom premium UI minimalist styling enhancements
st.markdown("""
    <style>
    .main .block-container { padding-top: 2rem; padding-bottom: 1rem; }
    h1 { color: #1B263B; font-weight: 800; letter-spacing: -0.5px; }
    h3 { color: #2E4053; font-weight: 600; }
    .stTextArea textarea { font-family: 'Inter', sans-serif; font-size: 15px; border-radius: 8px; }
    footer { visibility: hidden; }
    
    /* Elegant Custom Footer design */
    .custom-footer {
        text-align: center;
        padding: 24px;
        font-family: 'Inter', sans-serif;
        color: #85929E;
        font-size: 13px;
        font-weight: 500;
        margin-top: 60px;
        border-top: 1px solid #EAECEE;
    }
    </style>
""", unsafe_allow_html=True)

# =========================================================================
# 2. PUBLIC SAFE KEY MANAGEMENT (Pulls securely from Streamlit Cloud Secrets)
# =========================================================================
# We read this from Streamlit's hidden panel so your public GitHub stays safe!
if "OPENROUTER_API_KEY" in st.secrets:
    OPENROUTER_API_KEY = st.secrets["OPENROUTER_API_KEY"]
else:
    OPENROUTER_API_KEY = ""
# =========================================================================

MAX_DAILY_LIMIT = 1000
today_date = str(date.today())

# Automatically track and reset the daily limit when the date changes
if "tracking_date" not in st.session_state or st.session_state.tracking_date != today_date:
    st.session_state.tracking_date = today_date
    st.session_state.daily_words_used = 0

# 3. Sleek Interactive Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/gradient/100/dna-helix.png", width=65)
    st.title("Helix Core")
    st.markdown("---")
    
    if OPENROUTER_API_KEY:
        st.success("🔒 System Active & Connected")
    else:
        st.error("⚠️ Server Setup Required (See Dashboard Secrets)")
    st.markdown("---")
    
    # Symmetrical Graphical Daily Quota Tracker Dashboard Panel
    st.subheader("📊 Daily Usage Tracker")
    remaining_words = MAX_DAILY_LIMIT - st.session_state.daily_words_used
    
    # Calculate progress bar percentage values cleanly
    quota_percentage = min(float(st.session_state.daily_words_used) / MAX_DAILY_LIMIT, 1.0)
    st.progress(quota_percentage)
    st.caption(f"**{st.session_state.daily_words_used:,}** / {MAX_DAILY_LIMIT:,} Words Used Today")
    st.caption(f"Remaining Today: **{max(0, remaining_words):,} words**")
    
    st.markdown("---")
    st.markdown("### Engine Calibration")
    st.caption("✨ Optimized premium human metrics active")
    
    st.write("Perplexity Tuning")
    st.progress(0.90)
    st.write("Burstiness Variance")
    st.progress(0.95)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.caption("⚡ Powered by Databaseless Memory Optimization")

# 4. Main Header Canvas Layout
st.title("🧬 HELIX // AI Structural Disruptor")
st.markdown("##### *The Premium Writing Canvas That Shatters Robotic Text Frequencies*")

# Graphical Identity Header Image Accent
st.image(
    "https://encrypted-tbn0.gstatic.com/licensed-image?q=tbn:ANd9GcSWtvpuVZyt6CnCYFP8XfAh2cGUlZk7dhBxLEqeGM2XbgNe0QVr4GTWdBAFwyftvgAtFJJOy3lno_OG66U",
    use_container_width=True,
    caption="Helix Structural Engine Pacing Canvas"
)

st.markdown("---")

# Initialize Workspace Memory states safely
if "humanized_output" not in st.session_state:
    st.session_state.humanized_output = ""

# Connect Python directly to OpenRouter routing gateway
if OPENROUTER_API_KEY:
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=OPENROUTER_API_KEY,
    )

# 5. Dual Column Split Workspace Layout
col1, col2 = st.columns(2, gap="large")

with col1:
    st.subheader("📥 1. Source Material")
    with st.container(border=True):
        user_text = st.text_area(
            "Paste your raw machine-generated content:", 
            height=380,
            placeholder="Drop text here to analyze, isolate, and structurally disrupt..."
        )
        
        # Live counter calculation strings
        input_word_count = len(user_text.split()) if user_text.strip() else 0
        st.caption(f"Input Document Metrics: **{input_word_count} words**")
        
        submit_button = st.button("Shatter Structure & Humanize", type="primary", use_container_width=True)

# System prompt targeted at structural pacing metrics
DISRUPTOR_PROMPT = """
You are an expert academic writing editor. Your job is to take the user's text and completely disrupt its robotic AI fingerprints without altering any scientific terminology, data, or core facts.

Follow these strict formatting rules to maximize 'Burstiness' and 'Perplexity':
1. CRITICAL: Completely ban these words/phrases: 'delve', 'tapestry', 'testament to', 'furthermore', 'moreover', 'in conclusion', 'it is important to note'.
2. VARY SENTENCE LENGTHS DRASTICALLY: Write a very long, descriptive sentence with multiple clauses. Then follow it immediately with a short, punchy sentence (3-6 words). Never let three sentences in a row have the same length or rhythm.
3. INJECT HUMAN TRANSITIONS: Use natural conversational transitions like 'So,', 'But here is the catch:', 'Why? Because', 'To understand this, look at'.
4. HIGHLIGHT INTERACTIVE AREAS: Whenever a section needs the user's personal touch or original paraphrasing, wrap it in bracketed highlights like [👉 USER: Rewrite this specific conclusion in your own words].

Output ONLY the edited, structurally disrupted text with the user prompt brackets included. Do not include any extra introductory text.
"""

# In-memory compiler for the Microsoft Word download stream
def generate_docx_stream(text_content):
    doc = Document()
    doc.add_heading("Helix Humanizer Draft Workspace", level=1)
    
    paragraphs = text_content.split("\n\n")
    for p_text in paragraphs:
        if p_text.strip():
            doc.add_paragraph(p_text.strip())
            
    bio = io.BytesIO()
    doc.save(bio)
    bio.seek(0)
    return bio

with col2:
    st.subheader("✨ 2. Humanized Canvas Workspace")
    
    if submit_button and user_text:
        # Step A: Validate secret token settings
        if not OPENROUTER_API_KEY:
            st.error("🔑 App Error: OpenRouter Key missing from Streamlit Advanced Secrets Dashboard!")
            
        # Step B: Guard rail gate checking processing limits
        elif (st.session_state.daily_words_used + input_word_count) > MAX_DAILY_LIMIT:
            st.error(f"🛑 Daily Quota Limit Breached! This text has {input_word_count} words, but you only have {max(0, remaining_words)} words remaining in your free daily allocation today.")
            
        else:
            with st.status("🧬 Analyzing syntactic pacing...", expanded=True) as status:
                try:
                    st.write("Stripping robotic transition strings...")
                    response = client.chat.completions.create(
                        extra_headers={
                            "HTTP-Referer": "https://github.com", 
                            "X-Title": "Helix Humanizer Engine",
                        },
                        model="openrouter/free",
                        messages=[
                            {"role": "system", "content": DISRUPTOR_PROMPT},
                            {"role": "user", "content": user_text}
                        ]
                    )
                    st.session_state.humanized_output = response.choices[0].message.content
                    
                    # Update active metrics consumption upon successful processing execution
                    st.session_state.daily_words_used += input_word_count
                    
                    status.update(label="Disruption Complete!", state="complete", expanded=False)
                    st.rerun() # Refresh layout layers instantly to update graphical tracking values
                except Exception as e:
                    status.update(label="Processing Failed", state="error")
                    st.error(f"Execution Error: {str(e)}")

    # Display results and Download actions if text has been processed
    if st.session_state.humanized_output:
        with st.container(border=True):
            st.markdown(st.session_state.humanized_output)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Side-by-side user export actions
        action_col1, action_col2 = st.columns(2)
        with action_col1:
            docx_data = generate_docx_stream(st.session_state.humanized_output)
            st.download_button(
                label="📄 Download MS Word Document (.docx)",
                data=docx_data,
                file_name="helix_workspace_draft.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                use_container_width=True
            )
        with action_col2:
            st.download_button(
                label="📝 Download Plain Text (.txt)",
                data=st.session_state.humanized_output,
                file_name="helix_workspace_draft.txt",
                mime="text/plain",
                use_container_width=True
            )
    else:
        st.info("Your processed, structurally fluid workspace draft will display here once the disruptor engine completes calculation.")

# 6. Polished Development Footer Signature Banner
st.markdown("""
    <div class="custom-footer">
        🧬 Helix Engine v1.3.0 // Developed by Hassan
    </div>
""", unsafe_allow_html=True)