import random
import streamlit as st

st.set_page_config(page_title="벤치부터 발롱까지 (현실판)", page_icon="⚽", layout="centered")

# --- 프리미엄 다크 & 골드 축구 게임 테마 CSS ---
st.markdown("""
<style>
.stApp {
    background: linear-gradient(160deg, #090e1a 0%, #0f172a 55%, #111827 100%);
    color: #f8fafc;
}
h1 {
    background: linear-gradient(90deg, #fde047, #f59e0b, #fbbf24);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 900 !important;
    letter-spacing: -0.5px;
    text-align: center;
    padding-bottom: 6px;
}
h2, h3 {
    color: #f1f5f9 !important;
    font-weight: 700 !important;
}
[data-testid="stMetric"] {
    background: rgba(30, 41, 59, 0.78);
    border: 1px solid rgba(250, 204, 21, 0.30);
    border-radius: 14px;
    padding: 12px 14px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.35);
    text-align: center;
}
[data-testid="stMetricLabel"] {
    color: #94a3b8 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    justify-content: center;
}
[data-testid="stMetricValue"] {
    color: #fef08a !important;
    font-size: 23px !important;
    font-weight: 800 !important;
}
.stButton > button {
    background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
    color: #f8fafc !important;
    border: 1px solid #38bdf8;
    border-radius: 12px;
    padding: 12px 16px;
    font-weight: 700;
    font-size: 15px;
    transition: all 0.2s ease;
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.3);
}
.stButton > button:hover {
    background: linear-gradient(135deg, #0284c7 0%, #1d4ed8 100%);
    border-color: #fde047;
    color: #ffffff !important;
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(56, 189, 248, 0.35);
}
.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #10b981, #eab308);
    border-radius: 10px;
}
[data-testid="stAlert"] {
    border-radius: 14px;
    border: 1px solid rgba(148, 163, 184, 0.25);
    background-color: rgba(30, 41, 59, 0.85);
}
hr {
    border-color: rgba(250, 204, 21, 0.20) !important;
}
</style>
""", unsafe_allow_html=True)

# 절대 깨지지 않는 인라인 SVG 트로피 그래픽
TROPHY_SVGS = {
    "리그 우승": '<svg viewBox="0 0 120 120" width="76" height="76" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="silver" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#f8fafc"/><stop offset="50%" stop-color="#94a3b8"/><stop offset="100%" stop-color="#475569"/></linearGradient></defs><circle cx="60" cy="60" r="54" fill="#1e293b" stroke="#64748b" stroke-width="2"/><path d="M35 28 H85 V48 C85 65 73 75 60 75 C47 75 35 65 35 48 Z" fill="url(#silver)"/><path d="M35 34 C22 34 22 52 35 52" fill="none" stroke="url(#silver)" stroke-width="5"/><path d="M85 34 C98 34 98 52 85 52" fill="none" stroke="url(#silver)" stroke-width="5"/><rect x="53" y="75" width="14" height="14" fill="url(#silver)"/><rect x="40" y="89" width="40" height="9" rx="2" fill="#334155"/></svg>',
    "챔피언스리그": '<svg viewBox="0 0 120 120" width="76" height="76" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="uclSilver" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#ffffff"/><stop offset="45%" stop-color="#cbd5e1"/><stop offset="100%" stop-color="#64748b"/></linearGradient></defs><circle cx="60" cy="60" r="54" fill="#0f172a" stroke="#3b82f6" stroke-width="2.5"/><path d="M40 24 H80 V52 C80 68 71 76 60 76 C49 76 40 68 40 52 Z" fill="url(#uclSilver)"/><path d="M40 28 C18 22 14 58 41 56" fill="none" stroke="url(#uclSilver)" stroke-width="6.5" stroke-linecap="round"/><path d="M80 28 C102 22 106 58 79 56" fill="none" stroke="url(#uclSilver)" stroke-width="6.5" stroke-linecap="round"/><rect x="54" y="76" width="12" height="13" fill="url(#uclSilver)"/><rect x="38" y="89" width="44" height="10" rx="2" fill="#1e3a8a"/></svg>',
    "월드컵 우승": '<svg viewBox="0 0 120 120" width="76" height="76" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#fef08a"/><stop offset="50%" stop-color="#eab308"/><stop offset="100%" stop-color="#a16207"/></linearGradient></defs><circle cx="60" cy="60" r="54" fill="#1c1917" stroke="#eab308" stroke-width="2.5"/><circle cx="60" cy="36" r="15" fill="url(#gold)"/><path d="M48 48 C48 64 52 74 52 84 H68 C68 74 72 64 72 48 Z" fill="url(#gold)"/><rect x="44" y="84" width="32" height="6" fill="#15803d"/><rect x="42" y="90" width="36" height="8" rx="2" fill="url(#gold)"/></svg>',
    "발롱도르": '<svg viewBox="0 0 120 120" width="76" height="76" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="ballonGold" cx="35%" cy="35%" r="65%"><stop offset="0%" stop-color="#fef9c3"/><stop offset="50%" stop-color="#facc15"/><stop offset="100%" stop-color="#854d0e"/></radialGradient></defs><circle cx="60" cy="60" r="54" fill="#111827" stroke="#f59e0b" stroke-width="2.5"/><circle cx="60" cy="48" r="24" fill="url(#ballonGold)"/><path d="M45 48 L55 41 L66 41 L75 48 L66 56 L55 56 Z" fill="none" stroke="#92400e" stroke-width="1.5"/><path d="M38 76 Q60 66 82 76 L76 94 H44 Z" fill="#44403c" stroke="#f59e0b" stroke-width="1.5"/></svg>',
}

def render_trophy_card(trophy_type, label):
    svg = TROPHY_SVGS.get(trophy_type, TROPHY_SVGS["리그 우승"])
    html = (
        f'<div style="text-align:center; padding:10px 6px; background:linear-gradient(145deg,#1e293b,#0f172a); '
        f'border:1px solid rgba(250,204,21,0.35); border-radius:14px; margin-bottom:8px; box-shadow:0 4px 12px rgba(0,0,0,0.35);">'
        f'{svg}'
        f'<div style="font-size:12px; font-weight:700; color:#f8fafc; margin-top:4px;">{label}</div>'
        f'</div>'
    )
    st.markdown(html, unsafe_allow_html=True)

