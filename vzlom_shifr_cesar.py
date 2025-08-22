reference_freq = {
    'о': 0.09, 'а': 0.08, 'е': 0.07, 'и': 0.06, 'н': 0.06, 
    'т': 0.05, 'с': 0.05, 'р': 0.04, 'в': 0.04, 'л': 0.04,
    'к': 0.03, 'м': 0.03, 'д': 0.03, 'п': 0.03, 'у': 0.03,
    'я': 0.02, 'ы': 0.02, 'ь': 0.02, 'г': 0.02, 'з': 0.02,
    'б': 0.02, 'ч': 0.02, 'й': 0.01, 'х': 0.01, 'ж': 0.01,
    'ш': 0.01, 'ю': 0.01, 'ц': 0.01, 'щ': 0.01, 'э': 0.01,
    'ф': 0.01, 'ъ': 0.01, 'ё': 0.01
}

common_words = {"и", "в", "не", "на", "я", "бы", "с", "по", "что", "это", "как", "но", "он", "а", "то", "все", "она", "так", "его", "из", "у", "к", "за", "мы", "вы", "от", "ей", "о", "же", "ну", "вот", "ни", "до", "во", "ты", "их", "чем", "при", "да", "там", "им", "где", "есть", "для", "уж", "без", "над", "даже", "со", "раз", "под", "ли", "себя", "тем", "нее", "сам", "ним", "тот", "тем", "чем", "вдруг", "опять", "уже", "себе", "ним", "какой", "тогда", "потом", "здесь", "всегда", "иногда", "очень", "только", "после", "этот", "который", "чтобы"}

alphabet = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
alphabet_set = set(alphabet)

ciphertext = input("Введите зашифрованный текст: ").lower()
print("\n" + "="*50)
print("Начинаем взлом...")
print("="*50)

all_results = []

for key in range(1, len(alphabet)):
    decrypted_text = ''
    letter_count = 0
    freq_dict = {letter: 0 for letter in alphabet}
    
    for char in ciphertext:
        if char in alphabet_set:
            index = (alphabet.index(char) - key) % len(alphabet)
            decrypted_char = alphabet[index]
            decrypted_text += decrypted_char
            freq_dict[decrypted_char] += 1
            letter_count += 1
        else:
            decrypted_text += char
    
    if letter_count == 0:
        score = 0
        all_results.append((key, decrypted_text, score))
        continue
    
    freq_score = 0
    for letter in alphabet:
        actual_freq = freq_dict[letter] / letter_count
        expected_freq = reference_freq.get(letter, 0)
        freq_score += 1 - abs(actual_freq - expected_freq)
    
    words_score = 0
    words = decrypted_text.split()
    total_words = len(words)
    
    if total_words > 0:
        found_common = 0
        for word in words:
            clean_word = ''.join(char for char in word if char in alphabet_set)
            if clean_word in common_words and len(clean_word) > 1:
                found_common += 1
        
        words_score = (found_common / total_words) * 10
    
    bigram_penalty = 0
    impossible_bigrams = {'ъь', 'ьъ', 'ыъ', 'ъы', 'ёъ', 'ъё', 'ыё', 'ёы', 'йъ', 'ъй', 'ьь', 'ъъ'}
    
    for i in range(len(decrypted_text) - 1):
        bigram = decrypted_text[i:i+2]
        if bigram in impossible_bigrams:
            bigram_penalty += 5  
    
    total_score = (freq_score * 0.6) + (words_score * 2.0) - bigram_penalty
    
    all_results.append((key, decrypted_text, total_score))

all_results.sort(key=lambda x: x[2], reverse=True)

print("\nТОП-3 самых вероятных варианта:")
print("="*50)

for i, (key, text, score) in enumerate(all_results[:3], 1):
    print(f"\n--- ВАРИАНТ #{i} (Оценка: {score:.2f}) ---")
    print(f"Предполагаемый ключ: {key}")
    print(f"Расшифрованный текст: {text}")

show_all = input("\nПоказать все варианты? (y/n): ").lower()
if show_all == 'y':
    print("\n" + "="*50)
    print("ВСЕ ВАРИАНТЫ (от лучшего к худшему):")
    print("="*50)
    
    for i, (key, text, score) in enumerate(all_results, 1):
        print(f"\n--- Вариант {i:2d} --- Ключ: {key:2d} --- Оценка: {score:6.2f} ---")
        print(text)