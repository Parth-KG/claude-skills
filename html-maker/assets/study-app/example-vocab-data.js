/* Word data. Nouns: g|word|plural|english (g = m f n pl). Verbs: inf|er-form|Perfekt|english. Adjectives: word|comparative|english. Small words: word||english.
   ids are topic:word and must never be renamed once the learner has progress. */
const TOPICS=[
{id:'fam',n:'Familie & Leute',en:'Family & people',ic:'👨‍👩‍👧',t:'noun',w:`
m|Vater|Väter|father
f|Mutter|Mütter|mother
pl|Eltern|–|parents
m|Bruder|Brüder|brother
f|Schwester|Schwestern|sister
pl|Geschwister|–|siblings
m|Sohn|Söhne|son
f|Tochter|Töchter|daughter
n|Kind|Kinder|child
n|Baby|Babys|baby
m|Großvater|Großväter|grandfather
f|Großmutter|Großmütter|grandmother
m|Onkel|Onkel|uncle
f|Tante|Tanten|aunt
m|Mann|Männer|man, husband
f|Frau|Frauen|woman, wife
m|Freund|Freunde|friend (m), boyfriend
f|Freundin|Freundinnen|friend (f), girlfriend
m|Name|Namen|name
m|Geburtstag|Geburtstage|birthday
f|Hochzeit|Hochzeiten|wedding
m|Nachbar|Nachbarn|neighbour
f|Familie|Familien|family`},
{id:'wohn',n:'Wohnen',en:'Home',ic:'🏠',t:'noun',w:`
n|Haus|Häuser|house
f|Wohnung|Wohnungen|flat, apartment
n|Zimmer|Zimmer|room
f|Küche|Küchen|kitchen
n|Bad|Bäder|bathroom
n|Schlafzimmer|Schlafzimmer|bedroom
n|Wohnzimmer|Wohnzimmer|living room
m|Balkon|Balkone|balcony
m|Garten|Gärten|garden
f|Tür|Türen|door
n|Fenster|Fenster|window
m|Tisch|Tische|table
m|Stuhl|Stühle|chair
n|Bett|Betten|bed
m|Schrank|Schränke|cupboard, wardrobe
n|Sofa|Sofas|sofa
f|Lampe|Lampen|lamp
m|Schlüssel|Schlüssel|key
f|Miete|Mieten|rent
m|Kühlschrank|Kühlschränke|fridge`},
{id:'essen',n:'Essen & Trinken',en:'Food & drink',ic:'🥨',t:'noun',w:`
n|Brot|Brote|bread
n|Brötchen|Brötchen|bread roll
m|Käse|–|cheese
f|Butter|–|butter
n|Ei|Eier|egg
f|Milch|–|milk
m|Kaffee|–|coffee
m|Tee|Tees|tea
n|Wasser|–|water
m|Saft|Säfte|juice
m|Apfel|Äpfel|apple
f|Banane|Bananen|banana
f|Kartoffel|Kartoffeln|potato
f|Tomate|Tomaten|tomato
n|Gemüse|–|vegetables
n|Obst|–|fruit
n|Fleisch|–|meat
m|Fisch|Fische|fish
m|Reis|–|rice
m|Zucker|–|sugar
n|Salz|–|salt
m|Kuchen|Kuchen|cake
f|Suppe|Suppen|soup
n|Frühstück|Frühstücke|breakfast
n|Mittagessen|Mittagessen|lunch
n|Abendessen|Abendessen|dinner
f|Speisekarte|Speisekarten|menu
f|Rechnung|Rechnungen|bill
n|Glas|Gläser|glass
f|Tasse|Tassen|cup`},
{id:'kauf',n:'Einkaufen & Kleidung',en:'Shopping & clothes',ic:'🛍️',t:'noun',w:`
m|Supermarkt|Supermärkte|supermarket
n|Geschäft|Geschäfte|shop
m|Markt|Märkte|market
n|Kaufhaus|Kaufhäuser|department store
m|Preis|Preise|price
n|Geld|–|money
f|Kasse|Kassen|checkout, till
f|Tasche|Taschen|bag
f|Kleidung|–|clothes
f|Hose|Hosen|trousers
n|Hemd|Hemden|shirt
n|Kleid|Kleider|dress
f|Jacke|Jacken|jacket
m|Schuh|Schuhe|shoe
f|Größe|Größen|size
n|Angebot|Angebote|offer
f|Farbe|Farben|colour`},
{id:'arbeit',n:'Arbeit & Lernen',en:'Work & study',ic:'💼',t:'noun',w:`
f|Arbeit|Arbeiten|work, job
m|Beruf|Berufe|profession
f|Firma|Firmen|company
n|Büro|Büros|office
m|Chef|Chefs|boss (m)
f|Chefin|Chefinnen|boss (f)
m|Kollege|Kollegen|colleague (m)
f|Kollegin|Kolleginnen|colleague (f)
m|Termin|Termine|appointment
f|Schule|Schulen|school
f|Universität|Universitäten|university
m|Kurs|Kurse|course
f|Prüfung|Prüfungen|exam
m|Lehrer|Lehrer|teacher (m)
f|Lehrerin|Lehrerinnen|teacher (f)
m|Student|Studenten|student (m)
f|Studentin|Studentinnen|student (f)
n|Buch|Bücher|book
m|Kuli|Kulis|pen
m|Computer|Computer|computer
n|Handy|Handys|mobile phone
f|E-Mail|E-Mails|e-mail
m|Brief|Briefe|letter
f|Ausbildung|Ausbildungen|vocational training`},
{id:'frei',n:'Freizeit',en:'Free time',ic:'🎵',t:'noun',w:`
f|Freizeit|–|free time
n|Hobby|Hobbys|hobby
m|Sport|–|sport
n|Kino|Kinos|cinema
m|Film|Filme|film
n|Konzert|Konzerte|concert
f|Musik|–|music
n|Spiel|Spiele|game, match
n|Schwimmbad|Schwimmbäder|swimming pool
m|Park|Parks|park
n|Museum|Museen|museum
f|Party|Partys|party
n|Fest|Feste|celebration, festival
n|Geschenk|Geschenke|present, gift
f|Einladung|Einladungen|invitation
n|Wochenende|Wochenenden|weekend
m|Urlaub|Urlaube|holiday, vacation
n|Foto|Fotos|photo`},
{id:'reise',n:'Reisen & Verkehr',en:'Travel & transport',ic:'🚆',t:'noun',w:`
m|Bahnhof|Bahnhöfe|train station
m|Zug|Züge|train
m|Bus|Busse|bus
f|Haltestelle|Haltestellen|stop (bus, tram)
n|Auto|Autos|car
n|Fahrrad|Fahrräder|bicycle
n|Flugzeug|Flugzeuge|aeroplane
m|Flughafen|Flughäfen|airport
f|Fahrkarte|Fahrkarten|ticket (train, bus)
n|Gleis|Gleise|platform, track
f|Abfahrt|Abfahrten|departure
f|Ankunft|Ankünfte|arrival
f|Verspätung|Verspätungen|delay
n|Hotel|Hotels|hotel
m|Koffer|Koffer|suitcase
m|Pass|Pässe|passport
f|Reise|Reisen|journey, trip
n|Meer|Meere|sea
m|Berg|Berge|mountain
f|Straße|Straßen|street
f|Ampel|Ampeln|traffic light`},
{id:'stadt',n:'Stadt & Orte',en:'Town & places',ic:'🏙️',t:'noun',w:`
f|Stadt|Städte|town, city
n|Dorf|Dörfer|village
m|Platz|Plätze|square, place, seat
f|Bank|Banken|bank (money)
f|Post|–|post office
f|Apotheke|Apotheken|pharmacy
n|Krankenhaus|Krankenhäuser|hospital
n|Restaurant|Restaurants|restaurant
n|Café|Cafés|café
f|Kirche|Kirchen|church
f|Polizei|–|police
n|Rathaus|Rathäuser|town hall
f|Bibliothek|Bibliotheken|library
f|Ecke|Ecken|corner
m|Weg|Wege|way, path`},
{id:'koerper',n:'Gesundheit & Körper',en:'Health & body',ic:'🩺',t:'noun',w:`
m|Arzt|Ärzte|doctor (m)
f|Ärztin|Ärztinnen|doctor (f)
m|Kopf|Köpfe|head
n|Auge|Augen|eye
n|Ohr|Ohren|ear
f|Nase|Nasen|nose
m|Mund|Münder|mouth
m|Zahn|Zähne|tooth
m|Hals|Hälse|neck, throat
m|Arm|Arme|arm
f|Hand|Hände|hand
m|Bauch|Bäuche|stomach, belly
m|Rücken|Rücken|back
n|Bein|Beine|leg
m|Fuß|Füße|foot
n|Fieber|–|fever
f|Erkältung|Erkältungen|cold (illness)
n|Medikament|Medikamente|medicine
f|Tablette|Tabletten|tablet, pill
f|Praxis|Praxen|doctor's practice`},
{id:'zeit',n:'Zeit & Wetter',en:'Time & weather',ic:'⛅',t:'noun',w:`
m|Tag|Tage|day
f|Woche|Wochen|week
m|Monat|Monate|month
n|Jahr|Jahre|year
f|Stunde|Stunden|hour
f|Minute|Minuten|minute
f|Uhr|Uhren|clock, watch; o'clock
m|Morgen|Morgen|morning
m|Abend|Abende|evening
f|Nacht|Nächte|night
m|Sommer|Sommer|summer
m|Winter|Winter|winter
n|Wetter|–|weather
f|Sonne|Sonnen|sun
m|Regen|–|rain
m|Schnee|–|snow
m|Wind|Winde|wind
f|Temperatur|Temperaturen|temperature`},
{id:'verb',n:'Verben',en:'Verbs',ic:'⚡',t:'verb',w:`
sein|ist|ist gewesen|to be
haben|hat|hat gehabt|to have
werden|wird|ist geworden|to become
machen|macht|hat gemacht|to do, to make
gehen|geht|ist gegangen|to go, to walk
kommen|kommt|ist gekommen|to come
fahren|fährt|ist gefahren|to drive, to travel
fliegen|fliegt|ist geflogen|to fly
laufen|läuft|ist gelaufen|to run, to walk
bleiben|bleibt|ist geblieben|to stay
essen|isst|hat gegessen|to eat
trinken|trinkt|hat getrunken|to drink
schlafen|schläft|hat geschlafen|to sleep
sehen|sieht|hat gesehen|to see
lesen|liest|hat gelesen|to read
sprechen|spricht|hat gesprochen|to speak
schreiben|schreibt|hat geschrieben|to write
hören|hört|hat gehört|to hear, to listen
lernen|lernt|hat gelernt|to learn
arbeiten|arbeitet|hat gearbeitet|to work
wohnen|wohnt|hat gewohnt|to live (somewhere)
kaufen|kauft|hat gekauft|to buy
bezahlen|bezahlt|hat bezahlt|to pay
kosten|kostet|hat gekostet|to cost
kochen|kocht|hat gekocht|to cook
spielen|spielt|hat gespielt|to play
treffen|trifft|hat getroffen|to meet
helfen|hilft|hat geholfen|to help
geben|gibt|hat gegeben|to give
nehmen|nimmt|hat genommen|to take
finden|findet|hat gefunden|to find
suchen|sucht|hat gesucht|to look for
fragen|fragt|hat gefragt|to ask
antworten|antwortet|hat geantwortet|to answer
verstehen|versteht|hat verstanden|to understand
vergessen|vergisst|hat vergessen|to forget
wissen|weiß|hat gewusst|to know (a fact)
kennen|kennt|hat gekannt|to know (a person, place)
denken|denkt|hat gedacht|to think
bringen|bringt|hat gebracht|to bring
beginnen|beginnt|hat begonnen|to begin
besuchen|besucht|hat besucht|to visit
bekommen|bekommt|hat bekommen|to get, to receive
erzählen|erzählt|hat erzählt|to tell
gefallen|gefällt|hat gefallen|to please (Es gefällt mir = I like it)
schwimmen|schwimmt|ist geschwommen|to swim
tanzen|tanzt|hat getanzt|to dance
reisen|reist|ist gereist|to travel
warten|wartet|hat gewartet|to wait
öffnen|öffnet|hat geöffnet|to open
schließen|schließt|hat geschlossen|to close
waschen|wäscht|hat gewaschen|to wash
aufstehen|steht auf|ist aufgestanden|to get up
einkaufen|kauft ein|hat eingekauft|to go shopping
anrufen|ruft an|hat angerufen|to call (phone)
ankommen|kommt an|ist angekommen|to arrive
abfahren|fährt ab|ist abgefahren|to depart
einladen|lädt ein|hat eingeladen|to invite
fernsehen|sieht fern|hat ferngesehen|to watch TV
mitbringen|bringt mit|hat mitgebracht|to bring along
aufräumen|räumt auf|hat aufgeräumt|to tidy up
umziehen|zieht um|ist umgezogen|to move (house)
können|kann|hat gekonnt|can, to be able to
müssen|muss|hat gemusst|must, to have to
wollen|will|hat gewollt|to want
dürfen|darf|hat gedurft|may, to be allowed to
sollen|soll|hat gesollt|should, to be supposed to`},
{id:'adj',n:'Adjektive',en:'Adjectives',ic:'🎨',t:'adj',w:`
groß|größer|big, tall
klein|kleiner|small
alt|älter|old
neu|neuer|new
jung|jünger|young
gut|besser|good
schlecht|schlechter|bad
schön|schöner|beautiful, nice
teuer|teurer|expensive
billig|billiger|cheap
lang|länger|long
kurz|kürzer|short
schnell|schneller|fast
langsam|langsamer|slow
warm|wärmer|warm
kalt|kälter|cold
heiß|heißer|hot
hoch|höher|high
laut|lauter|loud
leise|leiser|quiet (sound)
hell|heller|bright, light
dunkel|dunkler|dark
leicht|leichter|easy, light
schwer|schwerer|difficult, heavy
müde|müder|tired
krank|kränker|ill
gesund|gesünder|healthy
glücklich|glücklicher|happy
traurig|trauriger|sad
lecker|leckerer|tasty
nett|netter|nice, kind
freundlich|freundlicher|friendly
früh|früher|early
spät|später|late
voll|voller|full
leer|leerer|empty
wichtig|wichtiger|important
ruhig|ruhiger|calm, quiet
viel|mehr|much, a lot
gern|lieber|gladly (ich esse gern = I like eating)`},
{id:'klein',n:'Kleine Wörter',en:'Little words',ic:'🔗',t:'small',w:`
heute||today
morgen||tomorrow
gestern||yesterday
jetzt||now
bald||soon
später||later
immer||always
oft||often
manchmal||sometimes
nie||never
schon||already
noch||still, yet
zuerst||first (of all)
dann||then
danach||after that
aber||but
oder||or
denn||because (normal word order)
weil||because (verb at the end)
dass||that (verb at the end)
wenn||if, when (verb at the end)`}
];
