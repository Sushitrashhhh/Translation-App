import streamlit as st
from services.translator import translate_text
from services.ocr import extract_text_from_image
from utils.language_map import LANGUAGE_MAP, OCR_LANGUAGES

def local_css(file_name):
    try:
        with open(file_name) as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    except FileNotFoundError:
        pass

def main():
    st.set_page_config(
        page_title="Translation App",
        page_icon="🌐",
        layout="centered"
    )

    local_css("assets/style.css")

    st.title("🌐 AI Translation App")
    st.markdown("<p style='text-align: center; color:#888;'>Translate text and images instantly.</p>", unsafe_allow_html=True)
    
    # Create Tabs
    tab_text, tab_image = st.tabs(['📝 Text Translate', '📷 Image Translate'])

    # ==========================
    # TAB 1: TEXT TRANSLATION
    # ==========================
    with tab_text:
        st.subheader('Type to Translate')
        
        # Layout: 2 Columns for language selection
        col1, col2 = st.columns(2)

        with col1:
            # 1. User picks "English" (The Name)
            source_lang_name = st.selectbox("From:", options=list(LANGUAGE_MAP.keys()), key="txt_src")
            
        with col2:
            # 2. User picks "French" (The Name)
            target_lang_name = st.selectbox("To:", options=list(LANGUAGE_MAP.keys()), index=1, key="txt_tgt")
        
        input_text = st.text_area("Enter text:", height=150, placeholder="Type here...", label_visibility="collapsed")
        
        if st.button("Translate Text 🚀", type="primary"):
            if input_text:
                with st.spinner("Translating..."):
                    try:
                        # 3. CRITICAL FIX: Convert Names ("English") to Codes ("en")
                        src_code = LANGUAGE_MAP[source_lang_name]
                        tgt_code = LANGUAGE_MAP[target_lang_name]
                        
                        # 4. Send CODES to the function
                        result = translate_text(input_text, src_code, tgt_code)
                        
                        st.success("Done!")
                        st.text_area("Result:", value=result, height=150)
                    except Exception as e:
                        st.error(f"Error: {e}")
            else:
                st.warning("Please enter text.")

    # ==========================
    # TAB 2: IMAGE TRANSLATION
    # ==========================
    with tab_image:
        st.subheader('Upload Image')
        
        upload_file = st.file_uploader('Choose an image...', type=['png','jpg','jpeg'])
        
        if upload_file:
            st.image(upload_file, caption='Uploaded Image', use_column_width=True)
            
            st.markdown("---")
            st.write("### Settings")
            c1, c2 = st.columns(2)
            
            # Source Language (OCR)
            with c1:
                ocr_lang_name = st.selectbox(
                    "Language IN Image:", 
                    options=list(OCR_LANGUAGES.keys()), 
                    key='ocr_src'
                )
                ocr_code = OCR_LANGUAGES[ocr_lang_name] # Convert to code (e.g., 'ja')

            # Target Language (Translation)
            with c2:
                tgt_lang_name = st.selectbox(
                    "Translate Result To:", 
                    options=list(LANGUAGE_MAP.keys()), 
                    index=0, 
                    key='img_tgt'
                )
                tgt_code = LANGUAGE_MAP[tgt_lang_name] # Convert to code (e.g., 'en')

            if st.button('Extract & Translate 📸', type="primary"):
                with st.spinner(f"Reading image..."):
                    
                    # Step A: Extract Text (OCR)
                    extracted_text = extract_text_from_image(upload_file, ocr_code)
                    
                    # Ensure it's a string
                    if isinstance(extracted_text, list):
                        extracted_text = " ".join(extracted_text)

                    if "Error" in extracted_text or "not supported" in extracted_text:
                        st.error(f"OCR Error: {extracted_text}")
                    else:
                        st.success('Text Found!')
                        with st.expander("View Original Text"):
                            st.text(extracted_text)
                        
                        # Step B: Translate Text
                        # We use 'auto' for source here since we already extracted it
                        final_trans = translate_text(extracted_text, 'auto', tgt_code)
                        
                        st.markdown("### Translation")
                        st.text_area("Result", value=final_trans, height=150)

if __name__ == "__main__":
    main()