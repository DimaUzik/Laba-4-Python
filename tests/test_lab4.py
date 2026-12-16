import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from lab4 import (
    find_substring, replace_substring, split_text,
    format_string_f, format_string_method,
    extract_emails, validate_phone_number, extract_hashtags, extract_mentions,
    count_words, count_sentences, word_frequency,
    extract_crypto_names, extract_temperatures, extract_humidity, extract_wind_speed,
)

WEATHER = "Київ: температура -3°C, вологість 82%, вітер 5 м/с. Львів: температура 1.5°C, вологість 76%, вітер 18 км/год."


class TestTextAnalyzer(unittest.TestCase):
    def test_find_substring(self):
        self.assertEqual(find_substring("Hello, world!", "world"), 7)

    def test_replace_substring(self):
        self.assertEqual(replace_substring("Hello, world!", "world", "Python"), "Hello, Python!")

    def test_split_text(self):
        self.assertEqual(split_text("Hello, world!", ", "), ["Hello", "world!"])

    def test_format_string_f(self):
        self.assertEqual(format_string_f("Alice", 30), "Мене звати Alice і мені 30 років.")

    def test_format_string_method(self):
        self.assertEqual(format_string_method("Bob", 25), "Мене звати Bob і мені 25 років.")

    def test_extract_emails(self):
        text = "Contact us at info@example.com or support@test.com"
        self.assertEqual(extract_emails(text), ["info@example.com", "support@test.com"])

    def test_validate_phone_number(self):
        self.assertTrue(validate_phone_number("+380123456789"))
        self.assertFalse(validate_phone_number("12345"))

    def test_extract_hashtags(self):
        self.assertEqual(extract_hashtags("I love #Python and #Programming"), ["#Python", "#Programming"])

    def test_extract_mentions(self):
        self.assertEqual(extract_mentions("Hello @user1 and @user2"), ["@user1", "@user2"])

    def test_count_words(self):
        self.assertEqual(count_words("This is a test sentence."), 5)

    def test_count_sentences(self):
        self.assertEqual(count_sentences("This is one. This is two! Is this three?"), 3)

    def test_word_frequency(self):
        self.assertEqual(word_frequency("a b a").most_common(1), [("a", 2)])

    def test_extract_crypto_names(self):
        self.assertEqual(extract_crypto_names("Економіка на крипто-кредитах NTCoin, курс 1 NTC = 1000 USD."), ["NTCoin"])

    def test_extract_temperatures(self):
        self.assertEqual(extract_temperatures(WEATHER), [-3.0, 1.5])

    def test_extract_humidity(self):
        self.assertEqual(extract_humidity(WEATHER), [82.0, 76.0])

    def test_extract_wind_speed(self):
        self.assertEqual(extract_wind_speed(WEATHER), [5.0, 5.0])


if __name__ == '__main__':
    unittest.main(verbosity=2)
