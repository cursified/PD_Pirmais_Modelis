# **Rezultāti**

## **1. Kas ir šie dati un no kurienes tie nāk?**

Datu kopa satur informāciju par rūpnieciskās iekārtas darbību. Tajā ir šādi dati:

- Produkta veids (L, M vai H).
- Gaisa un procesa temperatūra.
- Rotācijas ātrums.
- Griezes moments.
- Instrumenta nodilums.
- Informācija par to, vai iekārta ir sabojājusies un kāds ir bojājuma veids.

Kopā datu kopā ir 10 000 ierakstu. Katrs ieraksts parāda vienu iekārtas darbības gadījumu.

Dati iegūti no AI4I 2020 prognozējošās apkopes datu kopas, kas pieejama UCI mājaslapā.

Dati ir sintētiski, tas nozīmē, ka tie ir mākslīgi izveidoti, lai līdzinātos reālu iekārtu darbības datiem.

Failu es lejupielādēju 29.11.2026. un saglabāju mapē `dati/`. Sīkāka informācija ir failā `dati/AVOTS.txt`.

## **2. Kādas problēmas bija datos un ko es izdarīju?**

Es pārbaudīju, vai datos nav tukšu vietu un dublētu ierakstu. Nekādas šādas problēmas netika atrastas.

Tomēr tika atrastas divas citas problēmas:

**Pirmkārt**, kolonnu nosaukumi bija pārāk sarežģīti, tāpēc es tos saīsināju un padarīju vienkāršākus.

**Otrkārt**, 27 ierakstos bija nepareiza informācija par iekārtas bojājumiem:

- 18 ierakstos bija norādīts, ka bojājuma nav, lai gan tas bija atzīmēts.
- 9 ierakstos bija norādīts bojājums, lai gan neviens bojājuma veids nebija atzīmēts.

Šos 27 ierakstus es izdzēsu, jo nebija iespējams noteikt, kura informācija ir pareiza.

Failam bija arī īpašs kodējuma simbols (BOM), tāpēc datu nolasīšanai izmantoju `utf-8-sig`.

Pirms tīrīšanas bija 10 000 ierakstu, bet pēc tās palika 9973. Bojājumu gadījumu skaits samazinājās no 339 līdz 330.

## **3. Ko modelis prognozē un cik labi tas darbojas?**

Modelis mēģina paredzēt, vai iekārta sabojāsies, izmantojot šādu informāciju:

- Produkta veidu.
- Gaisa temperatūru.
- Procesa temperatūru.
- Rotācijas ātrumu.
- Griezes momentu.
- Instrumenta nodilumu.

Bojājumu veidu kolonnas modelī netika izmantotas, jo tajās jau ir norādīta informācija par bojājumiem.

Tika izmantots Random Forest modelis. Tas tika apmācīts ar 80% datu un pārbaudīts ar atlikušajiem 20%.

**Modeļa rezultāti:**

# **98,50%**

Modeļa precizitāte

# **96,69%**

Vienkāršā modeļa precizitāte

# **55%**

Atklāto bojājumu īpatsvars

# **100%**

Pareizo brīdinājumu īpatsvars

Vienkāršais modelis vienmēr paredz, ka iekārta nesabojāsies.

Mans modelis darbojas labāk, taču tam ir arī trūkumi.

No 66 reāliem bojājumiem modelis atklāja tikai 36. Pārējos 30 tas nepamanīja.

Toties modelis neizveidoja nevienu kļūdainu brīdinājumu.

## **4. Kā es izmantotu modeļa prognozes reālā sistēmā?**

Ja modelis paredzētu iespējamu bojājumu, sistēma nosūtītu brīdinājumu apkopes tehniķim.

Tehniķis pārbaudītu iekārtas temperatūru, griezes momentu un instrumenta nodilumu.

Ja problēma apstiprinātos, viņš veiktu nepieciešamo remontu vai nomainītu instrumentu, lai novērstu nopietnāku bojājumu.

Galīgo lēmumu vienmēr pieņemtu tehniķis, nevis modelis.

## **5. Kas notiek, ja modelis kļūdās?**

Ir divi galvenie kļūdu veidi.

**A. Kļūdains brīdinājums**

Modelis paredz bojājumu, bet iekārta patiesībā darbojas normāli.

Tādā gadījumā tehniķim lieki jāpārbauda iekārta. Tas var radīt papildu laika un naudas izmaksas.

Manā pārbaudē šādu kļūdu nebija.

**B. Nepamanīts bojājums**

Modelis paredz, ka iekārta darbojas normāli, bet patiesībā tai ir bojājums.

Šādā gadījumā problēma netiek laikus pamanīta un iekārta var sabojāties darba laikā.

Tas var izraisīt ražošanas pārtraukumu, papildu remonta izmaksas un citu detaļu bojājumus.

Manā pārbaudē tas notika 30 reizes no 66 bojājumiem jeb 45% gadījumu.

Šī ir nopietnākā modeļa problēma, jo tas nepamana gandrīz pusi no visiem bojājumiem.

## **6. Kādiem mērķiem šo modeli NEDRĪKST izmantot?**

Šo modeli nedrīkst izmantot kā vienīgo veidu, lai pārbaudītu iekārtas stāvokli.

Nedrīkst atcelt regulārās pārbaudes vai apkopi tikai tāpēc, ka modelis paredz normālu darbību.

Modelis nepamana 45% no reālajiem bojājumiem, tāpēc uz to nevar pilnībā paļauties.

Turklāt modelis ir izveidots ar mākslīgiem datiem. Pirms izmantošanas reālā rūpnīcā tas būtu jāpārbauda ar reālu iekārtu datiem.

## **Pašvērtējums**

Man izdevās izveidot pilnu darba procesu – pārbaudīt un sakārtot datus, izveidot modeli un pārbaudīt tā rezultātus.

Grūtākais bija atrast problēmas datos, jo tajos nebija tukšu vai dublētu ierakstu. Tomēr es atradu 27 ierakstus ar nepareizu informāciju par bojājumiem.

Nākamajā reizē es mēģinātu uzlabot modeli, lai tas spētu atklāt vairāk bojājumu, jo pašlaik tas atrod tikai 55% no tiem.
