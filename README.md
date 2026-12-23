# 🇮🇳 Sarkari Nilami Radar

Police, bijli vibhag, roadways aur BSNL apna purana maal MSTC ki website par nilam karte hain. Wahan list 20 alag offices me bikhri padi hai. Yeh repo use ek page me jod deta hai.

**Live page (Render):** https://sarkari-nilami-radar.onrender.com/
Mirror (GitHub Pages): https://ryder777777.github.io/sarkari-nilami-radar/
**WhatsApp channel:** https://whatsapp.com/channel/0029VbExoGW7IUYcKrLgWa0l

## Kya banaya

- **2,545 nilamiyan** abhi khuli ya aane wali hain (23 Dec 2026 ko MSTC se li gayi list; roz badalti hai), jinme **111 Delhi/Uttarakhand** ki sheher/vibhag naam se mili hain.
- State (20 MSTC offices), vibhag (Police, Bijli, Roadways, BSNL/Telecom, Railway, Customs, Defence, Annya) aur sheher se khoj sakte hain, aur har card se seedha apne WhatsApp par enquiry bhej sakte hain.
- Delhi/UK ki saari + agle 48 ghanton me band hone wali priority nilamiyon par **maal ke kuch lot, kul lot gintee aur inspection aakhiri tareekh** bhi dikhti hai (roz update.py MSTC lot-detail se laata hai).
- Chhoti suvidhaein: “Sirf abhi khuli hain / Sirf Delhi-UK / 48 ghante me band” quick-filter, list ka kram (tareekh/sheher/vibhag), card par saaf badge (Aaj band / Kal band / Tareekh nikal gayi), “Sab saaf karo” button, upar wale hisaab par click karke wahi list, aur naye dealer ke liye “Kaise boli lagayein” ke 4 step + aam sawal-jawab (EMD, catalogue, inspection kya hai).
- Roz ki WhatsApp post apne aap ban jaati hai: `aaj-ki-post.txt`

