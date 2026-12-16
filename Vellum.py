import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="MEHAR VELLUM", page_icon="✨", layout="wide")
st.markdown("""
<style>
.stApp{background:linear-gradient(145deg,#0b1222,#142440);color:#edf2fb}
section[data-testid="stSidebar"]{background:#101a2e}
h1,h2,h3{color:#e5c47f!important}
div.stButton>button{background:#d6b36a;color:#172033;border:0;border-radius:10px;font-weight:700}
</style>
""", unsafe_allow_html=True)

st.title("✨ MEHAR VELLUM")
st.caption("AI INTELLIGENCE & CREATIVE STUDIO")
st.warning("Private testing starter. Do not publish a shared API key. For public customer use, add a secure backend, authentication and rate limits.")

with st.sidebar:
    st.header("⚙️ AI Settings")
    api_key = st.text_input("Gemini API key", type="password", help="Create at https://aistudio.google.com/app/apikey")
    model = st.selectbox("Gemini model", ["gemini-2.5-flash", "gemini-2.0-flash"])

def generate(prompt, image=None):
    if not api_key:
        raise ValueError("Please enter your Gemini API key in the sidebar.")
    client = genai.Client(api_key=api_key)
    contents = [prompt]
    if image:
        contents.append(types.Part.from_bytes(data=image.getvalue(), mime_type=image.type or "image/jpeg"))
    response = client.models.generate_content(model=model, contents=contents)
    if not response.text:
        raise RuntimeError("AI returned no text. Please try again.")
    return response.text

product_tab, creative_tab, chat_tab, voice_tab, about_tab = st.tabs([
    "🛍️ Product Intelligence", "✍️ Creative Studio", "💬 AI Assistant", "🔊 Read Aloud", "ℹ️ About"
])

with product_tab:
    st.header("Product Intelligence & AI Marketing Studio")
    st.write("Upload a product photo to generate descriptions, highlights, ads, Daraz content and SEO.")
    photo = st.file_uploader("Upload product image", type=["jpg", "jpeg", "png", "webp"])
    if photo:
        st.image(photo, caption="Product photo", use_container_width=True)
    c1, c2 = st.columns(2)
    with c1:
        product_name = st.text_input("Product name (optional)")
        language = st.selectbox("Output language", ["Roman Urdu", "Urdu", "Sindhi", "Hindi", "English", "Arabic", "Punjabi"])
    with c2:
        platform = st.selectbox("Platform", ["All platforms", "Facebook", "Instagram", "TikTok", "Daraz", "Website"])
        duration = st.selectbox("Ad duration", ["15 seconds", "30 seconds", "60 seconds"])
    verified = st.text_area("Verified details only (optional)", placeholder="Confirmed price, brand, material, size, weight, warranty, model, stock, etc.")
    if st.button("✨ Generate Complete Marketing Package", type="primary", use_container_width=True):
        if not photo:
            st.error("Please upload a product image.")
        else:
            prompt = f"""
You are MEHAR VELLUM Product Intelligence & AI Marketing Studio. Analyze this image and create a complete marketing package in {language}.
User product name: {product_name or "Not supplied"}.
User-verified details: {verified or "None supplied"}.
Platform: {platform}. Video duration: {duration}.

STRICT ACCURACY:
Never invent price, brand, discount, warranty, material, weight, dimensions, stock, certifications, origin, technical specifications, safety or performance claims. Only state details directly visible and readable in the photo or explicitly supplied above. Mark uncertainty and missing facts clearly as "Not provided / needs confirmation". Do not treat guesses as facts.

Create these sections:
1. Image analysis: visible objects, likely category (mark as likely if uncertain), readable label text, confidence and limitations.
2. Product descriptions: short, detailed, professional sales and online-store versions.
3. Highlights: visible/verified features, benefits without unsupported promises, possible uses marked as inferred, specification list with unknowns flagged, unique points.
4. Marketing: 5 titles, 5 headlines, 5 selling points, customer benefits, likely target audience, customer problems it may help with, CTA.
5. Social ads: Facebook ad copy, Instagram caption and {duration} Reels scene-by-scene script, TikTok hook/script/caption, hashtags.
6. E-commerce: Daraz title, description, bullet points, SEO keywords and meta description.
7. Missing information to confirm: ask for important missing price, brand, material, size, weight, warranty or model details.
8. Publishing checklist: list claims to verify.
Write naturally in {language}. Do not invent any facts.
"""
            with st.spinner("Analyzing image and generating content..."):
                try:
                    st.session_state["product_result"] = generate(prompt, photo)
                    st.success("Package generated. Verify claims before publishing.")
                except Exception as e:
                    st.error(str(e))
    if st.session_state.get("product_result"):
        st.subheader("Generated Marketing Package")
        st.markdown(st.session_state["product_result"])
        st.download_button("Download TXT", st.session_state["product_result"], "mehar_product_marketing.txt")