def render_season_summary_card(summary):
    """방금 완료한 시즌의 결과를 메인 화면에 한눈에 보여주는 카드"""
    trophies_text = ", ".join(summary["trophies"]) if summary["trophies"] else "없음"
    choice_html = (
        f'<div style="font-size:13px; color:#cbd5e1; margin-top:6px;">🧭 <b>선택:</b> {summary["choice"]}</div>'
        if summary.get("choice") else ""
    )
    extra_lines = "".join(
        f'<div style="font-size:13px; color:#e2e8f0; margin-top:3px;">• {line}</div>'
        for line in summary.get("notes", [])
    )
    html = (
        f'<div style="background:linear-gradient(135deg, rgba(16,185,129,0.16), rgba(30,41,59,0.92)); '
        f'border:1px solid rgba(52,211,153,0.55); border-radius:14px; padding:14px 16px; margin:10px 0 14px 0;">'
        f'<div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:6px;">'
        f'<span style="font-size:15px; font-weight:800; color:#6ee7b7;">📊 {summary["title"]}</span>'
        f'<span style="font-size:12px; font-weight:700; color:#fef08a;">발롱도르: {summary["ballon"]}</span>'
        f'</div>'
        f'<div style="display:flex; flex-wrap:wrap; gap:14px; margin-top:8px; font-size:14px; color:#f8fafc;">'
        f'<span>⚽ <b>{summary["goals"]}골 {summary["assists"]}도움</b></span>'
        f'<span>💰 연봉 <b>{format_krw(summary["salary"])}</b></span>'
        f'<span>🏆 획득 트로피: <b style="color:#fde047;">{trophies_text}</b></span>'
        f'</div>'
        f'{choice_html}'
        f'{extra_lines}'
        f'</div>'
    )
    st.markdown(html, unsafe_allow_html=True)

def format_krw(man_won):
    if man_won >= 10000:
        uk = man_won / 10000
        return f"{uk:,.1f}억 원" if uk < 100 else f"{int(uk):,}억 원"
    return f"{int(man_won):,}만 원"

POSITIONS = {
    "ST (스트라이커)": {"shooting": 62, "passing": 50, "dribbling": 56, "physical": 58, "goal_w": 1.35, "ast_w": 0.65},
    "LW/RW (윙어)": {"shooting": 56, "passing": 55, "dribbling": 63, "physical": 54, "goal_w": 1.0, "ast_w": 1.15},
    "CM (미드필더)": {"shooting": 52, "passing": 63, "dribbling": 57, "physical": 55, "goal_w": 0.65, "ast_w": 1.35},
    "CB (수비수)": {"shooting": 42, "passing": 54, "dribbling": 48, "physical": 65, "goal_w": 0.25, "ast_w": 0.35},
}

START_LEAGUES = {
    "대한민국 (K리그2)": ["[K리그2] 서울 이랜드", "[K리그2] 수원 삼성", "[K리그2] 부산 아이파크"],
    "잉글랜드 (EFL 챔피언십)": ["[챔피언십] 리즈 유나이티드", "[챔피언십] 선덜랜드", "[챔피언십] 미들즈브러"],
    "스페인 (세군다 디비시온)": ["[세군다] 바르셀로나 아틀레틱", "[세군다] 레알 카스티야", "[세군다] 사라고사"],
    "독일 (분데스리가 2)": ["[2.분데스리가] 함부르크 SV", "[2.분데스리가] 샬케 04", "[2.분데스리가] 뉘른베르크"],
    "일본 (J2리그)": ["[J2리그] 요코하마 FC", "[J2리그] 시미즈 S-펄스", "[J2리그] 몬테디오 야마가타"],
}

NATIONALITIES = {
    "🇰🇷 대한민국": 0.65,
    "🏴󠁧󠁢󠁥󠁮󠁧󠁿 잉글랜드": 0.82,
    "🇫🇷 프랑스": 0.88,
    "🇧🇷 브라질": 0.88,
    "🇦🇷 아르헨티나": 0.86,
    "🇯🇵 일본": 0.68,
}

TACTICS = {
    "티키타카 (점유율 축구)": ("짧은 패스로 점유율을 높이는 팀입니다. 과감한 역습/돌파가 효과적입니다.", {"attack": 0.10, "pass": -0.06, "defend": 0.04}),
    "게겐프레싱 (강한 전방 압박)": ("강한 압박으로 공을 뺏으려 합니다. 침착한 패스로 압박을 벗어나는 것이 유리합니다.", {"attack": -0.05, "pass": 0.11, "defend": 0.02}),
    "선수비 후역습 (두 줄 수비)": ("수비를 촘촘히 세운 팀입니다. 패스로 빈틈을 만들거나 정면 돌파를 노려야 합니다.", {"attack": 0.02, "pass": 0.09, "defend": -0.08}),
    "측면 폭격 (빠른 윙어 활용)": ("측면 스피드가 위협적인 팀입니다. 수비 가담으로 뒷공간을 지키는 것이 안전합니다.", {"attack": -0.04, "pass": 0.03, "defend": 0.10}),
    "강력한 피지컬 (중원 싸움)": ("몸싸움이 거친 팀입니다. 무리한 돌파보다 빠른 패스 플레이가 훨씬 유리합니다.", {"attack": -0.07, "pass": 0.10, "defend": 0.04}),
}

WC_OPPONENTS = {
    "스페인": "티키타카 (점유율 축구)",
    "독일": "게겐프레싱 (강한 전방 압박)",
    "프랑스": "측면 폭격 (빠른 윙어 활용)",
    "브라질": "측면 폭격 (빠른 윙어 활용)",
    "아르헨티나": "선수비 후역습 (두 줄 수비)",
    "포르투갈": "티키타카 (점유율 축구)",
    "잉글랜드": "강력한 피지컬 (중원 싸움)",
    "네덜란드": "게겐프레싱 (강한 전방 압박)",
    "크로아티아": "강력한 피지컬 (중원 싸움)",
    "모로코": "선수비 후역습 (두 줄 수비)",
}

UCL_OPPONENTS = {
    "레알 마드리드": "측면 폭격 (빠른 윙어 활용)",
    "맨체스터 시티": "티키타카 (점유율 축구)",
    "FC 바르셀로나": "티키타카 (점유율 축구)",
    "바이에른 뮌헨": "게겐프레싱 (강한 전방 압박)",
    "PSG": "측면 폭격 (빠른 윙어 활용)",
    "리버풀": "게겐프레싱 (강한 전방 압박)",
    "아스널": "선수비 후역습 (두 줄 수비)",
    "인터 밀란": "선수비 후역습 (두 줄 수비)",
    "AC 밀란": "강력한 피지컬 (중원 싸움)",
    "아틀레티코 마드리드": "선수비 후역습 (두 줄 수비)",
    "도르트문트": "게겐프레싱 (강한 전방 압박)",
}

