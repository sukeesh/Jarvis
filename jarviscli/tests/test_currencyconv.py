import unittest
from unittest.mock import patch
from Jarvis import Jarvis
from plugins.currency_conv import Currencyconv, _find_currencies

from tests import PluginTest


class CurrencyConvTest(PluginTest):

    def setUp(self):
        _find_currencies.cache_clear()
        self.test = self.load_plugin(Currencyconv)

    def test_get_currency(self):
        self.queue_input('Greece')
        ret = self.test.get_currency(self.jarvis_api, 'Enter a currency', {'GREECE': 'EUR', 'EURO': 'EUR', 'BITCOINS': 'BTC'})
        self.assertEqual(ret, 'EUR')

    def test_find_currencies_is_cached(self):
        with patch('builtins.open', wraps=open) as open_mock:
            first = self.test.find_currencies()
            second = self.test.find_currencies()

        self.assertIs(first, second)
        open_mock.assert_called_once()


if __name__ == '__main__':
    unittest.main()
