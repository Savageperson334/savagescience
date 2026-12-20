"""Build the K-Pg site register: sites.csv, observations.csv, sources.csv.
Run: python build_register.py > register-summary.json   (standard library only)

Every value below is transcribed from the source named beside it; see MEASUREMENTS.md for what each
field means and README.md for how each source was read. Morgan et al. (2006) shocked-quartz values are
computed here from the PANGAEA tables in morgan2006/, which match PANGAEA byte for byte.
"""
import csv
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
CRATER = (21.3, -89.5)

SOURCES = {
    'schulte10': ('Schulte et al. 2010, Science 327:1214, supporting Table S1', '10.1126/science.1177265',
                  'https://lirias.kuleuven.be/retrieve/106539', 'automatic_reader'),
    'morgan06': ('Morgan et al. 2006, EPSL 251:264, Tables 1-3 via PANGAEA', '10.1016/j.epsl.2006.09.009',
                 'https://doi.org/10.1594/PANGAEA.723777', 'direct_table'),
    'smit99': ('Smit 1999, Annu. Rev. Earth Planet. Sci. 27:75, text', '10.1146/annurev.earth.27.1.75',
               'https://geo.vu.nl/~smit/georeis_USA_2025/files/smit1999AnnRev.pdf', 'automatic_reader'),
    'lyons20': ('Lyons et al. 2020, PNAS 117:25327, Figure 1 compilation of burn markers', '10.1073/pnas.2004596117',
                'https://pmc.ncbi.nlm.nih.gov/articles/PMC7568312', 'automatic_reader'),
    'woodheat': ('Repo wood-heat catalogue (its own primary sources)', '', '../wood-heat/README.md', 'repo'),
    'firedir': ('Repo fire-direction sites (Belcher et al. 2003, 2005, 2009; Santa Catharina et al. 2022)', '',
                '../../experiments/fire-direction/sites.csv', 'repo'),
    'pangaea_events': ('PANGAEA event records for DSDP/ODP holes (coordinates only)', '', 'https://www.pangaea.de', 'direct_table'),
    'osm': ('OpenStreetMap Nominatim gazetteer, place-name level (coordinates only)', '', 'https://nominatim.openstreetmap.org', 'gazetteer'),
    'atlas': ('Repo atlas and paleocoordinate site list (coordinates only)', '', '../paleocoordinates/sites.csv', 'repo'),
    'renne18': ('Renne et al. 2018, Geology 46:547, Gorgonilla Island', '10.1130/G40224.1',
                'https://escholarship.org/uc/item/6pt8z88k', 'automatic_reader'),
    'scasso05': ('Scasso et al. 2005, Cretaceous Research 26:283, abstract', '10.1016/j.cretres.2004.12.003',
                 'http://hdl.handle.net/20.500.12110/paper_01956671_v26_n2_p283_Scasso', 'abstract'),
    'ntrs576': ('Impact mineralogy and chemistry of the Cretaceous-Tertiary boundary at DSDP Site 576, conference abstract, NASA NTRS 19940007619', '',
                'https://ntrs.nasa.gov/citations/19940007619', 'abstract'),
}

# Coordinates: (lat, lon, source, quality). quality: hole (drill hole), outcrop (published section point),
# place (gazetteer town or feature, ~10-50 km), uncertain (gazetteer match may be the wrong place).
C = {}
def at(sid, lat, lon, src, q): C[sid] = (lat, lon, src, q)
for sid, (la, lo) in {'DSDP465': (33.8205, 178.919), 'DSDP576': (32.3560, 164.2757), 'DSDP577': (32.4418, 157.7233),
                      'DSDP596': (-23.8533, -165.6545), 'ODP738': (-62.709, 82.7878), 'ODP803': (2.4330, 160.5410),
                      'ODP807': (3.6060, 156.6250), 'ODP886': (44.6897, -168.24), 'ODP1209': (32.6517, 158.505983),
                      'ODP1210': (32.22353, 158.25936), 'ODP1211': (32.002183, 157.85), 'ODP1212': (32.448383, 157.711683),
                      'ODP690': (-65.16, 1.2048), 'ODP1262': (-27.185833, 1.577), 'ODP1267': (-28.098083, 1.710967),
                      'DSDP603': (35.4943, -70.0283), 'ODP1049': (30.14227, -76.11211), 'ODP1050': (30.099944, -76.234972),
                      'ODP1052': (29.951333, -76.626778), 'ODP1258': (9.43333, -54.73331), 'ODP1259': (9.3004, -54.199517),
                      'ODP1260': (9.265667, -54.544033), 'ODP999': (12.7433, -78.7403), 'ODP1001': (15.75705, -74.91045),
                      'DSDP540': (23.8288, -84.3708), 'DSDP605': (38.7422, -72.6092)}.items():
    at(sid, la, lo, 'pangaea_events', 'hole')
