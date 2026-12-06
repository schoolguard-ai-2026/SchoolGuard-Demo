
import streamlit as st
from google import genai

st.title("SchoolGuard AI")

tin = st.text_area("Nhập tin nhắn cần kiểm tra")

if st.button("Kiểm tra"):
    if not tin.strip():
        st.warning("Vui lòng nhập tin nhắn!")
    else:
        try:
            api_key = st.secrets["GEMINI_API_KEY"]
        except (KeyError, FileNotFoundError):
            st.error("Cần cấu hình khóa GEMINI_API_KEY.")
            st.stop()

        if not api_key:
            st.error("Cần cấu hình khóa GEMINI_API_KEY.")
            st.stop()

        try:
            client = genai.Client(api_key=api_key)

            prompt = f"""
            Phân tích tin nhắn sau dành cho học sinh THCS:
            {tin}

            Trả lời bằng tiếng Việt:
            1. Mức độ nguy cơ: THẤP, TRUNG BÌNH hoặc CAO.
            2. Giải thích nguy cơ.
            3. Đề xuất cách xử lý an toàn.
            """

            with st.spinner("Đang phân tích..."):
                response = client.models.generate_content(
                    model="gemini-3.6-flash",
                    contents=prompt
                )

            st.subheader("Kết quả phân tích")
            st.write(response.text)

        except Exception as e:
            st.error(f"Mã lỗi: {getattr(e, 'code', 'Không xác định')}")
            st.error(str(e))
