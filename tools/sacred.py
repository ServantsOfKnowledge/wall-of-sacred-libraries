"""Hand-picked list of sacred libraries for the Wall. Writes data/sacred.json.

Each row: id, name, kind, city, country, region, lat, lon, founded, url, about, events.
Coordinates are city or building level. Event months are the usual month. Ongoing ways to take part have no month.
Places already on the Wall of Libraries or the Wall of Manuscripts (Admont, Saint Gall, Strahov, al-Qarawiyyin,
the Vatican Library, the Jain bhandars of Patan, Jaisalmer and Koba, Saint Catherine's, LTWA, HMML, El Escorial,
Süleymaniye, Astan Quds Razavi, Palafoxiana) are left out here and named in About instead.
Websites are filled weekly from Wikidata by tools/photos.py in GitHub Actions; set one here only when checked.
"""
import json, sys

SA, EA, EU, NA, LA, AF, OC = 'South Asia', 'East and Southeast Asia', 'Europe', 'North America', 'Latin America', 'Africa and the Middle East', 'Oceania'

def E(t, k, m=None, when=None, u=None):
    return {k2: v for k2, v in dict(t=t, k=k, m=m, when=when, u=u).items() if v is not None}

ASK = E('Readers welcome on request: write ahead', 'open')
VISIT = E('Library hall open to visitors', 'open')
TOUR = E('Seen on a guided tour', 'open')