at('LL44', 30.3317, -157.8317, 'morgan06', 'hole')
for sid, aid in {'TANIS': 'TA', 'ELROS': 'ER', 'MIMB': 'EM', 'MUSS': 'MC', 'MADR': 'MD', 'BERW': 'BW', 'CCN': 'CN', 'TEAP': 'TD',
                 'RICK': 'RP', 'MUDB': 'MB', 'RCE': 'RC', 'WMC': 'WM', 'STKN': 'ST', 'SUGA': 'SU', 'MOOD': 'MO',
                 'KNUD': 'KF', 'CARA': 'CV', 'ELKE': 'EK', 'GUBB': 'GB', 'M0077': 'M77'}.items():
    C[sid] = ('atlas', aid)          # filled from the atlas below
for sid, (la, lo, q) in {'BOCH': (16.9955, -92.8935, 'place'), 'ALBI': (18.1389, -88.6816, 'place'),
                         'MONC': (22.4108, -83.7028, 'uncertain'), 'PENA': (23.0922, -82.2263, 'place'),
                         'CACA': (22.8264, -83.2566, 'place'), 'BELO': (18.3778, -72.5875, 'place'),
                         'LCEI': (20.8037, -97.6019, 'uncertain'), 'LAJI': (26.7686, -99.6206, 'uncertain'),
                         'MULA': (24.8944, -98.9532, 'place'), 'PENO': (26.3026, -100.0556, 'uncertain'),
                         'POPA': (26.1846, -100.7955, 'place'), 'BRAZ': (31.0175, -96.7272, 'place'),
                         'STOD': (36.8557, -89.9452, 'place'), 'SHEL': (32.1154, -87.4064, 'place'),
                         'ANTI': (32.0082, -87.063, 'place'), 'MILL': (32.0996, -87.3675, 'place'),
                         'WBIJ': (39.4441, -104.2887, 'place'), 'SUSS': (43.6983, -106.295, 'place'),
                         'BROW': (47.6625, -106.5698, 'place'), 'MORG': (49.0017, -106.6457, 'place'),
                         'FREN': (49.3941, -108.0428, 'uncertain'), 'BASS': (39.5843, -74.441, 'place'),
                         'PETR': (43.6138, 12.6486, 'place'), 'STEV': (55.2787, 12.4461, 'place'),
                         'BIDA': (43.4392, -1.5899, 'place'), 'AGOS': (38.4369, -0.6397, 'place'),
                         'BJAL': (42.8766, 27.8845, 'place'), 'ELLE': (35.9486, 9.0977, 'place'),
                         'WOOD': (-41.9303, 174.084, 'place'), 'MWAI': (-43.0687, 172.6996, 'uncertain'),
                         'FLAX': (-41.7992, 174.0516, 'place'), 'CHAN': (-41.8379, 174.1977, 'place'),
                         'SUMB': (38.4143, 56.1379, 'uncertain'), 'FRON': (43.35, 13.103, 'place'),
                         'POTY': (-7.934, -34.8684, 'place'), 'ALAM': (37.5808, -3.2337, 'place'),
                         'COXQ': (20.2163, -97.559, 'place'), 'ALVA': (18.2968, -88.653, 'place')}.items():
    at(sid, la, lo, 'osm', q)
at('RATO', 37.25, -104.75, 'morgan06', 'place')
at('GORG', 2.9381, -78.2147, 'osm', 'place')      # Isla Gorgonilla
# Added 20 Dec 2026 (gazetteer, place level): Cidra village (Matanzas), Kawaryufu (Urahoro, Tokachi), Capiro district of
# Santa Clara, Seven Blackfoot Wilderness Study Area, Starkville town.
for sid, la, lo in (('CIDR', 22.9214, -81.54), ('KAWA', 43.0747, 143.6615), ('LCAP', 22.3923, -79.9631),
                    ('SEVB', 47.5409, -107.3877), ('STKS', 37.1153, -104.5242)):
    at(sid, la, lo, 'osm', 'place')

# Sites: id -> (name, region, setting, age_control)
S = {}
def site(sid, name, region, setting='', age='as_reported'): S[sid] = dict(name=name, region=region, setting=setting, age_control=age)

OBS = []
def obs(sid, typ, qty, status, src, loc, value='', low='', high='', units='', group='', note=''):
    OBS.append(dict(site_id=sid, type=typ, quantity=qty, value=value, low=low, high=high, units=units, status=status,
                    source_id=src, locator=loc, transcription=SOURCES[src][3], shared_group=group, note=note))

