# **Rezultāti**

## **1. Kas ir šie dati un no kurienes tie nāk?**

Datu kopa satur informāciju par rūpnieciskās iekārtas darbības procesu. Tajā iekļauts produkta kvalitātes veids (L, M vai H), gaisa temperatūra (K), procesa temperatūra (K), rotācijas ātrums (apgr./min), griezes moments (Nm), instrumenta nodilums (minūtēs), kopējais `machine failure` apzīmējums (1 = bojājums, 0 = normāla darbība), kā arī piecas kolonnas, kas norāda, kāda veida bojājums ir noticis: instrumenta nodiluma bojājums (TWF), siltuma izkliedes bojājums (HDF), jaudas bojājums (PWF), pārslodzes bojājums (OSF) un nejaušs bojājums (RNF).

Katrā no 10 000 rindām ir aprakstīts viens iekārtas darbības process.

Šī ir AI4I 2020 prognozējošās apkopes datu kopa no UCI Mašīnmācīšanās krātuves ([https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset?utm_source=chatgpt.com)), kurai ir CC BY 4.0 licence.

UCI norāda, ka tā ir *sintētiska* datu kopa, kas izveidota, lai atspoguļotu reālus prognozējošās apkopes datus. Tas nozīmē, ka vērtības ir ģenerētas pēc noteiktiem nosacījumiem, nevis iegūtas, veicot mērījumus reālās iekārtās.

Es lejupielādēju failu 29.11.2026. un saglabāju to nemainītu mapē `dati/`. Sīkāka informācija atrodama failā `dati/AVOTS.txt`.

## **2. Kādas problēmas bija datos un ko es ar tām izdarīju?**

Es pārbaudīju, vai datos nav trūkstošu vērtību un dublētu rindu. Netika atrasta neviena (0 trūkstošu vērtību un 0 dublētu rindu), tāpēc šajā ziņā datu tīrīšana nebija nepieciešama.

Tomēr es atklāju divas citas problēmas.

**Pirmkārt**, kolonnu nosaukumos bija atstarpes un iekavas (piemēram, `Air temperature [K]`), tāpēc es tos pārdēvēju vienkāršākos nosaukumos, piemēram, `air_temp_k`.

**Otrkārt**, 27 rindās bija pretrunas starp kopējo bojājuma apzīmējumu un bojājumu veidu kolonnām:

- 18 rindās `machine failure = 0`, lai gan nejauša bojājuma (RNF) vērtība bija 1.
- 9 rindās `machine failure = 1`, lai gan neviens bojājuma veids nebija atzīmēts.

Es izdzēsu šīs 27 rindas, nevis laboju tās, jo nebija iespējams noteikt, kurš no diviem pretrunīgajiem apzīmējumiem ir pareizs. Turklāt 27 rindas veido tikai 0,27% no visiem datiem.

Failā sākumā bija arī slēpta baitu secības atzīme (BOM), ko `pandas` bibliotēka parasti apstrādā automātiski. Tomēr drošības nolūkos es izmantoju `utf-8-sig` kodējumu.

Pirms datu tīrīšanas bija 10 000 rindu, bet pēc tās palika 9973 rindas. Bojājumu gadījumu skaits samazinājās no 339 līdz 330.

## **3. Ko modelis prognozē un cik labi tas darbojas?**

Modelis prognozē `machine_failure` vērtību (vai iekārta sabojāsies), izmantojot šādus datus:

- Produkta veidu.
- Gaisa temperatūru.
- Procesa temperatūru.
- Rotācijas ātrumu.
- Griezes momentu.
- Instrumenta nodilumu.

Es modelim neiekļāvu piecas bojājumu veidu kolonnas, jo tajās jau ir tieši norādīta atbilde par iespējamo bojājumu.

Tas ir Random Forest (nejaušā meža) klasifikācijas modelis, kas tika apmācīts ar 7978 rindām un pārbaudīts ar 1995 rindām (80/20 sadalījums).

**Modeļa darbības rezultāti**

# **98,50%**

Modeļa precizitāte

# **96,69%**

Bāzes modeļa precizitāte

# **55%**

Bojājumu noteikšanas pilnīgums (Recall)

# **100%**

Pozitīvo prognožu precizitāte (Precision)

Bāzes modelis vienmēr prognozē, ka bojājuma nebūs.

