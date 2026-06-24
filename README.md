# 네이버 IT/과학 뉴스 텍스트 수집 및 전처리

네이버 뉴스 IT/과학 카테고리 기사를 크롤링하고, 형태소 분석 및 단어 빈도 분석을 수행하는 프로젝트입니다.

---

## 프로젝트 구조

```
📁 project/
│
├── 📁 data/
│   └── naver_news.csv          # 수집된 기사 본문 데이터
│
├── 📁 src/
│   ├── crawler.py              # 네이버 뉴스 크롤러 (Selenium)
│   └── preprocessing.py        # 텍스트 전처리 및 빈도 분석
│
├── 📁 report/
│   ├── word_freq.png           # 상위 20개 단어 빈도 막대 그래프
│   ├── wordcloud.png           # 단어 빈도 워드 클라우드
│   └── 결과 분석 보고서.md      # 분석 결과 보고서
│
├── requirements.txt
└── README.md
```

---

## 사용 방법

### 1. 패키지 설치

```bash
pip install -r requirements.txt
```

### 2. 크롤링 실행

```bash
python src/crawler.py
```

- 네이버 뉴스 IT/과학 카테고리에서 기사 50개 수집
- 결과: `data/naver_news.csv` (본문 텍스트, 한 줄씩 저장)

### 3. 전처리 및 분석 실행

```bash
python src/preprocessing.py
```

- 정규표현식 텍스트 정제
- KoNLPy Okt 명사 추출
- PyTorch 기반 단어 빈도 계산
- 결과: `report/word_freq.png`, `report/wordcloud.png`

---

## 주요 기능

| 파일 | 기능 |
|---|---|
| `crawler.py` | Selenium으로 JS 렌더링 페이지 크롤링, 본문 추출 및 CSV 저장 |
| `preprocessing.py` | 정규표현식 정제 → 형태소 분석 → PyTorch 빈도 계산 → 시각화 |

---

## 기술 스택

- **크롤링**: Selenium, BeautifulSoup
- **전처리**: re, KoNLPy (Okt)
- **분석**: PyTorch, pandas
- **시각화**: matplotlib, WordCloud

---

## 요구 사항

- Python 3.8 이상
- Chrome 브라우저 설치 필요 (Selenium용)
- Windows 환경: 한글 폰트 `C:/Windows/Fonts/malgun.ttf` 사용