"""
닉네임 생성 모듈
키워드를 자연스럽고 창의적으로 변형하여 영어 캐릭터 이름 같은 닉네임을 생성합니다.
"""
import random
from typing import Dict, List


# 한글 키워드를 영어로 변환하는 딕셔너리
KEYWORD_TRANSLATIONS = {
    # 동물
    "기린": ["giraffe", "giraf", "gir", "rin"],
    "사자": ["lion", "leo", "lyon"],
    "호랑이": ["tiger", "tig", "tyger"],
    "강아지": ["puppy", "dog", "pup", "puppie"],
    "고양이": ["cat", "kitty", "felix", "feline"],
    "토끼": ["rabbit", "bunny", "bun"],
    "펭귄": ["penguin", "peng"],
    "돌고래": ["dolphin", "dolph"],
    "곰": ["bear", "teddy"],
    "여우": ["fox", "vixen"],
    "늑대": ["wolf", "lupine"],
    "펜더": ["panda", "pan"],
    "햄스터": ["hamster", "ham"],
    "쥐": ["mouse", "rat"],
    "새": ["bird", "feather"],
    "돼지": ["pig", "hog"],
    "코끼리": ["elephant", "ele"],
    "원숭이": ["monkey", "ape"],
    
    # 색상
    "파란색": ["blue", "azure", "cyan", "blu"],
    "빨간색": ["red", "crimson", "scarlet", "ruby"],
    "노란색": ["yellow", "gold", "amber", "sunshine"],
    "초록색": ["green", "emerald", "jade", "mint"],
    "검은색": ["black", "dark", "shadow", "night"],
    "흰색": ["white", "snow", "ivory", "pearl"],
    "하얀": ["white", "snow", "ivory", "pearl", "pure"],
    "핑크": ["pink", "rose", "blush"],
    "보라색": ["purple", "violet", "lavender"],
    "주황색": ["orange", "tangerine", "citrus"],
    "갈색": ["brown", "chocolate", "coffee"],
    "회색": ["gray", "grey", "silver"],
    "청록색": ["teal", "turquoise", "aqua"],
    "분홍색": ["pink", "rose", "blush"],
    
    # 형용사
    "귀여운": ["cute", "adorable", "sweet", "dear", "charming"],
    "재미있는": ["fun", "funny", "jolly", "merry", "cheerful"],
    "멋진": ["cool", "awesome", "epic", "rad", "stylish"],
    "예쁜": ["pretty", "beautiful", "lovely", "gorgeous"],
    "강한": ["strong", "mighty", "power", "brave"],
    "빠른": ["fast", "swift", "quick", "rapid"],
    "느린": ["slow", "gentle", "calm"],
    "밝은": ["bright", "light", "radiant"],
    "어두운": ["dark", "shadow", "mystic"],
    "부드러운": ["soft", "smooth", "gentle"],
    "따뜻한": ["warm", "cozy", "sunny"],
    "시원한": ["cool", "fresh", "breezy"],
    "조용한": ["quiet", "calm", "peace"],
    "활발한": ["active", "lively", "energetic"],
    "차분한": ["calm", "serene", "peaceful"],
    "평안한": ["peaceful", "calm", "tranquil", "serene", "quiet"],
    "무드 있는": ["moody", "atmospheric", "vibe", "ambient", "tone"],
    "무드있는": ["moody", "atmospheric", "vibe", "ambient", "tone"],
    "다연": ["dayeon", "dae", "yen", "daye"],
    "밝은": ["bright", "shiny", "glow"],
    "신비로운": ["mystic", "magic", "wonder"],
    "행복한": ["happy", "joyful", "cheer"],
    "슬픈": ["sad", "melancholy", "blue"],
    "신나는": ["exciting", "thrilling", "amazing"],
    
    # 음식
    "인절미": ["rice", "mochi", "sweet", "soft"],
    "케이크": ["cake", "sweet", "cream"],
    "과자": ["cookie", "candy", "sweet"],
    "초콜릿": ["chocolate", "cocoa", "sweet"],
    "사탕": ["candy", "sweet", "sugar"],
    "아이스크림": ["icecream", "ice", "cream"],
    "커피": ["coffee", "latte", "brew"],
    "차": ["tea", "brew", "leaf"],
    "빵": ["bread", "bun", "loaf"],
    "딸기": ["strawberry", "berry", "sweet"],
    "사과": ["apple", "fruit", "red"],
    "바나나": ["banana", "yellow", "fruit"],
    "포도": ["grape", "berry", "purple"],
    "수박": ["watermelon", "melon", "summer"],
    "복숭아": ["peach", "fruit", "pink"],
    "오렌지": ["orange", "citrus", "fruit"],
    "체리": ["cherry", "berry", "red"],
    
    # 자연
    "별": ["star", "stellar", "astra", "twinkle"],
    "달": ["moon", "luna", "celeste", "silver"],
    "하늘": ["sky", "heaven", "aero", "cloud"],
    "바다": ["ocean", "sea", "marine", "wave"],
    "구름": ["cloud", "sky", "fluffy"],
    "비": ["rain", "water", "drop"],
    "눈": ["snow", "white", "flake"],
    "바람": ["wind", "breeze", "air"],
    "태양": ["sun", "solar", "bright"],
    "꽃": ["flower", "bloom", "petal"],
    "나무": ["tree", "wood", "leaf"],
    "풀": ["grass", "green", "nature"],
    "산": ["mountain", "peak", "hill"],
    "강": ["river", "stream", "flow"],
    "호수": ["lake", "water", "calm"],
    "폭포": ["waterfall", "fall", "rush"],
    "숲": ["forest", "wood", "green"],
    "섬": ["island", "isle", "land"],
    
    # 계절/날씨
    "봄": ["spring", "bloom", "fresh"],
    "여름": ["summer", "sun", "warm"],
    "가을": ["autumn", "fall", "gold"],
    "겨울": ["winter", "snow", "cold"],
    "맑은": ["clear", "bright", "sunny"],
    "흐린": ["cloudy", "gray", "misty"],
    
    # 물체/사물
    "책": ["book", "page", "read"],
    "펜": ["pen", "write", "ink"],
    "공": ["ball", "round", "play"],
    "인형": ["doll", "toy", "cute"],
    "자동차": ["car", "auto", "drive"],
    "비행기": ["plane", "fly", "air"],
    "기차": ["train", "rail", "choo"],
    "배": ["ship", "boat", "sail"],
    "자전거": ["bike", "cycle", "wheel"],
    "파마머리": ["perm", "curl", "wave", "hair"],
    "머리": ["hair", "head", "top"],
    "헤어": ["hair", "style"],
    "집": ["house", "home", "roof"],
    "문": ["door", "gate", "entry"],
    "창문": ["window", "light", "view"],
    "등": ["lamp", "light", "glow"],
    "시계": ["clock", "time", "tick"],
    "가방": ["bag", "pack", "carry"],
    "신발": ["shoe", "foot", "step"],
    "모자": ["hat", "cap", "head"],
    
    # 액션/동사
    "뛰는": ["run", "jump", "dash"],
    "노는": ["play", "fun", "game"],
    "자는": ["sleep", "rest", "dream"],
    "먹는": ["eat", "bite", "taste"],
    "마시는": ["drink", "sip", "thirst"],
    "보는": ["see", "watch", "view"],
    "듣는": ["listen", "hear", "sound"],
    "말하는": ["speak", "talk", "say"],
    "노래하는": ["sing", "song", "voice"],
    "춤추는": ["dance", "move", "step"],
    "웃는": ["laugh", "smile", "joy"],
    "울는": ["cry", "tear", "sad"],
    
    # 기타 추상적 개념
    "사랑": ["love", "heart", "dear"],
    "꿈": ["dream", "wish", "hope"],
    "희망": ["hope", "wish", "dream"],
    "행복": ["happy", "joy", "bliss"],
    "평화": ["peace", "calm", "tranquil"],
    "자유": ["free", "liberty", "wild"],
    "용기": ["brave", "courage", "bold"],
    "기쁨": ["joy", "happy", "cheer"],
    "미소": ["smile", "happy", "joy"],
    "웃음": ["laugh", "joy", "happy"],
}


