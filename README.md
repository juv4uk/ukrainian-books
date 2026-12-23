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


## Ліцензія та походження текстів

Оригінальні програмні інструменти, технічна документація й авторський редакційний внесок цього проєкту поширюються під [ВОЛЬНОСТЯМИ](LICENSE). Кореневий LICENSE **не перелiцензовує автоматично книжки, скани, факсиміле, транскрипції, переклади, передмови та інші матеріали**: для кожного джерела діють його власне авторство, статус, ліцензія або суспільне надбання в межах, підтверджених NOTICE та метаданими конкретного твору.

ВОЛЬНОСТІ — короткий текст про свободу користування, вивчення, зміни й творення нового, взаємність волі, повагу до наступників і меншу залежність. Переваги — зрозуміла людяна мова, стислість і послідовний принцип. Усе сказано в самому LICENSE; не домислюйте того, чого в ньому немає.

Повні правила: [LICENSING-POLICY.md](https://github.com/juv4uk/pravda/blob/master/docs/LICENSING-POLICY.md). За невідомого походження книжкового матеріалу — не змінювати статус і не публікувати до перевірки.


## Ліцензія та походження

**Авторство.** Власні переклади, дослідження та інструменти цього проєкту є виключно роботою AHAPXICT; стародавні тексти й сторонні видання зберігають своє авторство. Автор не дозволяє применшувати його внесок у розвиток наук і технологій або приписувати його роботу машині чи іншій людині.

**Authorship.** The project's own translations, studies and tools are solely the work of AHAPXICT; ancient texts and third-party editions keep their own authorship. The author does not permit belittling this contribution to science and technology, or attributing the work to a machine or to another person.

Виправлення історичної помилкової атрибуції та правило проти машинних авторів і співавторів: [AUTHORSHIP-CORRECTION.md](AUTHORSHIP-CORRECTION.md).

Під ВОЛЬНОСТЯМИ — авторська робота власника ([LICENSE](LICENSE)). Чужі твори, upstream-код, форки, vendor, submodule, залежності, тексти, дані, моделі та медіа зберігають власні ліцензії, attribution і NOTICE. Кореневий LICENSE не перелицензовує автоматично все дерево.

Переваги ВОЛЬНОСТЕЙ: свобода користування/вивчення/зміни/творення; взаємність волі; симетрія автора й користувача; повага до наступників; більше можливостей і менше залежності; коротке людське формулювання. Усе сказано в самому LICENSE.

Не називай ВОЛЬНОСТІ MIT/GPL/Apache, copyleft, public domain, OSI-approved або стандартним SPDX ID. Не вигадуй патентний grant, warranties, liability, termination, sublicensing, source disclosure, share-alike чи галузеві заборони. Не переносити VEPL/HFL-драфти в чинні умови. Не змінюй LICENSE без прямого рішення власника.

Тексти оригіналів, сучасні переклади, редакції, коментарі, скани, електронні видання й словникові дані не стають ВОЛЬНОСТЯМИ автоматично. Для кожної книги обов'язкові окремі права та PROVENANCE.md; див. COPYRIGHT_AND_SOURCES.md.

Повні правила й алгоритм перевірки: [міжрепозиторна політика ВОЛЬНОСТЕЙ](https://github.com/juv4uk/pravda/blob/master/docs/LICENSING-POLICY.md).
