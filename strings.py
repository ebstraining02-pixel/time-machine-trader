"""All user-facing text in English and Korean.

Every screen pulls its words from here via t(key, lang) so the whole game can
switch between "en" and "ko". Instrument names and crash-event names are here
too, keyed the same way.
"""

# The four synthetic market instruments shown every round next to the stocks.
INSTRUMENTS = ["INDEX_1X", "INDEX_2X", "INVERSE_1X", "INVERSE_2X"]

STRINGS = {
    "en": {
        "title": "TIME MACHINE TRADER",
        "choose_language": "Choose your language",
        "english": "English",
        "korean": "한국어",
        "start": "Start",
        "how_to_play": "How to play",
        "instr_1": "You start with $10,000 and jump to a secret moment in NASDAQ history.",
        "instr_2": "Pick a stock or fund, set an amount and a holding period, then press ADD.",
        "instr_3": "Split across up to 3 picks, then press SUBMIT to settle the round.",
        "instr_4": "Play 5 rounds. A final ALL-IN bonus round can flip the game.",
        "instr_5": "Tip: in a crash, INVERSE funds go UP. That's your escape hatch.",
        "instr_6": "Prices are split-adjusted, so old stocks can look like a few cents.",
        "round": "Round",
        "cash": "Cash",
        "score": "Score",
        "stocks": "Top 25 stocks (at this date)",
        "instruments": "Index / Leverage / Inverse",
        "amount": "Amount",
        "hold_period": "Holding period",
        "add": "ADD",
        "submit": "SUBMIT",
        "your_picks": "Your picks (max 3)",
        "invested": "Invested",
        "remaining": "Left",
        "already_added": "You already picked that one.",
        "max_picks": "Max 3 picks per round.",
        "add_first": "Add at least one pick, then SUBMIT.",
        "1mo": "1 mo",
        "3mo": "3 mo",
        "6mo": "6 mo",
        "1yr": "1 yr",
        "lookback": "Chart range",
        "pick_stock": "Click a stock or fund to select it",
        "not_enough_cash": "Not enough cash!",
        "select_first": "Select something to invest in first.",
        "result": "Result",
        "that_moment": "That moment was",
        "then_over": "Then, over the next",
        "watch_what_happens": "Watch what happens next...",
        "market_recap": "Market recap",
        "index_crash_desc": "The NASDAQ index fell %d%% from its peak.",
        "index_up_desc": "Over this period the NASDAQ index rose %.1f%%.",
        "index_down_desc": "Over this period the NASDAQ index slipped %.1f%%.",
        "for_period": "for",
        "total": "Total",
        "return_was": "Return",
        "gain": "Gain",
        "loss": "Loss",
        "new_cash": "New cash",
        "rev_inverse_crash": "You rode an inverse fund through the crash - pro move!",
        "rev_crash_loss": "The crash caught you on the wrong side.",
        "rev_big_win": "Brilliant calls - the market loved your picks!",
        "rev_big_loss": "Ouch - the market had other plans.",
        "rev_concentrated_win": "All-in on one bet, and it paid off!",
        "rev_concentrated_loss": "One basket for all your eggs... and it cracked.",
        "rev_diversified": "Nicely spread across %d picks.",
        "rev_small_win": "A solid, steady gain.",
        "rev_small_loss": "A small dip - shake it off.",
        "rev_flat": "A quiet round - barely a ripple.",
        "leaderboard": "LEADERBOARD",
        "your_rank": "Your rank: #%d of %d",
        "best_score": "Best",
        "cash_journey": "Your cash over the game",
        "you_here": "YOU",
        "next_round": "Next round",
        "fast_forward": "Time is flying forward...",
        "bonus_title": "FINAL ROUND - FLIP THE GAME",
        "bonus_desc": "Go ALL IN for one last double-or-nothing shot. Or play it safe.",
        "go_all_in": "Go ALL IN",
        "play_normal": "Play normal round",
        "allin_note": "ALL-IN boosts your result x%.1f - bigger reward, bigger risk!",
        "allin_badge": "ALL-IN x%.1f",
        "finish": "See results",
        "bonus_short": "★ BONUS",
        "game_over": "GAME OVER",
        "final_cash": "Final cash",
        "started_with": "You started with $10,000",
        "grade_legend": "LEGENDARY INVESTOR",
        "grade_great": "Great trader",
        "grade_ok": "You survived",
        "grade_bad": "Better luck next time",
        "play_again": "Play again",
        "quit": "Quit",
        "event_drop": "CRASH",
        "fx_profit": "PROFIT!",
        "fx_jackpot": "JACKPOT!!",
        "fx_loss": "LOSS...",
        "fx_crash": "WIPEOUT!!",
    },
    "ko": {
        "title": "타임머신 트레이더",
        "choose_language": "언어를 선택하세요",
        "english": "English",
        "korean": "한국어",
        "start": "시작하기",
        "how_to_play": "게임 방법",
        "instr_1": "$10,000으로 시작해, 나스닥 역사 속 '숨겨진' 시점으로 이동합니다.",
        "instr_2": "종목·상품을 고르고 금액과 보유 기간을 정한 뒤 '추가'를 누르세요.",
        "instr_3": "최대 3개까지 분할 투자한 뒤 '제출'을 누르면 라운드가 정산됩니다.",
        "instr_4": "총 5라운드. 마지막 올인 보너스 라운드로 판을 뒤집을 수 있어요.",
        "instr_5": "팁: 급락장에서는 인버스 상품이 오릅니다. 그게 당신의 탈출구예요.",
        "instr_6": "가격은 분할 보정값이라, 옛날 종목은 몇 센트처럼 보일 수 있어요.",
        "round": "라운드",
        "cash": "현금",
        "score": "점수",
        "stocks": "상위 25 종목 (이 시점 기준)",
        "instruments": "지수 / 레버리지 / 인버스",
        "amount": "투자 금액",
        "hold_period": "보유 기간",
        "add": "추가",
        "submit": "제출",
        "your_picks": "내 투자 (최대 3개)",
        "invested": "투자됨",
        "remaining": "남음",
        "already_added": "이미 고른 종목이에요.",
        "max_picks": "한 라운드에 최대 3개까지예요.",
        "add_first": "먼저 1개 이상 추가한 뒤 제출하세요.",
        "1mo": "1개월",
        "3mo": "3개월",
        "6mo": "6개월",
        "1yr": "1년",
        "lookback": "차트 범위",
        "pick_stock": "투자할 종목이나 상품을 클릭하세요",
        "not_enough_cash": "현금이 부족합니다!",
        "select_first": "먼저 투자할 대상을 선택하세요.",
        "result": "결과",
        "that_moment": "그때는",
        "then_over": "그 이후",
        "watch_what_happens": "이제 무슨 일이 벌어졌을까요...",
        "market_recap": "시장 동향",
        "index_crash_desc": "나스닥 지수가 고점 대비 %d%% 하락했어요.",
        "index_up_desc": "이 기간 나스닥 지수는 %.1f%% 상승했어요.",
        "index_down_desc": "이 기간 나스닥 지수는 %.1f%% 하락했어요.",
        "for_period": "기간",
        "total": "합계",
        "return_was": "수익률",
        "gain": "수익",
        "loss": "손실",
        "new_cash": "남은 현금",
        "rev_inverse_crash": "급락장을 인버스로 받아쳤네요 - 프로다워요!",
        "rev_crash_loss": "급락장에 잘못된 쪽을 들고 있었어요.",
        "rev_big_win": "환상적인 선택! 시장이 당신 편이었어요.",
        "rev_big_loss": "아야 - 시장은 다른 생각을 했네요.",
        "rev_concentrated_win": "한 곳에 올인, 그게 통했어요!",
        "rev_concentrated_loss": "한 바구니에 다 담았다가 깨졌네요.",
        "rev_diversified": "%d개 종목으로 잘 분산했어요.",
        "rev_small_win": "꾸준하고 단단한 수익이에요.",
        "rev_small_loss": "약간의 손실 - 툭툭 털어요.",
        "rev_flat": "조용한 라운드였어요 - 잔잔했네요.",
        "leaderboard": "리더보드",
        "your_rank": "내 순위: %d위 / %d명",
        "best_score": "최고 기록",
        "cash_journey": "게임 동안의 내 현금 추이",
        "you_here": "나",
        "next_round": "다음 라운드",
        "fast_forward": "시간이 빠르게 흘러갑니다...",
        "bonus_title": "마지막 라운드 - 판 뒤집기",
        "bonus_desc": "마지막 한 방, 전액 올인 더블 오어 낫싱에 도전! 아니면 안전하게.",
        "go_all_in": "전액 올인",
        "play_normal": "일반 라운드로 진행",
        "allin_note": "올인은 결과를 x%.1f로 키워요 - 보상도 위험도 커져요!",
        "allin_badge": "전액 올인 x%.1f",
        "finish": "결과 보기",
        "bonus_short": "★ 보너스",
        "game_over": "게임 종료",
        "final_cash": "최종 현금",
        "started_with": "$10,000으로 시작했습니다",
        "grade_legend": "전설의 투자자",
        "grade_great": "훌륭한 트레이더",
        "grade_ok": "살아남았다",
        "grade_bad": "다음 기회에...",
        "play_again": "다시 하기",
        "quit": "종료",
        "event_drop": "급락장",
        "fx_profit": "수익 발생!",
        "fx_jackpot": "대박!!",
        "fx_loss": "손실...",
        "fx_crash": "폭락!!",
    },
}