# --- Schulte et al. 2010, Table S1: (ids, names, region, paleodistance km, components, max Ir ppb, setting) ---
S1 = [
    (['GUAY'], ['Guayal, Tabasco'], 'Southern Mexico and Cuba', 300, 'SP SQ NI', 0.8, 'bathyal'),
    (['BOCH'], ['Bochil, Chiapas'], 'Southern Mexico and Cuba', 300, 'SP SQ NI', 1.5, 'bathyal'),
    (['ALBI'], ['Albion Island, Belize'], 'Southern Mexico and Cuba', 300, 'SP SQ', None, 'terrestrial'),
    (['MONC'], ['Moncada, Cuba'], 'Southern Mexico and Cuba', 400, 'SP SQ', 0.5, 'bathyal'),
    (['LCAP', 'SISA', 'PENA', 'CACA', 'CIDR'], ['Loma Capiro, Cuba', 'Santa Isabel, Cuba', 'Peñalver, Cuba', 'Cacarajícara, Cuba', 'Cidra, Cuba'],
     'Southern Mexico and Cuba', 400, 'SP SQ', None, 'bathyal'),
    (['BELO'], ['Beloc, Haiti'], 'Gulf of Mexico', 500, 'SP SQ NI', 28, 'bathyal'),
    (['LCEI'], ['La Ceiba, Mexico'], 'Gulf of Mexico', 700, 'SP SQ NI', None, 'lower bathyal'),
    (['MIMB'], ['El Mimbral, Mexico'], 'Gulf of Mexico', 700, 'SP SQ NI', 0.5, 'lower bathyal'),
    (['LAJI'], ['La Lajilla, Mexico'], 'Gulf of Mexico', 750, 'SP AC', 0.25, 'lower bathyal'),
    (['MULA'], ['El Mulato, Mexico'], 'Gulf of Mexico', 780, 'SP AC', 1, 'lower bathyal'),
    (['PENO'], ['El Peñón, Mexico'], 'Gulf of Mexico', 800, 'SP AC', None, 'middle bathyal'),
    (['SIER'], ['La Sierrita, Mexico'], 'Gulf of Mexico', 800, 'SP AC', 0.3, 'middle bathyal'),
    (['POPA'], ['La Popa Basin, Mexico'], 'Gulf of Mexico', 800, 'SP AC', None, 'inner neritic'),
    (['BRAZ'], ['Brazos River, Texas'], 'Gulf of Mexico', 900, 'SP AC', None, 'neritic'),
    (['STOD'], ['Stoddard County, Missouri'], 'Gulf of Mexico', 900, 'SP', None, 'neritic'),
    (['MUSS', 'SHEL', 'ANTI', 'MILL'], ['Mussel Creek, Alabama', 'Shell Creek, Alabama', 'Antioch Church core, Alabama', 'Millers Ferry, Alabama'],
     'Gulf of Mexico', 900, 'SP AC', None, 'neritic'),
    (['ODP999', 'ODP1001'], ['ODP Site 999', 'ODP Site 1001'], 'Caribbean Sea', 600, 'SP', None, 'bathyal'),
    (['SUGA'], ['Sugarite, Raton Basin, New Mexico'], 'Western Interior', 2100, 'SP SQ', 2.7, 'terrestrial'),
    (['STKS'], ['Starkville South, Raton Basin, Colorado'], 'Western Interior', 2250, 'SP SQ', 56, 'terrestrial'),
    (['STKN'], ['Starkville North, Raton Basin, Colorado'], 'Western Interior', 2250, 'SP SQ', 6, 'terrestrial'),
    (['LCAN'], ['Long Canyon, Raton Basin, Colorado'], 'Western Interior', 2250, 'SQ', 8.2, 'terrestrial'),
    (['BERW'], ['Berwind Canyon, Raton Basin, Colorado'], 'Western Interior', 2250, 'SP SQ', 27, 'terrestrial'),
    (['WBIJ'], ['West Bijou Site, Denver Basin, Colorado'], 'Western Interior', 2250, 'SQ', 0.68, 'terrestrial'),
    (['DOGI'], ['Dogie Creek, Powder River Basin, Wyoming'], 'Western Interior', 2500, 'SP SQ', 20.8, 'terrestrial'),
    (['TEAP'], ['Teapot Dome, Powder River Basin, Wyoming'], 'Western Interior', 2500, 'SP SQ', 22, 'terrestrial'),
    (['SUSS'], ['Sussex, Powder River Basin, Wyoming'], 'Western Interior', 2500, 'SQ', 26, 'terrestrial'),
    (['MUDB'], ['Mud Buttes, Williston Basin, North Dakota'], 'Western Interior', 2700, 'SP SQ', 1.36, 'terrestrial'),
    (['BROW'], ['Brownie Butte, Hell Creek area, Montana'], 'Western Interior', 3100, 'SP SQ', 1.04, 'terrestrial'),
    (['KNUD'], ["Knudsen's Farm, Alberta"], 'Western Interior', 3400, 'SQ', 3.4, 'terrestrial'),
    (['MORG'], ['Morgan Creek, Saskatchewan'], 'Western Interior', 3400, 'SQ', 3, 'terrestrial'),
    (['FREN'], ['Frenchman River, Saskatchewan'], 'Western Interior', 3400, 'SP', 1.35, 'terrestrial'),
    (['DSDP603'], ['DSDP Site 603'], 'Northwest Atlantic', 2600, 'SP SQ', None, 'bathyal'),
    (['ODP1049', 'ODP1050', 'ODP1052'], ['ODP Site 1049 (Blake Nose)', 'ODP Site 1050 (Blake Nose)', 'ODP Site 1052 (Blake Nose)'],
     'Northwest Atlantic', 2400, 'SP SQ', 1.3, 'lower bathyal'),
    (['BASS'], ['Bass River core, New Jersey'], 'Northwest Atlantic', 2500, 'SP SQ AC', None, 'neritic'),
    (['ODP1258', 'ODP1259', 'ODP1260'], ['ODP Site 1258 (Demerara Rise)', 'ODP Site 1259 (Demerara Rise)', 'ODP Site 1260 (Demerara Rise)'],
     'Northwest Atlantic', 4500, 'SP SQ AC', 1.5, 'bathyal'),
    (['DSDP524'], ['DSDP Site 524'], 'South Atlantic', 9600, '', 3, 'abyssal'),
    (['ODP690'], ['ODP Site 690 (Maud Rise)'], 'South Atlantic', 11000, '', 1.5, 'abyssal'),
    (['ODP1262', 'ODP1267'], ['ODP Site 1262 (Walvis Ridge)', 'ODP Site 1267 (Walvis Ridge)'], 'South Atlantic', 9400, 'SP SQ', None, 'abyssal'),
    (['GUBB', 'PETR'], ['Gubbio, Italy', 'Petriccio, Italy'], 'Europe, Africa, Asia', 9200, 'SP SQ NI', 8, 'bathyal'),
    (['STEV', 'NYEK'], ['Stevns Klint, Denmark', 'Nye Kløv, Denmark'], 'Europe, Africa, Asia', 10200, 'SP SQ NI', 48, 'neritic'),
    (['BIDA'], ['Bidart, France'], 'Europe, Africa, Asia', 9500, 'NI', 6, 'upper-middle bathyal'),
    (['CARA'], ['Caravaca, Spain'], 'Europe, Africa, Asia', 8200, 'SP SQ NI', 56, 'bathyal'),
    (['AGOS'], ['Agost, Spain'], 'Europe, Africa, Asia', 8300, 'SP SQ NI', 24.4, 'upper-middle bathyal'),
    (['BJAL'], ['Bjala, Bulgaria'], 'Europe, Africa, Asia', 9500, 'SP SQ NI', 6.1, 'bathyal'),
    (['ELKE', 'ELLE'], ['El Kef, Tunisia', 'Ellès, Tunisia'], 'Europe, Africa, Asia', 9100, 'SP NI', 18, 'outer neritic-upper bathyal'),
    (['AINS'], ['Aïn Settara, Tunisia'], 'Europe, Africa, Asia', 9100, 'SP SQ NI', 11, 'outer neritic-upper bathyal'),
    (['LL44'], ['LL44-GPC3 core, North Pacific'], 'Pacific Ocean', 7200, 'SP SQ NI', 12, 'abyssal'),
    (['DSDP465'], ['DSDP Site 465 (Hess Rise)'], 'Pacific Ocean', 7900, 'SP SQ NI', 54, 'lower bathyal'),
    (['DSDP576', 'DSDP577'], ['DSDP Site 576', 'DSDP Site 577 (Shatsky Rise)'], 'Pacific Ocean', 9300, 'SP SQ NI', 13.4, 'abyssal'),
    (['DSDP596'], ['DSDP Site 596'], 'Pacific Ocean', 9700, 'SP SQ NI', 10.8, 'abyssal'),
    (['ODP738'], ['ODP Site 738 (Kerguelen Plateau)'], 'Pacific Ocean (as grouped in Table S1; the site is in the Indian Ocean)', 10500, '', 18, 'abyssal'),
    (['ODP803', 'ODP807'], ['ODP Site 803', 'ODP Site 807 (Ontong Java Plateau)'], 'Pacific Ocean', 11000, 'SP SQ NI', 10.8, 'abyssal'),
    (['ODP886'], ['ODP Site 886'], 'Pacific Ocean', 6450, 'SP SQ NI', 3.6, 'abyssal'),
    (['ODP1209', 'ODP1210', 'ODP1211', 'ODP1212'], ['ODP Site 1209', 'ODP Site 1210', 'ODP Site 1211', 'ODP Site 1212 (Shatsky Rise)'],
     'Pacific Ocean', 11400, '', None, 'abyssal'),
    (['WOOD'], ['Woodside Creek, New Zealand'], 'Pacific Ocean', 10500, 'SP SQ NI', 70, 'bathyal'),
    (['MWAI'], ['Mid-Waipara, New Zealand'], 'Pacific Ocean', 10500, 'SP', 0.49, 'neritic'),
    (['FLAX'], ['Flaxbourne River, New Zealand'], 'Pacific Ocean', 10500, 'SP', 21, 'upper-middle bathyal'),
    (['MOOD'], ['Moody Creek Mine, New Zealand'], 'Pacific Ocean', 10500, 'SP', 4.1, 'terrestrial'),
]
PALEO = {}
for ids, names, region, dist, comps, ir, setting in S1:
    group = '+'.join(ids) if len(ids) > 1 else ''
    for sid, name in zip(ids, names):
        site(sid, name, region, setting, 'ejecta' if comps else ('iridium' if ir else 'as_reported'))
        PALEO[sid] = (dist, 'schulte10')
        loc = 'Table S1, ' + region.split(' (')[0]
        if comps:
            obs(sid, 'ejecta', 'components', 'present', 'schulte10', loc, value=comps, group=group,
                note='SP spherules, SQ shocked quartz, NI Ni-rich spinel, AC accretionary carbonate clasts')
        else:
            obs(sid, 'ejecta', 'components', 'qualitative', 'schulte10', loc, group=group, note='Table S1 gives no ejecta components (n.a. or dash)')
        if ir is not None:
            obs(sid, 'iridium', 'max_ppb', 'present', 'schulte10', loc, value=ir, units='ppb', group=group)
        if 'SQ' in comps:
            obs(sid, 'shocked_quartz', 'presence', 'present', 'schulte10', loc, group=group)