WC_ROUNDS = ["조별리그 최종전", "16강", "8강", "4강", "결승전"]
UCL_ROUNDS = ["16강", "8강", "4강", "결승전"]

CLUBS = [
    ("[K리그1] 울산 HD", 15, 0.30, (5, 15), False, 15, 58),
    ("[K리그1] 전북 현대", 15, 0.25, (5, 15), False, 15, 58),
    ("[K리그1] FC 서울", 15, 0.20, (4, 14), False, 14, 57),
    ("[J1리그] 비셀 고베", 18, 0.25, (6, 18), False, 16, 59),
    ("[J1리그] 요코하마 F. 마리노스", 18, 0.22, (6, 16), False, 16, 59),
    ("[MLS] LAFC", 22, 0.22, (12, 30), False, 18, 62),
    ("[스코틀랜드] 셀틱", 25, 0.45, (10, 22), True, 24, 63),
    ("[벨기에] 클뤼프 브뤼허", 28, 0.32, (12, 24), True, 26, 64),
    ("[튀르키예] 갈라타사라이", 30, 0.35, (18, 38), True, 28, 65),
    ("[에레디비시] 아약스", 35, 0.28, (15, 35), True, 30, 66),
    ("[에레디비시] PSV 에인트호번", 35, 0.30, (14, 32), True, 30, 66),
    ("[프리메이라] SL 벤피카", 38, 0.30, (18, 42), True, 32, 67),
    ("[프리메이라] FC 포르투", 38, 0.28, (18, 40), True, 32, 67),
    ("[프리메이라] 스포르팅 CP", 38, 0.28, (16, 38), True, 32, 67),
    ("[분데스리가] 프랑크푸르트", 45, 0.12, (25, 55), False, 38, 70),
    ("[분데스리가] RB 라이프치히", 50, 0.18, (35, 75), True, 42, 72),
    ("[세리에A] AS 로마", 48, 0.14, (30, 65), False, 40, 71),
    ("[세리에A] 나폴리", 52, 0.22, (35, 75), True, 44, 73),
    ("[리그1] AS 모나코", 48, 0.16, (30, 65), True, 40, 71),
    ("[라리가] 레알 소시에다드", 48, 0.12, (28, 60), False, 40, 71),
    ("[라리가] 세비야", 46, 0.10, (25, 55), False, 38, 70),
    ("[EPL] 브라이턴", 48, 0.10, (35, 70), False, 42, 72),
    ("[EPL] 아스톤 빌라", 52, 0.14, (45, 90), True, 45, 73),
    ("[EPL] 뉴캐슬 유나이티드", 54, 0.14, (50, 100), True, 46, 74),
    ("[분데스리가] 보루시아 도르트문트", 58, 0.22, (45, 95), True, 48, 76),
    ("[분데스리가] 바이엘 레버쿠젠", 58, 0.24, (45, 95), True, 48, 76),
    ("[세리에A] AC 밀란", 62, 0.22, (50, 110), True, 50, 77),
    ("[세리에A] 유벤투스", 64, 0.25, (60, 120), True, 52, 78),
    ("[EPL] 토트넘 홋스퍼", 65, 0.16, (70, 150), True, 52, 78),
    ("[EPL] 첼시", 66, 0.18, (80, 170), True, 52, 78),
    ("[라리가] 아틀레티코 마드리드", 70, 0.20, (80, 180), True, 55, 79),
    ("[리그1] PSG", 76, 0.65, (150, 320), True, 58, 82),
    ("[세리에A] 인터 밀란", 78, 0.35, (100, 210), True, 58, 82),
    ("[분데스리가] 바이에른 뮌헨", 80, 0.45, (130, 260), True, 62, 83),
    ("[EPL] 리버풀", 82, 0.32, (140, 280), True, 62, 83),
    ("[EPL] 아스널", 82, 0.30, (140, 280), True, 60, 83),
    ("[EPL] 맨체스터 시티", 86, 0.45, (200, 380), True, 66, 85),
    ("[라리가] FC 바르셀로나", 86, 0.42, (180, 350), True, 66, 85),
    ("[라리가] 레알 마드리드", 86, 0.45, (220, 420), True, 68, 85),
]

WORLD_CUP_AGES = {18, 22, 26, 30, 34}

