import csv
import re
import openpyxl

# Оригінальні критерії з alphabet.csv (x3, x4, x5, x6, x7)
PHONEME_COORDS = {
    'а': (2, 0, 0, 0, 0), 'о': (1, 0, 0, 0, 0), 'у': (1, 0, 0, 0, 0),
    'е': (2, 0, 0, 0, 0), 'и': (2, 0, 0, 0, 0), 'і': (2, 0, 0, 0, 0),
    'б': (0, 2, 1, 1, 1), 'в': (0, 1, 1, 2, 1), 'г': (0, 2, 4, 2, 1),
    'ґ': (0, 2, 4, 1, 1), 'д': (0, 2, 3, 1, 1), "д'": (0, 2, 3, 1, 2),
    'з': (0, 2, 3, 2, 1), "з'": (0, 2, 3, 2, 3), 'дз': (0, 2, 3, 4, 1),
    "дз'": (0, 2, 3, 4, 3), 'ж': (0, 2, 3, 2, 1), 'дж': (0, 2, 3, 4, 1),
    'л': (0, 1, 3, 2, 1), "л'": (0, 1, 3, 2, 2), 'м': (0, 1, 2, 3, 1),
    'н': (0, 1, 2, 3, 1), "н'": (0, 1, 2, 3, 2), 'р': (0, 1, 3, 5, 1),
    "р'": (0, 1, 3, 5, 3), 'к': (0, 3, 3, 1, 1), 'п': (0, 3, 1, 1, 1),
    'с': (0, 3, 3, 2, 1), "с'": (0, 3, 3, 2, 3), 'й': (0, 2, 3, 2, 2),
    'т': (0, 3, 3, 1, 1), "т'": (0, 3, 3, 1, 2), 'ц': (0, 3, 3, 4, 1),
    "ц'": (0, 3, 3, 4, 3), 'ш': (0, 3, 3, 2, 1), 'ч': (0, 3, 3, 4, 1),
    'х': (0, 3, 3, 2, 1), 'ф': (0, 3, 1, 2, 1)
}

VOWELS = set("аеиіоуяюєї")

def text_to_phonemes(word: str) -> list[str]:
    """Розбиває слово на фонеми згідно з правилами української мови."""
    word = word.lower()
    phonemes = []
    i = 0

    while i < len(word):
        char = word[i]

        if char in ("'", "’", "ʼ"):
            i += 1
            continue

        if char == 'д' and i + 1 < len(word):
            if word[i+1] == 'з':
                phonemes.append('дз')
                i += 2
                continue
            elif word[i+1] == 'ж':
                phonemes.append('дж')
                i += 2
                continue

        if char == 'щ':
            phonemes.extend(['ш', 'ч'])
        elif char == 'ї':
            phonemes.extend(['й', 'і'])
        elif char in ('я', 'ю', 'є'):
            base_vowel = {'я': 'а', 'ю': 'у', 'є': 'е'}[char]
            if i == 0 or word[i-1] in VOWELS or word[i-1] in ("'", "’", "ʼ"):
                phonemes.extend(['й', base_vowel])
            else:
                if phonemes and not phonemes[-1].endswith("'") and phonemes[-1] != 'й':
                    phonemes[-1] += "'"
                phonemes.append(base_vowel)
        elif char == 'ь':
            if phonemes and not phonemes[-1].endswith("'") and phonemes[-1] != 'й':
                phonemes[-1] += "'"
        elif char == 'і':
            if phonemes and phonemes[-1] not in VOWELS and not phonemes[-1].endswith("'") and phonemes[-1] != 'й':
                phonemes[-1] += "'"
            phonemes.append('і')
        elif char.isalpha():
            phonemes.append(char)
        i += 1

    validated_phonemes = []
    for p in phonemes:
        if p not in PHONEME_COORDS:
            hard_version = p.replace("'", "")
            if hard_version in PHONEME_COORDS:
                validated_phonemes.append(hard_version)
        else:
            validated_phonemes.append(p)

    return validated_phonemes

def process_sentences_to_dict(sentences: list[str]) -> dict[str, list]:
    """Returns a dict: { 'Full Tongue Twister': [ [p, x1, x2, ...], ... ] }"""
    results = {}
    for sentence in sentences:
        words_data = []
        words = re.findall(r'\b\w+\b', sentence.lower())
        global_sound_idx = 1

        for word_idx, word in enumerate(words, start=1):
            phonemes = text_to_phonemes(word)
            word_phonemes = []
            for p in phonemes:
                coords = PHONEME_COORDS.get(p, (0, 0, 0, 0, 0))
                # Data: Phoneme, GlobalIdx, WordIdx, x3-x7
                word_phonemes.append([p, global_sound_idx, word_idx, *coords])
                global_sound_idx += 1

            words_data.append(word_phonemes) # Grouped by word

        results[sentence] = words_data
    return results

def save_as_csv(data_dict: dict, filename: str):
    header = ["Phoneme", "x1", "x2", "x3", "x4", "x5", "x6", "x7"]
    with open(filename, mode='w', encoding='utf-8', newline='') as file:
        writer = csv.writer(file)
        for sentence, words in data_dict.items():
            writer.writerow([f"SENTENCE: {sentence}"]) # Sentence at the top
            writer.writerow(header)

            for word_group in words:
                writer.writerows(word_group)
                writer.writerow([]) # Newline between words

            writer.writerow([]) # Extra newline after the whole tongue twister

def save_as_xlsx(data_dict: dict, filename: str):
    wb = openpyxl.Workbook()
    # Remove default sheet
    wb.remove(wb.active)

    header = ["Phoneme", "x1", "x2", "x3", "x4", "x5", "x6", "x7"]

    for idx, (sentence, words) in enumerate(data_dict.items()):
        # Sheet names have a 31 char limit
        sheet_title = f"Twister_{idx+1}"
        ws = wb.create_sheet(title=sheet_title)

        # First line is the sentence
        ws.append([sentence])
        ws.append(header)

        for word_group in words:
            for row in word_group:
                ws.append(row)
            ws.append([]) # Empty row between words

    wb.save(filename)
