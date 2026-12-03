# 🚇 서울시 지하철 승하차 인원 분석

서울 열린데이터 광장의 **지하철 호선별 역별 승하차 인원 정보 API**를 활용하여, 원하는 날짜의 지하철 이용 현황을 실시간으로 조회하고 시각화하는 Streamlit 기반 웹 애플리케이션입니다.

## ✨ 주요 기능

- **날짜별 실시간 데이터 조회**: 사이드바의 달력에서 원하는 사용일자를 선택하면 해당 날짜의 지하철 승하차 데이터를 API로 실시간 호출합니다.
- **데이터 기본 정보 확인**: 수집된 역/노선 수, 결측치, 중복 행 여부를 한눈에 확인할 수 있습니다.
- **총승객수 통계 요약**: 선택된 날짜의 최대, 최소, 평균 총승객수를 요약하여 제공합니다.
- **상위 3개 역 순위**: 역명별 총승객수 기준 상위 3개 역과 이용객 수를 표시합니다.
- **상위 10개 역/호선별 복합 차트 시각화**: 총승객수(막대그래프)와 승차/하차 인원(이중 축 꺾은선그래프)을 한눈에 비교할 수 있는 그래프를 제공합니다.

## 🛠 기술 스택

- **Language**: Python
- **Web Framework**: Streamlit
- **Data Analysis**: Pandas
- **Visualization**: Matplotlib
- **API Communication**: Requests
- **Data Source**: [서울 열린데이터 광장](https://data.seoul.go.kr/) (CardSubwayStatsNew)

## 📁 프로젝트 구조

```text
.
├── githup.py                # 메인 Streamlit 애플리케이션 소스 코드
├── requirements.txt         # 필요한 파이썬 라이브러리 목록
├── packages.txt             # (선택) Streamlit Cloud 배포 시 한글 폰트 설치용 (fonts-nanum)
└── .streamlit/
    └── secrets.toml         # 서울 열린데이터 광장 API 키 설정 파일 (Git 제외 권장)
```

## 🚀 설치 및 실행 방법

### 1. 저장소 클론
```bash
git clone https://github.com/your-username/your-repository.git
cd your-repository
```

### 2. 필요한 라이브러리 설치
```bash
pip install -r requirements.txt
```

### 3. API 키 설정
프로젝트 루트 디렉토리에 `.streamlit` 폴더를 생성하고, 그 안에 `secrets.toml` 파일을 만들어 발급받은 서울 열린데이터 광장 API 키를 입력합니다.

```toml
# .streamlit/secrets.toml
seoulkey = "여기에_발급받은_API_키를_입력하세요"
```
> ⚠️ **주의**: API 키가 외부에 노출되지 않도록 `.gitignore` 파일에 `.streamlit/secrets.toml`을 반드시 추가해 주세요.

### 4. 애플리케이션 실행
```bash
streamlit run githup.py
```

## ☁️ Streamlit Cloud 배포 시 참고사항

- **한글 폰트 깨짐 방지**: 그래프에 `NanumGothic` 폰트가 적용되어 있습니다. 리눅스 환경인 Streamlit Cloud에 배포할 경우, 저장소 최상단에 `packages.txt` 파일을 생성하고 아래 내용을 추가해 주세요.
  ```text
  fonts-nanum
  ```
- **Secrets 등록**: 배포 설정 화면의 `Advanced settings` > `Secrets` 항목에 로컬 `secrets.toml`과 동일하게 `seoulkey = "발급받은_API_키"`를 입력해 주세요.