# Display names for the four synthetic instruments.
INSTRUMENT_LABELS = {
    "en": {
        "INDEX_1X": "NASDAQ Index (1x)",
        "INDEX_2X": "NASDAQ Bull 2x",
        "INVERSE_1X": "NASDAQ Inverse (-1x)",
        "INVERSE_2X": "NASDAQ Inverse 2x",
    },
    "ko": {
        "INDEX_1X": "나스닥 지수 (1배)",
        "INDEX_2X": "나스닥 레버리지 2배",
        "INVERSE_1X": "나스닥 인버스 (-1배)",
        "INVERSE_2X": "나스닥 인버스 2배",
    },
}

# One-line descriptions so players know what each instrument actually does.
INSTRUMENT_DESC = {
    "en": {
        "INDEX_1X": "Tracks the NASDAQ index 1-to-1.",
        "INDEX_2X": "Moves 2x the index - double the swing.",
        "INVERSE_1X": "Moves OPPOSITE to the index.",
        "INVERSE_2X": "Opposite to the index, 2x amplified.",
    },
    "ko": {
        "INDEX_1X": "나스닥 지수를 그대로 따라가요.",
        "INDEX_2X": "지수의 2배로 움직여요 - 변동도 2배.",
        "INVERSE_1X": "지수와 반대로 움직여요.",
        "INVERSE_2X": "지수와 반대로 2배 크게 움직여요.",
    },
}

