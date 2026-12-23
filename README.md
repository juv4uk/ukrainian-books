<!-- vyshnia-logo -->
<h5 align="center"><samp>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;,-.&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;,'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;/&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;.--'.-'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;.&nbsp;&nbsp;\&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;'&nbsp;.&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`---'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;.-~~~~~~~~~~~~~~~~~~~~~-.<br>
&nbsp;(&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;)<br>
&nbsp;`-.__.-~~-.__.-~~-.__.--'<br>
&nbsp;|&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;|<br>
&nbsp;|=======================|<br>
&nbsp;|&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;|<br>
&nbsp;|_______________________|
</samp></h5>

# Українська бібліотека — власні переклади та дослідження

**Автор проєкту · Project author:** [AHAPXICT](https://github.com/juv4uk)

Незалежний український корпус філологічних досліджень, редакторських карток, власних перекладів, бібліографії та інструментів перевірки. Перший напрям — **«Аштавакра-ґіта»**. Це **не форк** [історичного сховища livros](https://github.com/juv4uk/livros): чужі книжки, PDF, переклади та коментарі без підтверджених прав сюди не переносимо.

**Як читати статуси:** електронна транскрипція санскриту — це свідок тексту, а не автоматично критичне видання; власна редакторська картка — чернетка до незалежної рецензії; сучасне філософське есе — не традиційний коментар і не доказ авторського задуму давнього твору.

## «Аштавакра-ґіта»: джерела та нумерація

- [Реєстр 20 глав](research/ashtavakra/registry-20-chapters.md) і [порозділовий CSV](research/ashtavakra/registry-20-chapters.csv) — машинна звірка двох цифрових свідків: [GRETIL](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_aSTAvakragItA.txt) та [SARIT TEI](https://github.com/sarit/SARIT-corpus/blob/master/astavakragita.xml).
- За методом, описаним у реєстрі, **обидва свідки містять по 298 пронумерованих текстових позицій у 20 главах**, без розбіжностей у наборі надрукованих номерів. Водночас SARIT має 297 атрибутів `xml:id="verse_N.M"` на різних XML-тегах і 296 таких атрибутів саме на `<lg>`. **Це різні одиниці підрахунку, а не два відсутні санскритські вірші.** Історичний стовпець `SARIT_віршів` у CSV обліковує лише `<lg xml:id>`, що пояснено в реєстрі.
- [Карта різночитань](research/ashtavakra/variant-map.md), [відбір кандидатів для ручного розбору](research/ashtavakra/variant-shortlist.md) і [часткова перевірка третього цифрового свідка](research/ashtavakra/third-witness.md) — окремі етапи дослідження. Нумераційний збіг **не доводить** тотожності санскритських читань.
- [285 чи 298 шлок?](research/ashtavakra/studies/verse-count-285-vs-298.md) — методологічна джерелознавча чернетка щодо різних підрахунків; без припущення про невстановлене критичне видання.

Для незалежного відтворення звірки треба врахувати викладені в реєстрі **версії й походження цифрових файлів**, зокрема обмеження доступу до живого GRETIL. Це не академічне засвідчення всіх різночитань.

## Українські матеріали та редакторський процес

- [Філологічні примітки до 1.1–1.5](research/ashtavakra/verses-1-1-to-1-5.md) — власний аналітичний внесок, пов'язаний із [попередньою роботою в livros](https://github.com/juv4uk/livros/pull/14). Також доступні [примітки до 1.6–1.10](research/ashtavakra/verses-1-6-to-1-10.md).
- [Лексикографічна примітка про `toṣa` у 1.2](research/ashtavakra/verse-1-2-tosa.md), [бібліографія](research/ashtavakra/bibliography.md) і [редакторський словник](editorial/GLOSSARY.md).
- [Схема JSON-карток віршів](docs/VERSE_CARD_SCHEMA.md) визначає поля джерел GRETIL/SARIT, граматики, власного українського перекладу, варіантів, прав і доказу рецензування. **Наявність картки чи зелений CI не означає**, що її текст незалежно рецензовано.
- [Анархічне читання «Аштавакра-ґіти»](research/ashtavakra/anarchist-reading.md) — **окрема сучасна нерецензована інтерпретація**, а не санскритський першотекст, традиційний коментар чи політична програма самого твору.

## Повне видання «Аштавакра-ґіти» (робоча чернетка)

- **Наукова частина:** `books/ashtavakra-gita/rozdil-1-naukove.md` … `rozdil-20-naukove.md` — усі 20 глав, 298 віршів, кожен пʼятьма шарами: деванагарі, українська транслітерація, переклад, науковий коментар з українською паралеллю, власна схема.
- **Наш поетичний переклад, не канонічний:** `books/ashtavakra-gita/poetychnyi/` — усі 20 глав, 298 віршів. Він не замінює науковий переклад і не є канонічним; див. [каталог](books/ashtavakra-gita/poetychnyi/README.md).
- **Власні малюнки:** 336 векторних схем і начерків у сховищі, з них 299 — [схеми до віршів](books/ashtavakra-gita/ilustratsii/README.md), ще 21 — [оповідні](books/ashtavakra-gita/ilustratsii-naratyvni/README.md). Це сучасні схеми, а не історичні зображення.
- **Українські паралелі:** [реєстр](books/ashtavakra-gita/paraleli.json) — 214 записів, з них 48 позначені «ПОТРЕБУЄ ПЕРЕВІРКИ». **Жодної цитати** з українських авторів у виданні немає: усі паралелі — вказівки на твір без цитати, бо перевіреного за джерелом рядка ми не наводимо.
- **PDF** збирається з `books/ashtavakra-gita/main.tex` (XeLaTeX); сам артефакт не комітиться.

## Походження, права та видання

Для загальних правил агентів, переваг ВОЛЬНОСТЕЙ та точного розмежування авторського й стороннього матеріалу див. [міжрепозиторну політику](https://github.com/juv4uk/pravda/blob/master/docs/LICENSING-POLICY.md).

Для **власних внесків**, на які автори мають права, прийняті тільки **[ВОЛЬНОСТІ](LICENSE)**; тотожна копія тексту міститься у [VOLNOST.md](VOLNOST.md). Ця ліцензія не створює прав на сторонні твори, електронні транскрипції, сучасні переклади чи чужі коментарі.

До використання джерел і випуску книжки перевіряйте [реєстр прав](COPYRIGHT_AND_SOURCES.md), [паспорти джерел](docs/sources/README.md) та [шаблон паспорта походження окремого видання](docs/PROVENANCE_TEMPLATE.md). Бібліографічне посилання не замінює дозволу на відтворення чужого тексту. Навіть успішна тестова збірка PDF не є дозволом на публікацію; PDF/EPUB для конкретної книжки потребують окремої перевірки прав і походження.

## Як долучитися та перевірити

Перед правками перегляньте [дорожню карту](tasks/ROADMAP.md), [правила співпраці](CONTRIBUTING.md) та [інструкцію початку роботи](docs/START.md). Оберіть незайнятий Issue, залиште точний **CLAIM**, працюйте в окремій гілці й відкривайте вузький PR. Перед злиттям потрібні актуальний SHA `main`, зелені перевірки й незалежний відповідний review.

```sh
python3 scripts/check_project.py
python3 scripts/check_duplicate_cards.py --strict
python3 scripts/bootstrap_issues.py --dry-run
```

Workflow «Якість і походження» запускається на PR і push до `main`; робочий процес складання власних видань запускається окремо. **Автоматичний тест контролює структуру, а не істинність перекладу чи правовий статус джерела.**


## Ліцензія та походження

**Авторство власних внесків.** Власні переклади, дослідження, редакторські картки та інструменти цього проєкту — авторська робота AHAPXICT. Давні тексти, цифрові транскрипції, сучасні видання, переклади й коментарі інших авторів зберігають власне авторство та умови використання.

**Authorship.** The project's own translations, research, editorial cards and tools are authored by AHAPXICT. Ancient works, digital transcriptions, modern editions, translations and commentaries by others retain their own authorship and terms.

Оригінальна робота власника, на яку він має права, поширюється під [ВОЛЬНОСТЯМИ](LICENSE). Кореневий LICENSE не перелицензовує автоматично чужі книжки, скани, факсиміле, транскрипції, словникові дані, сучасні переклади чи інші сторонні матеріали. Кожне джерело зберігає власну ліцензію, атрибуцію та обмеження; бібліографічне посилання саме по собі не є дозволом на відтворення.

Перед використанням матеріалів і випуском видання звіряйте [реєстр прав](COPYRIGHT_AND_SOURCES.md), [паспорти джерел](docs/sources/README.md) та [шаблон паспорта походження](docs/PROVENANCE_TEMPLATE.md). Для кожної книги необхідні окремі підтвердження прав і походження; PDF/EPUB не публікувати лише на підставі успішної збірки.

Повні правила для агентів і міжрепозиторна політика: [ВОЛЬНОСТІ та авторство](https://github.com/juv4uk/pravda/blob/master/docs/LICENSING-POLICY.md). За невідомого походження або права — BLOCKED / ASK-OWNER; не копіювати й не публікувати матеріал до перевірки.

Історичні машинні записи авторства та співавторства в Git зафіксовані в [реєстрі корекцій атрибуції](https://github.com/juv4uk/pravda/blob/master/docs/AUTHORSHIP-CORRECTIONS-2026-12-23.md); ці записи не визнаються людським авторством.