# Western Interior rows marked (FS): fern spore spike reported (Table S1).
for sid in ['SUGA', 'STKS', 'STKN', 'LCAN', 'BERW', 'WBIJ', 'DOGI', 'TEAP', 'SUSS', 'MUDB', 'BROW', 'KNUD', 'MORG', 'WOOD', 'MWAI', 'MOOD']:
    S[sid]['fern_spike'] = 'yes'

# --- Sites added from other sources ---
site('FRON', 'Frontale, Italy', 'Europe, Africa, Asia', 'marine', 'as_reported')
site('RATO', 'Raton Basin (general sample)', 'Western Interior', 'terrestrial', 'ejecta')
site('MADR', 'Madrid East South, Raton Basin, Colorado', 'Western Interior', 'terrestrial', 'ejecta')
site('CCN', 'Clear Creek North, Colorado', 'Western Interior', 'terrestrial', 'as_reported')
site('RCE', 'Rock Creek East, Saskatchewan', 'Western Interior', 'terrestrial', 'ejecta')
site('WMC', 'Wood Mountain Creek, Saskatchewan', 'Western Interior', 'terrestrial', 'ejecta')
site('RICK', "Rick's Place, Montana", 'Western Interior', 'terrestrial', 'as_reported')
site('POTY', 'Poty Quarry, Brazil', 'South Atlantic margin', 'shallow marine', 'as_reported')
site('TANIS', 'Tanis, North Dakota', 'Western Interior', 'terrestrial', 'ejecta')
site('ELROS', 'El Rosario, Baja California', 'Pacific margin of Mexico', 'continental slope', 'radiometric')
site('M0077', 'IODP M0077, Chicxulub peak ring', 'Chicxulub crater', 'marine (crater)', 'iridium')
site('DSDP605', 'DSDP Site 605', 'Northwest Atlantic', 'bathyal', 'as_reported')
site('DSDP540', 'DSDP Site 540', 'Gulf of Mexico', 'bathyal', 'as_reported')
site('MEGH', 'Meghalaya, India', 'Europe, Africa, Asia', 'marine', 'as_reported')
site('KAWA', 'Kawaruppu, Hokkaido, Japan', 'Pacific margin of Asia', 'marine', 'as_reported')
site('SUMB', 'Sumbar, Turkmenistan', 'Europe, Africa, Asia', 'marine', 'as_reported')
site('CHAN', 'Chancet Rocks, New Zealand', 'Pacific Ocean', 'marine', 'as_reported')
site('ALAM', 'Alamedilla, Spain', 'Europe, Africa, Asia', 'marine', 'ejecta')
site('COXQ', 'Coxquihui, Mexico', 'Gulf of Mexico', 'deep water (600-3000 m)', 'as_reported')
site('ALVA', 'Álvaro Obregón, Quintana Roo', 'Southern Mexico and Cuba', 'terrestrial-shallow', 'ejecta')
site('REDD', 'Red Deer River, Alberta', 'Western Interior', 'terrestrial', 'ejecta')
site('SEVB', 'Seven Blackfoot coulee, Montana', 'Western Interior', 'terrestrial', 'ejecta')
site('GORG', 'Gorgonilla Island, Colombia', 'Pacific margin of South America', 'bathyal', 'ejecta')
site('NEUQ', 'Jagüel Formation, Neuquén Basin, Argentina (section not located)', 'South Atlantic margin', 'neritic shelf', 'biostratigraphy')