def _is_korean(text: str) -> bool:
    """텍스트가 한글인지 확인"""
    for char in text:
        if '\uAC00' <= char <= '\uD7A3':  # 한글 유니코드 범위
            return True
    return False


def _hangul_to_romanization(text: str) -> List[str]:
    """한글을 로마자 표기로 변환 (이름/고유명사용)"""
    # 한글 자소를 로마자로 변환하는 매핑 (표준 로마자 표기법 기반)
    # 초성 (19개)
    initials = ['g', 'kk', 'n', 'd', 'tt', 'r', 'm', 'b', 'pp', 's', 
                'ss', '', 'j', 'jj', 'ch', 'k', 't', 'p', 'h']
    
    # 중성 (21개)
    medials = ['a', 'ae', 'ya', 'yae', 'eo', 'e', 'yeo', 'ye', 'o', 'wa',
               'wae', 'oe', 'yo', 'u', 'wo', 'we', 'wi', 'yu', 'eu', 'ui', 'i']
    
    # 종성 (28개: 없음 + 27개)
    finals = ['', 'k', 'k', 'k', 'n', 'n', 'n', 't', 'l', 'k',
              'm', 'p', 'l', 'l', 'p', 'l', 'm', 'p', 'p', 't',
              't', 'ng', 't', 't', 'k', 't', 'p', 't']
    
    result_variations = []
    
    # 각 한글 문자를 로마자로 변환
    romanized = ""
    for char in text:
        if '\uAC00' <= char <= '\uD7A3':
            code = ord(char) - 0xAC00
            initial_idx = code // 588
            medial_idx = (code % 588) // 28
            final_idx = code % 28
            
            # 로마자 조합
            initial_rom = initials[initial_idx]
            medial_rom = medials[medial_idx]
            final_rom = finals[final_idx]
            
            syllable = initial_rom + medial_rom + final_rom
            romanized += syllable
        else:
            romanized += char.lower()
    
    # 전체 로마자 표기
    if romanized:
        result_variations.append(romanized.lower())
    
    # 부분 변형: 첫 음절의 다양한 형태
    if len(text) >= 2 and '\uAC00' <= text[0] <= '\uD7A3':
        first_char = text[0]
        rest = text[1:]
        
        code = ord(first_char) - 0xAC00
        initial_idx = code // 588
        medial_idx = (code % 588) // 28
        final_idx = code % 28
        
        first_rom = initials[initial_idx] + medials[medial_idx] + finals[final_idx]
        
        # 나머지 부분 변환
        rest_variations = _hangul_to_romanization(rest)
        for rest_rom in rest_variations[:1]:  # 첫 번째 변형만 사용 (재귀 방지)
            result_variations.append((first_rom + rest_rom).lower())
            # 첫 글자의 일부만 사용
            if len(first_rom) >= 2:
                result_variations.append((first_rom[:2] + rest_rom).lower())
            if len(first_rom) >= 3:
                result_variations.append((first_rom[:3] + rest_rom).lower())
    
    # 중복 제거
    result_variations = list(set([v for v in result_variations if v and len(v) > 0]))
    
    return result_variations if result_variations else [text.lower()]


