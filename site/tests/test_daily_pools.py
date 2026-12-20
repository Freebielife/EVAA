import unittest
from unittest.mock import patch

import pools


class DailyPoolsTests(unittest.TestCase):
    def setUp(self):
        for name, value in [('swap_catalog', {'groups': [{'total_count': 0, 'pools': []}], 'top': []}), ('by_address', ([], []))]:
            mock = patch.object(pools, name, return_value=value)
            mock.start()
            self.addCleanup(mock.stop)

    def test_failed_venue_keeps_previous_quantity_and_date(self):
        address = 'EQB3028an_-hZR8PZRuP0PfuLPXryViTKidokEUMXOOeV2X7'
        previous = {'asOf': 100, 'rows': [{'address': address, 'token': pools.NATIVE,
                    'symbol': 'TON', 'dex': 'Ston.fi (V2)', 'liquidityUsd': '12.5'}]}
        with patch.object(pools, 'indexed', side_effect=OSError('offline')), \
             patch.object(pools, 'moon', return_value=[]), \
             patch.object(pools, 'tonco', side_effect=OSError('offline')):
            result = pools.collect(200, previous)
        self.assertEqual(result['rows'][0]['dex'], 'STON.fi')
        self.assertEqual(result['rows'][0]['liquidityUsd'], 12.5)
        self.assertEqual(result['rows'][0]['asOf'], 100)
        self.assertEqual(result['venues']['Moon.cx'], {'asOf': 200, 'complete': True})
        self.assertIn('TONCO', result['failed'])

    def test_unrelated_pair_is_not_attributed_to_evaa(self):
        sides = [{'address': pools.NATIVE, 'symbol': 'TON'},
                 {'address': '-1:' + 'a' * 64, 'symbol': 'Other'}]
        self.assertIsNone(pools.matching(pools.NATIVE, sides, 'Moon.cx', pools.MASTER, 1))