with creative_tab:
    st.header("Creative Writing Studio")
    kind = st.selectbox("Content type", ["Short story", "Video script", "Wedding song lyrics", "Qawwali lyrics", "Product advertisement", "Islamic / educational story", "Social post", "Poem"])
    lang = st.selectbox("Language", ["Roman Urdu", "Urdu", "Sindhi", "Hindi", "English", "Arabic", "Punjabi"], key="creative_lang")
    brief = st.text_area("Describe your idea", height=140, placeholder="For a wedding song, provide bride/groom names, relationships, mood and details.")
    if st.button("Generate Creative Content"):
        if not brief.strip():
            st.warning("Please describe your idea.")
        else:
            prompt = f"""Write an original {kind} in {lang}. Follow this brief: {brief}
For songs, include Intro, Verse, Chorus, Bridge and Outro where appropriate, then suggest instruments and arrangement separately. Do not imitate a living artist or copy existing copyrighted lyrics. Do not invent real product facts or endorsements."""
            with st.spinner("Creating..."):
                try:
                    st.session_state["creative_result"] = generate(prompt)
                except Exception as e:
                    st.error(str(e))
    if st.session_state.get("creative_result"):
        st.markdown(st.session_state["creative_result"])
        st.download_button("Download creative content", st.session_state["creative_result"], "mehar_creative_content.txt")

with chat_tab:
    st.header("MEHAR AI Assistant")
    if "chat" not in st.session_state:
        st.session_state.chat = []
    for m in st.session_state.chat:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])
    msg = st.chat_input("Ask MEHAR VELLUM...")
    if msg:
        st.session_state.chat.append({"role": "user", "content": msg})
        with st.chat_message("user"):
            st.write(msg)
        prompt = "You are MEHAR VELLUM, a helpful multilingual creative and business assistant. Do not invent product facts or claim actions you have not done. Conversation:\n" + "\n".join(f'{x["role"]}: {x["content"]}' for x in st.session_state.chat[-10:])
        with st.chat_message("assistant"):
            try:
                with st.spinner("Thinking..."):
                    answer = generate(prompt)
                st.markdown(answer)
                st.session_state.chat.append({"role": "assistant", "content": answer})
            except Exception as e:
                st.error(str(e))
    if st.button("Clear conversation"):
        st.session_state.chat = []
        st.rerun()

with voice_tab:
    st.header("Read Aloud / Narration")
    st.info("This Streamlit starter includes text preparation only. Multilingual AI voice generation and MP3/WAV export are a separate upgrade; browser/device voice support varies by language.")
    narration = st.text_area("Paste text for narration", height=220)
    if narration:
        st.download_button("Download narration text", narration, "mehar_narration.txt")

with about_tab:
    st.header("About MEHAR VELLUM")
    st.markdown("""
**Included:** Gemini product image analysis, descriptions, highlights, marketing copy, Facebook/Instagram/TikTok scripts, Daraz/SEO content, creative writing, wedding song and Qawwali lyrics, AI chat and text downloads.

**Accuracy rule:** Price, brand, warranty, material, weight, dimensions, stock and technical specifications must never be invented.

**Future upgrades:** Secure backend, multilingual AI voices, MP3/WAV export, voice character library, image/video generation and automated editing.
""")
