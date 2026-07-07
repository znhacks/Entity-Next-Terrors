# story/chapter_01_mall.rpy
# Full Abnormal Guest Story — with Zen dialogue, branches, minigames, sanity system.

label chapter_01:
    jump scene_prologue

# ─────────────────────────────────────────────────────────────────────
# PROLOGUE
# ─────────────────────────────────────────────────────────────────────
label scene_prologue:
    $ save_name = "Prologue — The Mall"
    scene bg mall with fade

    "Sore itu, Zen berjalan santai di dalam mall yang masih cukup ramai."
    "Ia mengumpulkan berbagai kebutuhan harian — makanan ringan, baterai, senter, dan beberapa perlengkapan dapur."
    "Semua itu untuk persiapan tugasnya di sebuah kompleks perumahan di pinggiran kota."

    ME "Hmm... kayaknya ini sudah cukup. Nanti habis ini langsung pulang, besok pagi berangkat."

    "Kompleks perumahan itu bukan tempat biasa. Warga sekitar menyebutnya Area-000 —"
    "— sebuah kawasan yang sudah lama terbengkalai, tapi masih dihuni oleh segelintir orang yang memilih bertahan."

    scene bg mall quiet with fade

    "Malam perlahan turun. Zen keluar dari mall dan memilih jalan pintas yang biasanya ramai."
    "Tapi malam ini... jalan itu sunyi."

    ME "Eh? Biasanya sini rame... kemana semua orang?"

    "Dan kemudian — sebuah aroma menyeruak tiba-tiba."
    "Harum. Manis. Seperti bunga yang mekar di tempat yang salah."

    ME "(Mencium aroma itu) ...Wangi apa ini? Nggak ada orang pun..."

    "Zen berhenti melangkah. Angin bertiup pelan, tapi aroma itu seolah datang dari mana-mana — atau justru dari mana pun arahnya."

    menu:
        "A. Abaikan dan lanjutkan jalan (Ignore)":
            ME "Ah... mungkin dari toko bunga dekat sini. Sudah, jangan dipikirin."
            "Zen menarik napas panjang dan mempercepat langkahnya."
            "Namun sekilas, di ujung jalan yang gelap, ada sesuatu yang bergerak perlahan di balik bayangan."
            "Zen tidak menyadarinya."
            jump middle_story

        "B. Cari asal aroma (Discover)":
            ME "Tunggu... ini dari mana asalnya?"
            "Zen menoleh ke kiri, ke kanan, menelusuri trotoar sepi itu dengan langkah hati-hati."
            "Tidak ada toko buka. Tidak ada penjual bunga. Tidak ada siapa-siapa."
            ME "Aneh banget. Jelas-jelas wangi banget tapi... nggak ada apa-apa?"
            "Setelah beberapa menit ia berkeliling tanpa hasil, Zen akhirnya menghela napas dan meninggalkan tempat itu."
            ME "Ya sudahlah. Mungkin halusinasi karena lapar."
            jump middle_story

# ─────────────────────────────────────────────────────────────────────
# MIDDLE STORY — Peringatan Malam
# ─────────────────────────────────────────────────────────────────────
label middle_story:
    $ save_name = "Middle Story — Peringatan"
    scene black with fade

    # Unlock Sanity Bar
    $ sanity_unlocked = True
    $ sanity = 100
    show screen sanity_hud

    "SYSTEM" "⚠ Sanity Bar Aktif!"
    "SYSTEM" "Sanity Bar akan berkurang jika Zen terlalu banyak berpikir (overthinking). HINDARI MENCAPAI 0%%!"
    "SYSTEM" "Jika Sanity mencapai 0%%, Zen akan gila dan berakhir di rumah sakit (Stressed, Game Over)."

    scene bg home with fade

    "Zen tiba di rumah. Ia melempar tas belanjaan ke sofa dan langsung menuju dapur."

    ME "Makan dulu, baru berkemas. Besok harus pagi-pagi berangkat."

    "Ia menyantap sisa nasi goreng dari siang dengan cepat, lalu mandi kilat dan berbaring di kasur."
    "Beberapa menit berlalu. Matanya sudah setengah terpejam ketika —"
    "BZZ. BZZ."
    "Ponselnya bergetar."

    ME "(Mengedipkan mata) ...Siapa ini jam segini..."

    "Zen meraih ponsel dengan malas. Di layar, muncul notifikasi dari aplikasi berita darurat:"
    "\"⚠ PERINGATAN — Bukan simulasi. Ditemukan kematian misterius di sebuah rumah kawasan Area-000.\""

    ME "...Area-000?"

    "Matanya langsung terbuka lebar."

    ME "Itu... tempat yang mau gue datengin besok."

    menu:
        "A. Baca berita lengkap dan batalkan perjalanan (Listen to the news)":
            ME "Ini serius. Harus gue baca dulu semuanya."
            "Zen duduk tegak dan membaca tiap detail berita itu dengan seksama."
            "Semakin dibaca, semakin pucat wajahnya."
            ME "Nggak, nggak. Gue nggak bisa ke sana kalau situasinya kayak gini."
            jump neutral_ending

        "B. Abaikan dan tidur (Ignore the news)":
            $ adjust_sanity(-5)
            ME "...Ah, paling berita lebay. Lagian gue udah terlanjur sewa rumah di sana."
            "Zen meletakkan ponsel telungkup di kasur dan menutup matanya kembali."
            ME "Besok pikir besok. Sekarang tidur dulu."
            "Tapi sebelum benar-benar tertidur, sekilas bayangan hitam yang mengikutinya tadi malam kembali melintas di pikirannya."
            "...Ia abaikan itu juga."
            jump ignore_news_story

