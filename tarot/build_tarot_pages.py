import os
CHK={"us":"https://pay.hotmart.com/V108757515N?off=xzdterde","de":"https://pay.hotmart.com/V108757515N?off=2rdy0t8r"}
PIXEL=os.environ.get("TAROT_PIXEL_ID","1784268616003580")
L={
"us":dict(lang="en",price="$19.90",title="Tarot Made Simple: Learn to Read Any Card Without Memorizing 78 Meanings",
 desc="A beginner's tarot guide in PDF with a printable 78-card deck and 5 bonuses. Instant download.",
 h1="Read your first tarot spread today, without memorizing 78 cards",
 sub="Tarot Made Simple is a step-by-step PDF guide for complete beginners. Learn one method that works for every card, then practice with the printable deck.",
 cta="Get instant access for $19.90",under="Instant PDF download · One-time payment · 7-day refund policy",
 whyh="Why tarot feels hard at first",
 why=["You look up a card online and every site says something different.","78 meanings feel impossible to memorize, so you give up before your first reading.","You are not sure how to ask a question or which spread to use."],
 methh="The Map Method: 4 steps for any card",
 meth=[("1. The suit","Wands, Cups, Swords or Pentacles tell you the theme: action, feeling, thought or the material world."),("2. The number","Ace to Ten shows the moment: a beginning, a conflict, a completion."),("3. The image","Look first. Who is in the card? What are they doing? What do you feel?"),("4. Your question","Connect what you see to the question you asked, in your own words.")],
 insh="What is inside",
 ins=["Beginner's guide in PDF: how tarot works, how to prepare, how to ask good questions","All 78 cards explained one by one: keywords, symbols, upright and reversed","Your first 3-card reading in 15 minutes, with a full worked example","5 spreads, from one card to the Celtic Cross","12 beginner questions answered honestly"],
 bonh="5 bonuses included",
 bon=["Printable 78-card deck (classic Rider-Waite-Smith art, public domain)","Quick reference cheat sheet for all 78 cards","5-minute space preparation ritual","50 questions to ask the cards","Tarot journal template and a 7-day practice plan"],
 forh="Who this is for",
 forl=["Complete beginners with no deck knowledge","People who tried apps or videos and still felt lost","Anyone who wants tarot as a tool for reflection and self-knowledge"],
 notl="Tarot Made Simple is for reflection and personal insight. It does not predict the future and is not a substitute for medical, legal or financial advice.",
 gh="7-day refund policy",gt="If the guide is not what you expected, ask for a refund within 7 days of purchase through Hotmart and you will get your money back.",
 faqh="Questions",faq=[("Do I need a special gift?","No. You need a method and a little practice. The guide gives you both."),("Do I need a tarot deck?","You can use the printable deck included in the bonuses or any Rider-Waite-Smith style deck."),("How do I receive it?","Right after payment you get access to a download page and an email with the PDF files."),("Is this a physical product?","No. It is a digital PDF. You can print it if you like.")],
 foot="Payments are processed by Hotmart. This page is not part of Facebook or Meta.",legal=""),
"de":dict(lang="de",price="14,90 €",title="Tarot leicht gemacht: Karten lesen lernen, ohne 78 Bedeutungen auswendig zu lernen",
 desc="Tarot-Einsteigerguide als PDF mit druckbarem 78-Karten-Deck und 5 Boni. Sofort-Download.",
 h1="Deine erste Tarot-Legung noch heute, ohne 78 Karten auswendig zu lernen",
 sub="Tarot leicht gemacht ist ein Schritt-für-Schritt-Guide als PDF für absolute Anfänger. Du lernst eine Methode, die für jede Karte funktioniert, und übst mit dem druckbaren Deck.",
 cta="Jetzt sofort starten für 14,90 €",under="Sofort-Download als PDF · Einmalzahlung · 14 Tage Widerrufsrecht laut Gesetz, siehe unten",
 whyh="Warum Tarot am Anfang schwer wirkt",
 why=["Du suchst eine Karte im Internet und jede Seite sagt etwas anderes.","78 Bedeutungen auswendig zu lernen scheint unmöglich, also gibst du auf.","Du weißt nicht, wie du eine gute Frage stellst oder welche Legung passt."],
 methh="Die Landkarten-Methode: 4 Schritte für jede Karte",
 meth=[("1. Die Farbe","Stäbe, Kelche, Schwerter oder Münzen zeigen das Thema: Handeln, Fühlen, Denken oder die materielle Welt."),("2. Die Zahl","Vom Ass bis zur Zehn zeigt sie den Moment: Anfang, Konflikt, Abschluss."),("3. Das Bild","Schau zuerst hin. Wer ist auf der Karte? Was tut die Person? Was fühlst du?"),("4. Deine Frage","Verbinde, was du siehst, mit deiner Frage, in deinen eigenen Worten.")],
 insh="Das ist drin",
 ins=["Einsteigerguide als PDF: wie Tarot funktioniert, Vorbereitung, gute Fragen","Alle 78 Karten einzeln erklärt: Schlüsselwörter, Symbole, aufrecht und umgekehrt","Deine erste Drei-Karten-Legung in 15 Minuten, mit vollständigem Beispiel","5 Legungen, von einer Karte bis zum Keltischen Kreuz","12 Anfängerfragen ehrlich beantwortet"],
 bonh="5 Boni inklusive",
 bon=["Druckbares 78-Karten-Deck (klassische Rider-Waite-Smith-Kunst, gemeinfrei)","Kurzreferenz für alle 78 Karten","5-Minuten-Ritual zur Vorbereitung","50 Fragen an die Karten","Tarot-Tagebuch-Vorlage und 7-Tage-Übungsplan"],
 forh="Für wen das ist",
 forl=["Absolute Anfänger ohne Vorwissen","Alle, die mit Apps oder Videos nicht weitergekommen sind","Alle, die Tarot als Werkzeug für Reflexion und Selbsterkenntnis nutzen wollen"],
 notl="Tarot leicht gemacht dient der Reflexion und Selbsterkenntnis. Es sagt die Zukunft nicht voraus und ersetzt keine medizinische, rechtliche oder finanzielle Beratung.",
 gh="Widerruf und Rückerstattung",gt="Du kannst die Rückerstattung innerhalb der gesetzlichen Frist über Hotmart beantragen. Die genauen Bedingungen für digitale Inhalte siehst du an der Kasse.",
 faqh="Fragen",faq=[("Brauche ich eine besondere Gabe?","Nein. Du brauchst eine Methode und etwas Übung. Der Guide gibt dir beides."),("Brauche ich ein Tarot-Deck?","Du kannst das druckbare Deck aus den Boni oder ein beliebiges Deck im Rider-Waite-Smith-Stil nutzen."),("Wie erhalte ich es?","Direkt nach der Zahlung bekommst du Zugang zu einer Download-Seite und eine E-Mail mit den PDF-Dateien."),("Ist das ein physisches Produkt?","Nein, es ist ein digitales PDF. Du kannst es ausdrucken.")],
 foot="Die Zahlung wird über Hotmart abgewickelt. Diese Seite gehört nicht zu Facebook oder Meta.",
 legal="<p><b>Impressum:</b> [INSERIR: Name, Anschrift, E-Mail des Anbieters, USt-IdNr. falls vorhanden] · <a href='#'>Datenschutz</a> · <a href='#'>AGB</a></p>")}
