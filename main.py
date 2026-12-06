from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from openai import APIConnectionError, APIStatusError, AuthenticationError, RateLimitError
import os
import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError

load_dotenv()

st.set_page_config(page_title="인공지능 시인")
st.title("인공지능 시인")

with st.form("poem"):
    subject = st.text_input("시의 주제를 입력해주세요.", max_chars=100)
    submitted = st.form_submit_button("시 작성")

if submitted:
    subject = subject.strip()
    if not subject:
        st.warning("시의 주제를 입력해주세요.")
        st.stop()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        try:
            api_key = st.secrets.get("OPENAI_API_KEY")
        except StreamlitSecretNotFoundError:
            pass

    if not api_key:
        st.error("OPENAI_API_KEY 설정이 필요합니다.")
        st.stop()

    st.write(f"시의 주제: {subject}")
    try:
        chat_model = ChatOpenAI(
            model="gpt-4o-mini", api_key=api_key, timeout=30, max_retries=0
        )
        with st.spinner("시 작성 중 ..."):
            result = chat_model.invoke(f"다음 주제로 한국어 시를 한 편 써 줘.\n주제: {subject}")
    except AuthenticationError:
        st.error("API 키 인증에 실패했습니다. 수업용 키가 최신인지 확인해주세요.")
    except RateLimitError:
        st.error("API 사용 한도에 도달했거나 요청이 너무 많습니다.")
    except APIConnectionError:
        st.error("OpenAI API에 연결할 수 없습니다. 잠시 후 다시 시도해주세요.")
    except APIStatusError:
        st.error("OpenAI API가 요청을 처리하지 못했습니다. 잠시 후 다시 시도해주세요.")
    else:
        st.text(result.content)