label ignore_news_story:
    "Pagi datang. Alarm berbunyi jam lima pagi."
    ME "Yah... ya sudah. Berangkat."
    "Zen berkemas dengan cepat, melempar ransel ke punggung, dan keluar ke dinginnya pagi."
    jump filler_story

# ─────────────────────────────────────────────────────────────────────
# FILLER STORY — Rumah Sewa
# ─────────────────────────────────────────────────────────────────────
label filler_story:
    $ save_name = "Filler Story — Rumah Baru"
    scene bg rented exterior with fade

    "Area-000 memang terasa berbeda dari yang dibayangkan."
    "Jalan-jalannya terlalu sepi. Rumah-rumah di sekitarnya terkesan sudah lama tidak ditempati."
    "Beberapa jendela terlihat gelap, tertutup tirai lusuh yang tidak pernah dibuka."

    ME "Oke... tempat ini memang nggak seseram yang gue bayangkan."
    ME "...Eh, maksudnya gue bilang nggak seseram itu tapi tetep serem juga sih."

    "Akhirnya Zen tiba di rumah yang sudah ia sewa sebulan ke depan."
    "Rumah satu lantai bercat putih yang sekarang sudah agak kekuningan."
    "Ia membuka pintu, meletakkan tas, dan melihat sekeliling ruang tamu yang kosong."

    ME "Oke. Ini rumah gue sekarang. Sementara."
    ME "Jadi... sekarang ngapain dulu ya?"

    menu:
        "A. Periksa seluruh area rumah (Check surroundings)":
            scene bg rented interior with fade
            ME "Gue harus pastiin dulu ini rumah aman. Nggak mau ada kejutan yang nggak perlu."
            "Zen mulai memeriksa satu per satu ruangan — dapur, kamar mandi, kamar tidur, teras depan, bahkan naik ke atap sebentar."
            ME "Oke, oke. Semua clear. Pintu dan jendela terkunci dengan baik."
            "Tapi ketika ia membuka pintu belakang menuju halaman —"
            scene bg backyard with fade
            ME "Lah. Ini rumputnya udah kayak hutan mini."
            "Halaman belakang itu benar-benar penuh dengan rumput tinggi setinggi lutut."
            ME "Kalau dibiarkan gini bisa jadi sarang ular. Harus dibersihin dulu."

            # Reset grass variables
            $ g1 = False
            $ g2 = False
            $ g3 = False
            $ g4 = False
            $ g5 = False
            $ cut_grass_count = 0

            call screen grass_cutting_minigame

            scene bg backyard with fade
            ME "Nah, gitu dong. Sekarang lebih manusiawi dikit."
            "Halaman belakang kini terlihat jauh lebih rapi. Zen menepuk tangannya dengan puas."
            ME "Setidaknya kalau ada apa-apa, gue bisa liat dengan jelas sekarang."
            jump middle_story_2

        "B. Keluar cari minimarket (Look for 24/7 market)":
            $ adjust_sanity(-5)
            ME "Stok makanan gue tipis. Harus cari minimarket dulu."
            "Zen keluar dan menyusuri jalan sepi Area-000."
            scene bg crime scene with fade
            "Tapi ia harus berhenti karena jalan terhalang garis polisi berwarna kuning."
            ME "...Eh? Ada apa ini?"
            "Sebuah rumah di ujung gang itu dijaga oleh dua orang polisi. Garis polisi dipasang mengelilingi pekarangan."
            ME "Pak, permisi. Ada apa ya di sini?"
            "Polisi itu hanya melirik sebentar sebelum menggelengkan kepala."
            UNKNOWN "Kasus pembunuhan. Malam tadi. Lebih baik jangan terlalu dekat."
            ME "...Pembunuhan?"
            "Zen mundur perlahan. Kepalanya mulai penuh dengan pertanyaan."
            ME "(Dalam hati) Gue baru sampai hari ini, dan udah ada yang mati? Di kawasan yang sama?"
            "Rasa penasaran itu menempel di benaknya sepanjang perjalanan balik ke rumah."
            jump middle_story_2

        "C. Istirahat dulu sampai malam (Relaxing)":
            $ adjust_sanity(5)
            scene bg rented interior with fade
            ME "Ah, cape juga. Istirahat dulu ah. Nanti sore baru mikirin yang lain."
            "Zen berbaring di sofa tua itu, menatap langit-langit kamar."
            "Sunyi. Tidak ada suara kendaraan, tidak ada suara tetangga."
            ME "...Sepi banget. Tapi lumayan sih buat tidur."
            "Dalam diam, pikiran Zen perlahan menjadi jernih. Tubuhnya rileks untuk pertama kalinya hari ini."
            ME "Oke. Sekarang gue aman. Santai aja."
            jump middle_story_2

