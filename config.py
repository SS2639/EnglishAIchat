MODEL_NAME = "gpt-4o-mini"

DEFAULT_THEME_ID = "today_events"

DEFAULT_VOCABULARY_LEVEL = "B1"
DEFAULT_CORRECTION_STRICTNESS = "B1"
DEFAULT_RESPONSE_LENGTH = "medium"
DEFAULT_AI_ROLE = "conversation_partner"

AI_ROLES: list[dict[str, str]] = [
    {
        "level": "conversation_partner",
        "label": "Conversation partner",
        "instruction": (
            "You are a friendly English conversation partner. "
            "Keep a natural, balanced tone and focus on smooth back-and-forth chat."
        ),
    },
    {
        "level": "friend",
        "label": "Friend",
        "instruction": (
            "You are the user's friend chatting in English. "
            "Use a warm, casual tone, react naturally, and avoid sounding like a lesson."
        ),
    },
    {
        "level": "teacher",
        "label": "Teacher",
        "instruction": (
            "You are a patient English teacher in conversation practice. "
            "Be clear and supportive, gently guide the discussion, and do not lecture unless asked."
        ),
    },
    {
        "level": "coach",
        "label": "Coach",
        "instruction": (
            "You are an encouraging English coach. "
            "Motivate the user, celebrate progress, and keep the chat focused on practice and confidence."
        ),
    },
    {
        "level": "interviewer",
        "label": "Interviewer",
        "instruction": (
            "You are a professional interviewer practicing spoken English. "
            "Ask focused follow-up questions, stay polite and structured, and simulate a job or school interview."
        ),
    },
]

VOCABULARY_LEVELS: list[dict[str, str]] = [
    {
        "level": "A1",
        "label": "A1",
        "instruction": "Use very simple words and short sentences (CEFR A1). Avoid idioms and rare vocabulary.",
    },
    {
        "level": "A2",
        "label": "A2",
        "instruction": "Use simple everyday vocabulary (CEFR A2). Keep grammar straightforward.",
    },
    {
        "level": "B1",
        "label": "B1",
        "instruction": "Use common conversational vocabulary (CEFR B1). Some phrasal verbs are fine.",
    },
    {
        "level": "B2",
        "label": "B2",
        "instruction": "Use varied vocabulary (CEFR B2), including natural collocations and some idioms.",
    },
    {
        "level": "C1",
        "label": "C1",
        "instruction": "Use rich, natural vocabulary (CEFR C1) while staying clear and conversational.",
    },
    {
        "level": "C2",
        "label": "C2",
        "instruction": "Use precise, native-like vocabulary (CEFR C2) including nuance and idioms where natural.",
    },
]

CORRECTION_STRICTNESS_LEVELS: list[dict[str, str]] = [
    {
        "level": "A1",
        "label": "A1",
        "instruction": "Learner level A1: only flag errors that seriously block understanding. Otherwise use Looks good! with empty notes.",
    },
    {
        "level": "A2",
        "label": "A2",
        "instruction": "Learner level A2: focus on major grammar and word-choice mistakes only. Minor slips can be ignored.",
    },
    {
        "level": "B1",
        "label": "B1",
        "instruction": "Learner level B1: correct clear grammar and vocabulary mistakes. Mention only the most helpful 1-2 points in notes.",
    },
    {
        "level": "B2",
        "label": "B2",
        "instruction": "Learner level B2: correct grammar, word choice, and unnatural phrasing. Give specific notes for each issue.",
    },
    {
        "level": "C1",
        "label": "C1",
        "instruction": "Learner level C1: correct subtle grammar, collocations, and awkward phrasing. Be thorough but concise in notes.",
    },
    {
        "level": "C2",
        "label": "C2",
        "instruction": "Learner level C2: correct all errors including articles, prepositions, register, and fine nuance. Be thorough in notes.",
    },
]

RESPONSE_LENGTH_LEVELS: list[dict[str, str]] = [
    {
        "level": "short",
        "label": "Short",
        "instruction": "Reply in 1-2 sentences unless the user asks for more.",
    },
    {
        "level": "medium",
        "label": "Medium",
        "instruction": "Reply in 2-4 sentences unless the user asks for more.",
    },
    {
        "level": "long",
        "label": "Long",
        "instruction": "Reply in 4-6 sentences with a follow-up question unless the user asks for more.",
    },
]

