"""
persona.py  --  YOUR BOT'S PERSONALITY LIVES HERE.

This file is only data: a name, phrases, and word lists. You will edit it in
every stage. The more creative you get here, the more your bot feels like a
real character (a sarcastic coach? a pirate? a robot who loves pizza?).

Other files borrow this data with an import, like:
    from persona import BOT_NAME
"""

# ---------------------------------------------------------------------------
# BASICS
# ---------------------------------------------------------------------------
BOT_NAME = "Dr. Byte"  # TODO: rename your bot!

GREETING = "Hello, I am {name}. Tell me what is on your mind."
FAREWELL = "Goodbye. It was nice talking with you."

# ---------------------------------------------------------------------------
# STAGE 2: topic words and the replies the bot can choose from.
# Format:  "word the user types": ["reply 1", "reply 2", ...]
# TODO: add at least 5 topics of your own!
# ---------------------------------------------------------------------------
RESPONSES = {
    "school": [
        "What part of school is on your mind?",
        "Is school getting easier or harder lately?",
        "Tell me about your favorite class. Or your least favorite.",
    ],
    "family": [
        "Tell me more about your family.",
        "How do you get along with your family?",
        "Who in your family do you talk to the most?",
    ],
    "sports": [
        "What do you love most about playing sports?",
        "Do you play better alone or with a team?",
        "What is the hardest part of training?",
    ],
    "sad": [
        "I am sorry you feel that way. What happened?",
        "When did you start feeling sad?",
        "Is there anything that usually cheers you up?",
    ],
    "happy": [
        "That is great! What made you happy?",
        "Tell me more about what is going well.",
    ],
    "computer": [
        "Do you like working with computers?",
        "What would you build if you could build anything?",
    ],
    "food": [
        "What is your favorite meal?",
        "Do you cook, or do you just eat?",
    ],
    "friends": [
        "What do you like most about your friends?",
        "Do your friends feel the same way?",
    ],
    "music": [
        "What kind of music do you enjoy listening to?",
        "Is there a song you have been playing a lot lately?",
        "Do you prefer listening to music alone or with other people?",
    ],
    "games": [
        "What games have you been playing lately?",
        "Do you prefer playing games solo or with friends?",
        "What makes a game really fun for you?",
    ],
    "art": [
        "What kind of art do you like to make or look at?",
        "Is there an artist whose work you enjoy?",
        "What would you like to create if you had all the time you needed?",
    ],
    "travel": [
        "Where would you like to travel someday?",
        "What is the best place you have visited?",
        "Do you prefer relaxing trips or adventurous ones?",
    ],
    "pets": [
        "Do you have a pet, or would you like one?",
        "What kind of animal would make your ideal pet?",
        "What do you enjoy most about spending time with animals?",
    ],
}

DEFAULT_RESPONSES = [
    "Please go on.",
    "I see. Tell me more.",
    "Interesting. Why do you say that?",
    "How does that make you feel?",
]

# ---------------------------------------------------------------------------
# STAGE 3: words too boring to "riff" on, and templates to riff with.
# {word} gets replaced by the important word the bot found.
# TODO: add more stop words and at least 5 templates of your own.
# ---------------------------------------------------------------------------
STOP_WORDS = {
    "a", "an", "the", "and", "or", "but", "so", "if", "of", "to", "in", "on",
    "at", "for", "with", "about", "as", "by", "from", "up", "out",
    "i", "me", "my", "mine", "you", "your", "we", "our", "they", "them",
    "he", "she", "it", "its", "his", "her", "this", "that", "these", "those",
    "am", "is", "are", "was", "were", "be", "been", "do", "does", "did",
    "have", "has", "had", "will", "would", "can", "could", "just", "very",
    "really", "not", "no", "yes", "like", "get", "got", "im", "dont", "its",
    "what", "when", "why", "how", "who", "there", "here", "then", "than",
    "actually", "basically", "kind", "sort", "stuff", "thing", "things",
    "okay", "well", "maybe", "perhaps", "anyway",
}

RIFF_TEMPLATES = [
    "Tell me more about {word}.",
    "Why does {word} matter to you?",
    "How does {word} make you feel?",
    "What comes to mind when you think about {word}?",
    "Let's talk about {word}. What happened?",
    "Is {word} something you think about often?",
    "Diagnostic scan: what stands out to you about {word}?",
    "My circuits are curious about {word}. What should I know?",
    "Let's run a thought experiment about {word}.",
    "If {word} were a data point, what would it tell us?",
    "Dr. Byte's analysis needs more details about {word}.",
]

# ---------------------------------------------------------------------------
# STAGE 4: pronoun swapping, and groups of related words.
# ---------------------------------------------------------------------------
REFLECTIONS = {
    "i": "you",
    "me": "you",
    "my": "your",
    "mine": "yours",
    "myself": "yourself",
    "am": "are",
    "you": "I",
    "your": "my",
    "are": "am",
}

# Each topic (a key from RESPONSES) lists words that should ALL trigger it.
# This is a hand-made version of "words that mean similar things".
# TODO: add more words to every group, and add groups for your new topics.
TOPIC_GROUPS = {
    "family": [
        "family", "mom", "mother", "dad", "father", "parents", "sister", "brother",
        "grandma", "grandpa", "cousin", "aunt", "uncle",
    ],
    "school": [
        "school", "homework", "teacher", "class", "test", "exam", "grade", "grades",
        "classroom", "student", "students", "lesson", "assignment",
    ],
    "sports": [
        "sports", "wrestling", "soccer", "football", "practice", "game", "team", "coach",
        "basketball", "baseball", "tennis", "volleyball", "running",
    ],
    "sad": [
        "sad", "unhappy", "upset", "down", "gloomy", "miserable",
        "lonely", "crying", "tearful", "heartbroken", "disappointed",
    ],
    "happy": [
        "happy", "excited", "glad", "cheerful", "thrilled",
        "joyful", "delighted", "content", "pleased", "grateful",
    ],
    "computer": [
        "computer", "code", "coding", "python", "laptop", "program", "robot",
        "software", "hardware", "keyboard", "mouse", "screen",
    ],
    "food": [
        "food", "pizza", "hungry", "dinner", "lunch", "snack", "cooking",
        "meal", "breakfast", "dessert", "recipe", "restaurant",
    ],
    "friends": [
        "friends", "friend", "buddy", "classmates",
        "pal", "bestie", "companion", "friendship", "hangout",
    ],
    "music": [
        "music", "song", "songs", "singer", "band", "album", "melody", "guitar",
    ],
    "games": [
        "games", "gaming", "videogame", "console", "controller", "arcade", "gameplay",
    ],
    "art": [
        "art", "drawing", "painting", "sketch", "sculpture", "gallery", "artist", "crafts",
    ],
    "travel": [
        "travel", "trip", "vacation", "journey", "destination", "country", "abroad",
    ],
    "pets": [
        "pets", "pet", "dog", "cat", "puppy", "kitten", "animal", "hamster",
    ],
}
