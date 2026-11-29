# **Modelis no sistēmas datiem**

Neliels mašīnmācīšanās projekts, kas, izmantojot sensoru tipa mērījumus, prognozē, vai rūpnieciskā iekārta varētu sabojāties.

## **Projekta darbības apraksts**

- **Datu kopa:** AI4I 2020 prognozējošās apkopes datu kopa (UCI Mašīnmācīšanās krātuve, licence CC BY 4.0). Tā ir *sintētiska* datu kopa ar 10 000 ierakstiem, kas apraksta iekārtas darbības procesu: produkta veids (L/M/H), gaisa temperatūra, procesa temperatūra, rotācijas ātrums, griezes moments, instrumenta nodilums un informācija par to, vai iekārta ir sabojājusies.
- **Datu tīrīšana (**`tirisana.py`**):** nolasa sākotnējo failu no mapes `dati/`, pārdēvē neskaidros kolonnu nosaukumus, izdzēš 27 ierakstus, kuros bojājumu apzīmējumi ir savstarpēji pretrunīgi, un saglabā rezultātu failā `tirs.csv` (9973 ieraksti). Sākotnējais fails netiek mainīts.
- **Prognozēšanas mērķis (**`modelis.py`**):** apmāca Random Forest klasifikācijas modeli, lai prognozētu `machine_failure` vērtību (0 = normāla darbība, 1 = bojājums), un salīdzina tā precizitāti ar vairākuma klases bāzes modeli.
- **Pārskats:** failā `rezultati.md` ir izskaidroti dati, iegūtie rezultāti, iespējamās kļūdas un modeļa ierobežojumi.

## **Kā palaist projektu**

**1. Instalē nepieciešamās bibliotēkas:**

```
pip install pandas scikit-learn
```

**2. Vispirms palaid datu tīrīšanas skriptu (tas izveidos&#x20;**`tirs.csv`**&#x20;failu):**

```
python tirisana.py
```

**3. Pēc tam palaid modeļa skriptu (tas nolasīs&#x20;**`tirs.csv`**&#x20;failu):**

```
python modelis.py
```

## **Nepieciešamās Python bibliotēkas**

- `pandas` – datu apstrādei un analīzei.
- `scikit-learn` – mašīnmācīšanās modeļa izveidei, apmācībai un novērtēšanai.

## **Projekta failu struktūra**

```
dati/ai4i2020.csv   sākotnējā datu kopa (nemainīta)
dati/AVOTS.txt      informācija par avotu, lejupielādes datumu un licenci
t irisana.py        datu tīrīšanas skripts
tirs.csv            iztīrītā datu kopa
modelis.py          modeļa apmācība un novērtēšana
rezultati.md        rezultāti un to interpretācija
```