# --- Morgan et al. 2006: shocked quartz, summarised from the PANGAEA tables per site ---
MORGAN_SITE = {'Petriccio': 'PETR', 'Frontale': 'FRON', 'Agost': 'AGOS', 'Poty Quarry': 'POTY', 'Raton Basin': 'RATO',
               'Berwind Canyon': 'BERW', 'Berwind Canion': 'BERW', 'Madrid East South': 'MADR', 'Rock Creek East': 'RCE',
               'Wood Mountain Creek': 'WMC', 'Caravaca': 'CARA', 'Stevns Klint': 'STEV', 'Woodside Creek': 'WOOD',
               'Clear Creek East': None}
def area_site(area):
    for k, v in MORGAN_SITE.items():
        if area.replace('Zealand ', '').startswith(k): return k, v
    raise KeyError(area)
def rows(name): return list(csv.DictReader(open(HERE/'morgan2006'/name, encoding='utf-8'), delimiter='\t'))
quartz = defaultdict(list)
for r in rows('table2-optical-land.tsv'):
    k, sid = area_site(r['Area'])
    if sid: quartz[sid].append(('optical', r['Size fraction [um]'], r['Sample label'], int(r['Shocked quartz counted [#]']),
                                 float(r['Shocked quartz max size [um]']), float(r['Shocked quartz average size [um]'])))
