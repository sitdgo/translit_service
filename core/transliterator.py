class Transliterator:
    def __init__(self):
        # Хэш-таблица для быстрого поиска O(1)
        self.vocab = {
            'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd', 'е': 'e', 'ё': 'yo',
            'ж': 'zh', 'з': 'z', 'и': 'i', 'й': 'y', 'к': 'k', 'л': 'l', 'м': 'm',
            'н': 'n', 'о': 'o', 'п': 'p', 'р': 'r', 'с': 's', 'т': 't', 'у': 'u',
            'ф': 'f', 'х': 'h', 'ц': 'ts', 'ч': 'ch', 'ш': 'sh', 'щ': 'sch',
            'ъ': '', 'ы': 'y', 'ь': '', 'э': 'e', 'ю': 'yu', 'я': 'ya'
        }

    def translate(self, text: str) -> str:
        # Сложность O(n), где n - длина строки
        result = []
        for char in text:
            lower_char = char.lower()
            trans = self.vocab.get(lower_char, char)  # Сохраняем знаки препинания и латиницу

            if char.isupper():
                result.append(trans.capitalize())
            else:
                result.append(trans)

        return "".join(result)