LIFE_CHOICES = {
    17: {
        "title": "고등학교 졸업 전, 첫 갈림길",
        "desc": "프로 구단 1군 콜업 제의와 대학 진학 제의가 동시에 왔습니다.",
        "options": [
            ("🔥 1군 직행 (하이리스크)", "reputation+8, stamina-15, shooting+2, passing+2", "벤치에서 시작하지만 1군 경험을 쌓으며 빠르게 주목받았습니다."),
            ("🎓 대학 진학 후 드래프트", "shooting+5, passing+5, physical+4, reputation-2", "기초를 탄탄히 다져 기술이 크게 성장했습니다."),
            ("✈️ 해외 유스 트라이아웃", "dribbling+6, money-5000, reputation+5", "낯선 환경에서 드리블 감각을 키우며 스카우터의 눈에 띄었습니다."),
        ],
    },
    19: {
        "title": "U-20 월드컵 차출 vs 소속팀 주전 경쟁",
        "desc": "대표팀 차출 명단에 들었지만, 소속팀 감독은 남아달라고 설득합니다.",
        "options": [
            ("🌍 대표팀 차출 강행", "fans+15000, reputation+10, stamina-20", "세계 무대에서 활약하며 전국구 유망주로 떠올랐습니다!"),
            ("🏟️ 소속팀 잔류 선택", "shooting+4, physical+3, money+30000", "감독의 신임을 얻어 주전 자리를 굳혔습니다."),
        ],
    },
    21: {
        "title": "국제대회 메달과 커리어의 기로",
        "desc": "유럽 진출을 앞두고 메이저 연령별 대회에서 금메달에 도전할 수 있는 기회입니다.",
        "options": [
            ("🏅 국제대회 올인", "stamina-25, physical+2, reputation+12", "혹독한 일정을 버텨내며 커리어의 큰 걸림돌을 해결했습니다!"),
            ("💼 에이전시 계약 집중", "money+80000, passing+4, dribbling+3", "당장의 커리어와 계약 조건을 극대화하는 데 집중했습니다."),
        ],
    },
    24: {
        "title": "전성기의 문턱, 플레이 스타일과 재계약 방향",
        "desc": "선수가 팀의 중심으로 떠오르고 있습니다. 어떤 방향으로 전성기를 준비할까요?",
        "options": [
            ("⚡ 득점력 극대화 (에이스 모드)", "shooting+5, dribbling+3, reputation+8, stamina-10", "공격적인 마무리 능력을 끌어올리며 팀의 확실한 에이스가 되었습니다!"),
            ("💰 현 소속팀 충성 재계약 & 연봉 인상", "reputation+10, money+150000, salary_up:1.3", "구단과의 신뢰를 다지며 연봉 30% 인상과 보너스를 확보했습니다!"),
            ("🧠 전술 이해도 & 체력 관리 집중", "passing+5, physical+3, stamina+15", "부상 위험을 줄이고 팀을 조율하는 완성형 선수로 성장했습니다."),
        ],
    },
    27: {
        "title": "커리어 하이 & 주장 완장 제안",
        "desc": "팀의 핵심 에이스로 자리 잡았습니다. 감독이 주장직을 제안합니다.",
        "options": [
            ("©️ 주장 완장 수락", "reputation+15, passing+4, stamina-15", "팀을 이끌며 진정한 월드클래스 리더로 평가받습니다."),
            ("⚡ 개인 기록 집중", "shooting+6, dribbling+4, fans+25000", "팀 성적보다 개인 공격포인트에 집중해 최고의 시즌을 노립니다."),
        ],
    },
    30: {
        "title": "에이징 커브의 시작",
        "desc": "예전만큼 스프린트가 빠르지 않습니다. 플레이 스타일을 바꿀 때입니다.",
        "options": [
            ("🧠 플레이메이커 전향", "passing+8, physical-4, reputation+6", "시야와 패스 능력으로 팀의 두뇌 역할을 맡기 시작했습니다."),
            ("💪 혹독한 피지컬 유지", "physical+4, stamina-25, shooting+2", "체력 소모가 크지만 여전히 위협적인 돌파력을 유지합니다."),
        ],
    },
    33: {
        "title": "은퇴 전 마지막 불꽃",
        "desc": "신체 나이가 한계에 가까워졌습니다. 마지막 시즌을 어떻게 보낼까요?",
        "options": [
            ("🏟️ 현 소속팀에서 마지막 불꽃", "fans+35000, reputation+10, stamina+10", "현재 팀 팬들의 뜨거운 응원 속에 유종의 미를 거둘 준비를 합니다."),
            ("🔥 친정팀 복귀(연봉 10억 / 낭만)", "fans+45000, reputation+12, club:HOME, salary:100000", "첫 프로 데뷔팀으로 돌아와 아름다운 마무리를 준비합니다."),
        ],
    },
}

INJURY_CHOICE = {
    "title": "🚨 컨디션 저하로 인한 부상 발생!",
    "desc": "체력이 떨어진 상태에서 무리하다가 휴식이 필요한 부상이 생겼습니다. 어떻게 대처할까요?",
    "options": [
        ("🏥 1시즌 재활 치료 (재활비 2억 / 1시즌 결장)", "stamina+55, money-20000", "1시즌을 재활에 전념하여 건강한 컨디션으로 복귀합니다."),
        ("⚡ 무리해서 출전 강행 (능력치 하락 & 저조한 기록)", "physical-4, dribbling-3, stamina-10, reputation+4", "출전을 강행했지만 컨디션 난조로 능력치가 하락했습니다."),
    ],
}

def calc_market_value():
    ovr = overall()
    age = st.session_state.age
    age_mult = 1.3 if age <= 24 else (1.1 if age <= 28 else (0.7 if age <= 31 else 0.35))
    base_uk = max(2.0, ((ovr - 50) ** 2.15) * 0.45 + st.session_state.reputation * 2.5)
    return int(base_uk * age_mult * 10000)

def award_trophy(trophy_type, age):
    label = f"{trophy_type}({age}세)"
    st.session_state.trophies.append({"type": trophy_type, "label": label, "age": age})
    st.session_state.recent_trophies.append({"type": trophy_type, "label": label})
    if st.session_state.last_season_summary:
        st.session_state.last_season_summary["trophies"].append(label)

def is_ucl_club(club_name):
    return any(c[0] == club_name and c[4] for c in CLUBS)

def get_club_tier(club_name):
    return next((c[5] for c in CLUBS if c[0] == club_name), 10)

def calc_match_win_prob(choice_type, opp_tactic, base_power, round_idx):
    tactic_bonus = TACTICS[opp_tactic][1][choice_type]
    if choice_type == "attack":
        stat = (st.session_state.shooting + st.session_state.dribbling) / 2
        prob = base_power * 0.40 + (stat / 100) * 0.42 + tactic_bonus
    elif choice_type == "pass":
        stat = st.session_state.passing
        prob = base_power * 0.42 + (stat / 100) * 0.40 + tactic_bonus
    else:
        stat = st.session_state.physical
        prob = base_power * 0.40 + (stat / 100) * 0.38 + tactic_bonus
    prob -= round_idx * 0.055
    return max(0.10, min(0.90, prob))

def start_career(name, number, nationality, position, foot, start_country):
    p = POSITIONS[position]
    start_club = random.choice(START_LEAGUES[start_country])
    st.session_state.created = True
    st.session_state.name = name.strip() if name.strip() else "루키"
    st.session_state.number = number
    st.session_state.nationality = nationality
    st.session_state.position = position
    st.session_state.foot = foot
    st.session_state.start_country = start_country
    st.session_state.home_club = start_club
    st.session_state.age = 17
    st.session_state.season = 1
    st.session_state.club = start_club
    st.session_state.salary = random.randint(8000, 15000)

    foot_bonus = 2 if foot == "양발" else 0
    st.session_state.shooting = p["shooting"] + foot_bonus
    st.session_state.passing = p["passing"] + foot_bonus
    st.session_state.dribbling = p["dribbling"]
    st.session_state.physical = p["physical"]
    st.session_state.stamina = 100
    st.session_state.reputation = 10
    st.session_state.fans = 1000
    st.session_state.money = st.session_state.salary
    st.session_state.total_goals = 0
    st.session_state.total_assists = 0
    st.session_state.trophies = []
    st.session_state.recent_trophies = []
    st.session_state.last_ballon_rank = None
    st.session_state.best_ballon_rank = 999
    st.session_state.season_bonus_pts = 0
    st.session_state.season_won_ucl = False
    st.session_state.season_won_wc = False
    st.session_state.season_won_league = False
    st.session_state.last_choice_text = ""
    st.session_state.last_season_summary = None
    st.session_state.pending_choice = LIFE_CHOICES.get(17)
    st.session_state.transfer_window = False
    st.session_state.transfer_offers = []
    st.session_state.wc_active = False
    st.session_state.wc_round_idx = 0
    st.session_state.wc_opponent = ""
    st.session_state.wc_tactic = ""
    st.session_state.ucl_active = False
    st.session_state.ucl_round_idx = 0
    st.session_state.ucl_opponent = ""
    st.session_state.ucl_tactic = ""
    st.session_state.log = [
        f"📝 {st.session_state.nationality} {st.session_state.name}(No.{number}, {position}, {foot}) 선수가 **{start_club}**과 연봉 **{format_krw(st.session_state.salary)}**에 프로 계약을 맺었습니다!"
    ]
    st.session_state.game_over = False

