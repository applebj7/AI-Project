# PRD: 맞춤형 학습 공학 계산기 (Level-Based Edu-Calculator)

## 1. 개요 (Product Purpose)
본 서비스는 사용자의 학습 수준(초/중/고/대학생)에 맞춰 최적화된 수학적 해설과 풀이 과정을 제공하는 AI 기반 교육용 도구입니다. 정답 중심의 기존 계산기에서 벗어나, 학습자가 원리를 이해하고 유사 문제를 통해 실력을 다질 수 있는 환경을 제공합니다.

---

## 2. 사용자 페르소나 (User Personas)
### 2.1 초/중등생 (학습 기초 단계)
- **Goal**: 수학적 원리를 그림이나 쉬운 비유로 이해하고 싶어 함.
- **Pain Point**: 전문 용어가 어렵고, 왜 이런 결과가 나오는지 이해하기 힘듦.

### 2.2 고등/대학생 (심화 학습 단계)
- **Goal**: 정확한 증명 과정과 $LaTeX$을 활용한 전문적인 수식 표현을 확인하고 싶어 함.
- **Pain Point**: 풀이 과정이 생략된 계산기 결과로는 시험 대비나 과제 해결에 부족함을 느낌.

---

## 3. 사용자 스토리 (User Stories)
1. **[학습 수준 선택]**: 사용자는 자신의 학년/수준을 선택하여 자신에게 맞는 언어로 설명을 듣고 싶어 한다.
2. **[수식 입력 및 풀이]**: 사용자는 복잡한 수식을 입력하고, 단순 결과뿐만 아니라 상세한 단계별 풀이를 보고 싶어 한다.
3. **[원리 학습]**: 사용자는 풀이 과정 중에 사용된 주요 개념(예: 인수분해, 미분법 등)에 대한 설명을 즉시 확인하고 싶어 한다.
4. **[반복 학습]**: 사용자는 방금 푼 문제와 비슷한 유형의 문제를 풀어보며 개념을 확실히 익히고 싶어 한다.

---

## 4. 상세 기능 명세 (Functional Requirements)

### 4.1 수준별 맞춤 엔진 (Adaptive Engine)
- 사용자가 선택한 수준(Level 1~4)에 따라 LLM 프롬프트를 동적으로 변경.
- **Level 1 (초등)**: 사칙연산 중심, 실생활 비유 활용.
- **Level 4 (대학)**: 미적분, 선형대수 등 전문 용어 및 엄밀한 증명 포함.

### 4.2 AI 기반 해설 구성 (AI-Powered Explanation)
- **핵심 개념(Concept)**: 해당 수식의 이론적 배경 설명.
- **단계별 풀이(Steps)**: 논리적 비약 없는 순차적 풀이 과정 제시.
- **유사 문제(Similar Problems)**: 최소 2개 이상의 변형 문제 생성.

### 4.3 수식 렌더링 (Mathematical Rendering)
- 모든 수식 출력은 `MathJax` 또는 `KaTeX`를 활용하여 $LaTeX$ 포맷으로 렌더링.

---

## 5. 디자인 시스템 및 스타일 (Design System & Style)

### 5.1 Color Palette
- **Primary**: `#2563EB` (Royal Blue) - 신뢰감 있는 교육용 메인 컬러
- **Secondary**: `#F8FAFC` (Glassmorphism Background) - 깨끗하고 모던한 배경
- **Accent**: `#10B981` (Success Green) - 정답 및 이해 확인 버튼
- **Text**: `#1E293B` (Slate 800) - 가독성 높은 짙은 회색

### 5.2 Typography
- **Main Font**: 'Outfit' 또는 'Inter' (Google Fonts) - 현대적이고 깔끔한 산세리프체
- **Math Font**: `KaTeX` 기본 폰트 - 수식의 표준 가독성 확보

### 5.3 UI Components Style
- **Glassmorphism**: 카드 뉴스 스타일의 반투명 배경과 부드러운 그림자(Soft Shadow) 활용
- **Micro-animations**: 버튼 호버 시 약간의 확대(Scale up) 및 섹션 전환 시 부드러운 페이드인(Fade-in) 효과
- **Responsive Layout**: 모바일-퍼스트 설계를 통해 태블릿 및 PC 어디서든 최적화된 수식 환경 제공

---

## 6. 비기능적 요구사항 (Non-Functional Requirements)
- **응답성 (Performance)**: Groq AI API 호출 후 2초 이내에 사용자에게 피드백 제공.
- **사용성 (Usability)**: 별도의 학습 없이도 수식을 입력하고 수준을 선택할 수 있는 직관적 UI.
- **모듈화 (Modularity)**: 기능 확장 및 유지보수가 용이하도록 백엔드 로직을 모듈화하여 설계.

---

## 6. 서비스 흐름 (User Flow)
1. **접속**: 플랫폼 접속 후 수준(초/중/고/대) 선택.
2. **입력**: 계산하고자 하는 수식이나 궁금한 문제 입력.
3. **처리**: Flask 서버를 통해 Groq AI에 최적화된 프롬프트 전달 및 응답 수신.
4. **출력**: LaTeX로 렌더링된 결과물(결과물, 개념, 풀이, 유사 문제) 확인.

---

## 8. 프로젝트 구조 (Project Structure)
본 프로젝트는 Frontend(Vercel)와 Backend(Flask)로 구성된 모놀리식/마이크로서비스 구조를 따르며, 다음과 같은 디렉토리 체계를 가집니다.

```text
/
├── backend/                # Flask 백엔드 서버
│   ├── app.py              # 메인 애플리케이션 엔드포인트
│   ├── requirements.txt    # 의존성 패키지 (Flask, groq, flask-cors 등)
│   ├── .env                # 환경 변수 (GROQ_API_KEY 등)
│   └── services/           # 비즈니스 로직
│       └── ai_service.py   # Groq API 호출 및 프롬프트 관리
├── frontend/               # Vanilla JS 프론트엔드
│   ├── index.html          # 메인 UI 구조
│   ├── css/
│   │   └── style.css       # 모던 디자인 시스템 및 레이아웃
│   └── js/
│       ├── main.js         # UI 인터랙션 및 API 통신 로직
│       └── renderer.js     # LaTeX 렌더링 (MathJax/KaTeX 설정)
├── docs/                   # 프로젝트 관련 문서
│   ├── PRD.md
│   └── 프로그램 개요서.md
└── .gitignore              # Git 제외 설정
```

---

## 9. 릴리즈 계획 (Release Plan)
본 프로젝트는 총 4단계의 스프린트를 통해 개발 및 배포를 진행합니다.

| 단계 | 주요 내용 | 완료 목표 |
| :--- | :--- | :--- |
| **1단계: 환경 설정 및 API 연동** | 프로젝트 기반 구조 수립 및 Groq AI API 연동 확인 | Sprint 1 |
| **2단계: 프론트엔드 UI 개발** | 모던 디자인 시스템 기반 UI 컴포넌트 및 수식 입력창 구현 | Sprint 2 |
| **3단계: 백엔드 로직 구현** | 수준별 프롬프트 엔지니어링 및 데이터 정제 로직 완성 | Sprint 3 |
| **4단계: 통합 및 배포** | 전체 기능 통합 테스트 및 Vercel/Git 기반 배포 완료 | Sprint 4 |
