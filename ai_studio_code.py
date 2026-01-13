import streamlit as st
import base64
from openai import OpenAI

# 페이지 설정
st.set_page_config(page_title="AI 사진 평가기", page_icon="📸")

st.title("📸 AI 사진 평가 서비스")
st.write("사진을 올리면 AI가 점수와 피드백을 줍니다!")

# 파일 업로더
uploaded_file = st.file_uploader("평가받을 사진을 선택하세요...", type=["jpg", "png", "jpeg"])

def encode_image(image_file):
    return base64.b64encode(image_file.getvalue()).decode('utf-8')

if uploaded_file is not None:
    st.image(uploaded_file, caption='업로드된 사진', use_column_width=True)
    
    if st.button("사진 평가받기 ✨"):
        # Secrets에서 API 키 가져오기 (사용자 입력 X)
        try:
            api_key = st.secrets["OPENAI_API_KEY"]
        except:
            st.error("API 키가 설정되지 않았습니다.")
            st.stop()

        try:
            with st.spinner("AI가 분석 중입니다..."):
                client = OpenAI(api_key=api_key)
                base64_image = encode_image(uploaded_file)
                
                response = client.chat.completions.create(
                    model="gpt-4o",
                    messages=[
                        {
                            "role": "user",
                            "content": [
                                {"type": "text", "text": "이 사진을 전문 사진작가 관점에서 평가해줘. 1.총점(10점만점) 2.장점 3.조언 4.총평 순서로 말해줘."},
                                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}},
                            ],
                        }
                    ],
                    max_tokens=500,
                )
                st.success("평가 완료!")
                st.markdown(response.choices[0].message.content)
                
        except Exception as e:
            st.error(f"에러 발생: {e}")