def overall():
    return int((st.session_state.shooting + st.session_state.passing + st.session_state.dribbling + st.session_state.physical) / 4)

def age_stage(age):
    if age <= 22:
        return "🌱 유망주 (성장기)"
    elif age <= 28:
        return "🔥 전성기 (피크)"
    else:
        return "🧠 베테랑 (관리기)"

def apply_effect(effect_str):
    for part in effect_str.split(","):
        part = part.strip()
        if part.startswith("club:"):
            target = part.split(":", 1)[1]
            st.session_state.club = st.session_state.home_club if target == "HOME" else target
            continue
        if part.startswith("salary:"):
            st.session_state.salary = int(part.split(":", 1)[1])
            continue
        if part.startswith("salary_up:"):
            mult = float(part.split(":", 1)[1])
            st.session_state.salary = int(st.session_state.salary * mult)
            continue
        for op in ("+", "-"):
            if op in part:
                stat, val = part.split(op)
                val = int(val) if op == "+" else -int(val)
                if stat == "stamina":
                    st.session_state.stamina = max(10, min(100, st.session_state.stamina + val))
                elif stat in ("shooting", "passing", "dribbling", "physical"):
                    st.session_state[stat] = max(30, min(99, st.session_state[stat] + val))
                else:
                    st.session_state[stat] = max(0, st.session_state[stat] + val)
                break