# ─────────────────────────────────────────────────────────────────────
# MIDDLE STORY 2 — Tirai Jendela
# ─────────────────────────────────────────────────────────────────────
label middle_story_2:
    $ save_name = "Middle Story 2 — Mengunci Jendela"
    scene bg rented interior night with fade

    "Malam tiba."
    "Lampu jalan di luar hampir tidak ada. Area-000 tenggelam dalam kegelapan yang terasa terlalu pekat."
    "Zen menyalakan lampu meja satu-satunya dan duduk memandang ke luar jendela."

    ME "Gelap banget di luar. Nggak nyaman banget."
    ME "Mending tutup semua tirai dulu. Biar nggak ada yang bisa ngintip dari luar."

    "Ia berdiri dan mulai berjalan mengelilingi rumah."

    # Reset curtain variables
    $ curtain_kitchen = False
    $ curtain_bedroom = False
    $ curtain_livingroom = False

label curtain_hub:
    scene bg rented interior night with fade
    
    if curtain_kitchen and curtain_bedroom and curtain_livingroom:
        ME "Oke, semua tirai udah ketutup. Sekarang aman."
        jump peak_story

    menu:
        "Ke Dapur (Tutup Tirai)" if not curtain_kitchen:
            jump curtain_kitchen_scene
        "Ke Kamar Tidur (Tutup Tirai)" if not curtain_bedroom:
            jump curtain_bedroom_scene
        "Tutup Tirai Ruang Tamu" if not curtain_livingroom:
            if curtain_kitchen and curtain_bedroom:
                ME "Oke, tinggal yang di ruang tamu."
                jump peak_story
            else:
                ME "Mending gue tutup yang di belakang dulu deh, dapur sama kamar."
                jump curtain_hub

label curtain_kitchen_scene:
    scene bg kitchen night with fade
    ME "Dapur gelap banget. Merinding gue lama-lama di sini."
    "Zen menarik tirai jendela dapur hingga tertutup rapat."
    $ curtain_kitchen = True
    ME "Sip. Balik ke ruang tamu."
    jump curtain_hub

label curtain_bedroom_scene:
    scene bg bedroom night with fade
    ME "Kamar juga udah gelap."
    "Zen segera menutup tirai di kamar tidurnya."
    $ curtain_bedroom = True
    ME "Udah beres. Balik ke depan."
    jump curtain_hub