def _translate_keyword(keyword: str) -> str:
    """한글 키워드를 영어로 변환"""
    keyword_lower = keyword.strip().lower()
    
    # 딕셔너리에 있는 경우
    if keyword_lower in KEYWORD_TRANSLATIONS:
        return random.choice(KEYWORD_TRANSLATIONS[keyword_lower])
    
    # 부분 매칭 시도
    for kr_key, en_options in KEYWORD_TRANSLATIONS.items():
        if kr_key in keyword_lower or keyword_lower in kr_key:
            return random.choice(en_options)
    
    # 한글이지만 딕셔너리에 없는 경우
    if _is_korean(keyword):
        # 이름/고유명사처럼 보이는 경우 (2-4자, 한글만) 로마자 표기로 변환
        if 2 <= len(keyword) <= 4 and all('\uAC00' <= char <= '\uD7A3' for char in keyword):
            # 로마자 표기로 변환
            romanized_options = _hangul_to_romanization(keyword)
            if romanized_options:
                return random.choice(romanized_options)
        
        # 그 외의 경우 기본 영어 단어 중 랜덤 선택 (의미 있는 단어들)
        fallback_words = [
            "bright", "cool", "sweet", "nice", "fine", "good",
            "star", "moon", "sky", "ocean", "wind", "rain",
            "blue", "red", "green", "gold", "silver",
            "happy", "joy", "peace", "calm", "serene",
            "light", "dark", "warm", "cool", "fresh"
        ]
        return random.choice(fallback_words)
    
    # 영어 키워드인 경우 그대로 사용 (최대 6자로 제한)
    return keyword.lower()[:6]