CSS="""*{box-sizing:border-box;margin:0;padding:0}body{font-family:Georgia,serif;background:#1b0f33;color:#efe8fb;line-height:1.65}.w{max-width:760px;margin:0 auto;padding:0 20px}section{padding:56px 0}h1,h2{color:#e6c46a;line-height:1.2;text-align:center}h1{font-size:clamp(28px,6vw,46px)}h2{font-size:clamp(23px,4vw,32px);margin-bottom:22px}.sub{text-align:center;margin:18px auto 26px;font-size:18px}.cards{display:flex;gap:10px;justify-content:center;margin:30px 0}.cards img{width:30%;max-width:170px;border-radius:8px}.btn{display:block;max-width:440px;margin:26px auto 8px;padding:18px 22px;border-radius:12px;background:#e6c46a;color:#1b0f33;font-weight:700;text-align:center;text-decoration:none;font-size:18px}.under{text-align:center;font-size:13.5px;opacity:.75}ul{list-style:none}li{padding:8px 0 8px 28px;position:relative}li:before{content:"✦";position:absolute;left:0;color:#e6c46a}.step{background:#2a1a4d;border-radius:12px;padding:16px 18px;margin-bottom:12px}.step b{color:#e6c46a}.alt{background:#241545}.note{font-size:14px;opacity:.8;text-align:center;margin-top:20px}details{background:#2a1a4d;border-radius:10px;padding:14px 18px;margin-bottom:10px}summary{cursor:pointer;font-weight:700}footer{padding:30px 20px;text-align:center;font-size:12.5px;opacity:.7}a{color:#e6c46a}"""
def page(k):
    d=L[k];u=CHK[k]
    li=lambda xs:"<ul>"+"".join(f"<li>{x}</li>" for x in xs)+"</ul>"
    steps="".join(f"<div class='step'><b>{a}</b><br>{b}</div>" for a,b in d["meth"])
    faq="".join(f"<details><summary>{q}</summary><p style='margin-top:8px'>{a}</p></details>" for q,a in d["faq"])
    px=f"<script>!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','{PIXEL}');fbq('track','PageView');document.addEventListener('click',function(e){{if(e.target.closest('.btn'))fbq('track','InitiateCheckout')}});</script>"
    cards="".join(f"<img src='../assets/{c}.jpg' alt=''>" for c in (["M17","M18","M19"]))
    return f"""<!doctype html><html lang="{d['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{d['title']}</title><meta name="description" content="{d['desc']}">{px}<style>{CSS}</style></head><body>
<section><div class="w"><h1>{d['h1']}</h1><p class="sub">{d['sub']}</p><div class="cards">{cards}</div><a class="btn" href="{u}">{d['cta']}</a><p class="under">{d['under']}</p></div></section>
<section class="alt"><div class="w"><h2>{d['whyh']}</h2>{li(d['why'])}</div></section>
<section><div class="w"><h2>{d['methh']}</h2>{steps}</div></section>
<section class="alt"><div class="w"><h2>{d['insh']}</h2>{li(d['ins'])}</div></section>
<section><div class="w"><h2>{d['bonh']}</h2>{li(d['bon'])}<a class="btn" href="{u}">{d['cta']}</a></div></section>
<section class="alt"><div class="w"><h2>{d['forh']}</h2>{li(d['forl'])}<p class="note">{d['notl']}</p></div></section>
<section><div class="w"><h2>{d['gh']}</h2><p style="text-align:center">{d['gt']}</p></div></section>
<section class="alt"><div class="w"><h2>{d['faqh']}</h2>{faq}<a class="btn" href="{u}">{d['cta']}</a></div></section>
<footer>{d['foot']}{d['legal']}</footer><script>(function(){{var q=location.search.replace(/^\?/,'');if(!q)return;var p=new URLSearchParams(q);var sck=[p.get('utm_source'),p.get('utm_campaign'),p.get('utm_content')].filter(Boolean).join('|');document.querySelectorAll('a[href*="pay.hotmart.com"]').forEach(function(a){{a.href+=(a.href.indexOf('?')>-1?'&':'?')+q+(sck?'&sck='+encodeURIComponent(sck):'')}})}})();</script></body></html>"""
here=os.path.dirname(os.path.abspath(__file__))
for k in L:
    os.makedirs(f"{here}/{k}",exist_ok=True); open(f"{here}/{k}/index.html","w").write(page(k))
print("ok")