for name, label in (('table3-sem-land.tsv', 'Area'), ('table3-sem-odp.tsv', 'Event')):
    for r in rows(name):
        if label == 'Area': k, sid = area_site(r['Area'])
        else: sid = {'130-803D': 'ODP803', '208-1262': 'ODP1262', '207-1258A': 'ODP1258', '198-1209': 'ODP1209'}[r['Event']]
        if sid: quartz[sid].append(('sem', r.get('Sample position') or r.get('Sample depth'), '', int(r['Shocked quartz counted [#]']),
                                     float(r['Shocked quartz max size [um]']), float(r['Shocked quartz average size [um]'])))
for sid, samples in sorted(quartz.items()):
    loc = 'Tables 2-3 (PANGAEA.723770, 723771, 723775)'
    found = [s for s in samples if s[3] > 0]
    if not found:
        obs(sid, 'shocked_quartz', 'count', 'absent', 'morgan06', loc, value=0, units='grains',
            note=f'none found in {len(samples)} samples')
        continue
    obs(sid, 'shocked_quartz', 'max_grain_um', 'present', 'morgan06', loc, value=max(s[4] for s in found), units='um',
        note=f'largest of {len(samples)} samples (optical and SEM)')
    means = [s[5] for s in found]
    obs(sid, 'shocked_quartz', 'mean_grain_um', 'present', 'morgan06', loc, value=round(sum(means)/len(means), 1),
        low=min(means), high=max(means), units='um', note='range of sample means')
    opt = [s[3] for s in samples if s[0] == 'optical' and s[1] == '>60']
    if opt:
        obs(sid, 'shocked_quartz', 'count_per_50g', 'present' if max(opt) else 'absent', 'morgan06', 'Table 2 (PANGAEA.723770), >60 um fraction',
            value=max(opt), low=min(opt), high=max(opt), units='grains per 50 g',
            note='Western Interior values are fireball-layer estimates; other samples were counted')
# Clear Creek East: PANGAEA gives 30.70 N, 87.00 W (Alabama) but the site is in the Raton Basin; not used.

# --- Smit 1999: thicknesses and sizes reported in the text ---
SM = [('DOGI', 'thickness_cm', 2, '', '', 'p. 90, about 2 cm'), ('RATO', 'thickness_cm', 2, '', '', 'p. 90, Raton Basin about 2 cm'),
      ('REDD', 'thickness_cm', 2, '', '', 'p. 90, about 2 cm'), ('SEVB', 'thickness_cm', 0.5, '', '', 'p. 90, about 0.5 cm'),
      ('FREN', 'thickness_cm', 0.5, '', '', 'p. 90, about 0.5 cm'), ('ODP1049', 'thickness_cm', '', 3, 17, 'p. 91, single graded layer 3-17 cm'),
      ('BELO', 'thickness_cm', '', 12, 70, 'p. 103, 12 to more than 70 cm'), ('ELKE', 'thickness_cm', 0.2, '', '', 'p. 79, about 2 mm'),
      ('ALAM', 'thickness_cm', '', 0.2, 0.5, 'p. 87, a few mm'), ('WOOD', 'thickness_cm', '', 0.2, 0.5, 'p. 87, a few mm'),
      ('ALVA', 'thickness_cm', 100, '', '', 'p. 104, basal spheroid bed about 1 m'),
      ('DOGI', 'spherule_size_mm', 0.95, '', '', 'p. 94, mean spherule size'), ('BASS', 'spherule_size_mm', 1.1, '', '', 'p. 94, about 1.1 mm'),
      ('DSDP603', 'spherule_size_mm', 1.1, '', '', 'p. 94, about 1.1 mm'), ('ODP1049', 'spherule_size_mm', '', '', 2.3, 'p. 94, green spherules up to 2.3 mm')]
for sid, qty, v, lo, hi, loc in SM:
    obs(sid, 'ejecta', qty, 'present', 'smit99', loc, value=v, low=lo, high=hi, units='cm' if qty.endswith('cm') else 'mm')