MSTC ki [copyright policy](https://www.mstcindia.co.in/content/Policy.aspx?h=copy) iski free ijazat deti hai, bas source likhna hota hai. Woh page par likha hai — source: MSTC Limited.

## Files

| File | Kaam |
|---|---|
| `index.html` | Jo page browser me khulta hai (saari nilamiyan isi me hain) |
| `template.html` | Page ka design — `update.py` ise bhar ke `index.html` banata hai |
| `update.py` | MSTC ke 20 offices se taaza list la ke `index.html`, `data.json` aur `aaj-ki-post.txt` banata hai |
| `aaj-ki-post.txt` | Aaj ki WhatsApp post (copy-paste ready) |
| `data.json` | Saari nilamiyan machine-readable format me |
| `.github/workflows/update.yml` | Roz subah 8 baje (IST) apne aap update chalane wala setup |

## Roz apne aap update kaise hota hai

GitHub Action (`.github/workflows/update.yml`) har roz `update.py` chalata hai aur badli hui files repo me commit kar deta hai — laptop ki zaroorat nahi, sirf phone se bhi sab chalega. Commit hote hi **Render** (main site) aur **GitHub Pages** (mirror) dono apne aap naya deploy kar dete hain. Chaahto to GitHub par repo ke **Actions** tab se "Run workflow" dabakar kabhi bhi manually bhi update kar sakte ho.

Deploy setup:
- Render: Static Site `sarkari-nilami-radar` — https://sarkari-nilami-radar.onrender.com (repo `main` branch, publish path `.`, build command khali, auto-deploy ON)
- Render dashboard: https://dashboard.render.com/static/srv-dclst1u1egvs73d60bvg

Manually chalane ke liye (kabhi laptop ho to):

```bash
python3 update.py
```

Sirf Python ki standard library chahiye, kuch install nahi karna padta.

## Sahi tareeke se paisa kaise banega

Page free hai — ye bheed laane ke liye hai. Paisa page se nahi, **alert aur madad (service)** se aayega. Seedha plan:

### Pehle ye ek kaam karna hai (2 minute, phone se)
1. ✅ Channel ban gaya: https://whatsapp.com/channel/0029VbExoGW7IUYcKrLgWa0l
2. ✅ Chat-only earning: owner ka WhatsApp number sirf chat ke liye joda hai (calling nahi) — har card ki enquiry aur teeno service package seedha usi number par ready message ke saath jaate hain. Channel free list ke liye hai.

### Roz ka kaam (30 minute)
- Subah `aaj-ki-post.txt` ko channel + scrap/kabaadi WhatsApp groups + status par daalo.
- Jo log poochhein, unko free me catalogue nikalne me madad karo — pehle bharosa, paisa baad me.

### Kamai ke 2 raste
1. **Paid alert — ₹300/mahina:** apne sheher ki roz subah personal list + band hone se pehle reminder + catalogue madad. Hisaab: 10 paid = ₹3,000, 100 paid = ₹30,000/mahina. Ye target hai, guarantee nahi — pehle 1-2 mahine ₹0 bhi ho sakta hai.
2. **Service package (page par live):** Catalogue Help ₹499, Registration Help ₹999, Full Bid Help ₹1,999. **Bharose ka nियम:** pehle number bhejkar confirm (help mumkin hai ya nahi), payment uske baad UPI se; technical problem se madad na mile to service fee refund. Ye paid alert se pehle aata hai.

### Model 1 ki shuruaat: "Sab Sarkari Nilami, Ek Page" (23 Dec 2026 se)
America me GovAuctions/BidProwl jaisi sites 60 platforms ki nilamiyan ek search me jodti hain. India me usi model ka pehla step live hai: MSTC ke andar **Customs aur Defence** ki nilamiyan ab alag category, alag filter button ("Customs/Defence only") aur roz ki post me alag section ke saath dikhti hain (pehle ye Police/Annya me ghuli hui thin). Sach ye hai: Customs/Defence/PSU zyadatar MSTC ke through hi bechte hain, isliye ye coverage asal hai — lekin "har portal alag se" wala hissa abhi baaki hai. CPPP (central tender portal) aur IREPS (railway) ka search captcha/session se band nikla, isliye unka adapter tabhi judenga jab bina-captcha wala rasta confirm hoga; tab tak koi jhootha "saare sources live" wala dawa nahi chalega. Khatarnak paso me agla target: CPPP adapter, phir bank property (Model 2).

### Log khud kaise aayenge (bina peeche bhage) — 3 niyam
1. **Logo ka fayda:** poori list free, bina login, roz taaza — isliye dealer khud dusron ko bhejte hain.
2. **Logo ki madad:** catalogue/registration packages, pehle confirm phir UPI payment, technical problem par refund — bharosa hi sabse bada advertisement hai.
3. **Logo ki problem solve:** page par step guides + FAQ (catalogue kahan milega, EMD kitna hai, jeetne ke baad kya hota hai). Log Google par yahi sawal dhundhte hain — jawab page par milta hai to log khud aate hain. WhatsApp channel ke description me keywords (MSTC, sarkari nilami, scrap auction, Delhi) rakho, channel search me bhi milega. Roz ki post me forward line hai taaki ek dealer dusre dealer ko bheje.
Sach: Google aur mukh-se-mukh (forward) dheere badhta hai, guarantee nahi — par ek baar aadat ban gayi to log khud aate rahenge aur peeche bhagna nahi padega.

### Saboot aur sach
- **Saboot:** Romania me ek akela aadmi sarkari tender ka data saaf karke [lagbhag €5,000 mahina](https://indie.md/journeys/mihai-datadriven/) kamata hai. Par woh engineer hai, pehla customer 2 mahine baad mila, aur yahan tak pahunchne me lagbhag 3 saal lage.
- **Rate:** India me tender alert [₹300 mahina](https://tracktender.com/) me bikta hai.
- **Sach:** [BidSahi](https://bidsahi.com/) yahi data pehle se dikhata hai, isliye aapka farak Hindi, apna ilaka (Delhi/UK) aur WhatsApp par personal madad hoga — yahi bechna hai, data nahi.
- **Na karein:** “lot pakka milega” jaisa jhootha vaada, ya bina kaam advance lena. Bharosa gaya to sab gaya.

## Abhi kya kami hai

- ~~Page khud update nahi hota~~ — ab GitHub Action se roz apne aap update hota hai (upar dekho).
- Maal ki poori list MSTC par captcha ke peeche hai, isliye page par nahi hai. Page par sirf auction number, vibhag, sheher aur tareekhein hain; detail MSTC par dekhni hogi.
- Purani gaadiyon wali nilami (RVSF) sirf registered scrapping centre ke liye hai, aam logon ke liye nahi. Page par in par badge laga hai.

## Doosra "kachra" jo dekha gaya

- **Museum ki free photos:** [4 lakh se zyada](https://www.metmuseum.org/policies/image-resources), par design bechne wale kai log [$1 roz tak hi](https://cutfileclassroom.com/best-places-to-sell-svg-files-2024/) kamate hain.
- **Purane band domain:** ek jaanch me 9 me se [5 spam wale nikle](https://sohanbhat23.substack.com/p/the-domain-resale-market-has-a-due).

## Agla kadam

1. **Setup (ho gaya ✅):** Page Render par live + GitHub Pages mirror + roz wala GitHub Action + free/paid ki saaf jaankari page par + har enquiry button seedha tumhare WhatsApp number par.
2. **WhatsApp channel (ho gaya ✅):** https://whatsapp.com/channel/0029VbExoGW7IUYcKrLgWa0l — page par “Channel join karo” button laga hai aur roz ki post me bhi link aata hai. Ab roz subah `aaj-ki-post.txt` channel + dealer groups me daalo. (Main link har jagah https://sarkari-nilami-radar.onrender.com hi use karo.)
3. **Test:** Pehle 100 log free me jodiye. Jab log roz dekhne lagein, tab ₹300 paid alert maangiye. 30 din me 100 log bhi na judein, to niche badlo (sirf Delhi, sirf police vehicles aadi).

## Source

MSTC Limited — https://www.mstcindia.co.in (Forthcoming e-Auctions, 20 offices)
Copyright policy: https://www.mstcindia.co.in/content/Policy.aspx?h=copy
