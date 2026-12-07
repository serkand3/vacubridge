"""Builds the static VacuBridge site (EN at /, TR at /tr/) into ./site"""
import os, json, html

SITE = "https://vacubridge.com"
EMAIL = "contact@vacubridge.com"
EM_U, EM_D = EMAIL.split("@")
PRICE = {"mete": "12900", "umay": "16900", "kayra": "22900", "kayra2": "27900"}
MODELS = (("mete", "3015"), ("umay", "4020"), ("kayra", "6020"), ("kayra2", "6025"))
OUT = "site"

IMG = {
    "mete": ["front", "low", "top", "rear"],
    "umay": ["front", "low", "top", "rear"],
    "kayra": ["front", "low", "top", "rear"],
}

T = {
"en": {
  "lang": "en", "path": "/", "other": "tr/", "other_label": "TR", "this_label": "EN",
  "title": "VacuBridge | Vacuum Gantry Sheet Loaders for Fiber Laser Cutting Machines",
  "desc": "VacuBridge vacuum gantry loaders lift sheet metal onto your fiber laser shuttle table. Models: Mete for 3015 (3 x 1.5 m), Umay for 4020 (4 x 2 m) Kayra for 6020 (6 x 2 m) and Kayra II for 6025 (6 x 2.5 m) beds.",
  "nav": ["Models", "How it works", "Gallery", "FAQ", "Contact"],
  "cta": "Request a quote",
  "hero_kicker": "Vacuum gantry sheet loaders",
  "hero_vid": "animation: picking a stainless sheet from the stack and loading it onto the laser shuttle table",
  "h1": "Load heavy sheets onto your laser in one move, with one operator",
  "hero_p": "VacuBridge is a vacuum gantry that spans your fiber laser's shuttle table and a stack table beside it. It picks the top sheet with vacuum cups, carries it across and lowers it onto the shuttle table: no crane hooks, no forklift juggling, no lifting by hand.",
  "see_models": "See the models",
  "stats": [("3015 to 6025", "laser bed sizes"), ("from $12,900", "list price, excl. VAT"), ("up to 6 mm", "full-size stainless sheet"), ("1 operator", "to load a sheet")],
  "how_h": "How it works",
  "how": [("Place the stack", "Put the sheet stack on the stack table beside the laser bed with a forklift or crane."),
          ("Pick", "The vacuum cups come down onto the top sheet and grip it. A gauge and alarm show the vacuum level."),
          ("Lift and carry", "Pneumatic cylinders lift the sheet clear of the stack and the bridge travels across to the shuttle table."),
          ("Lower and cut", "The sheet is lowered onto the table and released. The table goes into the laser and cutting starts.")],
  "models_h": "Four standard models, or a custom design",
  "models_p": "Clear list prices, no guesswork. All standard models share the same frame design, vacuum system and controls. Choose the one that matches your laser's shuttle table, or ask us for a custom design.",
  "spec_labels": ["Laser bed", "Max. sheet size", "Max. sheet weight", "Max. thickness", "Vacuum cups", "Lifting", "Control", "Power", "Approx. footprint (L × W × H)"],
  "models": {
    "mete": {"name": "VacuBridge Mete 3015", "tag": "For 3 × 1.5 m laser beds",
              "p": "The compact model for 3015 fiber lasers and smaller workshops. Quick, simple sheet loading in a small footprint.",
              "price": "$12,900", "spec": ["3015 (3000 × 1500 mm)", "3000 × 1500 mm", "214 kg", "6 mm stainless, full-size sheet", "4 × Ø200 mm", "Pneumatic, 2 × Ø100 × 700 mm cylinders (766 kg at 6 bar)", "Hand pendant", "≈ 1.4 kVA, 400 V 3-phase or 230 V", "≈ 4.3 × 5.1 × 3.9 m"]},
    "umay": {"name": "VacuBridge Umay 4020", "tag": "For 4 × 2 m laser beds",
              "p": "The everyday workhorse for the most popular large-format fiber lasers. Also handles 3 × 1.5 m sheets.",
              "price": "$16,900", "spec": ["4020 (4000 × 2000 mm)", "4000 × 2000 mm", "317 kg", "5 mm stainless, full-size sheet", "6 × Ø200 mm", "Pneumatic, 4 × Ø80 × 700 mm cylinders (943 kg at 6 bar)", "Hand pendant", "≈ 1.4 kVA, 400 V 3-phase or 230 V", "≈ 5.3 × 6.1 × 3.9 m"]},
    "kayra": {"name": "VacuBridge Kayra 6020", "tag": "For 6 × 2 m laser beds",
              "p": "The long-format model for 6-metre lasers. Also handles 4 × 2 m and 3 × 1.5 m sheets.",
              "price": "$22,900", "spec": ["6020 (6000 × 2000 mm)", "6000 × 2000 mm", "571 kg", "6 mm stainless, full-size sheet", "8 × Ø200 mm", "Pneumatic, 4 × Ø100 × 700 mm cylinders (1,531 kg at 6 bar)", "Hand pendant", "≈ 1.4 kVA, 400 V 3-phase or 230 V", "≈ 7.3 × 6.1 × 3.9 m"]},
    "kayra2": {"name": "VacuBridge Kayra II 6025", "tag": "For 6 × 2.5 m laser beds",
              "p": "The wide long-format model for 6 × 2.5 m lasers, with six Ø100 lift cylinders for full-size 6 mm sheets. Also handles 6 × 2 m and smaller sheets.",
              "price": "$27,900", "spec": ["6025 (6000 × 2500 mm)", "6000 × 2500 mm", "714 kg", "6 mm stainless, full-size sheet", "8 × Ø200 mm", "Pneumatic, 6 × Ø100 × 700 mm cylinders (2,297 kg at 6 bar)", "Hand pendant", "≈ 1.4 kVA, 400 V 3-phase or 230 V", "≈ 7.3 × 7.1 × 3.9 m"]},
  },
  "custom": {"name": "VacuBridge Custom", "tag": "Built to your laser and hall",
             "p": "Another bed size, a heavier load or a tight hall? We design the gantry around your laser and your sheets.",
             "spec": ["Any size, e.g. 8025, 12025", "To your requirement", "To your requirement", "To your requirement", "Sized to your sheets", "Pneumatic, sized to your load", "Hand pendant or to your spec", "To your site supply", "Designed for your hall"],
             "price": "Price on request", "btn": "Request a custom design", "alt": "VacuBridge custom design – illustration of a long-format gantry"},
  "quote_for": "Request a quote for",
  "price_from": "From", "price_note": "excl. VAT · ex-works",
  "incl_h": "Every standard model includes",
  "incl": ["Steel portal frame and stack table", "Pneumatic lift with Ø80 or Ø100 × 700 mm cylinders", "Vacuum system with Ø200 mm cups, gauge and low-vacuum alarm", "Control box with hand pendant and emergency stop", "Factory test before delivery"],
  "excl": "Not included: VAT, shipping and installation (quoted with your order), compressed-air supply, the laser machine and its shuttle table.",
  "spec_note": "Specifications are preliminary and may change with final design. Other bed sizes on request.",
  "sel_h": "Which model fits your laser?",
  "sel_cols": ["Model", "Laser bed", "Max. full-size sheet", "Lift cylinders", "Price from"],
  "sel_details": "Details", "sel_custom_bed": "Any other size", "sel_custom": "To your requirement",
  "why_h": "Why VacuBridge",
  "why": [("Safer loading", "Heavy and sharp-edged sheets stay on the vacuum cups, not in your operators' hands."),
          ("Less idle laser time", "Load the next sheet quickly so the laser spends more of the shift cutting."),
          ("Works beside your laser", "Spans a standard shuttle table and its own stack table, with its own controls."),
          ("Gentle on surfaces", "Rubber vacuum cups help protect stainless steel and aluminium surfaces."),
          ("Bolted, rigid frame", "A steel portal frame fixed to the floor, sized to your bed and your hall."),
          ("One operator", "A single person can load a full-size sheet from the pendant.")],
  "gal_h": "Gallery",
  "gal_note": "Product visualisations. The laser cutting machine and its shuttle table (shown in the workshop image and as a blue wireframe in the drawings) are for reference only and are not included.",
  "views": {"photo": "in the workshop", "front": "front view", "low": "low view", "top": "top view", "rear": "rear view"},
  "faq_h": "Frequently asked questions",
  "faq": [("Will it work with my laser?", "VacuBridge is designed to stand over the shuttle (exchange) table of fiber laser cutting machines with 3015, 4020, 6020 or 6025 beds. Send us your laser brand, model and a photo of the table area, and we will confirm the fit."),
          ("Is the shuttle table included?", "No. The shuttle table belongs to your laser machine. In our illustrations it is drawn as a blue wireframe for reference only."),
          ("Which sheet sizes can it handle?", "Mete 3015 handles sheets up to 3000 × 1500 mm, Umay 4020 up to 4000 × 2000 mm Kayra 6020 up to 6000 × 2000 mm and Kayra II 6025 up to 6000 × 2500 mm. Each also handles smaller standard sheets."),
          ("Can you build a custom size?", "Yes. Other bed sizes, heights and capacities are available on request. Tell us what you need in the quote form."),
          ("How much does it cost?", "List prices start at $12,900 for Mete 3015, $16,900 for Umay 4020 $22,900 for Kayra 6020 and $27,900 for Kayra II 6025, excluding VAT, ex-works. Custom designs are priced on request."),
          ("What is included in the price?", "The steel portal frame and stack table, the pneumatic lift, the vacuum system with cups, gauge and alarm, the control box with hand pendant, and a factory test. VAT, shipping, installation and your compressed-air supply are not included."),
          ("How do I get a final price and delivery time?", "Use the quote form below. Your written quote confirms the final price, delivery time, shipping and installation for your site.")],
  "contact_h": "Request a quote",
  "contact_p": "Tell us about your laser and your sheets. We will get back to you with a quote.",
  "f": {"name": "Name", "company": "Company", "email": "Email", "phone": "Phone (optional)", "laser": "Laser brand and model", "bed": "Laser bed size", "msg": "Message (sheet thickness, weight, questions)", "send": "Send request", "other": "Other / not sure", "custom": "Custom design"},
  "f_note": "The button opens your email app with your request filled in. You can also write to us directly at",
  "subject": "VacuBridge quote request",
  "footer": "Product visualisations; laser machine and shuttle table not included. Specifications are preliminary and may change.",
  "lightbox_close": "Close",
},
"tr": {
  "lang": "tr", "path": "/tr/", "other": "../", "other_label": "EN", "this_label": "TR",
  "title": "VacuBridge | Fiber Lazer Kesim Makineleri için Vakumlu Portal Sac Yükleyiciler",
  "desc": "VacuBridge vakumlu portal yükleyiciler sacı fiber lazerinizin mekik tablasına yerleştirir. Modeller: 3015 (3 x 1,5 m) tablalar için Mete, 4020 (4 x 2 m) için Umay, 6020 (6 x 2 m) için Kayra, 6025 (6 x 2,5 m) için Kayra II.",
  "nav": ["Modeller", "Nasıl çalışır", "Galeri", "SSS", "İletişim"],
  "cta": "Teklif isteyin",
  "hero_kicker": "Vakumlu portal sac yükleyiciler",
  "hero_vid": "animasyon: istiften paslanmaz sac alıp lazer mekik tablasına yükleme",
  "h1": "Ağır sacları lazerinize tek hareketle, tek operatörle yükleyin",
  "hero_p": "VacuBridge, fiber lazerinizin mekik tablasını ve yanındaki istif tablasını kapsayan vakumlu bir portaldır. En üstteki sacı vakum vantuzlarıyla alır, karşıya taşır ve mekik tablasına indirir: vinç kancası yok, forkliftle uğraş yok, elle kaldırma yok.",
  "see_models": "Modelleri inceleyin",
  "stats": [("3015 – 6025", "lazer tabla ölçüleri"), ("12.900 USD'den", "liste fiyatı, KDV hariç"), ("6 mm'ye kadar", "tam boy paslanmaz sac"), ("1 operatör", "ile sac yükleme")],
  "how_h": "Nasıl çalışır",
  "how": [("Yığını yerleştirin", "Sac yığınını forklift veya vinçle lazer tablasının yanındaki istif tablasına koyun."),
          ("Alın", "Vakum vantuzları en üstteki sacın üzerine iner ve sacı tutar. Vakum seviyesi gösterge ve alarmla izlenir."),
          ("Kaldırın ve taşıyın", "Pnömatik silindirler sacı yığından kaldırır, köprü mekik tablasının üzerine ilerler."),
          ("İndirin ve kesin", "Sac tablaya indirilir ve bırakılır. Tabla lazerin içine girer ve kesim başlar.")],
  "models_h": "Dört standart model veya özel tasarım",
  "models_p": "Açık liste fiyatları, tahmine gerek yok. Tüm standart modeller aynı şase tasarımını, vakum sistemini ve kumandayı kullanır. Lazerinizin mekik tablasına uyan modeli seçin veya bizden özel tasarım isteyin.",
  "spec_labels": ["Lazer tablası", "Maks. sac ölçüsü", "Maks. sac ağırlığı", "Maks. kalınlık", "Vakum vantuzu", "Kaldırma", "Kumanda", "Güç", "Yaklaşık ölçüler (U × G × Y)"],
  "models": {
    "mete": {"name": "VacuBridge Mete 3015", "tag": "3 × 1,5 m lazer tablaları için",
              "p": "3015 fiber lazerler ve küçük atölyeler için kompakt model. Küçük bir alanda hızlı ve basit sac yükleme.",
              "price": "12.900 USD", "spec": ["3015 (3000 × 1500 mm)", "3000 × 1500 mm", "214 kg", "6 mm paslanmaz, tam boy sac", "4 × Ø200 mm", "Pnömatik, 2 × Ø100 × 700 mm silindir (6 bar'da 766 kg)", "El kumandası", "≈ 1,4 kVA, 400 V 3 faz veya 230 V", "≈ 4,3 × 5,1 × 3,9 m"]},
    "umay": {"name": "VacuBridge Umay 4020", "tag": "4 × 2 m lazer tablaları için",
              "p": "En yaygın büyük formatlı fiber lazerler için günlük iş makinesi. 3 × 1,5 m sacları da taşır.",
              "price": "16.900 USD", "spec": ["4020 (4000 × 2000 mm)", "4000 × 2000 mm", "317 kg", "5 mm paslanmaz, tam boy sac", "6 × Ø200 mm", "Pnömatik, 4 × Ø80 × 700 mm silindir (6 bar'da 943 kg)", "El kumandası", "≈ 1,4 kVA, 400 V 3 faz veya 230 V", "≈ 5,3 × 6,1 × 3,9 m"]},
    "kayra": {"name": "VacuBridge Kayra 6020", "tag": "6 × 2 m lazer tablaları için",
              "p": "6 metrelik lazerler için uzun format model. 4 × 2 m ve 3 × 1,5 m sacları da taşır.",
              "price": "22.900 USD", "spec": ["6020 (6000 × 2000 mm)", "6000 × 2000 mm", "571 kg", "6 mm paslanmaz, tam boy sac", "8 × Ø200 mm", "Pnömatik, 4 × Ø100 × 700 mm silindir (6 bar'da 1.531 kg)", "El kumandası", "≈ 1,4 kVA, 400 V 3 faz veya 230 V", "≈ 7,3 × 6,1 × 3,9 m"]},
    "kayra2": {"name": "VacuBridge Kayra II 6025", "tag": "6 × 2,5 m lazer tablaları için",
              "p": "6 × 2,5 m lazerler için geniş uzun format model; tam boy 6 mm saclar için altı adet Ø100 kaldırma silindiri. 6 × 2 m ve daha küçük sacları da taşır.",
              "price": "27.900 USD", "spec": ["6025 (6000 × 2500 mm)", "6000 × 2500 mm", "714 kg", "6 mm paslanmaz, tam boy sac", "8 × Ø200 mm", "Pnömatik, 6 × Ø100 × 700 mm silindir (6 bar'da 2.297 kg)", "El kumandası", "≈ 1,4 kVA, 400 V 3 faz veya 230 V", "≈ 7,3 × 7,1 × 3,9 m"]},
  },
  "custom": {"name": "VacuBridge Özel Tasarım", "tag": "Lazerinize ve holünüze göre",
             "p": "Farklı bir tabla ölçüsü, daha ağır yük veya dar bir hol mü? Portalı lazerinize ve saclarınıza göre tasarlıyoruz.",
             "spec": ["Her ölçü, ör. 8025, 12025", "İhtiyacınıza göre", "İhtiyacınıza göre", "İhtiyacınıza göre", "Saclarınıza göre", "Pnömatik, yükünüze göre boyutlandırılır", "El kumandası veya isteğinize göre", "Tesisinizin beslemesine göre", "Holünüze göre tasarlanır"],
             "price": "Fiyat teklif üzerine", "btn": "Özel tasarım teklifi isteyin", "alt": "VacuBridge özel tasarım – uzun format portal görseli"},
  "quote_for": "Teklif isteyin:",
  "price_from": "Başlangıç", "price_note": "KDV hariç · fabrika teslim",
  "incl_h": "Her standart modele dahildir",
  "incl": ["Çelik portal şase ve istif tablası", "Ø80 veya Ø100 × 700 mm silindirli pnömatik kaldırma", "Ø200 mm vantuzlu vakum sistemi, gösterge ve düşük vakum alarmı", "El kumandalı ve acil stoplu kumanda panosu", "Teslimat öncesi fabrika testi"],
  "excl": "Dahil değildir: KDV, nakliye ve kurulum (siparişle birlikte teklif edilir), basınçlı hava beslemesi, lazer makinesi ve mekik tablası.",
  "spec_note": "Teknik özellikler ön bilgidir ve nihai tasarımla değişebilir. Diğer tabla ölçüleri talep üzerine yapılır.",
  "sel_h": "Lazerinize hangi model uyar?",
  "sel_cols": ["Model", "Lazer tablası", "Maks. tam boy sac", "Kaldırma silindiri", "Başlangıç fiyatı"],
  "sel_details": "Detaylar", "sel_custom_bed": "Diğer tüm ölçüler", "sel_custom": "İhtiyacınıza göre",
  "why_h": "Neden VacuBridge",
  "why": [("Daha güvenli yükleme", "Ağır ve keskin kenarlı saclar operatörün elinde değil, vakum vantuzlarında taşınır."),
          ("Lazer daha az bekler", "Sonraki sacı hızla yükleyin, lazer vardiyanın daha büyük kısmında kessin."),
          ("Lazerinizin yanında çalışır", "Standart bir mekik tablasını ve kendi istif tablasını kapsar, kendi kumandasıyla çalışır."),
          ("Yüzeyi korur", "Kauçuk vakum vantuzları paslanmaz çelik ve alüminyum yüzeylerin korunmasına yardımcı olur."),
          ("Cıvatalı, rijit şase", "Zemine sabitlenen çelik portal şase, tablanıza ve holünüze göre boyutlandırılır."),
          ("Tek operatör", "Tam boy bir sacı tek kişi el kumandasından yükleyebilir.")],
  "gal_h": "Galeri",
  "gal_note": "Ürün görselleridir. Lazer kesim makinesi ve mekik tablası (atölye görselinde ve çizimlerde mavi tel kafes olarak gösterilen) yalnızca referans içindir ve teslimata dahil değildir.",
  "views": {"photo": "atölyede", "front": "ön görünüş", "low": "alt açı", "top": "üst görünüş", "rear": "arka görünüş"},
  "faq_h": "Sıkça sorulan sorular",
  "faq": [("Lazerimle çalışır mı?", "VacuBridge, 3015, 4020, 6020 veya 6025 tablalı fiber lazer kesim makinelerinin mekik (değiştirme) tablasının üzerinde durmak üzere tasarlanmıştır. Lazerinizin markasını, modelini ve tabla alanının bir fotoğrafını gönderin, uyumu teyit edelim."),
          ("Mekik tablası dahil mi?", "Hayır. Mekik tablası lazer makinenize aittir. Görsellerimizde yalnızca referans için mavi tel kafes olarak çizilmiştir."),
          ("Hangi sac ölçülerini taşır?", "Mete 3015, 3000 × 1500 mm'ye kadar; Umay 4020, 4000 × 2000 mm'ye kadar; Kayra 6020, 6000 × 2000 mm'ye kadar; Kayra II 6025, 6000 × 2500 mm'ye kadar sacları taşır. Her model daha küçük standart sacları da taşır."),
          ("Özel ölçüde yapabilir misiniz?", "Evet. Diğer tabla ölçüleri, yükseklikler ve kapasiteler talep üzerine yapılır. İhtiyacınızı teklif formunda belirtin."),
          ("Fiyatı ne kadar?", "Liste fiyatları Mete 3015 için 12.900 USD, Umay 4020 için 16.900 USD Kayra 6020 için 22.900 USD ve Kayra II 6025 için 27.900 USD'den başlar; KDV hariç, fabrika teslimdir. Özel tasarımlar teklif üzerine fiyatlandırılır."),
          ("Fiyata neler dahil?", "Çelik portal şase ve istif tablası, pnömatik kaldırma, vantuz, gösterge ve alarmlı vakum sistemi, el kumandalı kumanda panosu ve fabrika testi. KDV, nakliye, kurulum ve basınçlı hava beslemeniz dahil değildir."),
          ("Kesin fiyatı ve teslim süresini nasıl öğrenirim?", "Aşağıdaki teklif formunu kullanın. Yazılı teklifiniz tesisinize göre kesin fiyatı, teslim süresini, nakliye ve kurulumu teyit eder.")],
  "contact_h": "Teklif isteyin",
  "contact_p": "Bize lazerinizi ve saclarınızı anlatın, size teklifle dönelim.",
  "f": {"name": "Ad soyad", "company": "Firma", "email": "E-posta", "phone": "Telefon (isteğe bağlı)", "laser": "Lazer markası ve modeli", "bed": "Lazer tabla ölçüsü", "msg": "Mesaj (sac kalınlığı, ağırlık, sorularınız)", "send": "Talebi gönder", "other": "Diğer / emin değilim", "custom": "Özel tasarım"},
  "f_note": "Düğme, talebiniz doldurulmuş olarak e-posta uygulamanızı açar. Bize doğrudan şu adresten de yazabilirsiniz:",
  "subject": "VacuBridge teklif talebi",
  "footer": "Ürün görselleridir; lazer makinesi ve mekik tablası dahil değildir. Teknik özellikler ön bilgidir ve değişebilir.",
  "lightbox_close": "Kapat",
},
}

