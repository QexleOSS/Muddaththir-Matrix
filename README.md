# Muddaththir Matrix

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Prolog](https://img.shields.io/badge/Prolog-SWI--Prolog-9C2A2A)
![Claims](https://img.shields.io/badge/claims-32-6A4C93)

<p align="center"><img src="https://i.imageupload.app/f98f6b334b299c985923.svg" width="104" alt="Muddaththir Matrix logo"></p>

A reproducible check of the Quran code/Code 19 claims popularized by biochemist Rashad Khalifa in the 1970s. The structural pattern is measured on the text. The contested counts appear with the exact convention that produces them. You can rerun the whole thing from the corpus.

<p align="center"><img src="https://i.imageupload.app/aa13be0cd53b21d476cd.gif" alt="Interactive claim matrix demo" width="820"></p>

## Four readings

The number 19 in 74:30 ("Over it are nineteen", "We have only made their number 19 as a trial for those who disbelieve so that those who were given the Book will be convinced and those who have believed will increase in faith, and those who were given the Book and the believers will not mistrust, and that those in whose hearts is disease, and the disbelievers, will say "What does God intend with this example?"") has four main readings. The first two are interpretive
frameworks. The last two are code-19 positions that make falsifiable predictions
about the text.

| Reading                                       | Core                                                                                                           | 9:128-129                                            | Falsifiable prediction                                                              | What the data says                                                                                                    |
| --------------------------------------------- | -------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------- | ----------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| **Traditional Islamic**: 19 angels            | 74:30 refers to the nineteen angels over Hell. 74:31 calls the number a trial. No text-wide mathematical code. | Part of the Quran.                                   | None about a text-wide code.                                                        | The structural 19s are not the point of this reading. It neither predicts nor needs them.                             |
| **Secular/statistical**: law of large numbers | The 19s are patterns found by selecting counts and rules. A large text yields multiples of small primes.       | Part of the Quran. Deleting them is p-hacking.       | Hard counts should fail to replicate. Isolated hits are expected.                   | The structural core is real but small. The hard word and initial counts do not replicate on Tanzil under fixed rules. |
| **Theory A: Preserved Miracle**               | Code 19 is a miracle embedded in the Quran. The Quran is preserved intact per 15:9.                            | Part of revelation.                                  | The structural core holds without deleting anything.                                | The structural core holds on the intact 6,236-verse text. Several whole-Quran word counts depend on the edition.      |
| **Theory B: Messenger and Tamper Seal**       | Rashad Khalifa is a messenger. Code 19 is a mathematical seal that detects human additions.                    | Human additions. The preserved text is 6,234 verses. | Rahim = 114 only after 9:128 is removed. Whole-Quran totals work on the 6,234 text. | Rahim = 114 after 9:128 is removed. Allah = 2,698 does not reproduce on Tanzil; it needs the exact edition and rule.  |

The two code-19 readings agree on the structural core and divide at 9:128-129.
The traditional and secular readings are the main non-code-19 frameworks.

---

## The anchor verses

**74:30-31. The number is named:**

> `عليها تسعة عشر`
>
> “Over it are nineteen.”
>
> `وما جعلنا عدتهم إلا فتنة للذين كفروا`
>
> “And We have not made their number except as a trial for those who
> disbelieve.” (74:31)
>
> `وليزداد الذين آمنوا إيمانا ولا يرتاب الذين أوتوا الكتاب والمؤمنون`
>
> “...and that those who believe may increase in faith, and that those who
> were given the Scripture and the believers may not doubt.” (74:31)

**15:9. The preservation claim:**

> `إنا نحن نزلنا الذكر وإنا له لحافظون`
>
> “Indeed, it is We who sent down the Reminder, and indeed, We will be its
> guardian.”

If the text is preserved, you can check the pattern on the text you have. That
is what this repo does.

---

## The structural core

These are fixed features of the text. They hold on the intact 6,236-verse text
and are accepted by both code-19 theories.

| Fact                | Count | 19 relation | Status |
| ------------------- | ----: | ----------- | ------ |
| Suras               |   114 | 19 × 6      | holds  |
| Basmala letters     |    19 | 19 × 1      | holds  |
| Basmala occurrences |   114 | 19 × 6      | holds  |
| Sura 96 verses      |    19 | 19 × 1      | holds  |
| Sura numbers 9-27   |   342 | 19 × 18     | holds  |
| Qaf in Sura 50      |    57 | 19 × 3      | holds  |
| Qaf in Sura 42      |    57 | 19 × 3      | holds  |
| Sura 110 words      |    19 | 19 × 1      | holds  |
| 110:1 letters       |    19 | 19 × 1      | holds  |

The basmala count is the loop: 112 sura openings + 1:1 + 27:30 = 114. Sura 9 is
the only sura without an opening basmala. Sura 27 has the extra one inside
27:30. The sura numbers from 9 to 27 sum to 342.

These are fixed features of the text: the number of suras, the letters of the
opening formula, the missing and extra basmala loop, the Qaf counts. The text
names 19 in 74:30.

The Qaf counts are the cleanest letter counts. Qaf has no hamza or spelling
ambiguity. Sura 50 has 57. Sura 42 has 57. Together they make 114.

---

## The fork: 9:128-129

| Claim                    |        Intact 6,236 | After removing 9:128-129 | Published target | What it shows                                                |
| ------------------------ | ------------------: | -----------------------: | ---------------: | ------------------------------------------------------------ |
| Rahim                    |                 115 |                  **114** |              114 | Theory B's mechanism works exactly.                          |
| Allah (broad token rule) |               2,708 |                    2,707 |      2,699/2,698 | Needs a different edition or rule. Not reproduced on Tanzil. |
| Nun 68                   |             132/131 |                  132/131 |              133 | Edition-sensitive.                                           |
| ALM 2                    |        10,119/8,947 |             10,119/8,947 |            9,899 | Alif and rasm-sensitive.                                     |
| ALM 3                    |         5,807/5,153 |              5,807/5,153 |            5,662 | Alif and rasm-sensitive.                                     |
| KHYAS 19                 |                 764 |                      764 |              798 | Edition-sensitive.                                           |
| Sura 96 letters          |                 288 |                      288 |              285 | Count-rule-sensitive.                                        |
| 96:1-5                   | 20 words/78 letters |                    20/78 |            19/76 | Word and letter-rule-sensitive.                              |
| Al-Rahman                |               65/45 |                    65/45 |               57 | Rule-sensitive.                                              |
| Ism                      |               62/14 |                    62/14 |               19 | Rule-sensitive.                                              |

The Rahim row is the cleanest single result in the project. The intact text
gives 115. Remove 9:128, which contains “Ra'ufun Rahim,” and the count becomes 114. The Prolog matrix finds that result only under the removal convention and
the broad token rule:

```prolog
?- conv(C), holds(rahim, C).
C = c(minus_9_128_129,no,normalized,contains) ;
C = c(minus_9_128_129,no,bare,contains).
```

After the removal, the count is 114. That matches Theory B's prediction.

The Allah total is the other side of the fork. When you remove 9:129, the broad
count falls from 2,708 to 2,707, not to 2,698. The 2,698 figure needs the exact
edition and rule used by the claimant. The repo reports the gap. If you have the
exact text, swap it in and rerun.

---

## The full claim matrix

The Prolog side represents a convention as:

```prolog
c(Text, Opening, Alif, WordRule)
% Text:     intact | minus_9_128_129
% Opening:  yes | no          (include the 112 sura-opening basmalas?)
% Alif:     normalized | bare (hamza-alif -> alif, or count bare alif)
% WordRule: contains | exact  (substring token match, or exact token)
```

A claim holds when the measured value equals the published target under a
convention. The report:

```
self-check: 114 suras, 6236 verses, 19-letter basmala, 112 opening basmalas

claim                       target    verdict   holds   example convention
--------------------------------------------------------------------------
basmala_letters             19        ALL       16      intact/yes/normalized/contains
suras                       114       ALL       16      intact/yes/normalized/contains
basmala_count               114       ALL       16      intact/yes/normalized/contains
gap_9_27                    342       ALL       16      intact/yes/normalized/contains
sura96_verses               19        ALL       16      intact/yes/normalized/contains
sura96_letters              285       NO        0       -
first_rev_words             19        NO        0       -
first_rev_letters           76        NO        0       -
sura110_words               19        SOME      8       intact/no/normalized/contains
sura110_first_letters       19        SOME      8       intact/no/normalized/contains
alm_2                       9899      NO        0       -
alm_3                       5662      NO        0       -
alms_7                      5320      NO        0       -
alr_10                      2489      NO        0       -
alr_11                      2489      NO        0       -
alr_12                      2375      NO        0       -
almr_13                     1482      NO        0       -
alr_14                      1197      NO        0       -
alr_15                      912       NO        0       -
khyas_19                    798       NO        0       -
alm_29                      1672      NO        0       -
alm_30                      1254      NO        0       -
alm_31                      817       NO        0       -
alm_32                      570       NO        0       -
ys_36                       285       NO        0       -
qaf_50                      57        ALL       16      intact/yes/normalized/contains
qaf_42                      57        ALL       16      intact/yes/normalized/contains
nun_68                      133       NO        0       -
allah                       2698      NO        0       -
rahman                      57        NO        0       -
rahim                       114       SOME      2       minus_9_128_129/no/normalized/contains
ism                         19        NO        0       -

Conventions: c(Text, Opening, Alif, WordRule)
  Text= intact | minus_9_128_129
  Opening= yes | no; Alif= normalized | bare; WordRule= contains | exact
```

`ALL` means all 16 conventions reproduce the target. `SOME` means a subset
does. `NO` means none do.

`python3 verify.py` prints the same 32 claims from `data/claims.json` under the
reference convention: intact text; initials and single-letter claims include
the opening basmala; bulk letters and words exclude it.

---

## Reproduce it

```sh
git clone https://github.com/QexleOSS/muddaththir-matrix
cd muddaththir-matrix
make check
```

`make check` runs the whole pipeline:

- `perl export.pl`: writes `quran.pl` and `claims.pl`
- `python3 verify.py` and the test suite
- `swipl` report and `data/matrix.json`
- `python3 sync_matrix.py` and an HTML freshness check

Other targets:

```sh
make html       # rebuild index.html only
make hardware   # Verilog + Lean
make fetch      # curl + SHA-256 + gzip
```

`python3 verify.py --strict` exits 1 if any checked claim fails, for CI use.
`export.pl` writes `quran.pl` and `claims.pl`. Both are generated, not source.

---

## Hardware and proof

These are exhibits. The core claim matrix stays in Prolog. Python and Perl do
the data work. Run both with
`nix-shell -p gnumake --run "make hardware"`.

### Verilog: a hardware 19-counter

`hardware/counter.v` counts either every valid letter or one 16-bit code.
`hardware/tb_counter.v` streams a ROM generated from the corpus.

Scope:

- Basmala: 19 letters.
- Sura 50: 57 Qaf.
- Sura 42: 57 Qaf.

Expected:

```
basmala: count=19 expect=19
PASS
sura50_qaf: count=57 expect=57
PASS
sura42_qaf: count=57 expect=57
PASS
```

`hardware/gen_rom.py` writes 16-bit Unicode code points from the normalized
corpus.

### Lean 4 (proof of the counting function)

`proof/gen_lean.py` writes `proof/Proof.lean` with the basmala and Sura 42/50
letter lists. It defines a `count` function and proves:

- `count (fun _ => true) basmala = 19`
- `count (fun c => c == 'ق') sura50 = 57`
- `count (fun c => c == 'ق') sura42 = 57`

Run:

```sh
python3 proof/gen_lean.py
lean proof/Proof.lean
```

The `#eval` prints `57`. The proof covers the counting function and the encoded
lists. It does not cover the manuscript, the edition, or theological claims.

---

## 5 choices that move the counts

The structural core stays the same across conventions only the contested counts move with the choices below:

1. **Edition and rasm** (Tanzil Simple Clean is not the Uthmani text, the Cairo
   text, or the exact digital text used by each claimant. Hamza-alif forms,
   alef maqsura, and optional spellings change letter counts).
2. **Basmala** (1:1 is a numbered verse. The 112 sura openings are not. 27:30
   contains one inside a verse. Including or excluding them changes counts).
3. **Word boundary** (“tokens containing `الله`” and “exact token `الله`” are
   different numbers. So are `الرحيم` and `رحيم`).
4. **Verse set** (the intact Hafs text has 6,236 verses. The 6,234-verse text
   omits 9:128-129. Some whole-Quran totals only work on that text).
5. **Multiple comparisons** (a lone multiple of 19 is weak evidence. The
   structural core and the 9:128-129 result carry more weight because they
   constrain each other. The project reports exact claims and their conventions.
   It does not compute one p-value).

_**The tool does not privilege Tanzil. If you have the exact text a claimant used,
pass it to `verify.py --text` or re-export it for Prolog.**_

---

## Screenshots

<p align="center"><img src="https://i.imageupload.app/700d03d2818a384ae5b4.png" alt="Muddaththir Matrix collation sheet" width="820"></p>

---

## Data and license

**Quran text:** Tanzil Quran Text, Simple Clean, Version 1.1, Hafs numbering,
114 suras, 6,236 numbered verses.

| Item                   | Value                                                                                                                                |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| Source                 | <https://tanzil.net/pub/download/index.php?quranType=simple-clean&outType=txt&agree=true>                                            |
| Uncompressed size      | 745,035 bytes                                                                                                                        |
| Gzipped size           | 187,630 bytes                                                                                                                        |
| SHA-256 (uncompressed) | `2559f385c725bfd8bab095d2bf08395b74bc5bacaa0c3825eaf159ae018027af`                                                                   |
| SHA-256 (gzipped)      | `20add592e3f36034d191866ce9538d6a4c5176cece03df209f032e2c5f8c17cf`                                                                   |
| License                | CC BY 3.0; the Tanzil copyright block is retained in the gzipped text                                                                |
| Metadata               | `data/suras.tsv`, derived from Tanzil's `quran-data.xml`; SHA-256 `2cf77d164b0710386479c17d3b4072848f6c2a43c40493eb3e32fa6adbf9b8cc` |

To refetch and verify the source:

```sh
sh data/fetch.sh
```