Tātad izveidotais modelis darbojas labāk par bāzes modeli, taču tikai par 1,81 procentpunktu.

Tomēr kopējā precizitāte neatspoguļo vienu būtisku trūkumu: no 1995 pārbaudes rindām tikai 66 bija reāli bojājumi. Modelis atklāja 36 no tiem (pilnīgums jeb Recall – 0,55), bet 30 bojājumus nepamanīja.

Modelis neradīja nevienu kļūdainu brīdinājumu (Precision – 1,00).

## **4. Ko es darītu ar modeļa prognozi, ja tas darbotos reālā sistēmā?**

Ja modelis prognozētu iespējamu bojājumu, uzraudzības sistēma izveidotu brīdinājumu apkopes tehniķim.

Pēc tam tehniķis pārbaudītu konkrētās iekārtas instrumenta nodilumu, griezes momentu un temperatūru. Ja problēma apstiprinātos, viņš nomainītu instrumentu vai ieplānotu apkopi nākamajā plānotajā iekārtas apturēšanas reizē, nevis gaidītu, līdz iekārta pilnībā sabojājas.

Galīgo lēmumu pieņem tehniķis, nevis modelis.

## **5. Kas notiek, ja modelis kļūdās?**

**A. Kļūdains brīdinājums (modelis prognozē bojājumu, bet iekārta darbojas normāli).**

Tehniķim jātērē laiks, lai pārbaudītu iekārtu, kurai patiesībā nav problēmu. Sliktākajā gadījumā iekārtu var nevajadzīgi apturēt vai nomainīt instrumentu, kas rada laika un ražošanas izmaksas.

Manā pārbaudes datu kopā šāda kļūda nenotika (0 kļūdainu brīdinājumu no 1929 normālas darbības gadījumiem), taču, izmantojot citus datus, tā varētu rasties.

**B. Nepamanīts bojājums (modelis prognozē normālu darbību, bet patiesībā ir bojājums).**

Brīdinājums netiek izveidots, tāpēc neviens nepārbauda iekārtu un bojājums netiek novērsts laikus. Tā rezultātā iekārta var sabojāties ražošanas laikā.

Tas var izraisīt instrumentu vai produktu bojājumus, neplānotu ražošanas pārtraukumu un remonta izmaksas.

Manā pārbaudes datu kopā tas notika 30 reizes no 66 reāliem bojājumiem (45%).

Šai sistēmai nepamanīts bojājums ir nopietnāka problēma. Kļūdains brīdinājums rada papildu pārbaudes izmaksas, savukārt nepamanīts bojājums var izraisīt neplānotu ražošanas pārtraukumu.

Turklāt modelis nepamana gandrīz pusi no visiem bojājumiem. Tāpēc modeļa prognozi „normāla darbība” nevar uzskatīt par pierādījumu tam, ka iekārta ir pilnīgā darba kārtībā.

## **6. Kādiem mērķiem šo modeli NEDRĪKST izmantot?**

Šo modeli nedrīkst izmantot, lai izlaistu vai atceltu regulārās pārbaudes un plānoto apkopi tikai tāpēc, ka modelis prognozē normālu darbību.

Pārbaudes datos modelis nepamanīja 45% reālo bojājumu. Tāpēc tehniķis, kurš pilnībā paļautos uz modeļa prognozēm, varētu nepārbaudīt iekārtu, kurai patiesībā ir bojājums.

Turklāt modelis tika apmācīts ar sintētiskiem datiem, tāpēc pirms tā izmantošanas reālā rūpnīcā tas būtu atkārtoti jāpārbauda ar reālu iekārtu datiem.

## **Pašvērtējums**

Man veiksmīgi izdevās izveidot pilnu darba procesu, kurā datu tīrīšana, modelis un pārskats izmanto vienus un tos pašus datus un katru reizi, tos palaižot, iegūst vienādus rezultātus.

Visgrūtākā daļa bija tā, ka datu kopā nebija trūkstošu vērtību vai dublētu rindu, tāpēc man bija jāmeklē cita veida problēmas. Rezultātā es atradu 27 rindas ar pretrunīgiem bojājumu apzīmējumiem.

Nākamajā reizē es izmēģinātu arī citus modeļa iestatījumus, lai tas spētu atklāt vairāk reālo bojājumu, jo pašreizējais modelis atrod tikai 55% no tiem.