A = [
 # South Asia
 ('sikh-ref', 'Sikh Reference Library', 'gurdwara', 'Amritsar', 'India', SA, 31.6200, 74.8765, 1946, None,
  'The library of the Golden Temple complex, run by the SGPC. Its rare manuscripts of the Guru Granth Sahib were lost in 1984, and it has been rebuilding its collection since.', [ASK]),
 ('moodbidri', 'Siddhanta Basadi and Jain Math, Moodbidri', 'temple', 'Moodabidri', 'India', SA, 13.0680, 74.9940, None, None,
  'A Digambara Jain temple town in coastal Karnataka whose bhandar keeps palm-leaf manuscripts of the Dhavala, Jayadhavala and Mahadhavala commentaries.', [E('Manuscripts shown to visitors by the math', 'open'), E('Jnana Panchami: the scriptures are worshipped', 'festival', 11)]),
 ('rkmic', 'Ramakrishna Mission Institute of Culture library', 'monastery', 'Kolkata', 'India', SA, 22.5137, 88.3664, 1938, 'https://www.rmic.org',
  'A large public library at Gol Park run by the monks of the Ramakrishna Order, with a children’s library and reading rooms open to members.', [E('Reading rooms open to members', 'open'), E('Talks and classes', 'exhibition')]),
 ('tawang', 'Tawang Monastery library', 'monastery', 'Tawang', 'India', SA, 27.5856, 91.8594, 1681, None,
  'India’s largest Buddhist monastery, high in Arunachal Pradesh. Its library holds the Kangyur and Tengyur and old xylograph books, some written in gold.', [VISIT, E('Torgya festival with masked dances', 'festival', 1)]),
 ('tabo', 'Tabo Monastery', 'monastery', 'Tabo', 'India', SA, 32.0935, 78.3833, 996, None,
  'A thousand-year-old monastery in Spiti, founded by the translator Rinchen Zangpo, which keeps old Buddhist manuscripts and thangkas beside its painted halls.', [VISIT]),
 ('hemis', 'Hemis Monastery', 'monastery', 'Hemis', 'India', SA, 33.9123, 77.7034, 1672, None,
  'The richest monastery in Ladakh, with a museum and a collection of old Buddhist texts.', [VISIT, E('Hemis festival with masked dances', 'festival', 6)]),
 ('rumtek', 'Rumtek Monastery', 'monastery', 'Gangtok', 'India', SA, 27.2886, 88.5619, 1966, None,
  'The seat of the Karmapa in exile, rebuilt in Sikkim in the 1960s, with the Karma Shri Nalanda Institute for Buddhist studies.', [VISIT]),
 ('namdroling', 'Namdroling Monastery', 'monastery', 'Bylakuppe', 'India', SA, 12.4310, 75.9670, 1963, None,
  'The Golden Temple of the Tibetan settlement at Bylakuppe in Karnataka, home to thousands of monks and nuns and a monastic college.', [VISIT, E('Losar, Tibetan New Year', 'festival', 2)]),
 ('serampore', 'Serampore College Carey Library', 'seminary', 'Serampore', 'India', SA, 22.7522, 88.3420, 1818, None,
  'The library of the college founded by William Carey and the Serampore Mission, with Bibles and grammars printed in dozens of Indian languages by the mission press.', [ASK]),
 ('utc', 'United Theological College library', 'seminary', 'Bengaluru', 'India', SA, 12.9930, 77.6040, 1910, None,
  'A theological library in Bengaluru with the archives of Christianity in India, open to researchers.', [ASK]),
 ('rachol', 'Rachol Seminary library', 'seminary', 'Raia', 'India', SA, 15.3050, 74.0050, 1610, None,
  'The Patriarchal Seminary of Rachol in Goa, whose library keeps books and manuscripts from Portuguese Goa, including early Konkani grammars.', [ASK]),
 ('deoband', 'Darul Uloom Deoband library', 'mosque', 'Deoband', 'India', SA, 29.6913, 77.6800, 1866, None,
  'The library of the great madrasa of Deoband, with Arabic, Persian and Urdu manuscripts.', [ASK]),
 ('nadwa', 'Allama Shibli Nomani Library, Nadwatul Ulama', 'mosque', 'Lucknow', 'India', SA, 26.8650, 80.9300, 1894, None,
  'The library of Nadwatul Ulama on the Gomti, with Arabic and Persian manuscripts and rare printed books.', [ASK]),
 ('meherjirana', 'First Dastoor Meherjirana Library', 'sacred', 'Navsari', 'India', SA, 20.9510, 72.9230, 1872, None,
  'A Parsi library in Navsari, the old seat of Zoroastrian priests in India, with Avestan, Pahlavi and Persian manuscripts.', [ASK]),
 ('dalada', 'Temple of the Tooth library', 'temple', 'Kandy', 'Sri Lanka', SA, 7.2936, 80.6413, None, None,
  'The octagonal Pattirippuwa of the Temple of the Sacred Tooth Relic in Kandy houses a library of palm-leaf books.', [VISIT, E('Esala Perahera procession', 'festival', 8)]),
 # East and Southeast Asia
 ('haeinsa', 'Haeinsa Temple, Janggyeong Panjeon', 'temple', 'Hapcheon', 'South Korea', EA, 35.8013, 128.0980, 802, None,
  'The halls built to store the Tripitaka Koreana, more than 80,000 woodblocks carved in the 13th century and kept by air alone.', [E('Halls seen from outside; temple stays on offer', 'open')]),
 ('kanazawa-bunko', 'Kanazawa Bunko', 'temple', 'Yokohama', 'Japan', EA, 35.3420, 139.6280, 1275, None,
  'A medieval samurai library kept for centuries by the Buddhist temple Shōmyō-ji beside it, now a museum.', [E('Museum open to visitors', 'open')]),
 ('kuthodaw', 'Kuthodaw Pagoda', 'temple', 'Mandalay', 'Myanmar', EA, 22.0047, 96.1131, 1868, None,
  'Known as the world’s largest book: the whole Pali canon carved on 729 marble slabs, each in its own small shrine.', [VISIT]),
 ('wat-phra-singh', 'Wat Phra Singh, Ho Trai', 'temple', 'Chiang Mai', 'Thailand', EA, 18.7886, 98.9818, 1345, None,
  'A Lanna temple whose raised scripture library, the Ho Trai, was built on a stone base to keep palm-leaf books safe from floods and insects.', [VISIT, E('Songkran: water and merit-making', 'festival', 4)]),
 ('yunju', 'Yunju Temple stone sutras', 'temple', 'Fangshan, Beijing', 'China', EA, 39.6031, 115.7558, 605, None,
  'Buddhist monks carved the scriptures on stone for a thousand years, more than 14,000 tablets, hidden in caves and below the temple.', [VISIT]),
 ('sakya', 'Sakya Monastery library', 'monastery', 'Sakya', 'China', EA, 28.9030, 88.0180, 1073, None,
  'A wall of books 60 metres long in the great hall of Sakya in Tibet, tens of thousands of volumes stacked to the ceiling.', [VISIT]),
 ('gandan', 'Gandan Monastery', 'monastery', 'Ulaanbaatar', 'Mongolia', EA, 47.9210, 106.8950, 1809, None,
  'Mongolia’s main Buddhist monastery, which kept praying through the purges and holds a library of Buddhist texts.', [VISIT]),
 # Europe
 ('lavra', 'Great Lavra, Mount Athos', 'monastery', 'Mount Athos', 'Greece', EU, 40.1720, 24.3830, 963, None,
  'The oldest monastery on Athos, with one of the great libraries of Greek manuscripts. Only men may visit the Holy Mountain, with a permit.', [E('Visits by permit, men only', 'open')]),
 ('melk', 'Melk Abbey library', 'monastery', 'Melk', 'Austria', EU, 48.2283, 15.3317, 1089, 'https://www.stiftmelk.at',
  'A Benedictine abbey above the Danube whose Baroque library inspired the library in Umberto Eco’s The Name of the Rose.', [TOUR]),
 ('kremsmuenster', 'Kremsmünster Abbey library', 'monastery', 'Kremsmünster', 'Austria', EU, 48.0540, 14.1300, 777, None,
  'A Benedictine abbey with a long Baroque library and the Codex Millenarius, a Gospel book from around 800.', [TOUR]),
 ('stflorian', 'St. Florian Abbey library', 'monastery', 'Sankt Florian', 'Austria', EU, 48.2070, 14.3790, None, None,
  'An Augustinian abbey near Linz with a Baroque library of some 150,000 volumes, where Anton Bruckner played the organ and lies buried.', [TOUR]),
 ('wiblingen', 'Wiblingen Abbey library', 'monastery', 'Ulm', 'Germany', EU, 48.3611, 9.9873, 1093, None,
  'A Rococo library hall with painted ceilings and statues of the virtues and the sciences.', [VISIT]),
 ('waldsassen', 'Waldsassen Abbey library', 'monastery', 'Waldsassen', 'Germany', EU, 50.0020, 12.3060, 1133, None,
  'A Cistercian abbey library held up by ten carved wooden figures who stand for human pride and folly.', [VISIT]),
 ('metten', 'Metten Abbey library', 'monastery', 'Metten', 'Germany', EU, 48.8550, 12.9180, 766, None,
  'A Benedictine abbey in Bavaria with a Baroque library still used by the monks.', [TOUR]),
 ('einsiedeln', 'Einsiedeln Abbey library', 'monastery', 'Einsiedeln', 'Switzerland', EU, 47.1268, 8.7518, 934, None,
  'The library of the great Benedictine pilgrimage abbey, with medieval manuscripts that are also online on e-codices.', [TOUR, E('Manuscripts online on e-codices', 'online', u='https://www.e-codices.unifr.ch')]),
 ('pannonhalma', 'Pannonhalma Archabbey library', 'monastery', 'Pannonhalma', 'Hungary', EU, 47.5530, 17.7550, 996, None,
  'A thousand-year-old Benedictine archabbey, a World Heritage site, with the largest monastic library in Hungary.', [TOUR]),
 ('rila', 'Rila Monastery', 'monastery', 'Rila', 'Bulgaria', EU, 42.1333, 23.3403, 927, None,
  'Bulgaria’s great Orthodox monastery in the mountains, which kept Bulgarian books and learning alive under Ottoman rule.', [VISIT]),
 ('montecassino', 'Monte Cassino Abbey', 'monastery', 'Cassino', 'Italy', EU, 41.4900, 13.8140, 529, None,
  'Saint Benedict’s own abbey. Its archive and library were carried to safety before the abbey was bombed flat in 1944.', [VISIT]),
 ('verona', 'Biblioteca Capitolare di Verona', 'church', 'Verona', 'Italy', EU, 45.4460, 10.9960, None, None,
  'The library of Verona’s cathedral chapter, often called the oldest library still working, with books copied here in the 5th century.', [VISIT]),
 ('montserrat', 'Montserrat Abbey library', 'monastery', 'Montserrat', 'Spain', EU, 41.5933, 1.8375, 1025, None,
  'The Benedictine abbey on the jagged mountain above Barcelona, whose library has been rebuilt twice after war.', [ASK]),
 ('mafra', 'Mafra Palace Library', 'monastery', 'Mafra', 'Portugal', EU, 38.9367, -9.3260, 1771, None,
  'A Rococo library in the Franciscan convent of the Mafra palace, where a colony of bats eats the insects at night.', [TOUR]),
 ('hereford', 'Hereford Cathedral Chained Library', 'church', 'Hereford', 'United Kingdom', EU, 52.0542, -2.7155, None, None,
  'The largest chained library still with its chains, rods and locks, beside the Mappa Mundi.', [VISIT]),
 ('wimborne', 'Wimborne Minster Chained Library', 'church', 'Wimborne Minster', 'United Kingdom', EU, 50.7998, -1.9867, 1686, None,
  'One of England’s first public libraries, a chained library above the vestry of a Dorset church.', [VISIT]),
 ('marsh', 'Marsh’s Library', 'church', 'Dublin', 'Ireland', EU, 53.3393, -6.2714, 1707, None,
  'Ireland’s first public library, built by Archbishop Narcissus Marsh beside St Patrick’s Cathedral, with wire cages where readers were locked in with rare books.', [VISIT]),
 ('zutphen', 'Librije, Zutphen', 'church', 'Zutphen', 'Netherlands', EU, 52.1384, 6.1955, 1564, None,
  'A chained library in the Walburgiskerk, unchanged since the 16th century, its books still chained to the desks.', [VISIT]),
 ('ets-haim', 'Ets Haim Library', 'synagogue', 'Amsterdam', 'Netherlands', EU, 52.3676, 4.9081, 1616, None,
  'The library of the Portuguese Synagogue, the oldest Jewish library still in use.', [E('Seen with a visit to the synagogue', 'open'), E('Collection online', 'online')]),
 # Africa and the Middle East
 ('azhar', 'Al-Azhar Library', 'mosque', 'Cairo', 'Egypt', AF, 30.0458, 31.2627, 970, None,
  'The library of al-Azhar mosque and university, one of the great collections of Arabic manuscripts.', [ASK]),
 ('surian', 'Deir al-Surian library', 'monastery', 'Wadi El Natrun', 'Egypt', AF, 30.3177, 30.3497, None, None,
  'The Syrian Monastery in the desert, whose monks kept Syriac manuscripts in a tower for a thousand years.', [VISIT]),
 ('marashi', 'Ayatollah Marashi Najafi Library', 'mosque', 'Qom', 'Iran', AF, 34.6420, 50.8780, 1965, None,
  'A great library of Islamic manuscripts built up by one scholar who skipped meals to buy them, and opened to all.', [ASK]),
 ('aqsa', 'Al-Aqsa Mosque Library', 'mosque', 'Jerusalem', 'Palestine', AF, 31.7761, 35.2358, 1922, None,
  'The library in the Haram al-Sharif, with manuscripts and Qurans gathered from the mosques of Jerusalem.', [ASK]),
 ('masjid-nabawi', 'Library of the Prophet’s Mosque', 'mosque', 'Medina', 'Saudi Arabia', AF, 24.4672, 39.6111, None, None,
  'The library inside the Prophet’s Mosque in Medina, with manuscripts and a hall for women readers. The central area is open to Muslims only.', [E('Open to Muslim visitors', 'open')]),
 # Latin America
 ('sanfrancisco-lima', 'Convent of San Francisco library', 'monastery', 'Lima', 'Peru', LA, -12.0459, -77.0275, 1673, None,
  'A Franciscan library of some 25,000 old books above the catacombs of Lima.', [TOUR]),
 # North America
 ('burke', 'Burke Library, Union Theological Seminary', 'seminary', 'New York', 'United States', NA, 40.8115, -73.9622, 1836, None,
  'One of the largest theological libraries in the Americas, now part of Columbia University Libraries.', [ASK]),
 ('sbma', 'Santa Barbara Mission Archive-Library', 'church', 'Santa Barbara', 'United States', NA, 34.4383, -119.7135, None, None,
  'The archive and library of the Franciscan missions of California, kept at the Old Mission.', [ASK]),
]