def generate_nickname(keyword1: str, keyword2: str, keyword3: str, style: str, keyword4: str = None) -> Dict[str, str]:
    """
    키워드 3-4개와 스타일을 조합하여 자연스러운 영어 닉네임을 생성합니다.
    
    Args:
        keyword1: 첫 번째 키워드
        keyword2: 두 번째 키워드
        keyword3: 세 번째 키워드
        style: 닉네임 스타일 ("aesthetic", "cute", "game", "professional" 등)
        keyword4: 네 번째 키워드 (선택사항)
    
    Returns:
        {"nickname": "<생성된 닉네임>"} 형식의 딕셔너리 (7~12자, 영어)
    """
    # 입력 타입 검증
    if not isinstance(keyword1, str) or not isinstance(keyword2, str) or not isinstance(keyword3, str):
        return {"nickname": "UnknownUser"}
    
    if not isinstance(style, str):
        style = "creative"
    
    # 키워드 리스트 정리 및 영어로 변환
    keywords_list = [keyword1, keyword2, keyword3]
    if keyword4 and isinstance(keyword4, str):
        keywords_list.append(keyword4)
    
    # 영어로 변환 (None이나 빈 문자열 필터링)
    english_keywords = []
    for k in keywords_list:
        if k and isinstance(k, str) and k.strip():
            try:
                translated = _translate_keyword(k)
                if translated:
                    english_keywords.append(translated)
            except Exception:
                # 변환 실패 시 기본값 사용
                english_keywords.append("user")
    
    if not english_keywords:
        return {"nickname": "UnknownUser"}
    
    # 첫 번째 키워드(필수 포함)와 나머지 키워드 분리
    first_keyword = english_keywords[0]
    other_keywords = english_keywords[1:] if len(english_keywords) > 1 else []
    
    # 나머지 키워드를 랜덤하게 섞기
    if other_keywords:
        random.shuffle(other_keywords)
    
    # 스타일별 닉네임 생성 로직 (첫 번째 키워드 필수 포함)
    if style == "aesthetic":
        nickname = _generate_aesthetic_nickname(first_keyword, other_keywords)
    elif style == "cute":
        nickname = _generate_cute_nickname(first_keyword, other_keywords)
    elif style == "game":
        nickname = _generate_game_nickname(first_keyword, other_keywords)
    elif style == "professional":
        nickname = _generate_professional_nickname(first_keyword, other_keywords)
    else:
        nickname = _generate_creative_nickname(first_keyword, other_keywords)
    
    # 최종 길이 조절 (7~12자)
    nickname = _adjust_length(nickname, min_len=7, max_len=12)
    
    return {"nickname": nickname.capitalize()}


def _adjust_length(name: str, min_len: int = 7, max_len: int = 12) -> str:
    """닉네임 길이를 7~12자 사이로 조절"""
    current_len = len(name)
    
    if current_len < min_len:
        # 너무 짧으면 확장
        diff = min_len - current_len
        
        # 자연스러운 영어 확장
        extensions = ["y", "ie", "er", "ly", "in", "on"]
        
        while len(name) < min_len and diff > 0:
            suffix = random.choice(extensions)
            if len(name) + len(suffix) <= max_len:
                name = name + suffix
                diff -= len(suffix)
            else:
                break
        
        # 여전히 짧으면 중복 추가
        if len(name) < min_len:
            repeat_part = name[-2:] if len(name) >= 2 else name
            while len(name) < min_len and len(name) + len(repeat_part) <= max_len:
                name = name + repeat_part
                if len(name) >= min_len:
                    break
    
    elif current_len > max_len:
        # 너무 길면 자르기
        name = name[:max_len]
    
    return name