LOGO = '''<svg class="logo-mark" viewBox="0 0 40 32" aria-hidden="true"><path d="M3 30V6h34v24" fill="none" stroke="#7f8790" stroke-width="4"/><rect x="11" y="12" width="18" height="8" fill="#1c2d55"/><rect x="11" y="18" width="18" height="2" fill="#f5c400"/><path d="M14 20v4M20 20v4M26 20v4" stroke="#1c2d55" stroke-width="2"/></svg>'''

CSS = r"""
:root{--navy:#1c2d55;--navy2:#13203f;--gray:#7f8790;--gray2:#e9ecef;--ink:#1d2330;--muted:#5b6473;--yellow:#f5c400;--bg:#f6f7f9;--r:14px}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:var(--ink);background:#fff;line-height:1.55}
img{max-width:100%;height:auto;display:block}a{color:var(--navy)}.wrap{max-width:1180px;margin:0 auto;padding:0 20px}
header{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.95);backdrop-filter:blur(6px);border-bottom:1px solid var(--gray2)}
.bar{display:flex;align-items:center;justify-content:space-between;height:64px;gap:16px}
.brand{display:flex;align-items:center;text-decoration:none}.brand img{height:35px;width:auto}@media(max-width:400px){.brand img{height:28px}}
nav ul{display:flex;gap:22px;list-style:none;margin:0;padding:0}nav a{text-decoration:none;color:var(--ink);font-weight:500;font-size:.95rem}nav a:hover{color:var(--navy)}
.right{display:flex;align-items:center;gap:12px}.lang{font-weight:700;font-size:.85rem;text-decoration:none;border:1.5px solid var(--gray2);border-radius:8px;padding:5px 9px;color:var(--ink)}.lang span{color:var(--muted);font-weight:500}
.btn{display:inline-block;background:var(--yellow);color:var(--navy2);font-weight:700;text-decoration:none;padding:12px 20px;border-radius:10px;border:0;cursor:pointer;font-size:1rem}.btn:hover{filter:brightness(.95)}
.btn.ghost{background:transparent;border:2px solid rgba(255,255,255,.5);color:#fff}.btn.small{padding:8px 14px;font-size:.9rem}
.menu-t{display:none;background:none;border:0;font-size:1.6rem;cursor:pointer;color:var(--navy)}
.hero{background:linear-gradient(135deg,var(--navy2),var(--navy) 60%,#2b4078);color:#fff;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:1.05fr 1fr;gap:36px;align-items:center;padding-top:64px;padding-bottom:64px}
.kicker{display:inline-block;color:var(--yellow);font-weight:700;letter-spacing:.06em;text-transform:uppercase;font-size:.8rem;margin-bottom:12px}
h1{font-size:clamp(2rem,4vw,3rem);line-height:1.12;margin:0 0 18px}.hero p{color:#d6dcea;font-size:1.1rem;margin:0 0 26px}.hero .ctas{display:flex;gap:12px;flex-wrap:wrap}
.hero-img{background:#eef1f4;border-radius:var(--r);box-shadow:0 20px 50px rgba(0,0,0,.35);overflow:hidden}.hero-vid{display:block;width:100%;height:auto;aspect-ratio:752/560;object-fit:cover}
.stats{background:var(--navy2);color:#fff}.stats .wrap{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;padding-top:22px;padding-bottom:22px}
.stats div{text-align:center}.stats strong{display:block;color:var(--yellow);font-size:1.35rem}.stats span{color:#b9c2d6;font-size:.9rem}
section{padding:76px 0}h2{font-size:clamp(1.6rem,3vw,2.2rem);margin:0 0 12px;color:var(--navy2)}.lead{color:var(--muted);max-width:720px;margin:0 0 36px;font-size:1.05rem}
.alt{background:var(--bg)}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;counter-reset:s}
.step{background:#fff;border:1px solid var(--gray2);border-radius:var(--r);padding:22px;position:relative}
.step:before{counter-increment:s;content:counter(s);display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:var(--navy);color:var(--yellow);font-weight:800;margin-bottom:12px}
.step h3{margin:0 0 6px;font-size:1.05rem}.step p{margin:0;color:var(--muted);font-size:.95rem}
.models{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}.card.custom{border:2px dashed var(--gray)}.card.custom .tag{background:var(--navy);color:var(--yellow)}
.card{background:#fff;border:1px solid var(--gray2);border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column}
.card .img{background:#eef1f4}.card .body{padding:24px;display:flex;flex-direction:column;flex:1}
.tag{display:inline-block;background:var(--yellow);color:var(--navy2);font-weight:700;font-size:.8rem;padding:3px 10px;border-radius:20px;margin-bottom:10px;align-self:flex-start}
.card h3{margin:0 0 6px;font-size:1.45rem;color:var(--navy2)}.card p{color:var(--muted);margin:0 0 16px}
table{width:100%;border-collapse:collapse;font-size:.93rem;margin-bottom:20px}th,td{text-align:left;padding:8px 0;border-bottom:1px solid var(--gray2);vertical-align:top}th{color:var(--muted);font-weight:500;width:46%;padding-right:10px}td{font-weight:600}
.price{display:flex;align-items:baseline;flex-wrap:wrap;gap:4px 10px;background:var(--bg);border-left:4px solid var(--yellow);border-radius:8px;padding:10px 14px;margin:0 0 16px}.price span{color:var(--muted);font-size:.9rem;font-weight:600}.price strong{font-size:1.7rem;line-height:1.1;color:var(--navy2)}.price strong.req{font-size:1.15rem}.price small{color:var(--muted);font-size:.82rem}
.incl{margin-top:24px;background:var(--bg);border:1px solid var(--gray2);border-radius:var(--r);padding:22px 24px}.incl h3{margin:0 0 10px;color:var(--navy2);font-size:1.1rem}.incl ul{margin:0 0 12px;padding:0;list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:6px 20px}.incl li{padding-left:24px;position:relative}.incl li:before{content:"✓";position:absolute;left:0;color:var(--navy);font-weight:800}.incl p{margin:0;color:var(--muted);font-size:.9rem}
.sel{background:#fff;border:1px solid var(--gray2);border-radius:var(--r);padding:22px 24px;margin:0 0 28px;box-shadow:0 1px 2px rgba(10,20,40,.04)}.sel h3{margin:0 0 12px;color:var(--navy2);font-size:1.15rem}.sel-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}.sel table{width:100%;min-width:640px;border-collapse:collapse;font-size:.95rem}.sel th,.sel td{text-align:left;padding:11px 12px;border-bottom:1px solid var(--gray2);vertical-align:top}.sel thead th{font-size:.8rem;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);font-weight:700;border-bottom:2px solid var(--navy)}.sel tbody th a{color:var(--navy2);font-weight:800;text-decoration:none;border-bottom:2px solid var(--yellow)}.sel tbody th a:hover{color:var(--navy)}.sel tbody tr:hover{background:var(--bg)}.sel tbody tr:last-child th,.sel tbody tr:last-child td{border-bottom:0;color:var(--muted)}.sel .sub{color:var(--muted);font-size:.85rem;white-space:nowrap}.sel td,.sel th{white-space:nowrap}.sel tbody th{position:sticky;left:0;background:#fff;z-index:1}.sel tbody tr:hover th{background:var(--bg)}.sel thead th:first-child{position:sticky;left:0;background:#fff;z-index:2}.sel tbody tr:last-child td{white-space:normal}.sel .pr{font-weight:800;color:var(--navy2);white-space:nowrap}.sel-note{margin:10px 0 0;color:var(--muted);font-size:.82rem}
.card .btn{margin-top:auto;align-self:flex-start}.note{color:var(--muted);font-size:.85rem;margin-top:18px}
.why{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.why div{padding:22px;border-radius:var(--r);background:#fff;border:1px solid var(--gray2);border-top:4px solid var(--yellow)}
.why h3{margin:0 0 6px;font-size:1.05rem;color:var(--navy2)}.why p{margin:0;color:var(--muted);font-size:.95rem}
.gal{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.gal button{padding:0;border:1px solid var(--gray2);border-radius:10px;overflow:hidden;cursor:zoom-in;background:#eef1f4}
.gal figcaption{font-size:.8rem;color:var(--muted);padding:6px 8px;text-align:left;background:#fff}
.faq details{background:#fff;border:1px solid var(--gray2);border-radius:12px;padding:16px 20px;margin-bottom:10px}.faq summary{font-weight:700;cursor:pointer;color:var(--navy2)}.faq details p{margin:10px 0 0;color:var(--muted)}
.contact{background:linear-gradient(135deg,var(--navy2),var(--navy));color:#fff}.contact h2{color:#fff}.contact .lead{color:#cdd5e6}
form{display:grid;grid-template-columns:1fr 1fr;gap:14px;max-width:820px}label{display:flex;flex-direction:column;gap:6px;font-size:.9rem;color:#dfe5f1}
input,select,textarea{font:inherit;padding:11px 12px;border-radius:9px;border:1px solid #3a4c7c;background:#fff;color:var(--ink)}textarea{min-height:120px;resize:vertical}
.full{grid-column:1/-1}.fnote{color:#b9c2d6;font-size:.85rem;margin-top:14px}.fnote a{color:var(--yellow)}
footer{background:#0e1730;color:#9aa5bd;font-size:.85rem;padding:28px 0}footer .wrap{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}footer a{color:#cdd5e6}
.lb{position:fixed;inset:0;background:rgba(8,12,24,.9);display:none;align-items:center;justify-content:center;z-index:50;padding:20px}.lb.open{display:flex}.lb img{max-height:90vh;border-radius:10px;background:#eef1f4}
.lb button{position:absolute;top:16px;right:20px;background:var(--yellow);border:0;border-radius:8px;padding:8px 14px;font-weight:700;cursor:pointer}
@media(max-width:900px){nav{display:none;position:absolute;top:64px;left:0;right:0;background:#fff;border-bottom:1px solid var(--gray2)}nav.open{display:block}nav ul{flex-direction:column;gap:0;padding:8px 20px}nav li a{display:block;padding:10px 0}
.menu-t{display:block}.right .btn{display:none}.hero .wrap{grid-template-columns:1fr;padding-top:40px}.steps,.why{grid-template-columns:1fr 1fr}.models{grid-template-columns:minmax(0,1fr)}.gal{grid-template-columns:1fr 1fr}.stats .wrap{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.steps,.why{grid-template-columns:1fr}form{grid-template-columns:1fr}}
"""

