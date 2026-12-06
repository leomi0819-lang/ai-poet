# 인공지능 시인

시의 주제를 입력하면 GPT-4o mini로 한국어 시를 생성합니다.

## VS Code에서 실행

압축을 풀고 VS Code에서 해당 폴더를 엽니다. PowerShell 터미널에서 아래 명령을 실행합니다.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run main.py
```

로컬 실행용 키는 프로젝트 폴더에 `.env`를 만들어 설정합니다. 과제에 안내된 현재 수업용 키로 바꾸세요.

```dotenv
OPENAI_API_KEY="여기에_수업용_키"
```

## 배포 및 제출

1. GitHub 저장소에 `main.py`, `requirements.txt`, `.gitignore`, `README.md`를 올립니다.
2. Streamlit Community Cloud에서 저장소와 브랜치를 선택하고 Main file path를 `main.py`로 지정합니다.
3. App URL 이름을 `aipoet<학번>`으로 지정합니다. 꺾쇠 없이 본인 학번을 붙입니다.
4. Advanced settings의 Secrets에 아래 값을 입력한 뒤 배포합니다.

```toml
OPENAI_API_KEY = "여기에_수업용_키"
```

5. 배포 페이지에서 주제를 입력하고 **시 작성**을 눌러 결과를 확인한 뒤 LMS에 `https://aipoet<학번>.streamlit.app/` 주소를 제출합니다.

`.env`와 `.streamlit/secrets.toml`은 GitHub에 올리지 않습니다.