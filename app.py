import streamlit as st
import pandas as pd
from google import genai
from google.genai import types
from PIL import Image

st.set_page_config(
    page_title="B.Tech Jargon Translator",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.main-title {font-size: 42px; font-weight: 800; margin-bottom: 5px;}
.subtitle {font-size: 18px; color: #777; margin-bottom: 25px;}
.result-box {padding: 25px; border-radius: 15px; border: 1px solid #ddd; margin-top: 20px;}
.footer {text-align: center; color: gray; margin-top: 40px;}
</style>
""", unsafe_allow_html=True)

if "history" not in st.session_state:
    st.session_state.history = []
if "total_explanations" not in st.session_state:
    st.session_state.total_explanations = 0
if "last_result" not in st.session_state:
    st.session_state.last_result = None

try:
    api_key = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=api_key)
except Exception:
    client = None

with st.sidebar:
    st.header("⚙️ Settings")
    audience = st.selectbox(
        "Who is this explanation for?",
        ["Non-Technical Parent", "School Student", "College Student", "Complete Beginner"]
    )
    difficulty = st.select_slider(
        "Explanation Level",
        options=["Very Simple", "Simple", "Intermediate"],
        value="Very Simple"
    )
    style = st.selectbox(
        "Explanation Style",
        ["Everyday Example", "Restaurant Analogy", "Shopping Analogy",
         "Classroom Analogy", "Workplace Analogy"]
    )
    st.divider()
    st.subheader("📊 Project Statistics")
    st.metric("Explanations", st.session_state.total_explanations)
    st.metric("Terms in History", len(st.session_state.history))
    st.divider()
    st.info("Gemini AI converts technical B.Tech concepts into simple everyday language.")

st.markdown('<div class="main-title">🎓 B.Tech Jargon Translator</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Turning complicated Computer Engineering concepts into simple everyday explanations.</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.metric("Terms Explained", st.session_state.total_explanations,
              delta="+1" if st.session_state.total_explanations else "0")
with c2:
    st.metric("Audience", audience)
with c3:
    st.metric("Difficulty", difficulty)
with c4:
    st.metric("AI Engine", "Gemini")

st.divider()
st.subheader("🔍 Enter a Technical Term")

with st.form("jargon_form"):
    term = st.text_input("Technical term", placeholder="Example: API, Machine Learning, Cloud Computing...")
    additional_context = st.text_area(
        "Optional context",
        placeholder="Example: Explain this because my parents asked me what I study."
    )
    submitted = st.form_submit_button("🚀 Explain With AI", use_container_width=True)

def generate_explanation(term, audience, difficulty, style, context):
    system_prompt = """
You are B.Tech Jargon Translator AI.
Explain Computer Engineering and technology concepts to people without
a technical background. Use simple English and avoid unnecessary jargon.

Always provide:
1. Simple Definition
2. Everyday Analogy
3. Real-World Example
4. Why It Is Used
5. Key Points
6. Common Misconception
7. One-Line Summary

Make it feel like a student explaining the concept to their parent.
"""
    user_prompt = f"""
Technical term: {term}
Audience: {audience}
Difficulty: {difficulty}
Analogy style: {style}
Additional context: {context or "None"}

Create a clear, friendly explanation.
"""
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.7
        )
    )
    return response.text

if submitted:
    if not term.strip():
        st.warning("Please enter a technical term.")
    elif client is None:
        st.error("Gemini API key is not configured. Add GEMINI_API_KEY in Streamlit Secrets.")
    else:
        with st.spinner("🤖 Gemini is preparing a simple explanation..."):
            try:
                result = generate_explanation(term, audience, difficulty, style, additional_context)
                st.session_state.last_result = result
                st.session_state.history.append({
                    "Term": term,
                    "Audience": audience,
                    "Difficulty": difficulty
                })
                st.session_state.total_explanations += 1
            except Exception as e:
                st.error(f"Gemini API error: {e}")

if st.session_state.last_result:
    st.divider()
    st.subheader("🧠 AI Explanation")
    st.markdown('<div class="result-box">', unsafe_allow_html=True)
    st.markdown(st.session_state.last_result)
    st.markdown("</div>", unsafe_allow_html=True)
    st.download_button(
        "📥 Download Explanation",
        data=st.session_state.last_result,
        file_name="btech_jargon_explanation.txt",
        mime="text/plain"
    )

st.divider()
st.subheader("📷 Explain a Technical Image")
st.write("Upload a screenshot, diagram, architecture diagram or technical image.")
uploaded_image = st.file_uploader("Upload image", type=["png", "jpg", "jpeg"])

if uploaded_image:
    image = Image.open(uploaded_image)
    c1, c2 = st.columns(2)
    with c1:
        st.image(image, caption="Uploaded Image", use_container_width=True)
    with c2:
        image_question = st.text_area(
            "What should AI explain?",
            value="Explain this technical diagram to a non-technical parent."
        )
        if st.button("🔎 Analyze Image", use_container_width=True):
            if client is None:
                st.error("Gemini API key is missing.")
            else:
                with st.spinner("Analyzing image..."):
                    try:
                        response = client.models.generate_content(
                            model="gemini-2.5-flash",
                            contents=[image, image_question],
                            config=types.GenerateContentConfig(
                                system_instruction=(
                                    "Explain the uploaded technical image in "
                                    "extremely simple language suitable for a non-technical parent."
                                )
                            )
                        )
                        st.success("Image Analysis Complete")
                        st.markdown(response.text)
                    except Exception as e:
                        st.error(f"Image analysis failed: {e}")

st.divider()
st.subheader("📚 Explanation History")
if st.session_state.history:
    history_df = pd.DataFrame(st.session_state.history)
    st.data_editor(history_df, use_container_width=True, hide_index=True)
else:
    st.info("Your explanation history will appear here.")

st.divider()
st.subheader("💡 Try These Terms")
sample_terms = ["API", "Machine Learning", "Cloud Computing", "Database",
                "Neural Network", "Git", "Docker", "Operating System"]
cols = st.columns(4)
for i, sample in enumerate(sample_terms):
    with cols[i % 4]:
        st.button(sample, key=f"sample_{i}", use_container_width=True)

st.markdown(
    '<div class="footer">🎓 B.Tech Jargon Translator | MirAI School of Technology Capstone</div>',
    unsafe_allow_html=True
)