def _is_adjective(word: str) -> bool:
    """단어가 형용사인지 판단"""
    adjectives = {
        "cute", "adorable", "sweet", "dear", "pretty", "beautiful", "lovely", "gorgeous",
        "fun", "funny", "jolly", "merry", "cheerful", "happy", "joyful",
        "cool", "awesome", "epic", "rad", "stylish",
        "strong", "mighty", "power", "brave", "bold",
        "fast", "swift", "quick", "rapid",
        "slow", "gentle", "calm",
        "bright", "light", "radiant", "shiny",
        "dark", "shadow", "mystic",
        "soft", "smooth",
        "warm", "cozy", "sunny",
        "fresh", "breezy",
        "quiet", "peaceful", "serene",
        "active", "lively", "energetic",
        "exciting", "thrilling", "amazing",
        "sad", "melancholy", "blue"
    }
    return word.lower() in adjectives


def _prioritize_nouns(keywords: List[str]) -> List[str]:
    """명사를 우선적으로 선택하도록 키워드 재배열 (형용사끼리만 조합되는 것 방지)"""
    nouns = []
    adjectives = []
    
    for kw in keywords:
        if _is_adjective(kw):
            adjectives.append(kw)
        else:
            nouns.append(kw)
    
    # 명사가 있으면 명사를 우선, 형용사는 보조로
    if nouns:
        # 명사와 형용사를 적절히 섞되, 명사 우선
        # 명사가 있으면 최소 1개 이상은 명사를 포함하도록
        result = nouns.copy()
        if adjectives and len(result) < 3:
            # 형용사는 최대 1개만 추가 (명사 우선)
            if random.choice([True, True, False]):  # 67% 확률로 형용사 추가
                result.append(random.choice(adjectives))
        return result
    else:
        # 형용사만 있으면 어쩔 수 없이 형용사만 사용
        return adjectives


def _reverse_string(word: str) -> str:
    """문자열을 거꾸로 뒤집기"""
    return word[::-1]


