"""Offline data and generated artifact consistency tests."""
import base64
import json
from pathlib import Path
import re
import unittest
from build import build

HERE=Path(__file__).resolve().parent

class AtlasTests(unittest.TestCase):
    def test_data(self):
        d=build()
        sites={s['id']:s for s in d['sites']}
        self.assertEqual(len(sites),34)
        self.assertEqual(sum(s['modern'] is not None for s in sites.values()),27)
        self.assertEqual(len(d['tiles']),588)
        for m,count in zip(d['models'],(16,20)):
            self.assertEqual(sum(s['paleo'].get(m,{}).get('66',{}).get('lat_lon') is not None for s in sites.values()),count)
        self.assertIsNone(sites['ER']['paleo'][d['models'][1]]['66']['lat_lon'])
        self.assertEqual(sites['KC']['modern'],sites['KF']['modern'])
        self.assertEqual(sites['KC']['paleo'],{})
        self.assertEqual(sites['TA']['secondary_category'],'Sulfur')
        for tile in d['tiles']:
            self.assertTrue(0<=tile['fraction_speed']<=1 and 0<=tile['fraction_amp']<=1)
            self.assertGreater(tile['matched_wet_km2'],0)
        for grid in [*d['dem'].values(),d['climate']]:
            self.assertEqual(len(base64.b64decode(grid['values'])),grid['rows']*grid['cols']*2)
        for site in sites.values():
            self.assertTrue(site['sources'])
            if site['modern']:
                self.assertTrue(-90<=site['modern'][0]<=90 and -180<=site['modern'][1]<=180)
    def test_generated_html(self):
        text=(HERE/'index.html').read_text()
        marker='const DATA='
        d=json.loads(text.split(marker,1)[1].split(';\nconst $=',1)[0])
        self.assertEqual(d,build())
        self.assertNotIn('/*__ATLAS_DATA__*/',text)
        self.assertNotRegex(text,r'<script[^>]+src=')

if __name__=='__main__':
    unittest.main()
