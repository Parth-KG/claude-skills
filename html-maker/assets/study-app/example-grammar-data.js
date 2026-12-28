/* Grammar topics. Drill types: mc {q,o,a,ex} · order {q,w,acc,ex} (w = chips; acc = accepted sentences) · type {q,a:[answers],ex}.
   Topic ids are save keys: never rename. */
const G=[
{id:'wort',n:'Verb auf Position 2',en:'Word order: verb second',ic:'2️⃣',book:'early units',
rule:`<p>In a normal German sentence the <b>conjugated verb is always in position 2</b>. Position 1 can be the subject, a time, a place… If it isn't the subject, the subject moves <b>behind</b> the verb.</p>
<table><tr><th>1</th><th>2 (verb)</th><th>rest</th></tr>
<tr><td>Ich</td><td class="end">arbeite</td><td>heute nicht.</td></tr>
<tr><td>Heute</td><td class="end">arbeite</td><td>ich nicht.</td></tr>
<tr><td>Am Montag</td><td class="end">habe</td><td>ich einen Termin.</td></tr></table>
<p><b>Questions:</b> W-question → W-word, then verb (<i>Wo <b>wohnst</b> du?</i>). Yes/no question → verb first (<i><b>Kommst</b> du morgen?</i>).</p>`,
ex:['Heute arbeite ich nicht.','Am Montag habe ich einen Termin.','Wo wohnst du?','Kommst du morgen?'],
d:[
{t:'order',q:'Build the sentence, starting with "Heute".',w:['Heute','arbeite','ich','nicht'],acc:['Heute arbeite ich nicht'],ex:'Time first → verb second → subject third.'},
{t:'order',q:'Build the sentence.',w:['Am Montag','habe','ich','einen Termin'],acc:['Am Montag habe ich einen Termin','Ich habe am Montag einen Termin'],ex:'Either the time or the subject can come first, but the verb stays in position 2.'},
{t:'order',q:'Make a W-question.',w:['Wo','wohnst','du'],acc:['Wo wohnst du?'],ex:'W-word first, verb second.'},
{t:'order',q:'Make a yes/no question.',w:['Kommst','du','morgen'],acc:['Kommst du morgen?'],ex:'Yes/no questions start with the verb.'},
{t:'mc',q:'Morgen ___ ins Kino.',o:['wir gehen','gehen wir','gehen'],a:1,ex:'"Morgen" is position 1, so the verb comes next: Morgen gehen wir ins Kino.'},
{t:'mc',q:'Was ___ du am Wochenende?',o:['machst','machen','macht'],a:0,ex:'du → -st: du machst.'},
{t:'mc',q:'Which sentence is correct?',o:['Im Sommer ich fahre nach Goa.','Im Sommer fahre ich nach Goa.','Ich im Sommer fahre nach Goa.'],a:1,ex:'Verb in position 2. "Im Sommer" takes position 1, so the subject goes after the verb.'},
{t:'order',q:'Build the sentence.',w:['Ich','spreche','ein bisschen','Deutsch'],acc:['Ich spreche ein bisschen Deutsch'],ex:'Subject, verb, then the rest.'}
]},
{id:'akk',n:'Akkusativ',en:'The accusative',ic:'🎯',book:'early units',
rule:`<p>The <b>direct object</b> (the thing you have, buy, see, need…) is in the accusative. Good news: <b>only the masculine changes</b>.</p>
<table><tr><th></th><th>der (m)</th><th>die (f)</th><th>das (n)</th><th>die (Pl.)</th></tr>
<tr><td>Nominativ</td><td>der / ein / kein</td><td>die / eine / keine</td><td>das / ein / kein</td><td>die / – / keine</td></tr>
<tr><td>Akkusativ</td><td>de<b class="end">n</b> / ein<b class="end">en</b> / kein<b class="end">en</b></td><td>die / eine / keine</td><td>das / ein / kein</td><td>die / – / keine</td></tr></table>
<p><b>Pronouns:</b> ich → <b class="end">mich</b> · du → <b class="end">dich</b> · er → <b class="end">ihn</b> · sie → sie · es → es · wir → <b class="end">uns</b> · ihr → <b class="end">euch</b> · Sie → Sie</p>
<p>Typical verbs: haben, brauchen, kaufen, sehen, suchen, essen, trinken, möchten, es gibt.</p>`,
ex:['Ich kaufe einen Apfel.','Hast du einen Hund?','Es gibt hier keinen Supermarkt.','Ich liebe ihn.'],
d:[
{t:'mc',q:'Ich kaufe ___ Apfel.',o:['ein','einen','einem'],a:1,ex:'der Apfel → accusative masculine: einen Apfel.'},
{t:'mc',q:'Hast du ___ Hund?',o:['ein','einen','eine'],a:1,ex:'der Hund → einen Hund.'},
{t:'mc',q:'Ich brauche ___ neue Jacke.',o:['ein','einen','eine'],a:2,ex:'die Jacke is feminine, and the feminine doesn\'t change: eine.'},
{t:'mc',q:'Wir haben ___ Auto.',o:['kein','keinen','keine'],a:0,ex:'das Auto is neuter, and the neuter doesn\'t change: kein Auto.'},
{t:'mc',q:'Siehst du ___ Mann dort?',o:['der','den','dem'],a:1,ex:'der Mann → den Mann (accusative).'},
{t:'mc',q:'Ich trinke ___ Kaffee.',o:['der','den','dem'],a:1,ex:'der Kaffee → den Kaffee.'},
{t:'mc',q:'Es gibt hier ___ Supermarkt.',o:['kein','keinen','keine'],a:1,ex:'"Es gibt" + accusative. der Supermarkt → keinen.'},
{t:'mc',q:'Thomas ist nett. Ich mag ___.',o:['er','ihn','ihm'],a:1,ex:'er → ihn in the accusative.'},
{t:'mc',q:'Kennst du ___ noch? Ich bin Priya!',o:['ich','mich','mir'],a:1,ex:'ich → mich in the accusative.'}
]},
{id:'modal',n:'Modalverben',en:'Modal verbs',ic:'🔑',book:'early units',
rule:`<p>können, müssen, wollen, dürfen, sollen, möchten. The modal is in <b>position 2</b>, and the second verb goes to the <b>end, in the infinitive</b>.</p>
<table><tr><th></th><th>können</th><th>müssen</th><th>wollen</th><th>dürfen</th><th>möchten</th></tr>
<tr><td>ich</td><td class="end">kann</td><td class="end">muss</td><td class="end">will</td><td class="end">darf</td><td>möchte</td></tr>
<tr><td>du</td><td>kannst</td><td>musst</td><td>willst</td><td>darfst</td><td>möchtest</td></tr>
<tr><td>er/sie/es</td><td class="end">kann</td><td class="end">muss</td><td class="end">will</td><td class="end">darf</td><td>möchte</td></tr>
<tr><td>wir/sie/Sie</td><td>können</td><td>müssen</td><td>wollen</td><td>dürfen</td><td>möchten</td></tr></table>
<p>⚠ ich and er have the <b>same</b> form and no -t: <i>ich kann, er kann</i>.</p>`,
ex:['Ich kann heute nicht kommen.','Du musst mehr Wasser trinken.','Ich möchte einen Kaffee trinken.','Kannst du mir helfen?'],
d:[
{t:'mc',q:'Ich ___ heute nicht kommen.',o:['kann','kannst','können'],a:0,ex:'ich kann (no ending).'},
{t:'mc',q:'Du ___ mehr Wasser trinken.',o:['musst','muss','müssen'],a:0,ex:'du musst.'},
{t:'order',q:'Build the sentence.',w:['Ich','möchte','einen Kaffee','trinken'],acc:['Ich möchte einen Kaffee trinken'],ex:'Modal in position 2, infinitive at the end.'},
{t:'order',q:'Build the sentence.',w:['Wir','müssen','am Samstag','arbeiten'],acc:['Wir müssen am Samstag arbeiten','Am Samstag müssen wir arbeiten'],ex:'arbeiten goes to the end.'},
{t:'mc',q:'Hier ___ man nicht rauchen.',o:['darf','dürfen','darfst'],a:0,ex:'man is like er: man darf.'},
{t:'mc',q:'Er ___ Deutsch lernen.',o:['will','wollt','willst'],a:0,ex:'er will (same as ich will).'},
{t:'mc',q:'Kannst du mir ___?',o:['helfen','hilfst','geholfen'],a:0,ex:'After a modal: the infinitive.'},
{t:'order',q:'Make a yes/no question.',w:['Kannst','du','mir','helfen'],acc:['Kannst du mir helfen?'],ex:'Question: modal first, infinitive at the end.'}
]},
{id:'trenn',n:'Trennbare Verben',en:'Separable verbs',ic:'✂️',book:'early units',
rule:`<p>Verbs like <i>aufstehen, anrufen, einkaufen, fernsehen</i> split in the present: the verb goes to position 2, and the <b>prefix goes to the very end</b>.</p>
<table><tr><th>Infinitive</th><th>Present</th><th>Perfekt</th></tr>
<tr><td>aufstehen</td><td>Ich stehe um 7 Uhr <b class="end">auf</b>.</td><td>Ich bin <b class="end">auf</b>ge<b>standen</b>.</td></tr>
<tr><td>anrufen</td><td>Ich rufe dich morgen <b class="end">an</b>.</td><td>Ich habe dich <b class="end">an</b>gerufen.</td></tr>
<tr><td>einkaufen</td><td>Wir kaufen heute <b class="end">ein</b>.</td><td>Wir haben <b class="end">ein</b>gekauft.</td></tr></table>
<p>With a modal it stays together at the end: <i>Ich muss heute <b>einkaufen</b>.</i> In the Perfekt, <b>-ge-</b> goes between the prefix and the verb.</p>`,
ex:['Ich stehe um sieben Uhr auf.','Ich rufe dich morgen an.','Der Zug kommt um acht Uhr an.','Ich muss heute einkaufen.'],
d:[
{t:'mc',q:'Ich ___ um sieben Uhr ___. (aufstehen)',o:['stehe … auf','aufstehe … –','stehe … an'],a:0,ex:'Ich stehe um sieben Uhr auf: the prefix goes to the end.'},
{t:'order',q:'Build the sentence.',w:['Ich','rufe','dich','morgen','an'],acc:['Ich rufe dich morgen an','Morgen rufe ich dich an'],ex:'"an" goes to the very end.'},
{t:'order',q:'Build the sentence.',w:['Der Zug','kommt','um 8 Uhr','an'],acc:['Der Zug kommt um 8 Uhr an','Um 8 Uhr kommt der Zug an'],ex:'ankommen → kommt … an.'},
{t:'mc',q:'Wann ___ der Film ___? (anfangen)',o:['fängt … an','anfängt … –','fangt … an'],a:0,ex:'anfangen → er fängt … an (with umlaut, like fahren → fährt).'},
{t:'mc',q:'Ich muss heute ___.',o:['einkaufen','kaufe ein','eingekauft'],a:0,ex:'With a modal, the separable verb stays together at the end.'},
{t:'mc',q:'Ich habe meine Freunde ___.',o:['eingeladen','geeinladen','einladen'],a:0,ex:'Perfekt: ein + ge + laden = eingeladen.'},
{t:'mc',q:'Am Abend ___ ich ___. (fernsehen)',o:['sehe … fern','fernsehe … –','sehe … an'],a:0,ex:'fernsehen → ich sehe … fern.'},
{t:'mc',q:'Räumst du heute dein Zimmer ___?',o:['auf','an','ein'],a:0,ex:'aufräumen = to tidy up → räumst … auf.'}
]},
{id:'perf',n:'Perfekt',en:'Past tense (Perfekt)',ic:'⏪',book:'A2 core · by 31 March',
rule:`<p>Spoken past tense = <b>haben/sein</b> in position 2 + <b>Partizip II</b> at the end.</p>
<table><tr><th>Type</th><th>Pattern</th><th>Example</th></tr>
<tr><td>regular</td><td><b class="end">ge</b>…<b class="end">t</b></td><td>machen → gemacht, kaufen → gekauft</td></tr>
<tr><td>irregular</td><td><b class="end">ge</b>…<b class="end">en</b></td><td>essen → gegessen, schreiben → geschrieben</td></tr>
<tr><td>separable</td><td>prefix + <b class="end">ge</b> + …</td><td>einkaufen → eingekauft</td></tr>
<tr><td>be-/ver-/er-, -ieren</td><td><b class="end">no ge-</b></td><td>besucht, verstanden, erzählt, telefoniert</td></tr></table>
<p><b>sein</b> for movement from A to B and for change: gehen, fahren, kommen, fliegen, laufen, aufstehen. Also <b>sein</b> and <b>bleiben</b>: <i>ich bin gewesen, ich bin geblieben</i>. Almost everything else takes <b>haben</b>.</p>`,
ex:['Ich habe gestern Pizza gegessen.','Wir sind nach Berlin gefahren.','Am Wochenende habe ich meine Oma besucht.','Er ist zu Hause geblieben.'],
d:[
{t:'mc',q:'Ich ___ gestern Pizza gegessen.',o:['habe','bin','hat'],a:0,ex:'essen → haben.'},
{t:'mc',q:'Wir ___ nach Berlin gefahren.',o:['haben','sind','seid'],a:1,ex:'fahren = movement → sein. wir sind.'},
{t:'type',q:'machen → Ich habe ___',a:['gemacht'],ex:'Regular: ge-mach-t.'},
{t:'type',q:'kaufen → Ich habe ___',a:['gekauft'],ex:'Regular: ge-kauf-t.'},
{t:'mc',q:'Sie ist um 7 Uhr ___.',o:['aufgestanden','aufgesteht','geaufstanden'],a:0,ex:'auf + ge + standen.'},
{t:'mc',q:'Hast du das ___?',o:['verstanden','geverstanden','verstehen'],a:0,ex:'ver- verbs: no ge-.'},
{t:'type',q:'schreiben → Ich habe ___',a:['geschrieben'],ex:'Irregular: geschrieben.'},
{t:'order',q:'Build the sentence.',w:['Ich','habe','am Wochenende','meine Oma','besucht'],acc:['Ich habe am Wochenende meine Oma besucht','Am Wochenende habe ich meine Oma besucht'],ex:'haben in position 2, participle at the end. besuchen → besucht (no ge-).'},
{t:'mc',q:'Er ___ zu Hause geblieben.',o:['hat','ist','war'],a:1,ex:'bleiben → sein.'},
{t:'type',q:'trinken → Ich habe ___',a:['getrunken'],ex:'Irregular: getrunken.'}
]},
{id:'praet',n:'war & hatte',en:'Simple past of sein / haben',ic:'🕰️',book:'A2 core',
rule:`<p>For <b>sein</b> and <b>haben</b> (and the modals), Germans normally use the simple past, not the Perfekt.</p>
<table><tr><th></th><th>sein</th><th>haben</th><th>können</th></tr>
<tr><td>ich</td><td class="end">war</td><td class="end">hatte</td><td>konnte</td></tr>
<tr><td>du</td><td>war<b class="end">st</b></td><td>hatte<b class="end">st</b></td><td>konntest</td></tr>
<tr><td>er/sie/es</td><td class="end">war</td><td class="end">hatte</td><td>konnte</td></tr>
<tr><td>wir</td><td>war<b class="end">en</b></td><td>hatte<b class="end">n</b></td><td>konnten</td></tr>
<tr><td>ihr</td><td>war<b class="end">t</b></td><td>hatte<b class="end">t</b></td><td>konntet</td></tr>
<tr><td>sie/Sie</td><td>war<b class="end">en</b></td><td>hatte<b class="end">n</b></td><td>konnten</td></tr></table>
<p>Also: musste, wollte, durfte. ich and er are again the same.</p>`,
ex:['Gestern war ich krank.','Wie war der Urlaub?','Wir hatten keine Zeit.','Gestern konnte ich leider nicht kommen.'],
d:[
{t:'mc',q:'Gestern ___ ich krank.',o:['war','warst','waren'],a:0,ex:'ich war.'},
{t:'mc',q:'___ du am Wochenende zu Hause?',o:['Warst','War','Wart'],a:0,ex:'du warst.'},
{t:'mc',q:'Wir ___ keine Zeit.',o:['hatte','hatten','hattet'],a:1,ex:'wir hatten.'},
{t:'mc',q:'Wie ___ der Urlaub?',o:['war','waren','hatte'],a:0,ex:'der Urlaub = er → war.'},
{t:'mc',q:'Ich ___ Kopfschmerzen.',o:['hatte','hattest','war'],a:0,ex:'Kopfschmerzen haben → ich hatte.'},
{t:'mc',q:'Ihr ___ sehr nett.',o:['war','wart','waren'],a:1,ex:'ihr wart.'},
{t:'mc',q:'Gestern ___ ich leider nicht kommen.',o:['konnte','konntest','können'],a:0,ex:'ich konnte, the simple past of können.'}
]},
{id:'dat',n:'Dativ',en:'The dative',ic:'🎁',book:'A2 core · by 31 March',
rule:`<p>The dative is the <b>receiver</b> (the person you give to or help), and it comes after some verbs and prepositions.</p>
<table><tr><th></th><th>der (m)</th><th>die (f)</th><th>das (n)</th><th>die (Pl.)</th></tr>
<tr><td>Dativ</td><td>de<b class="end">m</b> / ein<b class="end">em</b></td><td>de<b class="end">r</b> / ein<b class="end">er</b></td><td>de<b class="end">m</b> / ein<b class="end">em</b></td><td>de<b class="end">n</b> … + <b class="end">n</b></td></tr></table>
<p><b>Pronouns:</b> ich → <b class="end">mir</b> · du → <b class="end">dir</b> · er → <b class="end">ihm</b> · sie → <b class="end">ihr</b> · es → <b class="end">ihm</b> · wir → <b class="end">uns</b> · ihr → <b class="end">euch</b> · sie → <b class="end">ihnen</b> · Sie → <b class="end">Ihnen</b></p>
<p>Dative verbs: <b>helfen, danken, gefallen, gehören, schmecken, antworten</b>. Giving: <i>Ich gebe <b>der Frau</b> (Dat) <b>das Geld</b> (Akk).</i></p>`,
ex:['Ich helfe dem Mann.','Das Buch gefällt mir.','Wie geht es dir?','Ich schenke dem Kind einen Ball.'],
d:[
{t:'mc',q:'Ich helfe ___ Mann.',o:['der','den','dem'],a:2,ex:'helfen + dative; der Mann → dem Mann.'},
{t:'mc',q:'Das Buch gefällt ___. (ich)',o:['mich','mir','ich'],a:1,ex:'gefallen + dative: mir.'},
{t:'mc',q:'Ich gebe ___ Frau das Geld.',o:['die','der','den'],a:1,ex:'The receiver is dative: die Frau → der Frau.'},
{t:'mc',q:'Vielen Dank! Wir danken ___. (Sie)',o:['Sie','Ihnen','Ihr'],a:1,ex:'danken + dative: Ihnen.'},
{t:'mc',q:'Ich schenke ___ Kind einen Ball.',o:['das','dem','den'],a:1,ex:'das Kind → dem Kind (dative).'},
{t:'mc',q:'Kannst du ___ helfen? (wir)',o:['uns','wir','unser'],a:0,ex:'wir → uns.'},
{t:'mc',q:'Wie geht es ___? (du)',o:['dich','dir','du'],a:1,ex:'Wie geht es dir? is a fixed phrase with the dative.'},
{t:'mc',q:'Der Kuchen schmeckt ___ Kindern.',o:['die','den','dem'],a:1,ex:'Plural dative: den + noun + n → den Kindern.'}
]},
{id:'praep',n:'Präpositionen',en:'Prepositions',ic:'📍',book:'A2 core · by 31 March',
rule:`<table><tr><th>Always Akkusativ</th><th>Always Dativ</th><th>Wo? Dativ · Wohin? Akkusativ</th></tr>
<tr><td><b>für, ohne, durch, gegen, um</b></td><td><b>aus, bei, mit, nach, seit, von, zu</b></td><td><b>in, an, auf, über, unter, vor, hinter, neben, zwischen</b></td></tr></table>
<p><b>Short forms:</b> zu dem = <b class="end">zum</b> · zu der = <b class="end">zur</b> · in dem = <b class="end">im</b> · in das = <b class="end">ins</b> · an dem = <b class="end">am</b> · bei dem = <b class="end">beim</b> · von dem = <b class="end">vom</b></p>
<p><b>Wo?</b> (where, no movement) → Dativ: <i>Ich bin <b>im</b> Kino.</i><br><b>Wohin?</b> (moving to) → Akkusativ: <i>Ich gehe <b>ins</b> Kino.</i></p>
<p>⚠ <b>nach Hause</b> (going home) · <b>zu Hause</b> (at home).</p>`,
ex:['Ich fahre mit dem Bus.','Ich gehe heute zum Arzt.','Wir gehen ins Kino.','Ich bin zu Hause.'],
d:[
{t:'mc',q:'Ich fahre mit ___ Bus.',o:['der','den','dem'],a:2,ex:'mit + dative: der Bus → dem Bus.'},
{t:'mc',q:'Das Geschenk ist für ___ Mutter.',o:['mein','meine','meiner'],a:1,ex:'für + accusative; feminine doesn\'t change: meine.'},
{t:'mc',q:'Ich gehe heute ___ Arzt.',o:['zum','zur','zu'],a:0,ex:'zu + dem Arzt = zum Arzt.'},
{t:'mc',q:'Sie wohnt seit ___ Jahr in Berlin.',o:['ein','einem','einen'],a:1,ex:'seit + dative: das Jahr → einem Jahr.'},
{t:'mc',q:'Das Buch liegt auf ___ Tisch. (Wo?)',o:['den','dem','der'],a:1,ex:'Wo? → dative: dem Tisch.'},
{t:'mc',q:'Ich lege das Buch auf ___ Tisch. (Wohin?)',o:['den','dem','der'],a:0,ex:'Wohin? (movement) → accusative: den Tisch.'},
{t:'mc',q:'Wir gehen am Abend ___ Kino.',o:['im','ins','in'],a:1,ex:'Going there (Wohin?) → in das = ins.'},
{t:'mc',q:'Ich bin gerade ___ Kino.',o:['im','ins','in den'],a:0,ex:'Being there (Wo?) → in dem = im.'},
{t:'mc',q:'Ich komme ___ Indien.',o:['von','aus','nach'],a:1,ex:'Your country of origin: aus.'},
{t:'mc',q:'Um 18 Uhr fahre ich ___ Hause.',o:['nach','zu','bei'],a:0,ex:'Going home = nach Hause.'},
{t:'mc',q:'Heute Abend bin ich ___ Hause.',o:['nach','zu','bei'],a:1,ex:'At home = zu Hause.'}
]},
{id:'neben',n:'weil · dass · wenn',en:'Subordinate clauses',ic:'🔚',book:'A2 core · by 31 March',
rule:`<p>After <b>weil</b> (because), <b>dass</b> (that) and <b>wenn</b> (if, when) the conjugated verb goes to the <b>end</b>. Always put a comma before them.</p>
<table><tr><th>Main clause</th><th>Subordinate clause → verb at the end</th></tr>
<tr><td>Ich komme nicht,</td><td>weil ich krank <b class="end">bin</b>.</td></tr>
<tr><td>Ich glaube,</td><td>dass es morgen <b class="end">regnet</b>.</td></tr>
<tr><td>Ich lerne Deutsch,</td><td>weil ich in Deutschland studieren <b class="end">möchte</b>.</td></tr></table>
<p><b>denn</b> also means "because", but keeps normal word order: <i>…, denn ich <b>bin</b> krank.</i><br>If the wenn-clause comes first, the main clause starts with the verb: <i>Wenn ich Zeit habe, <b>lese</b> ich.</i></p>`,
ex:['Ich komme nicht, weil ich krank bin.','Ich glaube, dass es morgen regnet.','Wenn ich Zeit habe, lese ich ein Buch.'],
d:[
{t:'order',q:'Ich komme nicht, weil …',w:['ich','bin','krank'],acc:['ich krank bin'],ex:'weil → verb at the end: ich krank bin.'},
{t:'order',q:'Ich glaube, dass …',w:['morgen','regnet','es'],acc:['es morgen regnet'],ex:'dass → verb at the end.'},
{t:'order',q:'Ich lerne Deutsch, weil …',w:['ich','möchte','in Deutschland','studieren'],acc:['ich in Deutschland studieren möchte'],ex:'With a modal, the modal comes last: studieren möchte.'},
{t:'mc',q:'Ich bleibe zu Hause, weil ich müde ___.',o:['bin','ist','sein'],a:0,ex:'ich bin, at the end.'},
{t:'mc',q:'Which sentence is correct?',o:['Ich weiß, dass du hast keine Zeit.','Ich weiß, dass du keine Zeit hast.','Ich weiß, dass hast du keine Zeit.'],a:1,ex:'dass → verb at the end.'},
{t:'mc',q:'___ das Wetter schön ist, gehen wir in den Park.',o:['Wenn','Dass','Denn'],a:0,ex:'wenn = if/when.'},
{t:'mc',q:'Ich komme nicht, ___ ich habe keine Zeit.',o:['weil','denn','dass'],a:1,ex:'The verb "habe" is in normal position 2, so it must be denn.'},
{t:'order',q:'Wenn ich Zeit habe, …',w:['ich','lese','ein Buch'],acc:['lese ich ein Buch'],ex:'The wenn-clause takes position 1, so the main clause starts with the verb.'}
]},
{id:'komp',n:'Komparativ',en:'Comparing things',ic:'📏',book:'A2 core',
rule:`<p><b>Comparative:</b> adjective + <b class="end">-er</b> + <b>als</b>. <b>Superlative:</b> <b>am</b> + adjective + <b class="end">-sten</b>. Short words often get an umlaut.</p>
<table><tr><th></th><th>Komparativ</th><th>Superlativ</th></tr>
<tr><td>klein</td><td>klein<b class="end">er</b></td><td>am klein<b class="end">sten</b></td></tr>
<tr><td>groß</td><td>gr<b class="end">ö</b>ß<b class="end">er</b></td><td>am größten</td></tr>
<tr><td>alt</td><td><b class="end">ä</b>lt<b class="end">er</b></td><td>am ältesten</td></tr>
<tr><td>gut</td><td><b class="end">besser</b></td><td>am <b class="end">besten</b></td></tr>
<tr><td>gern</td><td><b class="end">lieber</b></td><td>am <b class="end">liebsten</b></td></tr>
<tr><td>viel</td><td><b class="end">mehr</b></td><td>am <b class="end">meisten</b></td></tr></table>
<p>Different → <b>als</b>: <i>größer als ich</i>. The same → <b>so … wie</b>: <i>so groß wie ich</i>.</p>`,
ex:['Mein Bruder ist älter als ich.','Ich trinke lieber Tee als Kaffee.','Am liebsten esse ich Pizza.','Ich bin so groß wie meine Schwester.'],
d:[
{t:'mc',q:'Berlin ist ___ als München. (groß)',o:['großer','größer','mehr groß'],a:1,ex:'groß → größer (umlaut + er).'},
{t:'mc',q:'Mein Bruder ist älter ___ ich.',o:['als','wie','dann'],a:0,ex:'Comparative + als.'},
{t:'mc',q:'Ich bin so groß ___ meine Schwester.',o:['als','wie','so'],a:1,ex:'so … wie = as … as.'},
{t:'mc',q:'Ich trinke ___ Tee als Kaffee. (gern)',o:['gerner','lieber','mehr gern'],a:1,ex:'gern → lieber → am liebsten.'},
{t:'mc',q:'Am ___ esse ich Pizza. (gern)',o:['liebsten','besten','meisten'],a:0,ex:'gern → am liebsten.'},
{t:'mc',q:'Im Winter ist es ___ als im Sommer. (kalt)',o:['kalter','kälter','kältest'],a:1,ex:'kalt → kälter.'},
{t:'mc',q:'Lisa singt gut, aber Anna singt ___.',o:['guter','besser','am besten'],a:1,ex:'gut → besser (comparing two people).'},
{t:'type',q:'teuer → Das Hotel ist ___ als die Pension.',a:['teurer'],ex:'teuer drops the e: teurer.'}
]}
];