JS = r"""
(function(){var v=document.querySelector('.hero-vid');if(!v)return;
if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches){v.removeAttribute('autoplay');v.pause();}
else{var p=v.play&&v.play();if(p&&p.catch)p.catch(function(){});}})();

document.querySelector('.menu-t').addEventListener('click',()=>document.querySelector('nav').classList.toggle('open'));
document.querySelectorAll('nav a').forEach(a=>a.addEventListener('click',()=>document.querySelector('nav').classList.remove('open')));
const lb=document.querySelector('.lb'),lbi=lb.querySelector('img');
document.querySelectorAll('[data-full]').forEach(b=>b.addEventListener('click',()=>{lbi.src=b.dataset.full;lbi.alt=b.querySelector('img').alt;lb.classList.add('open')}));
lb.addEventListener('click',e=>{if(e.target!==lbi)lb.classList.remove('open')});
document.addEventListener('keydown',e=>{if(e.key==='Escape')lb.classList.remove('open')});
document.querySelectorAll('[data-model]').forEach(a=>a.addEventListener('click',()=>{const s=document.getElementById('f-bed');if(s)s.value=a.dataset.model}));
document.querySelectorAll('a.em').forEach(a=>{const m=a.dataset.u+'@'+a.dataset.d;a.href='mailto:'+m;a.textContent=m});
const f=document.getElementById('qf');
f.addEventListener('submit',e=>{e.preventDefault();const d=new FormData(f),L=JSON.parse(f.dataset.labels);
let body='';for(const [k,v] of d.entries()){if(v)body+=L[k]+': '+v+'\n'}
location.href='mailto:'+f.dataset.u+'@'+f.dataset.d+'?subject='+encodeURIComponent(f.dataset.subject+' - '+(d.get('company')||d.get('name')))+'&body='+encodeURIComponent(body)});
"""

