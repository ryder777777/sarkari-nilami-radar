# 🇮🇳 Sarkari Nilami Radar

Police, bijli vibhag, roadways aur BSNL apna purana maal MSTC ki website par nilam karte hain. Wahan list 20 alag offices me bikhri padi hai. Yeh repo use ek Hindi page me jod deta hai.

**Live page (Render):** https://sarkari-nilami-radar.onrender.com/
Mirror (GitHub Pages): https://ryder777777.github.io/sarkari-nilami-radar/

## Kya banaya

- **2,545 nilamiyan** abhi khuli ya aane wali hain (23 Dec 2026 ko MSTC se li gayi list; roz badalti hai), jinme **111 Delhi/Uttarakhand** ki sheher/vibhag naam se mili hain.
- State (20 MSTC offices), vibhag (Police, Bijli, Roadways, BSNL/Telecom, Railway, Annya) aur sheher se khoj sakte hain, aur har nilami WhatsApp par bhej sakte hain.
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

## Isse paisa kaise banega

- **Saboot:** Romania me ek akela aadmi sarkari tender ka data saaf karke [lagbhag €5,000 mahina](https://indie.md/journeys/mihai-datadriven/) kamata hai. Par woh engineer hai, pehla customer 2 mahine baad mila, aur yahan tak pahunchne me lagbhag 3 saal lage.
- **Rate:** India me tender alert [₹300 mahina](https://tracktender.com/) me bikta hai.
- **Hisaab:** 100 customer × ₹300 = ₹30,000 mahina, yaani ₹1,000 roz.
- **Sach:** pehle 1-2 mahine zero ho sakta hai. [BidSahi](https://bidsahi.com/) yahi data pehle se dikhata hai, isliye aapka farak Hindi, apna ilaka aur WhatsApp hoga.

## Abhi kya kami hai

- ~~Page khud update nahi hota~~ — ab GitHub Action se roz apne aap update hota hai (upar dekho).
- Maal ki poori list MSTC par captcha ke peeche hai, isliye page par nahi hai. Page par sirf auction number, vibhag, sheher aur tareekhein hain; detail MSTC par dekhni hogi.
- Purani gaadiyon wali nilami (RVSF) sirf registered scrapping centre ke liye hai, aam logon ke liye nahi. Page par in par badge laga hai.

## Doosra "kachra" jo dekha gaya

- **Museum ki free photos:** [4 lakh se zyada](https://www.metmuseum.org/policies/image-resources), par design bechne wale kai log [$1 roz tak hi](https://cutfileclassroom.com/best-places-to-sell-svg-files-2024/) kamate hain.
- **Purane band domain:** ek jaanch me 9 me se [5 spam wale nikle](https://sohanbhat23.substack.com/p/the-domain-resale-market-has-a-due).

## Agla kadam

1. **Main (setup):** Page free me online daalne aur roz apne aap update hone ka setup — **ho gaya** ✅ (Render par live + GitHub Pages mirror + roz wala GitHub Action).
2. **Aap:** Ek free WhatsApp channel banayenge, phir channel ka link kabaadi aur scrap dealer groups me daalenge. (Main link Render wala https://sarkari-nilami-radar.onrender.com hi har jagah use karo.)
3. **Test:** Pehle 100 log free me jodiye. Jab log roz dekhne lagein, tab ₹300 maangiye. 100 log bhi na judein, to idea badal denge.

## Source

MSTC Limited — https://www.mstcindia.co.in (Forthcoming e-Auctions, 20 offices)
Copyright policy: https://www.mstcindia.co.in/content/Policy.aspx?h=copy
