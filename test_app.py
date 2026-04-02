import unittest

from app import app
from core.transliterator import Transliterator


class TestTransliterationApp(unittest.TestCase):

    def setUp(self):
        # Настройка перед каждым тестом
        self.transliterator = Transliterator()
        self.client = app.test_client()

    def test_transliterator_logic(self):
        # Тестируем класс-переводчик напрямую
        self.assertEqual(self.transliterator.translate("вода"), "voda")
        self.assertEqual(self.transliterator.translate("Апишка"), "Apishka")
        self.assertEqual(self.transliterator.translate("Hello 123"), "Hello 123")

    def test_api_endpoint(self):
        # Тестируем HTTP POST запрос
        response = self.client.post('/api', json={"data": "апишка"})
        self.assertEqual(response.status_code, 200)

        json_data = response.get_json()
        self.assertEqual(json_data['status'], 'success')
        self.assertEqual(json_data['data'], 'apishka')


if __name__ == '__main__':
    unittest.main()
