import streamlit as st

from services.translator import translate_text
from utils.language_map import LANGUAGE_MAP
import os

def local_css(file_name):
   
   try:
     with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
   except FileNotFoundError:
      st.warning(f'Could not file style file:{file_name}')

def main():
   st.set_page_config(
      page_title="TRANSLATION APP",
      page_icon="https://cdn-icons-png.flaticon.com/128/1375/1375510.png",
      layout="centered"
   )

   local_css("assets/style.css")

   st.title("![Globe](https://cdn-icons-png.flaticon.com/128/1375/1375510.png) Translation App")
   st.markdown("<p 'style=text-aling: center; color:#888;'>Translate text between multiple languages using Google Translate API.</p>", unsafe_allow_html=True)

   st.markdown("---")
   col1, col2 = st.columns(2)

   with col1:
      sorce_lang = st.selectbox(
         "Select Source Language", 
         options=list(LANGUAGE_MAP.keys()), 
         format_func=lambda x: LANGUAGE_MAP[x])
      
   with col2:
      target_lang = st.selectbox(
         "Select Target Language", 
         options=list(LANGUAGE_MAP.keys()), 
         format_func=lambda x: LANGUAGE_MAP[x], 
         index=1)
    
   st.markdown('### INPUT TEXT')
   input_text = st.text_area("Enter text to translate", height=150, placeholder="Type your text here...", label_visibility="collapsed")
   if st.button("Translate 🚀", type="primary"):
      if not input_text.strip():
         st.warning("Please enter text to translate.")
      elif sorce_lang == target_lang:
         st.warning("Source and target languages must be different.")
      else:
         with st.spinner("Translating..."):
            try:
               result = translate_text(input_text, sorce_lang, target_lang)
               st.success("Translation Complete!")
               st.markdown("### Output")
               st.text_area(
                  label="Output Text",
                  label_visibility="collapsed",
                  value=result,
                  height=150
               )
            except Exception as e:
               st.error(f"Translation Error: {str(e)}")

if __name__ == "__main__":
    main()