GOV = {'mafra', 'kanazawa-bunko', 'yunju', 'haeinsa'}  # state-run or state museums; the rest are run by religious bodies

# Days when sacred books are honoured.
DAYS = [
 E('Vasant Panchami: Saraswati, goddess of learning, is worshipped with books and pens', 'day', 2),
 E('Losar, Tibetan New Year: monasteries open for prayers', 'day', 2),
 E('World Book and Copyright Day (23 April)', 'day', 4, None, 'https://www.unesco.org/en/days/world-book-and-copyright'),
 E('Vesak: the Buddha’s birth, awakening and passing', 'day', 5),
 E('Guru Purnima: honouring teachers', 'day', 7),
 E('Paryushana: Jains read the Kalpa Sutra aloud', 'day', 8),
 E('Prakash Purab of the Guru Granth Sahib, first installed in the Harmandir Sahib in 1604', 'day', 9),
 E('European Heritage Days: many abbey and cathedral libraries open their doors', 'day', 9),
 E('Saraswati Puja and Ayudha Puja: books are laid before the goddess and not read for a day', 'day', 10),
 E('Simchat Torah: the yearly reading of the Torah ends and begins again', 'day', 10),
 E('Jnana Panchami: Jain bhandars air, clean and worship their manuscripts', 'day', 11),
]