PALEO.update({'ALAM': (7000, 'smit99'), 'RATO': (2200, 'smit99'), 'DSDP540': (530, 'smit99')})
for sid, qty, v, kind, loc in [('COXQ', 'deposit_thickness_cm', 90, 'poorly graded sandstone bed', 'p. 99'),
                               ('BOCH', 'deposit_thickness_cm', 7000, 'graded mass flow', 'p. 98, 70 m'),
                               ('DSDP540', 'deposit_thickness_cm', 260, 'melt-clast breccia unit', 'p. 104, 2.6 m'),
                               ('ALVA', 'deposit_thickness_cm', 3000, 'diamictite', 'p. 104, at least 30 m')]:
    obs(sid, 'tsunami', qty, 'present', 'smit99', loc, value=v, units='cm', note=kind)
obs('GORG', 'ejecta', 'thickness_cm', 'present', 'renne18', 'abstract and text: spherule bed about 20 mm, normally graded', value=2, units='cm',
    note='paper text gives 2000-3000 km southwest (read by an automatic reader); the plate model puts it at 151 deg, but Gorgona is an accreted Caribbean-plateau fragment the model may misplace; no shocked quartz reported')
obs('NEUQ', 'tsunami', 'deposit_thickness_cm', 'present', 'scasso05', 'abstract', low=15, high=25, units='cm',
    note='coarse sandstone with erosive base, rip-up clasts, normal grading, hummocky cross-bedding; K/Pg age from nannofossils')
obs('DSDP576', 'shocked_quartz', 'max_grain_um', 'present', 'ntrs576', 'abstract', value=160, units='um',
    note='largest grain recovered to date; method differs from Morgan et al. 2006 SEM, so not comparable with their sizes')
obs('POTY', 'tsunami', 'deposit_kind', 'qualitative', 'morgan06', 'Table 1 (PANGAEA.723766), description', value='tsunami deposit <500 m water depth')

# --- Fire: Lyons et al. 2020 Figure 1, and the repo's own records ---
LY = {'M0077': 'pah soot_charcoal', 'ODP738': 'pah soot_charcoal', 'ODP1262': 'pah soot_charcoal', 'DSDP605': 'pah',
      'MEGH': 'pah', 'CARA': 'pah soot_charcoal', 'STEV': 'pah soot_charcoal cenospheres', 'GUBB': 'pah soot_charcoal',
      'WOOD': 'pah soot_charcoal cenospheres fullerenes', 'KAWA': 'pah', 'MIMB': 'pah soot_charcoal', 'MUDB': 'pah',
      'MADR': 'pah', 'CCN': 'pah', 'BERW': 'pah', 'BELO': 'pah', 'CHAN': 'soot_charcoal', 'FLAX': 'fullerenes',
      'BRAZ': 'soot_charcoal fullerenes', 'ELKE': 'soot_charcoal', 'AGOS': 'soot_charcoal', 'SUMB': 'soot_charcoal',
      'DSDP465': 'soot_charcoal', 'RCE': 'soot_charcoal cenospheres', 'WMC': 'soot_charcoal cenospheres'}
for sid, markers in LY.items():
    for m in markers.split():
        obs(sid, 'fire', m, 'present', 'lyons20', 'Figure 1 and caption', note='marker reported; soot may come from the target rock, not local fire')
for sid in ['MADR', 'BERW', 'CCN', 'MUDB', 'RCE', 'WMC']:
    obs(sid, 'fire', 'charcoal', 'below_background', 'firedir', 'sites.csv (Belcher et al. 2009, PNAS)',
        note='charcoal below background in the boundary layer; much uncharred plant matter; disputed')
for sid in ['TEAP', 'RICK']:
    obs(sid, 'fire', 'charcoal', 'qualitative', 'woodheat', 'sites.csv (Belcher et al. 2003)', note='in situ charcoal in small numbers')
obs('ELROS', 'fire', 'charred_wood', 'present', 'firedir', 'sites.csv (Santa Catharina et al. 2022)',
    note='charred outer bark and cambium on three trunks; Raman 395-1,022 C')
obs('TANIS', 'fire', 'charred_wood', 'qualitative', 'woodheat', 'sites.csv (DePalma et al. 2019 SI p.16)', note='burnt logs; timing uncertain')
obs('MUSS', 'fire', 'charcoal', 'present', 'woodheat', 'sites.csv', note='transported charcoal stems about 10 cm; burning place unknown')
obs('TANIS', 'tsunami', 'deposit_kind', 'qualitative', 'woodheat', 'sites.csv (DePalma et al. 2019)', value='surge deposit with ejecta (seiche)')
obs('ELROS', 'tsunami', 'deposit_kind', 'qualitative', 'firedir', 'sites.csv (Santa Catharina et al. 2022)', value='shallow material re-sedimented onto the slope')