def e(s): return html.escape(s, quote=True)

def page(L):
    t = T[L]; other = T["tr" if L == "en" else "en"]
    ids = ["models", "how", "gallery", "faq", "contact"]
    p = t["path"]; pre = "../" if L == "tr" else ""
    nav = "".join(f'<li><a href="#{i}">{e(n)}</a></li>' for i, n in zip(ids, t["nav"]))
    stats = "".join(f"<div><strong>{e(a)}</strong><span>{e(b)}</span></div>" for a, b in t["stats"])
    steps = "".join(f'<div class="step"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in t["how"])
    cards = ""
    for key, bed in MODELS:
        m = t["models"][key]
        rows = "".join(f"<tr><th>{e(l)}</th><td>{e(v)}</td></tr>" for l, v in zip(t["spec_labels"], m["spec"]))
        cards += f'''<article class="card" id="{key}"><div class="img"><img src="{pre}img/vacubridge-{key}-photo.webp" width="1600" height="1062" loading="lazy" alt="{e(m['name'])} – {e(t['views']['front'])}"></div>
<div class="body"><span class="tag">{e(m['tag'])}</span><h3>{e(m['name'])}</h3><p>{e(m['p'])}</p><div class="price"><span>{e(t['price_from'])}</span><strong>{e(m['price'])}</strong><small>{e(t['price_note'])}</small></div><table>{rows}</table>
<a class="btn" href="#contact" data-model="{bed}">{e(t['quote_for'])} {e(' '.join(m['name'].split(' ')[1:-1]))}</a></div></article>'''
    import re as _re
    srows = ""
    for key, bed in MODELS:
        m = t["models"][key]; sp = m["spec"]
        cyl = _re.search(r"\d+ × Ø\d+", sp[5]).group(0)
        cap = _re.search(r"\(([^)]*)\)", sp[5]).group(1)
        srows += f'<tr><th scope="row"><a href="#{key}">{e(m["name"].replace("VacuBridge ", ""))}</a></th><td>{e(sp[0])}</td><td>{e(sp[3].split(",")[0])} <span class="sub">({e(sp[2])})</span></td><td>{e(cyl)} <span class="sub">({e(cap)})</span></td><td class="pr">{e(m["price"])}</td></tr>'
    srows += f'<tr><th scope="row"><a href="#custom">{e(t["custom"]["name"].replace("VacuBridge ", ""))}</a></th><td>{e(t["sel_custom_bed"])}</td><td>{e(t["sel_custom"])}</td><td>{e(t["sel_custom"])}</td><td class="pr">{e(t["custom"]["price"])}</td></tr>'
    seltable = f'<div class="sel"><h3>{e(t["sel_h"])}</h3><div class="sel-scroll"><table><thead><tr>{"".join(f"<th scope=col>{e(c)}</th>" for c in t["sel_cols"])}</tr></thead><tbody>{srows}</tbody></table></div><p class="sel-note">{e(t["price_note"])}</p></div>'
    c = t["custom"]
    rows = "".join(f"<tr><th>{e(l)}</th><td>{e(v)}</td></tr>" for l, v in zip(t["spec_labels"], c["spec"]))
    cards += f'''<article class="card custom" id="custom"><div class="img"><img src="{pre}img/vacubridge-custom-photo.webp" width="1600" height="1062" loading="lazy" alt="{e(c['alt'])}"></div>
<div class="body"><span class="tag">{e(c['tag'])}</span><h3>{e(c['name'])}</h3><p>{e(c['p'])}</p><div class="price"><strong class="req">{e(c['price'])}</strong></div><table>{rows}</table>
<a class="btn" href="#contact" data-model="{e(t['f']['custom'])}">{e(c['btn'])}</a></div></article>'''
    why = "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in t["why"])
    gal = ""
    for key, _ in MODELS:
        psrc = f"{pre}img/vacubridge-{key}-photo.webp"; nm = t["models"][key]["name"]
        gal += f'<button type="button" data-full="{psrc}"><figure style="margin:0"><img src="{psrc}" width="1600" height="1062" loading="lazy" alt="{e(nm)} – {e(t["views"]["photo"])}"><figcaption>{e(nm.replace("VacuBridge ", ""))} – {e(t["views"]["photo"])}</figcaption></figure></button>'
    psrc = f"{pre}img/vacubridge-custom-photo.webp"
    gal += f'<button type="button" data-full="{psrc}"><figure style="margin:0"><img src="{psrc}" width="1600" height="1062" loading="lazy" alt="{e(t["custom"]["name"])} – {e(t["views"]["photo"])}"><figcaption>{e(t["custom"]["name"].replace("VacuBridge ", ""))} – {e(t["views"]["photo"])}</figcaption></figure></button>'
    for key in ("mete", "umay", "kayra"):
        nm = t["models"][key]["name"]
        for v in IMG[key]:
            src = f"{pre}img/vacubridge-{key}-{v}.webp"
            gal += f'<button type="button" data-full="{src}"><figure style="margin:0"><img src="{src}" width="1600" height="1143" loading="lazy" alt="{e(nm)} – {e(t["views"][v])}"><figcaption>{e(nm.replace("VacuBridge ", ""))} – {e(t["views"][v])}</figcaption></figure></button>'
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    fl = t["f"]
    labels = {"name": fl["name"], "company": fl["company"], "email": fl["email"], "phone": fl["phone"], "laser": fl["laser"], "bed": fl["bed"], "message": fl["msg"]}
    jsonld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "name": "VacuBridge", "url": SITE + "/"},
        *[{"@type": "Product", "name": t["models"][k]["name"], "brand": {"@type": "Brand", "name": "VacuBridge"},
           "description": t["models"][k]["p"], "image": f"{SITE}/img/vacubridge-{k}-photo.webp", "category": "Sheet metal loading equipment",
           "offers": {"@type": "Offer", "url": f"{SITE}{p}#{k}", "priceCurrency": "USD", "price": PRICE[k],
                      "priceSpecification": {"@type": "UnitPriceSpecification", "price": PRICE[k], "priceCurrency": "USD", "valueAddedTaxIncluded": False},
                      "itemCondition": "https://schema.org/NewCondition", "seller": {"@type": "Organization", "name": "VacuBridge"}}} for k, _ in MODELS]]}
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="{SITE}{p}">
<link rel="alternate" hreflang="en" href="{SITE}/"><link rel="alternate" hreflang="tr" href="{SITE}/tr/"><link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="website"><meta property="og:title" content="{e(t['title'])}"><meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="{SITE}{p}"><meta property="og:image" content="{SITE}/img/vacubridge-umay-photo.webp"><meta property="og:locale" content="{'en_US' if L=='en' else 'tr_TR'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pre}favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
<link rel="preload" as="image" href="{pre}img/vacubridge-umay-photo.webp">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
</head>
<body>
<header><div class="wrap bar">
<a class="brand" href="./"><img src="{pre}logo.svg" width="242" height="35" alt="VacuBridge"></a>
<nav aria-label="Main"><ul>{nav}</ul></nav>
<div class="right"><a class="lang" href="{t['other']}" hreflang="{other['lang']}" lang="{other['lang']}">{t['this_label']} <span>/ {t['other_label']}</span></a>
<a class="btn small" href="#contact">{e(t['cta'])}</a><button class="menu-t" aria-label="Menu">☰</button></div>
</div></header>
<main>
<section class="hero" style="padding:0"><div class="wrap">
<div><span class="kicker">{e(t['hero_kicker'])}</span><h1>{e(t['h1'])}</h1><p>{e(t['hero_p'])}</p>
<div class="ctas"><a class="btn" href="#contact">{e(t['cta'])}</a><a class="btn ghost" href="#models">{e(t['see_models'])}</a></div></div>
<div class="hero-img"><video class="hero-vid" autoplay muted loop playsinline preload="auto" width="752" height="560" poster="{pre}img/vacubridge-umay-hero-poster.webp" aria-label="{e(t['models']['umay']['name'])} – {e(t['hero_vid'])}"><source src="{pre}img/vacubridge-umay-hero.mp4" type="video/mp4"><img src="{pre}img/vacubridge-umay-photo.webp" width="1600" height="1062" alt="{e(t['models']['umay']['name'])} – {e(t['views']['photo'])}"></video></div>
</div></section>
<div class="stats"><div class="wrap">{stats}</div></div>
<section id="how" class="alt"><div class="wrap"><h2>{e(t['how_h'])}</h2><div class="steps" style="margin-top:28px">{steps}</div></div></section>
<section id="models"><div class="wrap"><h2>{e(t['models_h'])}</h2><p class="lead">{e(t['models_p'])}</p>{seltable}<div class="models">{cards}</div><div class="incl"><h3>{e(t['incl_h'])}</h3><ul>{"".join(f"<li>{e(i)}</li>" for i in t['incl'])}</ul><p>{e(t['excl'])}</p></div><p class="note">{e(t['spec_note'])}</p></div></section>
<section class="alt"><div class="wrap"><h2>{e(t['why_h'])}</h2><div class="why" style="margin-top:28px">{why}</div></div></section>
<section id="gallery"><div class="wrap"><h2>{e(t['gal_h'])}</h2><p class="lead">{e(t['gal_note'])}</p><div class="gal">{gal}</div></div></section>
<section id="faq" class="alt faq"><div class="wrap" style="max-width:860px"><h2>{e(t['faq_h'])}</h2><div style="margin-top:24px">{faq}</div></div></section>
<section id="contact" class="contact"><div class="wrap"><h2>{e(t['contact_h'])}</h2><p class="lead">{e(t['contact_p'])}</p>
<form id="qf" data-u="{EM_U}" data-d="{EM_D}" data-subject="{e(t['subject'])}" data-labels='{e(json.dumps(labels, ensure_ascii=False))}'>
<label>{e(fl['name'])}<input name="name" required autocomplete="name"></label>
<label>{e(fl['company'])}<input name="company" autocomplete="organization"></label>
<label>{e(fl['email'])}<input name="email" type="email" required autocomplete="email"></label>
<label>{e(fl['phone'])}<input name="phone" type="tel" autocomplete="tel"></label>
<label>{e(fl['laser'])}<input name="laser"></label>
<label>{e(fl['bed'])}<select name="bed" id="f-bed"><option value="3015">3015 (3000 × 1500 mm) – Mete</option><option value="4020">4020 (4000 × 2000 mm) – Umay</option><option value="6020">6020 (6000 × 2000 mm) – Kayra</option><option value="6025">6025 (6000 × 2500 mm) – Kayra II</option><option value="{e(fl['custom'])}">{e(fl['custom'])}</option><option value="{e(fl['other'])}">{e(fl['other'])}</option></select></label>
<label class="full">{e(fl['msg'])}<textarea name="message"></textarea></label>
<div class="full"><button class="btn" type="submit">{e(fl['send'])}</button>
<p class="fnote">{e(t['f_note'])} <a class="em" href="#contact" data-u="{EM_U}" data-d="{EM_D}">{EM_U} [at] {EM_D}</a></p></div>
</form></div></section>
</main>
<footer><div class="wrap"><span>© 2026 VacuBridge</span><span>{e(t['footer'])}</span><a href="{t['other']}" hreflang="{other['lang']}">{'Türkçe' if L=='en' else 'English'}</a></div></footer>
<div class="lb" role="dialog" aria-modal="true"><button type="button">{e(t['lightbox_close'])}</button><img alt=""></div>
<script>{JS}</script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "51a25a55aabf4ea1a9a32423b95c4e4f"}}'></script><!-- End Cloudflare Web Analytics -->
</body></html>'''

os.makedirs(f"{OUT}/tr", exist_ok=True)
open(f"{OUT}/index.html", "w").write(page("en"))
open(f"{OUT}/tr/index.html", "w").write(page("tr"))
import shutil, subprocess
L = "/home/claude/logo/out"
_l = open(f"{L}/VacuBridge-logo-horizontal.svg").read().replace('viewBox="0 0 744 168" width="744" height="168"', 'viewBox="26 34 692 100" width="692" height="100"')
open(f"{OUT}/logo.svg", "w").write(_l)
shutil.copy(f"{L}/VacuBridge-app-icon.svg", f"{OUT}/favicon.svg")
subprocess.run(["rsvg-convert", "-w", "180", f"{L}/VacuBridge-app-icon.svg", "-o", f"{OUT}/apple-touch-icon.png"], check=True)
open(f"{OUT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
import datetime; TODAY = datetime.date.today().isoformat()
open(f"{OUT}/sitemap.xml", "w").write(f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
<url><loc>{SITE}/</loc><lastmod>{TODAY}</lastmod><xhtml:link rel="alternate" hreflang="en" href="{SITE}/"/><xhtml:link rel="alternate" hreflang="tr" href="{SITE}/tr/"/></url>
<url><loc>{SITE}/tr/</loc><lastmod>{TODAY}</lastmod><xhtml:link rel="alternate" hreflang="en" href="{SITE}/"/><xhtml:link rel="alternate" hreflang="tr" href="{SITE}/tr/"/></url>
</urlset>
''')
INDEXNOW_KEY = "102ecbf4ca5f3cf3a719f107af0fcccc"
open(f"{OUT}/{INDEXNOW_KEY}.txt", "w").write(INDEXNOW_KEY)
print("built")
