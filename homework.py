import os
import datetime
import smtplib
from email.mime.text import MIMEText

GMAIL_USER = os.environ["GMAIL_USER"]
GMAIL_PASS = os.environ["GMAIL_PASS"]

lessons = [
    # ӨДӨР 1 - 10: АНХАН ШАТ БА МЭНДЧИЛГЭЭ
    """🇮🇹 ӨДӨР 1/30: ӨӨРИЙГӨӨ ТАНИЛЦУУЛАХ БА «IL PADRINO»
1️⃣ Киноны ишлэл: «Gli farò un'offerta che non potrà rifiutare.» (Би түүнд татгалзахын аргагүй санал тавина.) -> 5 удаа дуурайж хэл.
2️⃣ Яриа: Ciao! Come ti chiami? - Mi chiamo Amka. Piacere! (Сайн уу? Хэн гэдэг вэ? - Намайг Амка гэдэг. Таатай байна!)
3️⃣ Зурах 4 үг: 🔵 il ragazzo (хүү), 🔴 la ragazza (охин), 🔵 l'amico (найз хүү), 🔴 l'amica (найз охин)
4️⃣ Дасгал: Өөрийгөө танилцуулсан 5 өгүүлбэр бич.""",

    """🇮🇹 ӨДӨР 2/30: ГЭР БҮЛ БА ХҮНДЛЭЛ
1️⃣ Киноны ишлэл: «Un uomo che non sta con la sua famiglia non sarà mai un vero uomo.» (Гэр бүлтэйгээ хамт байдаггүй эр хүн хэзээ ч жинхэнэ эр хүн болохгүй.)
2️⃣ Яриа: Hai fratelli o sorelle? - Sì, ho un fratello e una sorella. (Ах, эгч, дүүтэй юу? - Тийм ээ, би нэг эрэгтэй, нэг эмэгтэй дүүтэй.)
3️⃣ Зурах 4 үг: 🔵 il padre (аав), 🔴 la madre (ээж), 🔵 il fratello (ах/дүү), 🔴 la sorella (эгч/дүү)
4️⃣ Дасгал: Гэр бүлийнхнээ зурж, доор нь италиар нэрлэ.""",

    """🇮🇹 ӨДӨР 3/30: ХООЛ УНД БА РЕСТОРАН
1️⃣ Киноны ишлэл: «Lascia la pistola, prendi i cannoli.» (Буугаа орхиод, каннолигоо ав.)
2️⃣ Яриа: Che cosa vuoi mangiare? - Vorrei una pizza e dell'acqua, per favore. (Юу идмээр байна? - Нэг пицца, ус авъя, тэгэх үү.)
3️⃣ Зурах 4 үг: 🔵 il pane (талх), 🔴 l'acqua (ус), 🔵 il caffè (кофе), 🔴 la carne (мах)
4️⃣ Дасгал: Дурлаж иддэг 5 хоолоо италиар бич (Mi piace... - Надад ... таалагддаг).""",

    """🇮🇹 ӨДӨР 4/30: ТОО БА ЦАГ ХУГАЦАА (1-20)
1️⃣ Киноны ишлэл: «Oggi sono io, domani potresti essere tu.» (Өнөөдөр би байна, маргааш чи ч байж болно.)
2️⃣ Яриа: Scusa, che ore sono? - Sono le otto di sera. (Уучлаарай, цаг хэд болж байна? - Оройн 8 цаг болж байна.)
3️⃣ Зурах 4 үг: 🔵 l'orologio (цаг), 🔵 il giorno (өдөр), 🔴 la notte (шөнө), 🔴 la mattina (өглөө)
4️⃣ Дасгал: 1-ээс 20 хүртэлх тоог (uno, due, tre... venti) цээжээр бич.""",

    """🇮🇹 ӨДӨР 5/30: НАЙЗ НӨХӨД БА БИЕИЙН ХЭСГҮҮД
1️⃣ Киноны ишлэл: «Tieni i tuoi amici vicini, ma i tuoi nemici ancora più vicini.» (Найзуудаа ойр байлга, дайснуудаа бүр ч илүү ойр байлга.)
2️⃣ Яриа: Lui è il mio migliore amico. Ci fidiamo l'uno dell'altro. (Тэр бол миний хамгийн сайн найз. Бид бие биедээ итгэдэг.)
3️⃣ Зурах 4 үг: 🔵 il cuore (зүрх), 🔴 la testa (толгой), 🔴 la mano (гар), 🔵 l'occhio (нүд)
4️⃣ Дасгал: Хүний зураг зурж, биеийн 6 хэсгийг италиар нэрлэ.""",

    """🇮🇹 ӨДӨР 6/30: СУРГУУЛЬ БА ХИЧЭЭЛИЙН ХЭРЭГСЭЛ
1️⃣ Киноны ишлэл: «Un vero leader ascolta più di quanto parla.» (Жинхэнэ удирдагч ярихаасаа илүү сонсдог.)
2️⃣ Яриа: Dove vai adesso? - Vado a scuola. Ho lezione di italiano. (Хаашаа явж байна? - Сургууль руугаа явж байна. Итали хэлний хичээлтэй.)
3️⃣ Зурах 4 үг: 🔴 la scuola (сургууль), 🔵 il quaderno (дэвтэр), 🔴 la penna (үзэг), 🔵 lo zaino (үүргэвч)
4️⃣ Дасгал: Цүнхэн дотор чинь байдаг 5 зүйлийг бич (Nel mio zaino c'è...).""",

    """🇮🇹 ӨДӨР 7/30: 7 ХОНОГИЙН ШАЛГАЛТ БА ТЭВЧЭЭР
1️⃣ Киноны ишлэл: «La pazienza è l'arma dei forti.» (Тэвчээр бол хүчирхэг хүмүүсийн зэвсэг юм.)
2️⃣ Яриа: Con pazienza tutto è possibile! Hai ragione! (Тэвчээртэй байвал бүх зүйл боломжтой! Чиний зөв!)
3️⃣ Зурах 4 үг: 🔵 il libro (ном), 🔴 la parola (үг), 🔴 la voce (дуу хоолой), 🔵 il silenzio (чимээгүй байдал)
4️⃣ Дасгал: Эхний 6 өдөр сурсан 15 шинэ үгээ харж байгаад цээжээр бичиж шалга.""",

    """🇮🇹 ӨДӨР 8/30: БАЙГАЛЬ БА ЦАГ АГААР
1️⃣ Киноны ишлэл: «Il silenzio vale più di mille parole.» (Чимээгүй байх нь мянган үгнээс ч илүү үнэ цэнтэй.)
2️⃣ Яриа: Che tempo fa oggi? - Oggi fa freddo, ma c'è il sole. (Өнөөдөр цаг агаар ямар байна? - Хүйтэн, гэхдээ нартай байна.)
3️⃣ Зурах 4 үг: 🔵 il sole (нар), 🔴 la luna (сар), 🔵 il cielo (тэнгэр), 🔴 la montagna (уул)
4️⃣ Дасгал: Өөрийн сумын байгалийг 4 өгүүлбэрээр дүрсэлж бич.""",

    """🇮🇹 ӨДӨР 9/30: АМЬТАД БА ГЭР ОРОН
1️⃣ Киноны ишлэл: «Fatti rispettare, senza alzare la voce.» (Дуугаа өндөрсгөхгүйгээр өөрийгөө хүндлүүл.)
2️⃣ Яриа: Hai un animale domestico? - Sì, ho un cane e un gatto. (Гэрийн тэжээвэр амьтантай юу? - Тийм ээ, нохой, мууртай.)
3️⃣ Зурах 4 үг: 🔵 il cane (нохой), 🔵 il gatto (муур), 🔵 il cavallo (морь), 🔴 la casa (байшин)
4️⃣ Дасгал: Гэрт болон хөдөө байдаг 5 амьтныг зурж нэрлэ.""",

    """🇮🇹 ӨДӨР 10/30: АЯЛАЛ БА МӨРӨӨДӨЛ
1️⃣ Киноны ишлэл: «Ogni uomo ha un solo destino.» (Хүн бүрд ганцхан хувь тавилан бий.)
2️⃣ Яриа: Voglio visitare Roma e la Sicilia in Italia! (Би Италийн Ром болон Сицилид очиж үзмээр байна!)
3️⃣ Зурах 4 үг: 🔴 l'Italia (Итали), 🔵 il viaggio (аялал), 🔵 l'aereo (онгоц), 🔵 il mare (далай)
4️⃣ Дасгал: Италид очоод юу хийх тухайгаа 5 өгүүлбэр бич (Voglio vedere...).""",

    # ӨДӨР 11 - 20: ӨДӨР ТУТМЫН АМЬДРАЛ БА ДҮРЭМ
    """🇮🇹 ӨДӨР 11/30: ГАРАГИЙН НЭРС
1️⃣ Киноны ишлэл: «Non è niente di personale, sono solo affari.» (Энд хувийн өс хонзон байхгүй, зүгээр л бизнес.)
2️⃣ Яриа: Che giorno è oggi? - Oggi è lunedì. (Өнөөдөр ямар гараг вэ? - Өнөөдөр Даваа гараг.)
3️⃣ Гарагууд: lunedì (Даваа), martedì (Мягмар), mercoledì (Лхагва), giovedì (Пүрэв), venerdì (Баасан), sabato (Бямба), domenica (Ням).
4️⃣ Дасгал: Гараг бүрд юу хийдгээ 1 богино өгүүлбэрээр бич.""",

    """🇮🇹 ӨДӨР 12/30: ӨНГӨНҮҮД (I COLORI)
1️⃣ Киноны ишлэл: «La vendetta è un piatto che va servito freddo.» (Өшөө авалт бол хүйтнээр нь өгөх ёстой хоол.)
2️⃣ Яриа: Qual è il tuo colore preferito? - Il mio colore preferito è il nero. (Дуртай өнгө чинь юу вэ? - Хар өнгө.)
3️⃣ Өнгөнүүд: rosso (улаан), blu (цэнхэр), verde (ногоон), giallo (шар), nero (хар), bianco (цагаан).
4️⃣ Дасгал: Өрөөнд чинь байгаа 5 зүйлийг өнгөтэй нь хамт бич (Жишээ: il libro nero - хар ном).""",

    """🇮🇹 ӨДӨР 13/30: ХУВЦАС ХУНАР
1️⃣ Киноны ишлэл: «Un uomo deve essere elegante.» (Эр хүн дэгжин байх ёстой.)
2️⃣ Яриа: Cosa indossi oggi? - Indosso una camicia bianca e i pantaloni neri. (Өнөөдөр юу өмссөн бэ? - Цагаан цамц, хар өмд.)
3️⃣ Зурах 4 үг: 🔴 la camicia (цамц), 🔵 i pantaloni (өмд), 🔴 le scarpe (гутал), 🔵 il cappello (малгай)
4️⃣ Дасгал: Өөрийн дуртай хувцсаа зурж, өнгөтэй нь хамт бич.""",

    """🇮🇹 ӨДӨР 14/30: 2 ДОЛОО ХОНОГИЙН ШАЛГАЛТ
1️⃣ Киноны ишлэл: «La fiducia si guadagna, non si regala.» (Итгэлийг олж авдаг болохоос бэлэглэдэггүй.)
2️⃣ Яриа: Sto imparando molto velocemente! (Би маш хурдан сурч байна!)
3️⃣ Давтах: 1-20 тоо болон 7 гарагийн нэрийг цээжээр чанга хэл.
4️⃣ Дасгал: Өнгөрсөн 7 хоногт сурсан 15 үгээрээ жижиг түүх (5 өгүүлбэр) зохиож бич.""",

    """🇮🇹 ӨДӨР 15/30: ҮНДСЭН ҮЙЛ ҮГС (ESSERE - БАЙХ)
1️⃣ Киноны ишлэл: «Io sono il capo qui.» (Би эндхийн дарга нь.)
2️⃣ Хувирал: Io sono (Би байна), Tu sei (Чи байна), Lui/Lei è (Тэр байна), Noi siamo (Бид байна), Voi siete (Та нар байна), Loro sono (Тэд байна).
3️⃣ Зурах 4 тэмдэг нэр: alto (өндөр), basso (намхан), forte (хүчтэй), intelligente (ухаалаг)
4️⃣ Дасгал: Дээрх 6 хувирлаар тус бүр 1 өгүүлбэр зохио (Жишээ: Io sono forte - Би хүчтэй).""",

    """🇮🇹 ӨДӨР 16/30: ҮНДСЭН ҮЙЛ ҮГС (AVERE - БАЙХ / ЭЗЭМШИХ)
1️⃣ Киноны ишлэл: «Abbiamo un problema.» (Бидэнд нэг асуудал байна.)
2️⃣ Хувирал: Io ho (Надад байна), Tu hai (Чамд байна), Lui/Lei ha (Түүнд байна), Noi abbiamo (Бидэнд байна), Voi avete (Танд байна), Loro hanno (Тэдэнд байна).
3️⃣ Хэрэглээ: Ho fame (Би өлсөж байна), Ho sete (Би цангаж байна), Ho sonno (Би нойр хүрч байна).
4️⃣ Дасгал: Өөрт чинь юу юу байгааг 6 өгүүлбэрээр бич (Io ho...).""",

    """🇮🇹 ӨДӨР 17/30: ХОТ БА ЧИГЛЭЛ АСУУХ
1️⃣ Киноны ишлэл: «Conosco questa città come le mie tasche.» (Би энэ хотыг таван хуруу шигээ мэднэ.)
2️⃣ Яриа: Scusi, dov'è la stazione? - Vai sempre dritto e poi a sinistra. (Уучлаарай, буудал хаана вэ? - Чигээрээ яваад зүүн эргэ.)
3️⃣ Зурах 4 үг: 🔴 la città (хот), 🔴 la strada (гудамж), 🔵 il ponte (гүүр), 🔴 la piazza (талбай)
4️⃣ Дасгал: Гэрээсээ сургууль хүртэлх замаа италиар 4 өгүүлбэрээр тайлбарла.""",

    """🇮🇹 ӨДӨР 18/30: СПОРТ БА ХОББИ
1️⃣ Киноны ишлэл: «Nella vita bisogna sempre lottare.» (Амьдралд үргэлж тэмцэх хэрэгтэй.)
2️⃣ Яриа: Che sport fai? - Gioco a calcio e corro ogni mattina. (Ямар спортоор хичээллэдэг вэ? - Хөлбөмбөг тоглож, өглөө бүр гүйдэг.)
3️⃣ Зурах 4 үг: 🔵 il calcio (хөлбөмбөг), 🔵 il pallone (бөмбөг), 🔴 la musica (хөгжим), 🔵 il film (кино)
4️⃣ Дасгал: Чөлөөт цагаараа юу хийх дуртайгаа 5 өгүүлбэрээр бич.""",

    """🇮🇹 ӨДӨР 19/30: ДЭЛГҮҮР ХЭСЭХ БА ҮНЭ АСУУХ
1️⃣ Киноны ишлэл: «Tutto ha un prezzo.» (Бүх зүйл өөрийн гэсэн үнэтэй.)
2️⃣ Яриа: Quanto costa questo? - Costa dieci euro. È troppo caro! (Энэ ямар үнэтэй вэ? - 10 евро. Хэтэрхий үнэтэй байна!)
3️⃣ Зурах 4 үг: 🔵 i soldi (мөнгө), 🔵 il negozio (дэлгүүр), 🔵 il regalo (бэлэг), 🔴 la borsa (цүнх)
4️⃣ Дасгал: Дэлгүүрт худалдагчтай ярилцаж буй 6 мөр харилцан яриа зохиож бич.""",

    """🇮🇹 ӨДӨР 20/30: ТОО (20-100) БА НАС АСУУХ
1️⃣ Киноны ишлэл: «Il tempo passa veloce.» (Цаг хугацаа хурдан өнгөрдөг.)
2️⃣ Аравтууд: 20-venti, 30-trenta, 40-quaranta, 50-cinquanta, 60-sessanta, 70-settanta, 80-ottanta, 90-novanta, 100-cento.
3️⃣ Яриа: Quanti anni hai? - Ho quindici anni. (Чи хэдэн настай вэ? - Би 15 настай.)
4️⃣ Дасгал: Гэр бүлийнхээ бүх гишүүдийн насыг италиар бич (Mio padre ha... anni).""",

    # ӨДӨР 21 - 30: АХИСАН АНХАН ШАТ БА ЧӨЛӨӨТ ЯРИА
    """🇮🇹 ӨДӨР 21/30: 3 ДОЛОО ХОНОГИЙН ШАЛГАЛТ
1️⃣ Киноны ишлэл: «Chi non risica non rosica.» (Эрсдэл хийдэггүй хүн амжилтад хүрдэггүй.)
2️⃣ Давтах: Essere, Avere хоёр үйл үгийн хувирлыг цээжээр бич.
3️⃣ Сонсгол: YouTube дээр татсан итали киноны 1 хэсгийг үзээд таньсан 10 үгээ тэмдэглэ.
4️⃣ Дасгал: Өөрийн тухай 8 өгүүлбэртэй бүтэн танилцуулга зохио.""",

    """🇮🇹 ӨДӨР 22/30: МЭРГЭЖИЛ БА ИРЭЭДҮЙ
1️⃣ Киноны ишлэл: «Costruisci il tuo futuro con le tue mani.» (Ирээдүйгээ өөрийн гараар бүтээ.)
2️⃣ name: Daily Italian Email

on:
  schedule:
    # Өдөр 15:00 (UTC 07:00) болон Орой 20:00 (UTC 12:00)
    - cron: '0 7,12 * * *'
  workflow_dispatch:

jobs:
  send-email:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Run script
        env:
          GMAIL_USER: ${{ secrets.GMAIL_USER }}
          GMAIL_PASS: ${{ secrets.GMAIL_PASS }}
        run: python homework.py