# ─────────────────────────────────────────────────────────────────────
# PEAK STORY — Tamu Tak Diundang
# ─────────────────────────────────────────────────────────────────────
label peak_story:
    $ save_name = "Peak Story — Tamu Tak Diundang"
    scene bg rented interior night with fade

    "Zen kembali ke ruang tamu — tinggal satu tirai lagi yang belum ditutup."
    "Ia melangkah ke jendela besar menghadap halaman depan dan hendak menarik tirainya —"

    scene bg rented exterior night with hpunch

    "— tapi matanya tidak langsung beralih ke tirai."
    "Matanya tertuju ke luar. Ke halaman depan."
    "Di bawah sinar rembulan yang redup..."
    "...ada sesosok tubuh tergeletak di depan pintu rumahnya."

    ME "..."
    ME "A— apa itu?"

    "Zen tidak bergerak selama beberapa detik. Matanya terbelalak. Jantungnya berhenti sejenak."

    ME "Itu... manusia?"

    "Tubuh itu tidak bergerak. Sama sekali."

    ME "Astaga—"

    "Dengan tangan gemetar, Zen menarik tirai secepat mungkin hingga tertutup rapat."
    "Ia melangkah mundur, punggungnya membentur dinding."
    scene bg rented interior with fade

    ME "Tenang. Tenang. Jangan panik."
    ME "...Tapi itu jelas-jelas ada orang di depan pintu gue. Dan nggak gerak sama sekali."

    menu:
        "A. Telepon polisi (Call The Police)":
            ME "Gue harus telepon polisi. Sekarang."
            "Tangan Zen gemetar saat ia membuka layar ponselnya dan menghubungi nomor darurat."
            ME "Halo? Pak polisi? Gue di rumah sewa di Area-000. Di depan rumah gue ada seseorang yang tergeletak dan tidak bergerak. Tolong secepatnya—"
            "Beberapa menit kemudian, suara sirene mendekat dari kejauhan."
            scene bg crime scene with fade
            "Dua mobil polisi berhenti di depan rumah. Petugas segera memasang garis pembatas dan memulai investigasi."
            ME "(Dari balik tirai) Syukurlah mereka cepat."
            "Setelah hampir satu jam, polisi menyelesaikan pemeriksaan awal dan mengangkut jasad tersebut."
            "Seorang petugas mengetuk pintu rumah Zen."
            UNKNOWN "Laporan diterima. Kami akan terus memantau area ini. Jangan keluar malam ini."
            ME "...Siap, Pak. Terima kasih."
            "Setelah polisi pergi, rumah kembali sunyi."
            ME "...Malam yang panjang."
            jump end_of_test

        "B. Diam dan tunggu (Remain Silent)":
            $ adjust_sanity(-5)
            ME "Jangan... jangan buka pintu. Jangan telepon siapa-siapa."
            ME "Diam. Diam aja dulu."
            "Zen merosot perlahan ke lantai, bersandar di dinding bawah jendela."
            "Ia memeluk lututnya erat-erat dan tidak bergerak."
            "Suara jangkrik di luar terasa seperti teriakan."
            ME "(Berbisik) Kalau gue diam... nggak ada yang tau gue di sini. Aman."
            "Tapi pikiran itu tidak benar-benar menenangkan."
            "Setiap detik terasa seperti menit. Setiap menit terasa seperti jam."
            ME "...Siapa yang menaruh itu di sana?"
            jump end_of_test

# ─────────────────────────────────────────────────────────────────────
# ENDINGS
# ─────────────────────────────────────────────────────────────────────
label neutral_ending:
    $ sanity_unlocked = False
    hide screen sanity_hud
    scene black with fade

    ME "Nggak. Ini nggak worth it. Gue batalin aja perjalanannya."
    "Zen melempar ponsel ke kasur dan menatap langit-langit kamar."
    ME "Besok gue kontak kantor. Bilang kondisi lapangan nggak kondusif."
    "Ia mematikan lampu dan menutup matanya."
    "Di balik keheningan malam itu, sesuatu yang gelap memandanginya dari balik jendela."
    "Sesuatu yang Zen tidak akan pernah tahu."

    "╔══════════════════════════════════╗"
    "  NEUTRAL ENDING — Before Terrors Begin  "
    "╚══════════════════════════════════╝"
    "Zen selamat. Tapi misteri Area-000 tidak akan pernah terpecahkan olehnya."

    menu:
        "Main Lagi":
            jump start
        "Keluar":
            $ renpy.quit()

label stressed_ending:
    $ sanity_unlocked = False
    hide screen sanity_hud
    scene black with hpunch

    "SANITY ZEN MENCAPAI 0%%."
    ME "Nggak bisa... nggak bisa... semuanya... semuanya nggak masuk akal..."
    "Pikiran Zen tidak bisa berhenti berputar. Ia tidak bisa makan, tidak bisa tidur."
    "Beberapa hari kemudian, Zen ditemukan terduduk sendirian di sudut kamar, berbicara sendiri."
    "Ia dilarikan ke rumah sakit."

    "╔══════════════════════════════════╗"
    "  STRESSED ENDING — Broken Mind  "
    "╚══════════════════════════════════╝"
    "Zen tidak kuat menanggung beban ketakutan yang menumpuk."

    menu:
        "Coba Lagi":
            jump start
        "Keluar":
            $ renpy.quit()

label end_of_test:
    $ sanity_unlocked = False
    hide screen sanity_hud
    scene black with fade

    "Malam itu akhirnya berlalu."
    "Zen duduk di sudut ruangan, tidak bisa tidur, menatap pintu yang sudah dikunci berlapis."
    ME "...Siapa yang menaruh mayat itu di depan rumah gue?"
    ME "Dan kenapa justru di depan rumah... gue?"
    "Pertanyaan itu tidak terjawab malam itu."
    "Tapi sesuatu di kegelapan luar sudah tahu jawabnya."

    "╔══════════════════════════════════╗"
    "        ■ END OF TEST ■        "
    "╚══════════════════════════════════╝"
    "— To be continued... —"

    menu:
        "Main Lagi":
            jump start
        "Keluar":
            $ renpy.quit()
