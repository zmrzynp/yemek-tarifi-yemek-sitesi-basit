from flask import Flask, render_template
app = Flask(__name__)

metinler = {"brimstone":" Bir taktik harita KUŞAN. Brimstone'un duman bulutlarının ineceği konumları belirlemek için ATEŞ ET. Seçili alanda görüş engelleyen uzun süreli duman bulutları oluşturmak için ALT. ATIŞ ile onayla.",
            "clove":"Savaş meydanını görmek için KUŞAN. Clove'un duman bulutlarının düşeceği konumları belirlemek için ATEŞ ET. Seçili alanlarda görüş engelleyen duman bulutları oluşturmak için ALT. ATIŞ ile onayla. Clove bu yeteneği öldükten sonra da kullanabilir.",
            "iso":"Bir odaklanma sayacı BAŞLAT. Odaklanma tamamlandığında, öldürdüğün veya ölmeden önce senden hasar alan düşmanların enerji küresi düşürdüğü bir akış haline girersin. Bu küreye ateş ettiğinde herhangi bir kaynaktan gelecek ilk hasarı engelleyen bir kalkan kazanırsın.",
            "jett":"Kısa süreliğine sert bir rüzgâr estirmeye hazırlanmak için ETKİNLEŞTİR. Jett'i hareket ettiği yönde fırlatmak için TEKRAR KULLAN. Jett hareketsiz durursa ileriye doğru atılır. Rüzgâr Gibi'nin yükü her iki skorda bir dolar.",
            "neon":"Neon'u hızlandırmak için ANINDA gücünü odakla. Yükü dolduğunda, ALT. ATIŞ'la elektrikli kayma hareketini etkinleştir. Her iki skorda bir kayma hareketinin yükü dolar.",
            "omen":"Bir gölge küresi KUŞAN, küreleri yerleştirmek ve hedef almak için soyut bir dünyaya adım at. Küreyi işaretlenen konuma fırlatarak görüş engelleyen uzun süreli bir gölge küresi oluşturmak için yetenek tuşuna BAS. Hedef alma esnasında işaretçiyi daha uzağa götürmek için ATEŞ TUŞUNU BASILI TUT. İşaretçiyi daha yakına getirmek için ALT. ATIŞ TUŞUNU BASILI TUT. Normal hedef almaya geçmek için DOLDURMA TUŞUNA BAS.",
            "phonix":"Bir alev topu KUŞAN. Yere temas ettiğinde ya da bir gecikmenin ardından patlayan alev topunu fırlatmak için ATEŞ ET. Yerde bir süre kalan alev bölgesi düşmanlara hasar verir.",
            "raze":"Bir parça tesirli el bombası KUŞAN. Fırlatmak için ATEŞ ET. Bomba patlayıp hasar verdikten sonra her biri menzilindeki herkese hasar veren bombacıklar oluşturur. Yavaşça fırlatmak için ALT. ATIŞ kullan. Renk Tesirli Bomba'nın yükü her iki skorda bir dolar.",
            "reyna":"Yakınlardaki bir ruh küresini ANINDA tüketerek kısa süreliğine saydamlaş. İMPARATORİÇE etkinse, aynı zamanda görünmez olursun.",
            "sage":"Bir iyileştirme küresi KUŞAN. Nişangâhını hasar almış bir silah arkadaşına doğrult ve onu zaman içinde iyileştirmek için ATEŞ ET. Sage hasar aldıysa, zaman içinde kendini iyileştirmek için ALTERNATİF ATIŞ kullan.",
            "skye":"Bir şahin figürü KUŞAN. Şahini ileri göndermek için ATEŞ ET. Şahini nişangâhının baktığı tarafa yöneltmek için ATEŞ TUŞUNU BASILI TUT. Şahini havada uçarken kör edici bir bombaya çevirmek için yeteneği TEKRAR KULLAN; bu özellik menzili veya görüş hattı içinde bir düşman olup olmadığını doğrular.",
            "tejo":"Sanal bir hedefleme sistemi KUŞAN. Harita üzerinden en fazla iki hedef konum seçmek için ATEŞ ET. Otomatik olarak hedef konumlara doğru güdümlenen ve hedefe ulaştığında patlayan füzeler atmak için ALT. ATIŞ kullan"}

metinler2 = {"brimstone":"DUMANLI HAVA SAHASI",
             "clove":"Katakulli",
             "iso":"ÇELİK İRADE",
             "jett":"RÜZGÂR GİBİ",
             "neon":"YÜKSEK DEVİR",
             "omen":"KARANLIK ÖRTÜ",
             "phonix":"YAKAR TOP",
             "raze":"RENK TESİRLİ BOMBA",
             "reyna":"AZLET",
             "sage":"CAN KÜRESİ",
             "skye":"KILAVUZ IŞIK",
             "tejo":"Güdümlü Salvo"}

metinler3 = {"brimstone":"https://cmsassets.rgpub.io/sanity/files/dsfx7636/game_data/8e0b72295747346b60c354765944f5233fb208f2.mp4",
             "clove":"https://cmsassets.rgpub.io/sanity/files/dsfx7636/game_data/f74f0d7b96cae0bcf51e97ad99883a370508a381.mp4",
             "iso":"https://cmsassets.rgpub.io/sanity/files/dsfx7636/game_data/11ad2731215ec978c89fdb675aaf3b591c3c3c55.mp4",
             "jett":"https://cmsassets.rgpub.io/sanity/files/dsfx7636/game_data/ec6b3cf1f8ac09d597b0193de1d7bb81335b40e4.mp4",
             "neon":"https://cmsassets.rgpub.io/sanity/files/dsfx7636/game_data/a1c82c1a3aa3676bbff05dae9af8fdd8f2f25fb7.mp4",
             "omen":"https://cmsassets.rgpub.io/sanity/files/dsfx7636/game_data/ba0b035a5ff2bb8d9487ba461b3d15900ff50f6b.mp4",
             "phonix":"https://cmsassets.rgpub.io/sanity/files/dsfx7636/game_data/b702ed368fd050e7cb77adf26bc55bb63c5936fb.mp4",
             "raze":"https://cmsassets.rgpub.io/sanity/files/dsfx7636/game_data/d75fd65435a84906bb3e8ad0b97c505e7359697b.mp4",
             "reyna":"https://cmsassets.rgpub.io/sanity/files/dsfx7636/game_data/6a7db5a37dd8e6e6671699ff30ad297cf1f2eeda.mp4",
             "sage":"https://cmsassets.rgpub.io/sanity/files/dsfx7636/game_data/a247d196383136d3de15b4d6d9c816e3c8054ba0.mp4",
             "skye":"https://cmsassets.rgpub.io/sanity/files/dsfx7636/game_data/64edfd7af8a7125dd9c981c52fdc60f9560b821b.mp4",
             "tejo":"https://cmsassets.rgpub.io/sanity/files/dsfx7636/news/612a857ad0b5ebfa86611af953066356cd33fe97.mp4"}





@app.route("/")
def home():
    return render_template("index.html")



@app.route("/<hero>")
def ev(hero):
    metin=metinler[hero]
    metin2=metinler2[hero]
    metin3=metinler3[hero]
    return render_template("card.html",name=hero,metin=metin,metin2=metin2,metin3=metin3)

app.run(debug=True)











