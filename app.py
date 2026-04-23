
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="IB EE 워크숍 재연수 자료",
    page_icon="🌷",
    layout="wide"
)

BASE_DIR = Path(__file__).parent
ASSET_DIR = BASE_DIR / "materials"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800&display=swap');

html, body, [class*="css"]  {
    font-family: 'Noto Sans KR', sans-serif;
}

.stApp {
    background: linear-gradient(180deg, #fff8fc 0%, #fff1f7 100%);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 4rem;
    max-width: 1150px;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #fff4fa 0%, #ffeaf4 100%);
    border-right: 1px solid #f6cade;
}

h1 {
    color: #c84f7a;
    font-weight: 800;
    letter-spacing: -0.03em;
    margin-bottom: 0.4rem;
}

h2 {
    color: #d45c87;
    font-weight: 700;
    letter-spacing: -0.02em;
}

h3 {
    color: #de6d97;
    font-weight: 700;
    letter-spacing: -0.02em;
}

p, li, div {
    color: #5f4a57;
    font-size: 1rem;
}

.main-hero {
    background: linear-gradient(135deg, #ffe6f0 0%, #fff7fb 55%, #ffeef6 100%);
    border: 1px solid #f4bfd4;
    border-radius: 26px;
    padding: 2rem 2rem 1.7rem 2rem;
    box-shadow: 0 10px 30px rgba(216, 125, 160, 0.12);
    margin-bottom: 1.3rem;
}

.hero-sub {
    font-size: 1.02rem;
    color: #7c6170;
    line-height: 1.75;
    margin-top: 0.3rem;
}

.highlight-card {
    background: linear-gradient(135deg, #fff0f6 0%, #fff8fb 100%);
    border: 1px solid #f6c6da;
    border-radius: 22px;
    padding: 1.2rem 1.3rem;
    box-shadow: 0 8px 24px rgba(225, 146, 177, 0.08);
    margin-bottom: 1rem;
}

.section-card {
    background: rgba(255,255,255,0.78);
    border: 1px solid #f2d2df;
    border-radius: 22px;
    padding: 1.15rem 1.2rem;
    margin-bottom: 1rem;
    box-shadow: 0 8px 20px rgba(220, 151, 179, 0.07);
}

.flow-card {
    background: linear-gradient(135deg, #fff7fb 0%, #ffeef5 100%);
    border: 1px solid #f4cade;
    border-radius: 20px;
    padding: 1rem 1rem 0.9rem 1rem;
    min-height: 120px;
    box-shadow: 0 6px 16px rgba(224, 151, 179, 0.08);
}

.flow-num {
    display: inline-block;
    background: #ffcee0;
    color: #9c365d;
    border-radius: 999px;
    padding: 0.22rem 0.7rem;
    font-size: 0.82rem;
    font-weight: 700;
    margin-bottom: 0.7rem;
}

.badge {
    display: inline-block;
    padding: 0.25rem 0.65rem;
    border-radius: 999px;
    background: #ffd9e8;
    color: #9f3f66;
    font-size: 0.82rem;
    font-weight: 700;
    margin-right: 0.35rem;
    margin-bottom: 0.4rem;
}

.small-muted {
    color: #8d7280;
    font-size: 0.92rem;
}

.download-box {
    background: rgba(255,255,255,0.8);
    border: 1px solid #f0d0dd;
    border-radius: 18px;
    padding: 1rem;
    margin-bottom: 0.8rem;
}

.menu-button button {
    width: 100%;
    border-radius: 14px;
    border: 1px solid #f1c8d9;
    background: rgba(255,255,255,0.85);
    color: #8d496a;
    font-weight: 700;
    padding: 0.65rem 0.8rem;
    text-align: left;
    margin-bottom: 0.35rem;
}
.menu-button button:hover {
    border: 1px solid #ec9cbc;
    color: #9c365d;
    background: #fff8fb;
}

.stDownloadButton button {
    width: 100%;
    border-radius: 12px;
    background: linear-gradient(90deg, #f58ab2 0%, #ec76a2 100%);
    color: white;
    border: none;
    font-weight: 700;
}

.stDownloadButton button:hover {
    border: none;
    color: white;
    background: linear-gradient(90deg, #eb77a3 0%, #df5f92 100%);
}

div[data-testid="stExpander"] {
    border: 1px solid #f2d2df;
    border-radius: 18px;
    background: rgba(255,255,255,0.72);
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    background: #ffe8f2;
    border-radius: 12px 12px 0 0;
    padding: 0.5rem 1rem;
}

.stInfo, .stSuccess {
    border-radius: 16px;
}

div[data-baseweb="select"] > div {
    background: white !important;
    border-radius: 14px !important;
    border: 1px solid #efcade !important;
}

div[data-baseweb="tag"] {
    background: #ffe3ef !important;
    color: #9c365d !important;
}

.metric-soft {
    background: #fff7fb;
    border: 1px solid #f3cede;
    border-radius: 18px;
    padding: 1rem;
}

.poster-card {
    background: rgba(255,255,255,0.88);
    border: 1px solid #f0d1de;
    border-radius: 20px;
    padding: 0.8rem 0.8rem 1rem 0.8rem;
    box-shadow: 0 8px 20px rgba(220, 151, 179, 0.08);
    margin-bottom: 1rem;
}

.zoom-box {
    background: linear-gradient(135deg, #fff7fb 0%, #ffeef5 100%);
    border: 1px solid #efc4d6;
    border-radius: 24px;
    padding: 1rem 1rem 1.2rem 1rem;
    box-shadow: 0 10px 24px rgba(216, 125, 160, 0.10);
    margin-top: 1rem;
}
</style>
""", unsafe_allow_html=True)

COURSE_FLOW = [
    "개념 이해",
    "기준 재배치",
    "학생 친화적 언어로 변환",
    "포스터·안내 자료 제작",
    "샘플 EE 채점",
    "채점 결과 표준화",
    "초고 피드백·성찰 평가",
]

SESSION_SUMMARY = {
    "1차시": [
        "소논문을 수행하는 학생 및 교사의 자질을 IB 학습자상, ATL, 교수접근법과 연결해 정리",
        "학교의 교육 목표와 EE를 연결해 철학적 기반 점검",
    ],
    "2차시": [
        "My IB 자료 섹션을 탐색하고 학생·지도교사 지원 가능성을 정리",
        "EE 타임라인 초안을 구성하며 주체, 목표, 관리 주체를 구조화",
    ],
    "3차시": [
        "인용 및 출처 표기의 필요성을 독자·작성자·후속 연구 관점에서 재정리",
    ],
    "4차시": [
        "서론·본론·결론 점검 항목을 교과 공통/교과별 언어로 재배열",
        "교과별 자료 유형(1차/2차 자료)과 활용 지침 정리",
    ],
    "5차시": [
        "연구 질문 예시를 평가하고, 예상 결론·학문 영역·개념 쟁점·방법·구성을 검토",
        "교과별로 ‘반드시 알아야 할 것 / 조언이 필요한 것 / 절대 하면 안 되는 것’ 재구성",
    ],
    "6차시": [
        "교과통합 EE Q&A를 통해 경로 선택 기준 이해",
        "대주제 영역과 프레임워크, 두 과목의 통합 가능성을 검토",
    ],
    "7차시": [
        "평가 기준 A~E를 학생이 이해하기 쉬운 점검 항목으로 바꾸는 활동 진행",
    ],
    "8차시": [
        "샘플 EE를 기준별로 채점",
        "채점평 비교를 통해 표준화 경험",
    ],
    "9차시": [
        "초고 피드백 문장을 형식·내용·언어 차원에서 작성",
        "도서관 사서 / EE 코디네이터 역할 재정의",
    ],
    "10차시": [
        "성찰문을 기준에 따라 읽고, 요약이 아닌 ‘연구 과정의 성찰’이 드러나는지 점검",
    ],
}

RUBRIC_REFRAME = {
    "기준 A | 소논문의 프레임워크": {
        "핵심 질문": [
            "연구 질문이 무엇을 묻는지 독자에게 분명한가?",
            "연구 범위와 대상이 지나치게 넓지 않은가?",
            "선택한 연구 방법이 질문에 실제로 답할 수 있는가?",
            "서론–본론–결론 및 목차가 연구의 방향을 뒷받침하는가?",
        ],
        "워크숍에서 재구성한 포인트": [
            "연구 질문은 주제와 관련되어야 하고, 모호한 단어를 피해야 함",
            "연구 방법은 현실성이 있어야 하며, 데이터 수집 가능성과 학교 상황까지 고려해야 함",
            "구조적 관습은 단순히 존재하는 것이 아니라 연구 의사소통을 효과적으로 뒷받침해야 함",
        ],
    },
    "기준 B | 지식과 이해": {
        "핵심 질문": [
            "주제와 관련된 자료를 충분히 읽고 이해했는가?",
            "용어와 개념을 정확하게 사용하고 있는가?",
            "교과의 관점에서 글을 전개하고 있는가?",
        ],
        "워크숍에서 재구성한 포인트": [
            "자료를 많이 가져오는 것보다, 자료를 왜 쓰는지 이해하는 것이 중요함",
            "사례 하나로 전체 현상을 일반화하지 않도록 경계해야 함",
            "교과별 개념과 학술 용어를 활용해야 독자가 연구의 위치를 이해할 수 있음",
        ],
    },
    "기준 C | 분석과 논거": {
        "핵심 질문": [
            "자료를 나열하는 데 그치지 않고 분석하고 있는가?",
            "근거가 주장과 자연스럽게 연결되는가?",
            "사례가 연구 대상을 대표할 만큼 적절한가?",
        ],
        "워크숍에서 재구성한 포인트": [
            "단순 줄거리 요약, 자료 병렬 배치는 분석이 아님",
            "논거를 뒷받침하는 이론적 연결고리를 확인해야 함",
            "포커스 그룹이나 사례가 전체 연구 대상을 대표하는지 점검해야 함",
        ],
    },
    "기준 D | 논의와 평가": {
        "핵심 질문": [
            "결론이 본론에서 전개한 논의를 바탕으로 도출되는가?",
            "연구의 한계와 논의의 의미를 드러내는가?",
            "감상이나 단순 요약을 넘어 평가가 통합되어 있는가?",
        ],
        "워크숍에서 재구성한 포인트": [
            "별도의 평가 섹션을 두기보다 글 전체에 평가가 스며 있어야 함",
            "본론에서 다루지 않은 내용을 결론에서 새롭게 덧붙이면 논점이 흐려짐",
            "연구의 차별점, 한계, 중요성이 함께 제시되어야 함",
        ],
    },
    "기준 E | 성찰": {
        "핵심 질문": [
            "무엇을 했는지가 아니라, 어떻게 생각이 변했는지가 드러나는가?",
            "문제 해결 과정이나 선택의 이유가 구체적으로 보이는가?",
            "향후 학습 전이 가능성을 추상적이지 않게 말하고 있는가?",
        ],
        "워크숍에서 재구성한 포인트": [
            "연구 내용 자체에 대한 감상이 아니라 연구 과정에 대한 판단이 중요함",
            "문제 상황, 수정, 자신감의 변화가 사례와 함께 드러나야 함",
            "‘도움이 될 것 같다’ 수준을 넘어, 어디에 어떻게 적용할지 말해야 함",
        ],
    },
}

TEACHING_GUIDE = {
    "반드시 알아야 할 것": [
        "개인적 관심을 가진 주제를 선택하되, 연구 질문으로 구체화할 수 있어야 함",
        "연구에 필요한 자료가 실제로 존재하는지 초기에 확인해야 함",
        "1차 자료와 2차 자료의 차이를 이해하고, 교과 특성에 맞게 사용해야 함",
        "프레임워크는 연구 질문, 연구 방법, 구조가 연결되어 있어야 함",
        "학문적 진실성: 신뢰할 수 있는 정보원, AI 활용 범위, 인용의 중요성을 함께 이해해야 함",
    ],
    "조언이 필요한 것": [
        "관련 선행 연구를 보며 주제의 초점이 적절한지 조정하기",
        "학교 상황과 실험 가능성, 자료 수집 현실성을 함께 고려하기",
        "더 깊이 있는 사고를 촉진하는 질문어를 사용하도록 돕기",
        "방법론과 과목의 구조적 관습이 왜 연결되는지 설명해 주기",
    ],
    "절대로 하면 안 되는 것": [
        "너무 넓고 설명적인 주제 선택",
        "이중 질문 결합",
        "쉽게 답할 수 있는 질문 구성",
        "모호한 표현(예: 얼마나 중요한가, 어느 정도까지)을 무비판적으로 사용",
        "출처를 밝히지 않은 자료 활용, 신뢰할 수 없는 정보 인용",
    ]
}

SAMPLE_EE = {
    "교과": "한국어B",
    "연구질문": "<내 아이디는 강남 미인>에서 드러나는 미의 기준을 통해 본 한국 외모지상주의 문화의 원인과 그것이 한국 사회에 미치는 영향은 무엇인가?",
    "1차 채점": {
        "기준 A(6)": ("3", [
            "연구 질문에서 ‘그것이’가 무엇을 가리키는지 모호하여 논점이 선명하지 않음",
            "신문 기사, 논문 등을 활용한다고 밝혔으나 구체적 연구 방법은 드러나지 않음",
            "목차의 2.1과 2.2가 유사하여 구성상 구분이 약함",
        ]),
        "기준 B(6)": ("4", [
            "저널, 논문 등 다양한 자료를 통해 원인을 분석하려고 함",
            "외모지상주의를 주로 체중으로 인한 따돌림 사례로 한정해 설명함",
            "특정 사례 두 개만으로 ‘많은 사람들이 겪은 실제 사례’를 대변하려는 오류가 있음",
        ]),
        "기준 C(6)": ("5", [
            "관상학을 외모지상주의의 원인과 연결하며 근거를 제시함",
            "유교 문화와 여성에 대한 극단적 외모지상주의를 연결하며 논거를 전개함",
        ]),
        "기준 D(8)": ("3", [
            "결론이 본론의 논의를 종합하기보다 자신의 의견 제시에 가까움",
            "성형수술의 긍정적 영향 언급은 앞선 논의와 연결이 약함",
        ]),
        "기준 E(4)": ("3", [
            "연구 방법이나 프레임워크에 대한 이해가 높아진 점은 드러남",
            "연구 자체보다 연구한 내용에 대한 성찰이 중심이어서 아쉬움",
        ]),
    },
    "표준화 후 채점": {
        "총점": "19/30",
        "핵심 정리": [
            "자료는 비교적 다양하지만, 독자를 설득할 만큼 용어와 개념 이해가 충분하지 않음",
            "논리 전개는 있으나 효과적인 분석으로 보기는 어려운 지점이 있음",
            "결론에서 연구의 한계, 차별점, 중요성이 충분히 드러나지 않음",
            "감정 표현은 학술적 문체와 어긋남",
        ]
    }
}

DOWNLOAD_FILES = [
    "1.pdf", "2.pdf", "3-1.pdf", "4차시 소논문의 구조2.pdf", "5차시 소논문 경로.jpg",
    "7차시 소논문 평가 기준.pdf", "7차시 IB EE  체크리스트.pdf", "학문적 진실성 정책.pdf",
    "효과적인 인용 및 출처 표기.pdf", "소논문 연구 및 현장 조사를 위한 윤리적 지침.pdf",
    "IB와 인공 지능(AI)도구.pdf", "AI 사용해도 될까요.pdf", "인공지능 활용에 대한 13가지 시나리오.pdf",
    "AI_Malpractice_Scenarios.pdf", "IB 과학 실험에 관한 지침.pdf", "(활동_김지수)소논문 Cat1(410~412).pdf",
]

def file_info(path: Path):
    suffix = path.suffix.lower()
    if suffix in [".jpg", ".jpeg", ".png"]:
        return "이미지"
    if suffix == ".pdf":
        return "PDF"
    return suffix.replace(".", "").upper()

def set_page(name):
    st.session_state["page"] = name

def menu_button(label):
    return st.button(label, use_container_width=True)

def show_downloads():
    st.subheader("참고 자료 다운로드")
    st.caption("연수에 사용한 자료를 한곳에서 내려받을 수 있도록 정리했습니다.")
    zip_path = ASSET_DIR / "ee_reference_bundle.zip"
    if zip_path.exists():
        with open(zip_path, "rb") as f:
            st.download_button(
                "전체 자료 ZIP 다운로드",
                data=f.read(),
                file_name=zip_path.name,
                mime="application/zip",
                use_container_width=True
            )
    st.markdown("### 개별 자료")
    cols = st.columns(2)
    existing = [ASSET_DIR / name for name in DOWNLOAD_FILES if (ASSET_DIR / name).exists()]
    for i, path in enumerate(existing):
        with cols[i % 2]:
            st.markdown(f"<div class='download-box'><b>{path.name}</b><br><span class='small-muted'>{file_info(path)}</span></div>", unsafe_allow_html=True)
            with open(path, "rb") as f:
                st.download_button(
                    f"다운로드 · {path.name}",
                    data=f.read(),
                    file_name=path.name,
                    mime="application/octet-stream",
                    key=f"dl_{path.name}",
                    use_container_width=True
                )

if "page" not in st.session_state:
    st.session_state["page"] = "홈"

with st.sidebar:
    st.title("🌷 IB EE 재연수")
    st.markdown("<div class='menu-button'>", unsafe_allow_html=True)
    if menu_button("홈"): set_page("홈")
    if menu_button("연수의 핵심 구조"): set_page("연수의 핵심 구조")
    if menu_button("차시별 활동"): set_page("차시별 활동")
    if menu_button("기준 재배치 실습"): set_page("기준 재배치 실습")
    if menu_button("샘플 채점과 표준화"): set_page("샘플 채점과 표준화")
    if menu_button("피드백과 성찰"): set_page("피드백과 성찰")
    if menu_button("사서·EE 코디네이터의 역할"): set_page("사서·EE 코디네이터의 역할")
    if menu_button("RRS와 성찰"): set_page("RRS와 성찰")
    if menu_button("참고 자료 다운로드"): set_page("참고 자료 다운로드")
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("**사이트 목적**")
    st.caption("교내 선생님들이 EE 연수의 내용뿐 아니라, 연수 방식 자체를 이해하도록 돕는 재연수용 사이트")

page = st.session_state["page"]

if page == "홈":
    st.markdown("""
    <div class="main-hero">
        <h1>IB EE 워크숍 재연수 자료</h1>
        <p class="hero-sub">
        2026. 4. 10.(금) - 2026. 4. 12.(일)<br>
        IB 공식 워크숍
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="highlight-card">
        <h3>💡 연수의 핵심</h3>
        <p style="font-size:1.05rem; line-height:1.8;">
        EE를 설명하는 것에서 끝나는 연수가 아니라,<br>
        <b>교사가 학생에게 설명할 수 있도록 기준과 과정을 다시 구성하는 연수</b>였습니다.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("연수의 흐름")
    row1 = st.columns(4)
    for i, step in enumerate(COURSE_FLOW[:4], start=1):
        with row1[i-1]:
            st.markdown(f"""
            <div class="flow-card">
                <div class="flow-num">{i}단계</div>
                <div style="font-weight:700; color:#a14b70; font-size:1rem;">{step}</div>
            </div>
            """, unsafe_allow_html=True)

    row2 = st.columns(3)
    for i, step in enumerate(COURSE_FLOW[4:], start=5):
        with row2[i-5]:
            st.markdown(f"""
            <div class="flow-card">
                <div class="flow-num">{i}단계</div>
                <div style="font-weight:700; color:#a14b70; font-size:1rem;">{step}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("### 이 사이트에서 볼 수 있는 것")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""
        <div class="section-card">
        <span class="badge">활동</span><span class="badge">구조</span><span class="badge">재구성</span>
        <ul>
        <li>차시별 모둠 활동 요약</li>
        <li>평가 기준 재배치 사례</li>
        <li>학생 친화적 언어로 바꾼 설명 방식</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="section-card">
        <span class="badge">실습</span><span class="badge">채점</span><span class="badge">자료</span>
        <ul>
        <li>샘플 EE 채점과 표준화 맥락</li>
        <li>피드백과 성찰 평가 방향</li>
        <li>참고 자료 다운로드 메뉴</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

elif page == "연수의 핵심 구조":
    st.title("연수의 핵심 구조")
    st.markdown("""
    <div class="highlight-card">
    모둠 활동을 통해 <b>개념 이해 → 자기 언어화 → 학생용 재설계 → 실제 적용</b>까지 가는 흐름으로 구성되었습니다.
    </div>
    """, unsafe_allow_html=True)
    for idx, step in enumerate(COURSE_FLOW, start=1):
        st.markdown(f"""
        <div class="section-card">
            <span class="badge">{idx}단계</span>
            <b>{step}</b>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 왜 이런 방식이 중요한가?")
    st.markdown("""
    <div class="section-card">
    공식 문서를 그대로 전달하면 학생에게는 추상적으로 느껴질 수 있습니다.<br><br>
    그래서 연수에서는 <b>공식 기준을 다시 배열하고, 학생 친화적인 문장으로 바꿔 보고, 실제 샘플에 적용해 보는 과정</b>을 거쳤습니다.<br><br>
    즉, ‘알기’에서 끝나지 않고 <b>‘가르칠 수 있는 언어’로 바꾸는 것</b>이 핵심이었습니다.
    </div>
    """, unsafe_allow_html=True)

elif page == "차시별 활동":
    st.title("차시별 활동 요약")
    selected = st.pills("차시 선택", list(SESSION_SUMMARY.keys()), default="1차시")
    st.markdown(f"### {selected}")
    st.markdown("<div class='section-card'>", unsafe_allow_html=True)
    for item in SESSION_SUMMARY[selected]:
        st.markdown(f"- {item}")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("### 전체 차시 한눈에 보기")
    for session, items in SESSION_SUMMARY.items():
        with st.expander(session, expanded=False):
            for item in items:
                st.markdown(f"- {item}")

elif page == "기준 재배치 실습":
    st.title("평가 기준 재배치 실습")
    st.markdown("""
    <div class="highlight-card">
    공식 루브릭을 그대로 읽는 데서 멈추지 않고, <b>학생이 실제로 점검할 수 있는 질문형 문장</b>으로 바꾸는 활동을 진행했습니다.
    </div>
    """, unsafe_allow_html=True)

    for title, block in RUBRIC_REFRAME.items():
        st.markdown(f"<div class='section-card'><h3>{title}</h3>", unsafe_allow_html=True)
        st.markdown("**학생이 점검할 수 있도록 바꾼 질문**")
        for item in block["핵심 질문"]:
            st.markdown(f"- {item}")
        st.markdown("**워크숍에서 다시 정리한 포인트**")
        for item in block["워크숍에서 재구성한 포인트"]:
            st.markdown(f"- {item}")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("### 교사 안내용 재정리")
    cols = st.columns(3)
    keys = list(TEACHING_GUIDE.keys())
    for i, key in enumerate(keys):
        with cols[i]:
            st.markdown(f"<div class='section-card'><h3>{key}</h3>", unsafe_allow_html=True)
            for item in TEACHING_GUIDE[key]:
                st.markdown(f"- {item}")
            st.markdown("</div>", unsafe_allow_html=True)

elif page == "샘플 채점과 표준화":
    st.title("샘플 채점과 표준화")
    st.markdown("""
    <div class="highlight-card">
    샘플 EE를 실제로 읽고 기준별로 채점한 뒤, <b>동일한 글을 여러 사람이 어떻게 다르게 읽는지 비교하며 채점 기준을 표준화</b>했습니다.
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="section-card">
    <span class="badge">{SAMPLE_EE['교과']}</span>
    <h3>샘플 연구 질문</h3>
    <p>{SAMPLE_EE['연구질문']}</p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["1차 채점", "표준화 후 정리"])
    with tab1:
        for criterion, content in SAMPLE_EE["1차 채점"].items():
            score, bullets = content
            st.markdown(f"<div class='section-card'><h3>{criterion} · {score}점</h3>", unsafe_allow_html=True)
            for bullet in bullets:
                st.markdown(f"- {bullet}")
            st.markdown("</div>", unsafe_allow_html=True)

    with tab2:
        st.markdown(f"<div class='section-card'><h3>표준화 후 총점: {SAMPLE_EE['표준화 후 채점']['총점']}</h3>", unsafe_allow_html=True)
        for bullet in SAMPLE_EE["표준화 후 채점"]["핵심 정리"]:
            st.markdown(f"- {bullet}")
        st.markdown("</div>", unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            st.markdown("""
            <div class="section-card">
            <h3>표준화에서 드러난 공통 쟁점</h3>
            <ul>
            <li>연구 질문의 모호성</li>
            <li>사례 일반화의 위험</li>
            <li>분석과 설명의 경계</li>
            <li>결론과 본론의 연결 부족</li>
            </ul>
            </div>
            """, unsafe_allow_html=True)
        with c2:
            st.markdown("""
            <div class="section-card">
            <h3>교사 연수에 주는 시사점</h3>
            <ul>
            <li>학생에게 ‘왜 이 표현이 모호한지’를 설명할 언어가 필요함</li>
            <li>기준별 점수보다 근거 문장 쓰기 훈련이 중요함</li>
            <li>표준화는 채점 일관성과 피드백 질을 함께 높임</li>
            </ul>
            </div>
            """, unsafe_allow_html=True)

elif page == "피드백과 성찰":
    st.title("피드백과 성찰")
    tab1, tab2 = st.tabs(["초고 피드백", "성찰문 평가"])
    with tab1:
        st.markdown("""
        <div class="section-card">
        <h3>초고 피드백의 방향</h3>
        <ul>
        <li><b>형식과 구성</b>: 목차와 본문의 대응, 질문의 명확성, 구조의 일관성</li>
        <li><b>논리와 내용 전개</b>: 사례가 연구 대상을 대표하는지, 결론이 본론과 연결되는지</li>
        <li><b>언어와 문체</b>: 감정적 표현, 의미가 불명확한 문장, 학술적 어조 점검</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    with tab2:
        st.markdown("""
        <div class="section-card">
        <h3>성찰문 평가의 방향</h3>
        <ul>
        <li>연구한 ‘내용’이 아니라 <b>연구 과정에서의 사고 변화</b>가 드러나는가</li>
        <li>어려움, 수정, 문제 해결의 과정이 구체적으로 보이는가</li>
        <li>배운 점이 다른 맥락으로 어떻게 전이될 수 있는지 설명하는가</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        st.success("좋은 성찰은 ‘무엇을 했다’보다 ‘왜 바꾸었고 어떻게 성장했는가’를 보여줍니다.")

elif page == "사서·EE 코디네이터의 역할":
    st.title("사서 · EE 코디네이터의 역할")
    st.markdown("""
    <div class="highlight-card">
    도서관 사서와 EE 코디네이터는 단순 지원 인력이 아니라, <b>학교 안에서 연구가 가능하도록 만드는 연구 허브</b>의 역할을 수행합니다.
    </div>
    """, unsafe_allow_html=True)
    roles = {
        "연구 질문 개발 지원": [
            "주제 구체화와 방향 설정", "질문 범위 조정", "탐구 가능성 점검",
        ],
        "정보활용교육": [
            "키워드 설정과 검색 전략 지도", "DBpia, RISS, 국회도서관 등 학술 DB 활용 안내", "정보의 신뢰도·전문성·편향성 평가",
        ],
        "학문적 진실성 교육": [
            "인용 및 참고문헌 작성 지도", "무의식적 표절 예방", "AI 활용, 저작권, 출처 표기 의미 안내",
        ],
        "과정 관리": [
            "일정 관리와 진행 상황 점검", "교사 연수 자료 안내", "학생과 지도교사를 연결하는 조정 역할",
        ],
    }
    for title, items in roles.items():
        with st.expander(title, expanded=True):
            for item in items:
                st.markdown(f"- {item}")

elif page == "참고 자료 다운로드":
    st.title("참고 자료 다운로드")
    show_downloads()


elif page == "RRS와 성찰":
    st.title("RRS와 성찰 (Reflection)")
    st.markdown("""
    <div class="highlight-card">
    EE에서는 총 3번의 성찰 세션을 거치며, 최종적으로 성찰문을 제출합니다.<br>
    이때 핵심은 <b>과정 속에서의 사고 변화와 의사결정</b>을 기록하는 것입니다.<br><br>
    따라서 RRS(Research Reflection Space)는 선택이 아니라 <b>필수적인 기록 도구</b>입니다.
    </div>
    """, unsafe_allow_html=True)

    st.subheader("왜 RRS가 중요한가")
    st.markdown("""
    <div class="section-card">
    <ul>
    <li>연구 질문 설정부터 변화 과정까지 추적 가능</li>
    <li>성찰문 작성 시 구체적 근거 확보</li>
    <li>학생의 탐구 과정 ‘진정성’ 확보</li>
    <li>지도교사와의 피드백 질 향상</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("운영 제안")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="section-card">
        <h3>플랫폼 1. 네이버 블로그</h3>
        <ul>
        <li>개별 기록 축적 용이</li>
        <li>이미지, 링크, 자료 정리 편리</li>
        <li>시간 흐름 기반 성찰 기록 가능</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="section-card">
        <h3>플랫폼 2. 리로스쿨</h3>
        <ul>
        <li>학교 시스템 내 관리 가능</li>
        <li>과제형 RRS 제출 및 피드백 용이</li>
        <li>교사-학생 상호작용 강화</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

    st.subheader("워크숍에서 제작한 포스터")
    st.caption("이미지 자체를 바로 누르는 기능은 기본 Streamlit에서는 제한이 있어, 포스터 카드 아래에 ‘크게 보기’ 버튼을 두는 방식으로 구성했습니다.")
    img_paths = sorted([p for p in (ASSET_DIR).glob("rrs*.avif")])

    if "selected_poster" not in st.session_state:
        st.session_state["selected_poster"] = None

    cols = st.columns(3)
    for i, img in enumerate(img_paths):
        with cols[i % 3]:
            st.markdown("<div class='poster-card'>", unsafe_allow_html=True)
            st.image(str(img), use_container_width=True)
            if st.button(f"포스터 {i+1} 크게 보기", key=f"poster_zoom_{i}", use_container_width=True):
                st.session_state["selected_poster"] = str(img)
            st.markdown("</div>", unsafe_allow_html=True)

    if st.session_state.get("selected_poster"):
        st.markdown("<div class='zoom-box'>", unsafe_allow_html=True)
        top1, top2 = st.columns([6, 1])
        with top1:
            st.markdown("### 포스터 크게 보기")
        with top2:
            if st.button("닫기", key="close_poster", use_container_width=True):
                st.session_state["selected_poster"] = None
                st.rerun()
        if st.session_state.get("selected_poster"):
            st.image(st.session_state["selected_poster"], use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
