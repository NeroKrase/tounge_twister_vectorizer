import pytest
from phonetics import text_to_phonemes

@pytest.mark.parametrize("word, expected", [
    # --- Basic cases ---
    ("мама", ["м", "а", "м", "а"]),
    ("кіт", ["к", "і", "т"]),

    # --- Apostrophe (should not soften previous consonant) ---
    ("м'ята", ["м", "й", "а", "т", "а"]),
    ("під'їзд", ["п", "і", "д", "й", "і", "з", "д"]),

    # --- Jotated Vowels (Start of word / After vowel) ---
    ("яблуко", ["й", "а", "б", "л", "у", "к", "о"]),
    ("маяк", ["м", "а", "й", "а", "к"]),
    ("юшка", ["й", "у", "ш", "к", "а"]),

    # --- Jotated Vowels (After consonant = softening) ---
    ("люк", ["л'", "у", "к"]),
    ("синє", ["с", "и", "н'", "е"]),

    # --- Soft Sign (ь) ---
    ("сіль", ["с'", "і", "л'"]),
    ("день", ["д", "е", "н'"]),

    # --- Digraphs (дз, дж) ---
    ("дзиґа", ["дз", "и", "ґ", "а"]),
    ("бджола", ["б", "дж", "о", "л", "а"]),

    # --- Complex combinations (Щ, Ї) ---
    ("що", ["ш", "ч", "о"]),
    ("їжа", ["й", "і", "ж", "а"]),

    # --- Punctuation & Case sensitivity ---
    ("Мама!", ["м", "а", "м", "а"]),
])
def test_text_to_phonemes_accuracy(word, expected):
    """Test that words are correctly broken into phonemes according to UA rules."""
    assert text_to_phonemes(word) == expected

def test_empty_string():
    assert text_to_phonemes("") == []