def _create_english_name(first_keyword: str, other_keywords: List[str]) -> str:
    """영어 키워드를 자연스러운 캐릭터 이름으로 변형 (첫 번째 키워드 필수 포함)"""
    if not first_keyword:
        return ""
    
    # 첫 번째 키워드는 항상 포함
    # 나머지 키워드 중에서 추가 선택
    if not other_keywords:
        # 다른 키워드가 없으면 첫 번째 키워드만 사용
        all_keywords = [first_keyword]
    else:
        # 형용사만 조합되지 않도록 명사 우선 선택 (첫 번째 키워드 제외)
        prioritized_others = _prioritize_nouns(other_keywords)
        
        # 나머지 키워드 중 1-2개 선택 (첫 번째 키워드 + 나머지 1-2개 = 총 2-3개)
        use_others_count = random.choice([1, 1, 2])
        selected_others = random.sample(prioritized_others, min(use_others_count, len(prioritized_others)))
        
        # 첫 번째 키워드와 선택된 다른 키워드들을 합침
        all_keywords = [first_keyword] + selected_others
    
    selected = all_keywords
    
    # 자연스러운 영어 조합 전략
    strategy = random.choice([
        "compound_fusion",      # 합성어 융합
        "character_style",      # 캐릭터 이름 스타일
        "witty_combination",    # 위트 있는 조합
        "smooth_flow",          # 부드러운 흐름
        "creative_mix",         # 창의적 혼합
        "reverse_creative"      # 거꾸로 배열하는 창의적 조합
    ])
    
    if strategy == "compound_fusion":
        # 합성어처럼 자연스럽게 융합
        if len(selected) >= 2:
            word1 = selected[0]
            word2 = selected[1]
            
            # 각 단어의 일부를 추출하여 합성
            if len(word1) > 4:
                part1 = word1[:len(word1)//2 + 1] if random.choice([True, False]) else word1[-len(word1)//2:]
            else:
                part1 = word1
            
            if len(word2) > 4:
                part2 = word2[:len(word2)//2 + 1] if random.choice([True, False]) else word2[-len(word2)//2:]
            else:
                part2 = word2
            
            # 순서 결정
            if random.choice([True, False]):
                result = part1 + part2
            else:
                result = part2 + part1
            
            return result.lower()
        return selected[0].lower()
    
    elif strategy == "character_style":
        # 캐릭터 이름 스타일: 하나는 전체, 하나는 부분
        main = selected[0].lower()
        if len(selected) > 1:
            other = selected[1].lower()
            if len(other) > 3:
                part = other[:3] if random.choice([True, False]) else other[-3:]
            else:
                part = other
            
            if random.choice([True, False]):
                return part + main
            else:
                return main + part
        return main
    
    elif strategy == "witty_combination":
        # 위트 있는 조합: 각 키워드의 일부를 창의적으로 (첫 번째 키워드 필수 포함)
        # 첫 번째 키워드 (selected[0]) 처리
        first_word = selected[0]
        first_part = ""
        if len(first_word) <= 3:
            first_part = first_word
        elif len(first_word) <= 5:
            # 앞이나 뒤에서 2-3자 추출
            extract_len = random.randint(2, 3)
            if random.choice([True, False]):
                first_part = first_word[:extract_len]
            else:
                first_part = first_word[-extract_len:]
        else:
            # 중간 부분도 고려
            choice = random.choice([0, 1, 2])
            if choice == 0:
                first_part = first_word[:3]
            elif choice == 1:
                first_part = first_word[-3:]
            else:
                mid = len(first_word) // 2
                first_part = first_word[mid-1:mid+2]
        
        # 다른 키워드 처리
        other_parts = []
        for k in selected[1:]:
            if len(k) <= 3:
                other_parts.append(k)
            elif len(k) <= 5:
                extract_len = random.randint(2, 3)
                if random.choice([True, False]):
                    other_parts.append(k[:extract_len])
                else:
                    other_parts.append(k[-extract_len:])
            else:
                choice = random.choice([0, 1, 2])
                if choice == 0:
                    other_parts.append(k[:3])
                elif choice == 1:
                    other_parts.append(k[-3:])
                else:
                    mid = len(k) // 2
                    other_parts.append(k[mid-1:mid+2])
        
        # 첫 번째 키워드를 포함하여 조합 (순서는 랜덤하되 첫 번째 키워드는 항상 포함)
        all_parts = [first_part] + other_parts
        random.shuffle(all_parts)
        return "".join(all_parts)
    
    elif strategy == "smooth_flow":
        # 부드러운 흐름: 발음이 좋게 (첫 번째 키워드 필수 포함)
        if len(selected) == 1:
            return selected[0].lower()
        
        # 첫 번째 키워드 처리
        first_word = selected[0]
        first_part = ""
        if len(first_word) <= 4:
            first_part = first_word
        else:
            extract_len = random.randint(3, 4)
            if random.choice([True, False]):
                first_part = first_word[:extract_len]
            else:
                first_part = first_word[-extract_len:]
        
        # 다른 키워드 처리
        other_parts = []
        for k in selected[1:]:
            if len(k) <= 4:
                other_parts.append(k)
            else:
                extract_len = random.randint(3, 4)
                if random.choice([True, False]):
                    other_parts.append(k[:extract_len])
                else:
                    other_parts.append(k[-extract_len:])
        
        # 첫 번째 키워드를 포함하여 조합
        all_parts = [first_part] + other_parts
        random.shuffle(all_parts)
        result = "".join(all_parts)
        
        # 부드러운 끝맺음
        if len(result) < 7 and random.choice([True, False]):
            smooth_endings = ["y", "ie", ""]
            ending = random.choice(smooth_endings)
            if ending:
                result = result + ending
        
        return result
    
    elif strategy == "reverse_creative":
        # 거꾸로 배열하는 창의적 조합
        if len(selected) >= 2:
            word1 = selected[0].lower()
            word2 = selected[1].lower()
            
            # 각 단어의 일부 추출
            if len(word1) > 4:
                part1 = word1[:3] if random.choice([True, False]) else word1[-3:]
            else:
                part1 = word1
            
            if len(word2) > 4:
                part2 = word2[:3] if random.choice([True, False]) else word2[-3:]
            else:
                part2 = word2
            
            # 거꾸로 배열할지 결정
            if random.choice([True, False, False]):  # 33% 확률로 거꾸로
                # 하나를 거꾸로
                which_reverse = random.choice([0, 1, 2])
                if which_reverse == 0:
                    part1 = _reverse_string(part1)
                elif which_reverse == 1:
                    part2 = _reverse_string(part2)
                else:
                    # 둘 다 일부만 거꾸로
                    if len(part1) >= 2:
                        part1 = _reverse_string(part1[:2]) + part1[2:]
                    if len(part2) >= 2:
                        part2 = _reverse_string(part2[:2]) + part2[2:]
            
            # 조합
            if random.choice([True, False]):
                result = part1 + part2
            else:
                result = part2 + part1
            
            return result
        return selected[0].lower()
    
    else:  # creative_mix
        # 창의적 혼합
        main = selected[0].lower()
        others = selected[1:] if len(selected) > 1 else []
        
        if others:
            extracted = []
            for k in others[:2]:
                if len(k) <= 2:
                    extracted.append(k)
                else:
                    extract_len = random.randint(2, min(3, len(k)))
                    if random.choice([True, False]):
                        extracted.append(k[:extract_len])
                    else:
                        extracted.append(k[-extract_len:])
            
            if random.choice([True, False]):
                return "".join(extracted) + main
            else:
                return main + "".join(extracted)
        
        return main


def _generate_aesthetic_nickname(first_keyword: str, other_keywords: List[str]) -> str:
    """심미적이고 예술적인 스타일의 닉네임 생성"""
    base = _create_english_name(first_keyword, other_keywords)
    
    # 심미적인 접미사
    aesthetic_endings = ["y", "ie", "er", ""]
    if random.choice([True, False, False]) and len(base) < 11:
        ending = random.choice(aesthetic_endings)
        if ending:
            base = base + ending
    
    return base


def _generate_cute_nickname(first_keyword: str, other_keywords: List[str]) -> str:
    """귀여운 스타일의 닉네임 생성"""
    base = _create_english_name(first_keyword, other_keywords)
    
    # 귀여운 접미사
    cute_endings = ["y", "ie", "ee", "ie", ""]
    if random.choice([True, True, False]) and len(base) < 11:
        ending = random.choice(cute_endings)
        if ending:
            base = base + ending
    
    return base


def _generate_game_nickname(first_keyword: str, other_keywords: List[str]) -> str:
    """게임 스타일의 닉네임 생성"""
    base = _create_english_name(first_keyword, other_keywords)
    
    # 게임 스타일 접미사 (선택적)
    game_suffixes = ["", "er", "or", ""]
    if random.choice([True, False]) and len(base) < 10:
        suffix = random.choice(game_suffixes)
        if suffix:
            base = base + suffix
    
    return base


def _generate_professional_nickname(first_keyword: str, other_keywords: List[str]) -> str:
    """전문적이고 깔끔한 스타일의 닉네임 생성"""
    base = _create_english_name(first_keyword, other_keywords)
    
    # 전문적인 느낌: 깔끔하게
    if random.choice([False, False, True]) and len(base) < 11:
        professional_endings = ["er", ""]
        ending = random.choice(professional_endings)
        base = base + ending
    
    return base


def _generate_creative_nickname(first_keyword: str, other_keywords: List[str]) -> str:
    """창의적인 기본 스타일의 닉네임 생성"""
    base = _create_english_name(first_keyword, other_keywords)
    
    # 창의적인 변형
    if random.choice([True, False]) and len(base) < 11:
        creative_endings = ["y", "ie", "er", ""]
        ending = random.choice(creative_endings)
        if ending:
            base = base + ending
    
    return base