def atlas_coords():
    h = (ROOT/'atlas'/'index.html').read_text()
    d = json.loads(h.split('const DATA=', 1)[1].split(';\nconst $=', 1)[0])
    return {s['id']: s.get('modern') for s in d['sites']}


def gc(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (*a, *b))
    d = 2*math.asin(math.sqrt(math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2))
    br = math.degrees(math.atan2(math.sin(lo2-lo1)*math.cos(la2), math.cos(la1)*math.sin(la2)-math.sin(la1)*math.cos(la2)*math.cos(lo2-lo1)))
    return 6371.0*d, br % 360


FRAMES = json.loads((HERE/'site-frames.json').read_text())['sites'] if (HERE/'site-frames.json').exists() else {}
TYPES = {'ejecta', 'shocked_quartz', 'fire', 'tsunami', 'iridium'}
STATUS = {'present', 'absent', 'below_background', 'qualitative'}


def main():
    atlas = atlas_coords()
    for sid, v in list(C.items()):
        if v[0] == 'atlas':
            ll = atlas.get(v[1])
            if ll: C[sid] = (ll[0], ll[1], 'atlas', 'outcrop')
            else: del C[sid]
    assert set(C) <= set(S), set(C)-set(S)
    sites, unplaced = [], []
    for sid, s in sorted(S.items()):
        la, lo, src, q = C.get(sid, ('', '', '', 'missing'))
        row = dict(site_id=sid, name=s['name'], region=s['region'], setting=s['setting'], age_control=s['age_control'],
                   fern_spike=s.get('fern_spike', ''), modern_lat=la, modern_lon=lo, coord_source=src, coord_quality=q,
                   paleodistance_km_published=PALEO.get(sid, ('', ''))[0], paleodistance_source=PALEO.get(sid, ('', ''))[1])
        if la != '':
            d, b = gc(CRATER, (la, lo)); row.update(modern_distance_km=round(d), modern_bearing_deg=round(b, 1))
        else: row.update(modern_distance_km='', modern_bearing_deg='')
        fr = FRAMES.get(sid, {})
        row.update(plate_id=fr.get('plate_id', ''), paleomap_66ma_lat=(fr.get('paleomap_66ma') or ['', ''])[0],
                   paleomap_66ma_lon=(fr.get('paleomap_66ma') or ['', ''])[1],
                   crater_frame_km=fr.get('crater_frame_km', ''), crater_frame_bearing_deg=fr.get('crater_frame_bearing_deg', ''))
        if la != '' and not fr: unplaced.append(sid)
        sites.append(row)
    for o in OBS:
        assert o['site_id'] in S and o['type'] in TYPES and o['status'] in STATUS and o['source_id'] in SOURCES, o
        for k in ('value', 'low', 'high'):
            if o['units'] and o[k] != '' and k != 'value' or (o['units'] and k == 'value' and o[k] != ''):
                float(o[k])
        if o['low'] != '' and o['high'] != '': assert float(o['low']) <= float(o['high']), o
    for sid, (la, lo, *_ ) in C.items(): assert -90 <= la <= 90 and -180 <= lo <= 180, sid
    with open(HERE/'sites.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(sites[0])); w.writeheader(); w.writerows(sites)
    with open(HERE/'observations.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['obs_id']+list(OBS[0])); w.writeheader()
        for i, o in enumerate(OBS, 1): w.writerow(dict(obs_id=f'O{i:04d}', **o))
    with open(HERE/'sources.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['source_id', 'citation', 'doi', 'url', 'transcription'])
        for k, v in SOURCES.items(): w.writerow([k, *v])
    assert not unplaced, f'run site_frames.py, then build again: no 66 Ma position for {unplaced}'
    # Coordinates that disagree badly with the published paleodistance are flagged for checking.
    flags = []
    for r in sites:
        if r['modern_distance_km'] != '' and r['paleodistance_km_published'] != '':
            d, p = r['modern_distance_km'], r['paleodistance_km_published']
            if abs(d-p) > max(1000, .3*p): flags.append(dict(site=r['site_id'], modern_km=d, published_km=p))
    by_type = Counter(o['type'] for o in OBS)
    sites_by_type = {t: len({o['site_id'] for o in OBS if o['type'] == t}) for t in by_type}
    print(json.dumps(dict(
        sites=len(sites), observations=len(OBS), observations_by_type=dict(sorted(by_type.items())),
        sites_by_type=dict(sorted(sites_by_type.items())),
        sites_with_coordinates=sum(r['modern_lat'] != '' for r in sites),
        coord_quality=dict(Counter(r['coord_quality'] for r in sites)),
        transcription=dict(Counter(o['transcription'] for o in OBS)),
        shared_group_rows=sum(bool(o['shared_group']) for o in OBS),
        absence_rows=sum(o['status'] in ('absent', 'below_background') for o in OBS),
        sites_with_crater_frame=sum(r['crater_frame_km'] != '' for r in sites),
        distance_flags=flags), indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