# One thing each library keeps that a visitor would not expect.
TREASURE = {
    'moodbidri': 'The only surviving copies of the Dhavala commentaries, on palm leaves about 900 years old.',
    'tawang': 'A Kangyur written in letters of gold.',
    'haeinsa': 'More than 80,000 carved woodblocks, kept for 750 years without a single error found in the carving.',
    'kuthodaw': 'A book of 729 marble pages, each in its own small white shrine.',
    'wat-phra-singh': 'A library on stilts over a pond-like base, built to keep termites away from the books.',
    'yunju': 'Some 14,000 stone tablets of scripture, carved over a thousand years.',
    'sakya': 'A single wall of books 60 metres long, never fully catalogued.',
    'lavra': 'Some of the oldest Greek manuscripts on the Holy Mountain, read by monks for over a thousand years.',
    'melk': 'The library that inspired the labyrinth library of The Name of the Rose.',
    'kremsmuenster': 'The Codex Millenarius, a Gospel book from around the year 800.',
    'waldsassen': 'Ten life-size carved figures holding up the gallery, each mocking a human vice.',
    'montecassino': 'Its manuscripts, driven to Rome in German army trucks months before the 1944 bombing.',
    'verona': 'A 5th-century palimpsest in which a lost Roman law book was found under later writing.',
    'mafra': 'Bats that live in the library and eat the insects that would eat the books.',
    'hereford': 'The Mappa Mundi, a map of the world drawn around 1300 with Jerusalem at its centre.',
    'marsh': 'Wire cages where readers were locked in with the rarest books.',
    'zutphen': 'Books still chained to their desks since the 1560s.',
    'ets-haim': 'Manuscripts written by Amsterdam’s Sephardi Jews after they fled Spain and Portugal.',
    'surian': 'Syriac manuscripts from the 5th century, some of the oldest dated books in the world.',
    'marashi': 'Tens of thousands of manuscripts bought by one man who went without food to pay for them.',
    'sikh-ref': 'A collection rebuilt book by book after the original was lost in 1984.',
}

