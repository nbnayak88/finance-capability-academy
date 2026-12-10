"""Builds the Finance Capability Academy root landing page (index.html) as a single no-scroll screen,
matching the HR and CX hubs. Styling and shlokas are read from learning-township scripts/build_hr_landing.py
(HR_REPO env, default /home/claude/learning-township). Run from repo root: python3 scripts/fi/build_fi_landing.py
Streams without a published hub show as "Coming soon" tiles."""
import ast, glob, html, json, os, re

ROOT = "."
HR_REPO = os.environ.get("HR_REPO", "/home/claude/learning-township")
LOGO = re.search(r'<img src="(data:[^"]+)"', open(sorted(glob.glob("FI*-*/sectoral-case-studies/index.html"))[0]).read()).group(1)
HR = {n.targets[0].id: n.value for n in ast.parse(open(os.path.join(HR_REPO, "scripts/build_hr_landing.py"), encoding="utf-8").read()).body
      if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)}
CSS, WEBINAR = (ast.literal_eval(HR[k]) for k in ("CSS", "WEBINAR"))
CSS += "main .soon{opacity:.55;cursor:default;pointer-events:none}main .soon small::after{content:' · Coming soon'}"
# stream code (folder only, never shown), plain-language title, what it means, SAP product
S = [
("FI01","Financial Close","Close the books on time","S/4HANA Finance & Advanced Financial Closing"),
("FI02","Paying Suppliers","Pay right, on time","Accounts Payable & Ariba Invoicing"),
("FI03","Getting Paid","Collect cash faster","Receivables, Collections & Credit"),
("FI04","Tax","Stay compliant everywhere","Document & Reporting Compliance"),
("FI05","Treasury","Know your cash","Treasury & Cash Management"),
("FI06","Planning","Plan with confidence","Analytics Cloud for Planning"),
("FI07","Costs & Profit","See what really pays","Controlling & Margin Analysis"),
("FI08","Assets","Track every asset","Asset Accounting"),
("FI09","Risk & Controls","Prevent costly surprises","Process Control & Risk Management"),
("FI10","Finance Insights","Decide with data","Analytics Cloud"),
("FI11","AI for Finance","Put Joule to work","Joule & SAP Build"),
("FI12","Connected Finance","Make finance data flow","Integration Suite"),
]
# free Unsplash photos chosen for finance (not shared with HR or CX): id, alt text
PHOTOS = [
("photo-1765020553552-6286dde23660","A woman leading a discussion across the table with two colleagues"),
("photo-1565374392032-8007fb37c26e","Indian rupee banknotes, the money that payroll and payments move"),
("photo-1750922785381-fe3eb2f3277c","A tall bank building with palm trees"),
]
PHOTO_CREDIT = "Wafiq Raza, rupixen, Zoshua Colah"
# Finance-domain verses (the HR landing keeps its own set): Sanskrit, source, plain English
SHLOKAS = [
("कोशपूर्वाः सर्वारम्भाः।","Arthashastra 2.8.1","Every undertaking begins with the treasury."),
("सुखस्य मूलं धर्मः। धर्मस्य मूलम् अर्थः।","Chanakya Sutra 1–2","The root of happiness is right conduct; the root of right conduct is wealth."),
("अर्थस्य मूलं राज्यम्।","Chanakya Sutra 3","The root of wealth is good governance."),
("सत्यं वद। धर्मं चर।","Taittiriya Upanishad 1.11.1","Speak the truth. Act rightly."),
("भूत्यै न प्रमदितव्यम्।","Taittiriya Upanishad 1.11.1","Never be careless about prosperity."),
("नास्ति सत्यात् परो धर्मः।","Mahabharata","There is no duty higher than truth."),
("क्षणशः कणशश्चैव विद्यामर्थं च साधयेत्।","Subhashita","Gain knowledge moment by moment, and wealth grain by grain."),
("अल्पानामपि वस्तूनां संहतिः कार्यसाधिका।","Hitopadesha","Even small things, brought together, get the work done."),
("दानं भोगो नाशस्तिस्रो गतयो भवन्ति वित्तस्य।","Bhartrihari, Nitishataka","Wealth has three paths: it is given, it is used, or it is lost."),
("षड् दोषाः पुरुषेणेह हातव्या भूतिमिच्छता। निद्रा तन्द्रा भयं क्रोध आलस्यं दीर्घसूत्रता॥","Vidura Niti","Whoever seeks prosperity must give up six faults: oversleeping, drowsiness, fear, anger, idleness and delay."),
("उद्योगिनं पुरुषसिंहमुपैति लक्ष्मीः।","Hitopadesha","Prosperity comes to the one who strives like a lion."),
("धनधान्यप्रयोगेषु विद्यायाः संग्रहेषु च। आहारे व्यवहारे च त्यक्तलज्जः सुखी भवेत्॥","Chanakya Niti 7.2","Be open, never shy, in dealings with money and grain, in learning, at meals and in business; then you will be at ease."),
]
e = html.escape
tiles = []
for code, title, benefit, product in S:
    found = glob.glob(f"{ROOT}/{code}-*/sectoral-case-studies/index.html")
    if found:
        folder = os.path.basename(os.path.dirname(os.path.dirname(found[0])))
        tiles.append(f'<a href="{e(folder)}/sectoral-case-studies/"><b>{e(title)}</b><span>{e(benefit)}</span><small>{e(product)}</small></a>')
    else:
        tiles.append(f'<a class="soon" aria-disabled="true"><b>{e(title)}</b><span>{e(benefit)}</span><small>{e(product)}</small></a>')