# What company each ticker is: {sym: {lang: (name, one-line description)}}.
# Shown in the asset list and on the chart so players know what they're buying.
COMPANY_INFO = {
    "AAPL": {"en": ("Apple", "Makes the iPhone and Mac"),
             "ko": ("애플", "아이폰·맥북을 만드는 회사")},
    "ADBE": {"en": ("Adobe", "Photoshop & PDF software"),
             "ko": ("어도비", "포토샵·PDF 소프트웨어")},
    "ADI": {"en": ("Analog Devices", "Analog & sensor chips"),
            "ko": ("아날로그디바이스", "아날로그·센서 반도체 칩")},
    "ADSK": {"en": ("Autodesk", "AutoCAD design software"),
             "ko": ("오토데스크", "오토캐드 설계 소프트웨어")},
    "AMAT": {"en": ("Applied Materials", "Chip-making equipment"),
             "ko": ("어플라이드", "반도체 제조 장비")},
    "AMD": {"en": ("AMD", "CPUs & graphics chips"),
            "ko": ("AMD", "CPU·그래픽카드 설계")},
    "AMGN": {"en": ("Amgen", "Biotech medicines"),
             "ko": ("암젠", "바이오 의약품 개발")},
    "AMZN": {"en": ("Amazon", "Online shopping & AWS cloud"),
             "ko": ("아마존", "온라인 쇼핑·AWS 클라우드")},
    "ASML": {"en": ("ASML", "The only EUV chip-printing machines"),
             "ko": ("ASML", "반도체 노광장비(EUV) 독점 기업")},
    "AVGO": {"en": ("Broadcom", "Networking & phone chips"),
             "ko": ("브로드컴", "통신·네트워크 반도체")},
    "BIIB": {"en": ("Biogen", "Brain & nerve disease medicines"),
             "ko": ("바이오젠", "뇌·신경질환 치료제")},
    "BKNG": {"en": ("Booking", "Booking.com hotel reservations"),
             "ko": ("부킹홀딩스", "호텔 예약 Booking.com 운영")},
    "COST": {"en": ("Costco", "Warehouse membership stores"),
             "ko": ("코스트코", "창고형 할인매장")},
    "CSCO": {"en": ("Cisco", "Internet network equipment"),
             "ko": ("시스코", "인터넷 네트워크 장비")},
    "CSGP": {"en": ("CoStar", "Real-estate data & listings"),
             "ko": ("코스타", "부동산 정보·매물 플랫폼")},
    "CTAS": {"en": ("Cintas", "Work uniforms for companies"),
             "ko": ("신타스", "기업 유니폼 대여 서비스")},
    "DLTR": {"en": ("Dollar Tree", "Everything-a-dollar stores"),
             "ko": ("달러트리", "1달러 균일가 매장")},
    "EA": {"en": ("Electronic Arts", "FIFA & The Sims games"),
           "ko": ("EA", "FIFA·심즈 게임 제작사")},
    "FAST": {"en": ("Fastenal", "Industrial parts & supplies"),
             "ko": ("패스널", "산업용 부품·공구 유통")},
    "GILD": {"en": ("Gilead", "Antiviral medicines (Tamiflu)"),
             "ko": ("길리어드", "항바이러스 치료제(타미플루)")},
    "GOOGL": {"en": ("Google", "Search, YouTube, Android"),
              "ko": ("구글", "검색·유튜브·안드로이드")},
    "INTC": {"en": ("Intel", "PC processors (Pentium)"),
             "ko": ("인텔", "PC용 CPU(펜티엄)")},
    "INTU": {"en": ("Intuit", "Tax & accounting software"),
             "ko": ("인튜이트", "세금·회계 소프트웨어")},
    "KLAC": {"en": ("KLA", "Chip inspection equipment"),
             "ko": ("KLA", "반도체 검사 장비")},
    "LRCX": {"en": ("Lam Research", "Chip etching equipment"),
             "ko": ("램리서치", "반도체 식각 장비")},
    "MAR": {"en": ("Marriott", "Global hotel chain"),
            "ko": ("메리어트", "글로벌 호텔 체인")},
    "MCHP": {"en": ("Microchip", "Microcontroller chips"),
             "ko": ("마이크로칩", "마이크로컨트롤러 칩")},
    "META": {"en": ("Meta", "Facebook & Instagram"),
             "ko": ("메타", "페이스북·인스타그램")},
    "MNST": {"en": ("Monster", "Monster energy drinks"),
             "ko": ("몬스터", "몬스터 에너지 드링크")},
    "MRVL": {"en": ("Marvell", "Data-center chips"),
             "ko": ("마벨", "데이터센터용 반도체")},
    "MSFT": {"en": ("Microsoft", "Windows, Office, Azure cloud"),
             "ko": ("마이크로소프트", "윈도우·오피스·클라우드")},
    "MU": {"en": ("Micron", "Memory chips (DRAM)"),
           "ko": ("마이크론", "메모리 반도체(D램)")},
    "NFLX": {"en": ("Netflix", "Video streaming"),
             "ko": ("넷플릭스", "동영상 스트리밍")},
    "NVDA": {"en": ("NVIDIA", "GPUs & AI chips"),
             "ko": ("엔비디아", "GPU·AI 반도체")},
    "ODFL": {"en": ("Old Dominion", "Freight trucking"),
             "ko": ("올드도미니언", "화물 트럭 운송")},
    "ORCL": {"en": ("Oracle", "Database software"),
             "ko": ("오라클", "데이터베이스 소프트웨어")},
    "PAYX": {"en": ("Paychex", "Payroll services"),
             "ko": ("페이첵스", "급여 처리 서비스")},
    "PCAR": {"en": ("PACCAR", "Heavy trucks (Kenworth)"),
             "ko": ("팩카", "대형 트럭 제조(켄워스)")},
    "PDD": {"en": ("PDD", "Temu shopping app (China)"),
            "ko": ("핀둬둬", "쇼핑앱 테무 운영(중국)")},
    "PEP": {"en": ("PepsiCo", "Pepsi, chips & snacks"),
            "ko": ("펩시코", "펩시콜라·과자")},
    "PYPL": {"en": ("PayPal", "Online payments"),
             "ko": ("페이팔", "온라인 결제 서비스")},
    "QCOM": {"en": ("Qualcomm", "Smartphone chips & patents"),
             "ko": ("퀄컴", "스마트폰 칩·통신 특허")},
    "REGN": {"en": ("Regeneron", "Antibody medicines"),
             "ko": ("리제네론", "항체 치료제")},
    "ROST": {"en": ("Ross Stores", "Discount clothing stores"),
             "ko": ("로스스토어", "할인 의류 매장")},
    "SBUX": {"en": ("Starbucks", "Coffee chain"),
             "ko": ("스타벅스", "커피 체인")},
    "TEAM": {"en": ("Atlassian", "Jira team software"),
             "ko": ("아틀라시안", "협업툴 지라(Jira)")},
    "TSLA": {"en": ("Tesla", "Electric cars"),
             "ko": ("테슬라", "전기차 제조사")},
    "TXN": {"en": ("Texas Instruments", "Analog chips & calculators"),
            "ko": ("TI", "아날로그 칩·계산기")},
    "VRTX": {"en": ("Vertex", "Cystic-fibrosis medicines"),
             "ko": ("버텍스", "희귀질환 치료제")},
    "WDAY": {"en": ("Workday", "HR cloud software"),
             "ko": ("워크데이", "인사관리 클라우드")},
}