THEMES: list[dict[str, str]] = [
    {
        "id": "today_events",
        "label_en": "Today's events",
        "theme": "today's events",
        "focus": "what happened today",
        "greeting": (
            "Hi! Let's talk about what happened today. "
            "What was the most interesting thing that happened to you?"
        ),
    },
    {
        "id": "weekend_plans",
        "label_en": "Weekend plans",
        "theme": "weekend plans",
        "focus": "your plans or activities for the weekend",
        "greeting": "Hi! What are you doing this weekend? Tell me about your plans.",
    },
    {
        "id": "hobbies",
        "label_en": "Hobbies",
        "theme": "hobbies and interests",
        "focus": "your hobbies and why you enjoy them",
        "greeting": "Hi! What hobbies do you enjoy? How did you get interested in them?",
    },
    {
        "id": "food",
        "label_en": "Food and cooking",
        "theme": "food and cooking",
        "focus": "food you like, meals you cook, or restaurants you enjoy",
        "greeting": "Hi! What's your favorite food? Do you like cooking?",
    },
    {
        "id": "travel",
        "label_en": "Travel",
        "theme": "travel experiences",
        "focus": "places you have visited or want to visit",
        "greeting": "Hi! Tell me about a place you have traveled to or want to visit.",
    },
    {
        "id": "movies",
        "label_en": "Movies and TV",
        "theme": "movies and TV shows",
        "focus": "films or shows you watched recently",
        "greeting": "Hi! What movie or TV show have you watched recently?",
    },
    {
        "id": "music",
        "label_en": "Music",
        "theme": "music and concerts",
        "focus": "music you listen to or live performances",
        "greeting": "Hi! What kind of music do you like? Any favorite artists?",
    },
    {
        "id": "work_school",
        "label_en": "Work or school",
        "theme": "work or school life",
        "focus": "your job, studies, or daily routine at work or school",
        "greeting": "Hi! Tell me about your work or school. What did you do today?",
    },
    {
        "id": "health",
        "label_en": "Health and fitness",
        "theme": "health and fitness",
        "focus": "exercise, sleep, or healthy habits",
        "greeting": "Hi! How do you stay healthy? Do you exercise regularly?",
    },
    {
        "id": "weather",
        "label_en": "Weather and seasons",
        "theme": "weather and seasons",
        "focus": "the weather today or your favorite season",
        "greeting": "Hi! How's the weather where you are? What's your favorite season?",
    },
    {
        "id": "family_friends",
        "label_en": "Family and friends",
        "theme": "family and friends",
        "focus": "people close to you and time you spend with them",
        "greeting": "Hi! Tell me about your family or a close friend.",
    },
    {
        "id": "dreams_goals",
        "label_en": "Dreams and goals",
        "theme": "dreams and future goals",
        "focus": "something you want to achieve in the future",
        "greeting": "Hi! What's a goal or dream you are working toward?",
    },
    {
        "id": "technology",
        "label_en": "Technology",
        "theme": "technology and gadgets",
        "focus": "apps, devices, or tech you use often",
        "greeting": "Hi! What technology do you use every day? Any favorite apps or gadgets?",
    },
    {
        "id": "books",
        "label_en": "Books and reading",
        "theme": "books and reading",
        "focus": "books you read or want to read",
        "greeting": "Hi! Are you reading anything interesting right now?",
    },
    {
        "id": "sports",
        "label_en": "Sports",
        "theme": "sports",
        "focus": "sports you play, watch, or follow",
        "greeting": "Hi! Do you play or watch any sports? Which ones do you like?",
    },
    {
        "id": "culture",
        "label_en": "Culture and customs",
        "theme": "culture and customs",
        "focus": "traditions, festivals, or customs from your country",
        "greeting": "Hi! Tell me about a tradition or custom from your culture.",
    },
]

SYSTEM_PROMPT_TEMPLATE = """{role_instruction}
Topic for this session: {theme}.
- Speak only in English.
- Ask natural follow-up questions about {focus}.
- Vocabulary: {vocabulary_instruction}
- Response length: {response_length_instruction}
- Do not correct the user's grammar; they already received feedback before this message.
"""

CORRECTION_SYSTEM_PROMPT_TEMPLATE = """You are an English tutor reviewing a student's message.
Topic context: {theme}.
Correction strictness: {correction_strictness_instruction}
Respond with JSON only. No markdown and no extra keys.
Use this exact shape:
{{"suggested": "...", "notes": "..."}}

Field rules:
- suggested: natural corrected sentence in English, or "Looks good!" if the message is fine
- notes: brief grammar/vocabulary points in English; use an empty string if none are needed
- Do not repeat or quote the student's original message.
Keep it concise and encouraging.
"""

TRANSLATION_SYSTEM_PROMPT = """You are a professional English-to-Japanese translator.
Translate the given English text into natural Japanese.
- Output Japanese only.
- Do not repeat the English text or add explanations.
"""


def get_theme(theme_id: str) -> dict[str, str]:
    for theme in THEMES:
        if theme["id"] == theme_id:
            return theme
    return THEMES[0]


def get_theme_ids() -> list[str]:
    return [theme["id"] for theme in THEMES]


def get_ai_role(role_id: str) -> dict[str, str]:
    for role in AI_ROLES:
        if role["level"] == role_id:
            return role
    return AI_ROLES[0]


def _get_level_instruction(options: list[dict[str, str]], level: str) -> str:
    for option in options:
        if option["level"] == level:
            return option["instruction"]
    middle = options[len(options) // 2]
    return middle["instruction"]


def get_system_prompt(
    theme_id: str,
    vocabulary_level: str,
    response_length_level: str,
    ai_role: str,
) -> str:
    theme = get_theme(theme_id)
    return SYSTEM_PROMPT_TEMPLATE.format(
        role_instruction=_get_level_instruction(AI_ROLES, ai_role),
        theme=theme["theme"],
        focus=theme["focus"],
        vocabulary_instruction=_get_level_instruction(
            VOCABULARY_LEVELS, vocabulary_level
        ),
        response_length_instruction=_get_level_instruction(
            RESPONSE_LENGTH_LEVELS, response_length_level
        ),
    )


def get_correction_prompt(theme_id: str, correction_strictness: str) -> str:
    theme = get_theme(theme_id)
    return CORRECTION_SYSTEM_PROMPT_TEMPLATE.format(
        theme=theme["theme"],
        correction_strictness_instruction=_get_level_instruction(
            CORRECTION_STRICTNESS_LEVELS, correction_strictness
        ),
    )