img = "".join(f'<img src="https://images.unsplash.com/{i}?auto=format&amp;fit=crop&amp;crop=faces&amp;w=800&amp;q=75" alt="{e(alt)}">' for i, alt in PHOTOS)
JS = "(()=>{const s=" + json.dumps(SHLOKAS, ensure_ascii=False) + ";const x=s[Math.floor((Date.now()+19800000)/864e5)%s.length];document.getElementById('sk').textContent=x[0];document.getElementById('en').textContent=x[2]+' ('+x[1]+')'})();"
first = SHLOKAS[0]
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Finance Capability Academy · Skilled In India. Skilled For The World. | SuccessLabs Academy</title><meta name="description" content="Run Finance People Trust: practise finance transformation with SAP across 12 challenges and 11 industry sectors."><meta property="og:title" content="Run Finance People Trust."><meta property="og:description" content="Bringing Nalanda To The Heart Of Your Enterprise."><meta property="og:image" content="https://images.unsplash.com/{PHOTOS[0][0]}?auto=format&amp;fit=crop&amp;w=1200&amp;h=630&amp;q=75"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preconnect" href="https://images.unsplash.com"><link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;700&family=Noto+Sans+Devanagari:wght@600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body><div class="screen"><header class="hero"><div class="brand"><img src="{LOGO}" alt="SuccessLabs Academy logo"><span>SuccessLabs Academy<br>Finance Capability Academy · Finance Wednesday</span></div><p class="motto">Skilled In India. Skilled For The World.</p><h1>Run Finance <em>People Trust.</em></h1><p class="lead"><strong>Bringing Nalanda To The Heart Of Your Enterprise.</strong> <span>Pick a challenge and practise solving it with SAP.</span></p><div class="act"><a class="cta" href="{e(WEBINAR)}" target="_blank" rel="noopener">Join the Global Talent Pool →</a><span class="proof">12 challenges · 11 industry sectors</span></div><div class="photos">{img}</div></header><main aria-label="Choose a challenge">{"".join(tiles)}</main><footer><p class="shloka" aria-label="Shloka of the day"><b id="sk" lang="sa">{first[0]}</b><span id="en">{first[2]} ({first[1]})</span></p><p class="credit">Photos: {PHOTO_CREDIT} / <a href="https://unsplash.com/" target="_blank" rel="noopener">Unsplash</a><br>All enterprises are fictional. © SuccessLabs Academy</p></footer></div><script>{JS}</script></body></html>"""
open("index.html", "w", encoding="utf-8").write(page)
print(len(page), "tiles", len(tiles))