APPROX = {'sakya': 'city', 'lavra': 'city'}


def build(out):
    keys = 'id name kind city country region lat lon founded url about events'.split()
    rows = [dict(zip(keys, r)) for r in A]
    ids = [r['id'] for r in rows]
    assert len(ids) == len(set(ids)), 'duplicate id'
    assert not (set(GOV) - set(ids)) and not (set(TREASURE) - set(ids)) and not (set(APPROX) - set(ids))
    kinds = {'monastery', 'temple', 'church', 'mosque', 'gurdwara', 'synagogue', 'seminary', 'sacred'}
    try:  # keep the photo, wikidata, state and logo fields the weekly Actions added
        old = {r['id']: r for r in json.load(open(out))['sacred']}
    except (OSError, KeyError, ValueError):
        old = {}
    for r in rows:
        assert r['kind'] in kinds, r['id']
        if r['id'] in APPROX: r['approx'] = APPROX[r['id']]
        if r['id'] in TREASURE: r['treasure'] = TREASURE[r['id']]
        r['own'] = 'government' if r['id'] in GOV else 'private'
        assert -90 <= r['lat'] <= 90 and -180 <= r['lon'] <= 180, r['id']
        for e in r['events']:
            assert e.get('m') is None or 1 <= e['m'] <= 12, r['id']
        for k, v in old.get(r['id'], {}).items():
            if r.get(k) is None: r[k] = v
    json.dump({'sacred': [{k: v for k, v in r.items() if v is not None} for r in rows], 'days': DAYS}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(rows), 'sacred libraries', len({r['country'] for r in rows}), 'countries')


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'data/sacred.json')