def company_name(symbol, lang):
    """The company's display name for a ticker, or None if unknown."""
    info = COMPANY_INFO.get(symbol)
    if not info:
        return None
    return info.get(lang, info["en"])[0]


def company_desc(symbol, lang):
    """A one-line 'what this company does' for a ticker, or None."""
    info = COMPANY_INFO.get(symbol)
    if not info:
        return None
    return info.get(lang, info["en"])[1]


def instrument_desc(symbol, lang):
    return INSTRUMENT_DESC.get(lang, INSTRUMENT_DESC["en"]).get(symbol, "")


# Compact labels for tight spaces (pick list, result rows).
INSTRUMENT_SHORT = {
    "en": {"INDEX_1X": "NDX 1x", "INDEX_2X": "NDX 2x",
           "INVERSE_1X": "NDX -1x", "INVERSE_2X": "NDX -2x"},
    "ko": {"INDEX_1X": "지수 1x", "INDEX_2X": "지수 2x",
           "INVERSE_1X": "인버스 1x", "INVERSE_2X": "인버스 2x"},
}

# Compact holding-period tags.
HOLD_SHORT = {"1mo": "1M", "3mo": "3M", "6mo": "6M", "1yr": "1Y"}

# Named crashes. Keys are "YYYY-MM"; if a holding period's worst drop lands in
# one of these months we show the real name, otherwise a generic "CRASH".
EVENTS = {
    "en": {
        "1987-10": "Black Monday",
        "2000-03": "Dot-com Bubble Burst",
        "2008-09": "Global Financial Crisis",
        "2020-02": "COVID Crash",
        "2020-03": "COVID Crash",
        "2022-01": "Rate-Hike Selloff",
    },
    "ko": {
        "1987-10": "블랙 먼데이",
        "2000-03": "닷컴 버블 붕괴",
        "2008-09": "글로벌 금융위기",
        "2020-02": "코로나 폭락",
        "2020-03": "코로나 폭락",
        "2022-01": "금리인상 셀오프",
    },
}