def play_season_match(action_type):
    st.session_state.recent_trophies = []
    st.session_state.season_won_ucl = False
    st.session_state.season_won_wc = False
    st.session_state.season_won_league = False

    age = st.session_state.age
    ovr = overall()
    p = POSITIONS[st.session_state.position]
    age_factor = 0.65 if age <= 19 else (1.0 if age <= 28 else 0.8)
    action_factor = 0.7 if action_type == "rest" else (0.45 if action_type == "injured_force" else 1.05)

    goals = max(0, int(random.gauss(ovr / 5.5, 3.2) * age_factor * p["goal_w"] * action_factor))
    assists = max(0, int(random.gauss(ovr / 7.5, 2.2) * age_factor * p["ast_w"] * action_factor))

    st.session_state.total_goals += goals
    st.session_state.total_assists += assists
    st.session_state.reputation += max(1, (goals + assists) // 3)
    st.session_state.fans += (goals + assists) * random.randint(800, 3000)
    st.session_state.season_bonus_pts += (goals + assists) * 0.6
    st.session_state.money += st.session_state.salary

    action_label = "체력 관리/휴식" if action_type == "rest" else ("부상 강행 출전" if action_type == "injured_force" else "집중 훈련")
    choice_str = st.session_state.last_choice_text
    if choice_str:
        choice_summary = f"{choice_str} / 시즌 운영: {action_label}"
    else:
        choice_summary = f"시즌 운영: {action_label}"

    st.session_state.last_season_summary = {
        "title": f"{age}세 시즌 결산 [{st.session_state.club}]",
        "goals": goals,
        "assists": assists,
        "salary": st.session_state.salary,
        "trophies": [],
        "ballon": "집계 중",
        "choice": choice_summary,
        "notes": [],
    }
    st.session_state.last_choice_text = ""

    tag = " (부상 강행)" if action_type == "injured_force" else ""
    st.session_state.log.insert(0, f"⚽ **{age}세 시즌 기록 [{st.session_state.club}]{tag}**: {goals}골 {assists}도움 (연봉 {format_krw(st.session_state.salary)} 수령)")

    win_prob = next((c[2] for c in CLUBS if c[0] == st.session_state.club), 0.12)
    if random.random() < win_prob:
        award_trophy("리그 우승", age)
        st.session_state.season_won_league = True
        st.session_state.season_bonus_pts += 10
        st.session_state.last_season_summary["notes"].append(f"🥇 {st.session_state.club} 소속 리그 우승!")
        st.session_state.log.insert(0, f"🥇 **{st.session_state.club}** 소속으로 리그 우승 트로피를 들어 올렸습니다!")

def start_ucl():
    st.session_state.ucl_active = True
    st.session_state.ucl_round_idx = 0
    opps = [o for o in UCL_OPPONENTS.keys() if o not in st.session_state.club]
    opp = random.choice(opps)
    st.session_state.ucl_opponent = opp
    st.session_state.ucl_tactic = UCL_OPPONENTS[opp]
    st.session_state.log.insert(0, f"⭐ [{st.session_state.age}세 챔스 토너먼트] **{st.session_state.club}**이(가) 16강에 진출했습니다!")

def play_ucl_match(choice_type):
    age = st.session_state.age
    round_name = UCL_ROUNDS[st.session_state.ucl_round_idx]
    opp = st.session_state.ucl_opponent
    tactic = st.session_state.ucl_tactic
    club_power = next((c[1] for c in CLUBS if c[0] == st.session_state.club), 60) / 100.0
    win_prob = calc_match_win_prob(choice_type, tactic, club_power, st.session_state.ucl_round_idx)
    stam_cost = 8 if choice_type == "attack" else (5 if choice_type == "pass" else 3)
    st.session_state.stamina = max(5, st.session_state.stamina - stam_cost)

    if random.random() < win_prob:
        my_g = random.randint(1, 2) if choice_type == "attack" else random.randint(0, 1)
        my_a = random.randint(1, 2) if choice_type == "pass" else random.randint(0, 1)
        st.session_state.total_goals += my_g
        st.session_state.total_assists += my_a
        st.session_state.reputation += 4
        st.session_state.fans += 12000
        st.session_state.season_bonus_pts += 5
        if st.session_state.last_season_summary:
            st.session_state.last_season_summary["goals"] += my_g
            st.session_state.last_season_summary["assists"] += my_a
        st.session_state.log.insert(0, f"✅ [{age}세 챔스 {round_name}] vs {opp} 승리! ({int(win_prob*100)}% 확률 돌파, {my_g}골 {my_a}도움)")
        if st.session_state.ucl_round_idx == len(UCL_ROUNDS) - 1:
            award_trophy("챔피언스리그", age)
            st.session_state.season_won_ucl = True
            st.session_state.reputation += 18
            st.session_state.fans += 80000
            st.session_state.season_bonus_pts += 32
            if st.session_state.last_season_summary:
                st.session_state.last_season_summary["notes"].append(f"⭐ 챔피언스리그 결승 승리 (vs {opp})")
            st.session_state.log.insert(0, f"🏆 [{age}세 챔스] **{st.session_state.club}**이(가) {opp}을 꺾고 **챔피언스리그 우승**을 차지했습니다!!")
            finish_ucl_and_next()
        else:
            st.session_state.ucl_round_idx += 1
            opps = [o for o in UCL_OPPONENTS.keys() if o not in st.session_state.club]
            next_opp = random.choice(opps)
            st.session_state.ucl_opponent = next_opp
            st.session_state.ucl_tactic = UCL_OPPONENTS[next_opp]
    else:
        if st.session_state.last_season_summary:
            st.session_state.last_season_summary["notes"].append(f"⭐ 챔피언스리그 {round_name} 탈락 (vs {opp})")
        st.session_state.log.insert(0, f"❌ [{age}세 챔스 {round_name}] vs {opp} 패배… ({int(win_prob*100)}% 확률이었으나 아쉽게 탈락)")
        finish_ucl_and_next()

def finish_ucl_and_next():
    st.session_state.ucl_active = False
    if st.session_state.age in WORLD_CUP_AGES:
        start_world_cup()
    else:
        calc_ballon_dor_rank()
        if st.session_state.age >= 34:
            end_season_and_next_age()
        else:
            open_transfer_window()

def start_world_cup():
    st.session_state.wc_active = True
    st.session_state.wc_round_idx = 0
    opp = random.choice(list(WC_OPPONENTS.keys()))
    st.session_state.wc_opponent = opp
    st.session_state.wc_tactic = WC_OPPONENTS[opp]
    st.session_state.log.insert(0, f"🌍 [{st.session_state.age}세 월드컵 개막] {st.session_state.nationality} 대표팀에 승선했습니다!")

def play_wc_match(choice_type):
    age = st.session_state.age
    round_name = WC_ROUNDS[st.session_state.wc_round_idx]
    opp = st.session_state.wc_opponent
    tactic = st.session_state.wc_tactic
    nat_power = NATIONALITIES.get(st.session_state.nationality, 0.7)
    win_prob = calc_match_win_prob(choice_type, tactic, nat_power, st.session_state.wc_round_idx)
    stam_cost = 8 if choice_type == "attack" else (5 if choice_type == "pass" else 3)
    st.session_state.stamina = max(5, st.session_state.stamina - stam_cost)

    if random.random() < win_prob:
        my_g = random.randint(1, 2) if choice_type == "attack" else random.randint(0, 1)
        my_a = random.randint(1, 2) if choice_type == "pass" else random.randint(0, 1)
        st.session_state.total_goals += my_g
        st.session_state.total_assists += my_a
        st.session_state.reputation += 4
        st.session_state.fans += 15000
        st.session_state.season_bonus_pts += 6
        if st.session_state.last_season_summary:
            st.session_state.last_season_summary["goals"] += my_g
            st.session_state.last_season_summary["assists"] += my_a
        st.session_state.log.insert(0, f"✅ [{age}세 월드컵 {round_name}] vs {opp} 승리! ({int(win_prob*100)}% 확률 돌파, {my_g}골 {my_a}도움)")
        if st.session_state.wc_round_idx == len(WC_ROUNDS) - 1:
            award_trophy("월드컵 우승", age)
            st.session_state.season_won_wc = True
            st.session_state.reputation += 25
            st.session_state.fans += 120000
            st.session_state.season_bonus_pts += 40
            if st.session_state.last_season_summary:
                st.session_state.last_season_summary["notes"].append(f"🌍 월드컵 우승! (결승 vs {opp})")
            st.session_state.log.insert(0, f"🏆 [{age}세 월드컵] {st.session_state.nationality}가 {opp}을 꺾고 **월드컵 우승**을 차지했습니다!!")
            finish_wc_and_proceed()
        else:
            st.session_state.wc_round_idx += 1
            next_opp = random.choice(list(WC_OPPONENTS.keys()))
            st.session_state.wc_opponent = next_opp
            st.session_state.wc_tactic = WC_OPPONENTS[next_opp]
    else:
        if st.session_state.last_season_summary:
            st.session_state.last_season_summary["notes"].append(f"🌍 월드컵 {round_name} 탈락 (vs {opp})")
        st.session_state.log.insert(0, f"❌ [{age}세 월드컵 {round_name}] vs {opp} 패배… ({int(win_prob*100)}% 확률이었으나 아쉽게 탈락)")
        finish_wc_and_proceed()

def finish_wc_and_proceed():
    st.session_state.wc_active = False
    calc_ballon_dor_rank()
    if st.session_state.age >= 34:
        end_season_and_next_age()
    else:
        open_transfer_window()

def calc_ballon_dor_rank():
    club_tier = get_club_tier(st.session_state.club)
    ovr = overall()
    trophy_pts = st.session_state.season_bonus_pts
    st.session_state.season_bonus_pts = 0
    power = ovr * 0.65 + club_tier * 0.65 + st.session_state.reputation * 0.35 + trophy_pts + random.randint(-10, 10)
    can_win_first = (ovr >= 85) and (st.session_state.season_won_ucl or st.session_state.season_won_wc or club_tier >= 60)

    if power >= 195 and can_win_first:
        rank = 1
    elif power >= 170:
        rank = random.randint(2, 3)
    elif power >= 145:
        rank = random.randint(4, 10)
    elif power >= 120:
        rank = random.randint(11, 25)
    elif power >= 95:
        rank = random.randint(26, 40)
    else:
        rank = None

    st.session_state.last_ballon_rank = rank
    if st.session_state.last_season_summary:
        st.session_state.last_season_summary["ballon"] = f"{rank}위" if rank else "후보 외"

    if rank is not None:
        st.session_state.best_ballon_rank = min(st.session_state.best_ballon_rank, rank)
        if rank == 1:
            award_trophy("발롱도르", st.session_state.age)
            st.session_state.log.insert(0, f"🏆 [발롱도르 1위!!] {st.session_state.name} 선수가 세계 최고의 선수로 선정되었습니다!")
        else:
            st.session_state.log.insert(0, f"📊 [발롱도르 파워랭킹] {st.session_state.age}세 시즌 최종 {rank}위!")

def get_career_grade():
    t = st.session_state.trophies
    ballon_cnt = sum(1 for x in t if x["type"] == "발롱도르")
    wc_cnt = sum(1 for x in t if x["type"] == "월드컵 우승")
    score = len(t) * 15 + ballon_cnt * 40 + wc_cnt * 35 + st.session_state.total_goals * 0.25 + st.session_state.reputation * 0.5
    if ballon_cnt >= 2 or (ballon_cnt >= 1 and wc_cnt >= 1):
        return "S+ 등급", "👑 불멸의 GOAT", "축구 역사에 영원히 이름이 새겨질 전설이 되었습니다."
    elif ballon_cnt >= 1 or score >= 140:
        return "S 등급", "🌟 시대의 아이콘", "전 세계 팬들이 사랑한 당대 최고의 슈퍼스타입니다."
    elif score >= 95:
        return "A 등급", "🏅 클럽 레전드", "뛰어난 커리어를 남기며 구단과 팬들의 기억에 남았습니다."
    elif score >= 60:
        return "B 등급", "⚡ 비운의 천재", "재능은 빛났지만 조금 더 높은 곳을 노릴 수 있었던 아쉬움이 남습니다."
    else:
        return "C 등급", "🧳 성실한 저니맨", "묵묵히 그라운드를 누비며 자신만의 이야기를 완성했습니다."

def open_transfer_window():
    ovr = overall()
    rep = st.session_state.reputation
    fit_clubs = [c for c in CLUBS if c[0] != st.session_state.club and c[6] <= ovr + 6 and c[6] >= ovr - 12 and c[1] <= rep + 20]
    if len(fit_clubs) < 3:
        fit_clubs = [c for c in CLUBS if c[0] != st.session_state.club and c[1] <= rep + 20]
    offers = []
    if fit_clubs:
        picked = random.sample(fit_clubs, k=min(3, len(fit_clubs)))
        mv = calc_market_value()
        for club_name, _, _, sal_range, _, _, _ in picked:
            years = random.randint(2, 5)
            transfer_fee = int(mv * random.uniform(0.85, 1.35))
            annual_salary = random.randint(sal_range[0], sal_range[1]) * 10000
            offers.append((club_name, years, transfer_fee, annual_salary))
    st.session_state.transfer_offers = offers
    st.session_state.transfer_window = True

def end_season_and_next_age():
    st.session_state.transfer_window = False
    st.session_state.transfer_offers = []
    st.session_state.age += 1
    st.session_state.season += 1
    age = st.session_state.age

    if age <= 22:
        st.session_state.stamina = min(100, st.session_state.stamina + 20)
    elif age <= 28:
        st.session_state.stamina = min(100, st.session_state.stamina + 14)
    else:
        st.session_state.stamina = min(100, st.session_state.stamina + 8)
        drop = random.randint(1, 3) if age >= 31 else random.randint(0, 2)
        st.session_state.physical = max(40, st.session_state.physical - drop)
        if drop > 0:
            st.session_state.log.insert(0, f"📉 {age}세: 노화의 영향으로 피지컬이 {drop} 하락했습니다.")

    roll = random.random()
    if roll < 0.16:
        fans_gain = random.randint(5000, 35000)
        st.session_state.fans += fans_gain
        st.session_state.reputation += 4
        st.session_state.log.insert(0, f"✨ [돌발] 하이라이트 영상이 터지며 팬이 {fans_gain:,}명 늘었습니다!")
    elif roll < 0.28:
        bonus = max(3000, st.session_state.reputation * random.randint(800, 2000))
        st.session_state.money += bonus
        st.session_state.log.insert(0, f"💰 [돌발] 글로벌 브랜드 스폰서 계약으로 **{format_krw(bonus)}**을 벌었습니다!")

    if age >= 35:
        st.session_state.game_over = True
        st.session_state.pending_choice = None
        st.session_state.log.insert(0, "📣 35세의 나이로 현역에서 명예롭게 은퇴했습니다.")
    elif not st.session_state.pending_choice and age in LIFE_CHOICES:
        st.session_state.pending_choice = LIFE_CHOICES[age]

def finish_playing_season(action_type):
    play_season_match(action_type)
    if is_ucl_club(st.session_state.club) and overall() >= 75:
        start_ucl()
    elif st.session_state.age in WORLD_CUP_AGES:
        start_world_cup()
    else:
        calc_ballon_dor_rank()
        if st.session_state.age >= 34:
            end_season_and_next_age()
        else:
            open_transfer_window()

# --- 화면 렌더링 ---
st.title("⚽ 벤치부터 발롱까지")
st.markdown('<div style="text-align:center; color:#94a3b8; font-size:14px; margin-top:-10px; margin-bottom:18px;">현실판 축구 커리어 시뮬레이션</div>', unsafe_allow_html=True)

if "created" not in st.session_state:
    st.markdown(
        '<div style="background:rgba(30,41,59,0.75); border:1px solid rgba(250,204,21,0.35); '
        'border-radius:16px; padding:18px; margin-bottom:14px; text-align:center;">'
        '<div style="font-size:18px; font-weight:800; color:#fef08a;">🆕 선수 프로필 생성</div>'
        '<div style="font-size:13px; color:#cbd5e1; margin-top:4px;">벤치에서 시작해 발롱도르에 도전할 나만의 선수를 만들어보세요.</div>'
        '</div>',
        unsafe_allow_html=True,
    )
    with st.form("player_setup"):
        col_a, col_b = st.columns(2)
        name = col_a.text_input("선수 이름", value="김민수")
        number = col_b.number_input("등번호", min_value=1, max_value=99, value=10, step=1)
        col_c, col_d = st.columns(2)
        nationality = col_c.selectbox("국적", list(NATIONALITIES.keys()))
        position = col_d.selectbox("포지션", list(POSITIONS.keys()))
        col_e, col_f = st.columns(2)
        foot = col_e.selectbox("주발", ["오른발", "왼발", "양발"])
        start_country = col_f.selectbox("시작 국가(리그)", list(START_LEAGUES.keys()))
        submitted = st.form_submit_button("🚀 커리어 시작하기", use_container_width=True)
        if submitted:
            start_career(name, int(number), nationality, position, foot, start_country)
            st.rerun()
else:
    # 1. FUT 스타일 선수 프로필 카드 배너
    badges_html = ""
    if is_ucl_club(st.session_state.club) and overall() >= 75 and not st.session_state.game_over:
        badges_html += '<span style="background:#1d4ed8; color:#fff; padding:3px 10px; border-radius:999px; font-size:11px; font-weight:700; margin-left:6px;">⭐ 챔스 참가 중</span>'
    if st.session_state.age in WORLD_CUP_AGES and not st.session_state.game_over:
        badges_html += '<span style="background:#b45309; color:#fff; padding:3px 10px; border-radius:999px; font-size:11px; font-weight:700; margin-left:6px;">🌍 월드컵 시즌</span>'

    card_html = (
        f'<div style="background:linear-gradient(135deg,#1e293b,#0f172a); border:2px solid #eab308; '
        f'border-radius:16px; padding:16px 20px; margin-bottom:14px; box-shadow:0 8px 20px rgba(0,0,0,0.4);">'
        f'<div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">'
        f'<div>'
        f'<span style="font-size:22px; font-weight:900; color:#fef08a;">{st.session_state.name}</span> '
        f'<span style="font-size:16px; font-weight:700; color:#94a3b8;">#{st.session_state.number}</span>'
        f'{badges_html}'
        f'<div style="font-size:13px; color:#cbd5e1; margin-top:4px;">'
        f'{st.session_state.nationality} · {st.session_state.position} · 주발: {st.session_state.foot}'
        f'</div>'
        f'</div>'
        f'<div style="text-align:right;">'
        f'<div style="font-size:12px; color:#94a3b8;">시즌 {st.session_state.season} · {age_stage(st.session_state.age)}</div>'
        f'<div style="font-size:17px; font-weight:800; color:#38bdf8;">{st.session_state.age}세 | {st.session_state.club}</div>'
        f'</div>'
        f'</div>'
        f'</div>'
    )
    st.markdown(card_html, unsafe_allow_html=True)

    # 2. 핵심 스탯 대시보드
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("오버롤", overall())
    c2.metric("체력", f"{st.session_state.stamina}%")
    c3.metric("시장 가치", format_krw(calc_market_value()))
    c4.metric("발롱도르", f"{st.session_state.last_ballon_rank}위" if st.session_state.last_ballon_rank else "후보 외")

    st.progress(
        min(1.0, overall() / 99),
        text=f"슈팅 {st.session_state.shooting}  |  패스 {st.session_state.passing}  |  드리블 {st.session_state.dribbling}  |  피지컬 {st.session_state.physical}",
    )

    st.markdown(
        f'<div style="text-align:center; color:#cbd5e1; font-size:13px; margin-top:6px;">'
        f'통산 <b>{st.session_state.total_goals}G {st.session_state.total_assists}A</b> · '
        f'연봉 <b style="color:#fef08a;">{format_krw(st.session_state.salary)}</b> · '
        f'총 자산 <b style="color:#34d399;">{format_krw(st.session_state.money)}</b> · '
        f'팬 <b>{st.session_state.fans:,}명</b>'
        f'</div>',
        unsafe_allow_html=True,
    )

    # 3. 직전 시즌 결산 카드 (메인 화면에 바로 노출!)
    if st.session_state.last_season_summary:
        render_season_summary_card(st.session_state.last_season_summary)

    st.divider()

    # 4. 현재 진행 액션 / 이벤트 영역
    if st.session_state.game_over:
        grade, title, comment = get_career_grade()
        st.balloons()
        st.success(f"### 🏅 은퇴 커리어 최종 평가: [{grade}] {title}\n{comment}")
        s1, s2, s3 = st.columns(3)
        s1.metric("통산 공격포인트", f"{st.session_state.total_goals}G {st.session_state.total_assists}A")
        s2.metric("최종 누적 자산", format_krw(st.session_state.money))
        s3.metric("총 트로피", f"{len(st.session_state.trophies)}개")
        if st.button("🔄 새 선수로 다시 시작하기", use_container_width=True):
            st.session_state.clear()
            st.rerun()

    elif st.session_state.pending_choice:
        ch = st.session_state.pending_choice
        is_injury = (ch == INJURY_CHOICE)
        st.info(f"⚡ **[{st.session_state.age}세] {ch['title']}**\n\n{ch['desc']}")
        for idx, (label, eff, msg) in enumerate(ch["options"]):
            if st.button(label, key=f"choice_{st.session_state.age}_{idx}", use_container_width=True):
                apply_effect(eff)
                st.session_state.last_choice_text = label
                st.session_state.log.insert(0, f"🧭 [{st.session_state.age}세 선택] {label} → {msg}")
                st.session_state.pending_choice = None
                if is_injury:
                    if idx == 0:
                        st.session_state.recent_trophies = []
                        st.session_state.money += st.session_state.salary
                        st.session_state.last_season_summary = {
                            "title": f"{st.session_state.age}세 시즌 결산 [{st.session_state.club}]",
                            "goals": 0,
                            "assists": 0,
                            "salary": st.session_state.salary,
                            "trophies": [],
                            "ballon": "후보 외",
                            "choice": label,
                            "notes": ["🏥 부상 재활로 1시즌 결장 (체력 회복 완료)"],
                        }
                        st.session_state.last_choice_text = ""
                        st.session_state.log.insert(
                            0,
                            f"🏥 **{st.session_state.age}세 시즌 기록 [{st.session_state.club}]**: 재활로 1시즌 결장 (연봉 {format_krw(st.session_state.salary)} 수령)"
                        )
                        st.session_state.last_ballon_rank = None
                        if st.session_state.age >= 34:
                            end_season_and_next_age()
                        else:
                            open_transfer_window()
                    else:
                        finish_playing_season("injured_force")
                st.rerun()

    elif st.session_state.ucl_active:
        round_name = UCL_ROUNDS[st.session_state.ucl_round_idx]
        opp = st.session_state.ucl_opponent
        tactic = st.session_state.ucl_tactic
        club_power = next((c[1] for c in CLUBS if c[0] == st.session_state.club), 60) / 100.0
        p_att = int(calc_match_win_prob("attack", tactic, club_power, st.session_state.ucl_round_idx) * 100)
        p_pass = int(calc_match_win_prob("pass", tactic, club_power, st.session_state.ucl_round_idx) * 100)
        p_def = int(calc_match_win_prob("defend", tactic, club_power, st.session_state.ucl_round_idx) * 100)