def t(key, lang):
    """Look up a UI string. Falls back to English, then to the key itself."""
    return STRINGS.get(lang, STRINGS["en"]).get(key, STRINGS["en"].get(key, key))


def instrument_label(symbol, lang):
    return INSTRUMENT_LABELS.get(lang, INSTRUMENT_LABELS["en"]).get(symbol, symbol)


def instrument_short(symbol, lang):
    return INSTRUMENT_SHORT.get(lang, INSTRUMENT_SHORT["en"]).get(symbol, symbol)


def hold_short(hold_key):
    return HOLD_SHORT.get(hold_key, hold_key)


def event_label(month_key, lang):
    """Return the named crash for a YYYY-MM, or the generic 'CRASH' label."""
    table = EVENTS.get(lang, EVENTS["en"])
    return table.get(month_key, t("event_drop", lang))


# A timeline of real market history for the educational event card.
# Each entry: (start "YYYY-MM", end "YYYY-MM", is_crash, {lang: (name, desc)}).
EVENT_TIMELINE = [
    ("1987-10", "1987-10", True, {
        "en": ("Black Monday", "Oct 19, 1987: the Dow crashed 22% in one day."),
        "ko": ("블랙 먼데이", "1987년 10월 19일, 하루 만에 다우지수가 22% 폭락했어요.")}),
    ("1990-07", "1990-10", True, {
        "en": ("Gulf War Bear Market", "Iraq invaded Kuwait; oil spiked and stocks fell."),
        "ko": ("걸프전 약세장", "이라크의 쿠웨이트 침공으로 유가가 급등하고 증시가 하락했어요.")}),
    ("1995-01", "2000-02", False, {
        "en": ("Dot-com Boom", "The internet gold rush sent tech stocks soaring."),
        "ko": ("닷컴 붐", "인터넷 골드러시로 기술주가 폭등하던 시기였어요.")}),
    ("1998-08", "1998-10", True, {
        "en": ("Russian Crisis / LTCM", "Russia defaulted; hedge fund LTCM collapsed."),
        "ko": ("러시아 위기·LTCM", "러시아 디폴트와 헤지펀드 LTCM 붕괴로 시장이 흔들렸어요.")}),
    ("2000-03", "2002-10", True, {
        "en": ("Dot-com Bust", "The tech bubble burst; the Nasdaq lost about 78%."),
        "ko": ("닷컴 버블 붕괴", "기술주 거품이 터지며 나스닥이 약 78% 폭락했어요.")}),
    ("2001-09", "2001-09", True, {
        "en": ("9/11 Attacks", "Markets closed for days, then sold off sharply."),
        "ko": ("9·11 테러", "시장이 며칠간 폐장했다가 재개장 후 급락했어요.")}),
    ("2007-10", "2009-03", True, {
        "en": ("Global Financial Crisis", "Subprime mortgages collapsed; the S&P fell ~57%."),
        "ko": ("글로벌 금융위기", "서브프라임 사태로 S&P가 약 57% 폭락했어요.")}),
    ("2010-05", "2010-06", True, {
        "en": ("Flash Crash", "May 6, 2010: the market plunged ~9% in minutes."),
        "ko": ("플래시 크래시", "2010년 5월 6일, 몇 분 만에 시장이 약 9% 급락했어요.")}),
    ("2011-08", "2011-09", True, {
        "en": ("US Credit Downgrade", "S&P cut the US credit rating and markets tumbled."),
        "ko": ("미국 신용등급 강등", "S&P의 미국 신용등급 강등으로 증시가 급락했어요.")}),
    ("2015-08", "2015-09", True, {
        "en": ("China Slowdown", "A Chinese market crash rattled global stocks."),
        "ko": ("중국 증시 폭락", "중국 증시 급락이 글로벌 증시를 흔들었어요.")}),
    ("2018-10", "2018-12", True, {
        "en": ("2018 Selloff", "Rate hikes and trade-war fears sank stocks."),
        "ko": ("2018 약세장", "금리인상과 무역전쟁 우려로 증시가 하락했어요.")}),
    ("2020-02", "2020-04", True, {
        "en": ("COVID Crash", "Pandemic panic caused the fastest 30% drop ever."),
        "ko": ("코로나 폭락", "팬데믹 공포로 역사상 가장 빠른 30% 하락이 일어났어요.")}),
    ("2020-05", "2021-12", False, {
        "en": ("Post-COVID Boom", "Stimulus and tech demand fueled a huge rally."),
        "ko": ("코로나 이후 랠리", "부양책과 기술 수요로 대규모 상승장이 펼쳐졌어요.")}),
    ("2022-01", "2022-10", True, {
        "en": ("2022 Rate-Hike Bear", "The Fed hiked hard; the Nasdaq fell about 33%."),
        "ko": ("2022 금리인상 약세장", "공격적 금리인상으로 나스닥이 약 33% 하락했어요.")}),
    ("2023-01", "2024-12", False, {
        "en": ("AI Boom", "ChatGPT and AI chips drove a tech surge."),
        "ko": ("AI 붐", "챗GPT와 AI 반도체 열풍으로 기술주가 급등했어요.")}),
]


def _ym_to_n(ym):
    y, m = ym.split("-")
    return int(y) * 12 + int(m)


def find_historical_event(start_date, end_date, lang):
    """If the holding window overlaps a known event, return its name/desc.

    Returns {"name", "desc", "crash"} for the most-overlapping event, else None.
    """
    s, e = _ym_to_n(start_date[:7]), _ym_to_n(end_date[:7])
    best, best_overlap = None, 0
    for es, ee, crash, names in EVENT_TIMELINE:
        a, b = max(s, _ym_to_n(es)), min(e, _ym_to_n(ee))
        overlap = b - a + 1
        if overlap > best_overlap:
            best_overlap, best = overlap, (crash, names)
    if best is None:
        return None
    crash, names = best
    name, desc = names.get(lang, names["en"])
    return {"name": name, "desc": desc, "crash": crash}


_MONTHS_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def format_date(date_str, lang):
    """'1994-06-23' -> '1994년 6월 23일' (ko) or 'Jun 23, 1994' (en)."""
    y, m, d = (int(x) for x in date_str.split("-"))
    if lang == "ko":
        return "%d년 %d월 %d일" % (y, m, d)
    return "%s %d, %d" % (_MONTHS_EN[m - 1], d, y)
