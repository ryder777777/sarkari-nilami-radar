#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sarkari Nilami Radar — update.py
================================
MSTC Limited ki 20 offices ki "Forthcoming e-Auctions" list uthata hai,
ek Hindi index.html page banata hai, aur aaj-ki-post.txt me roz ki
WhatsApp post taiyar karta hai.

Source: MSTC Limited — https://www.mstcindia.co.in
MSTC ki copyright policy is data ko source likhkar free istemal karne
ki ijazat deti hai: https://www.mstcindia.co.in/content/Policy.aspx?h=copy

Kaise chalaye:
    python3 update.py

Sirf Python standard library chahiye (requests install karne ki zaroorat nahi).
Output files (is script ke folder me):
    index.html       — jo page browser me khulta hai
    aaj-ki-post.txt  — aaj ki WhatsApp post
    data.json        — saari nilamiyan machine-readable format me
"""

import json
import re
import time
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
IST = timezone(timedelta(hours=5, minutes=30))

PAGE_URL = "https://sarkari-nilami-radar.onrender.com/"
CHANNEL_URL = "https://whatsapp.com/channel/0029VbExoGW7IUYcKrLgWa0l"
WHATSAPP_LINK = "https://wa.me/918595658758"
MSTC_PAGE = "https://www.mstcindia.co.in/content/Forthcoming_e_Auctions_for_All_regions.aspx"
API = "https://www.mstcindia.co.in/mstcwebservice/Service.svc/getScrollMsg/{}"

# MSTC ke 20 offices (wahi list jo MSTC ki website istemal karti hai)
OFFICES = ["HO", "BBR", "BPL", "BLR", "CDG", "ERO", "GHY", "HYD", "JPR",
           "LKO", "NRO", "RNC", "RPR", "SRO", "TVC", "VAD", "BZA", "VZG",
           "WRO", "PTN"]

# Office code -> (State/Region ka naam khoj ke liye)
OFFICE_STATE = {
    "HO": "Head Office (Kolkata)",
    "BBR": "Odisha",
    "BPL": "Madhya Pradesh",
    "BLR": "Karnataka",
    "CDG": "Chandigarh / Punjab / Haryana / HP / J&K",
    "ERO": "Eastern Region (Kolkata, West Bengal)",
    "GHY": "North East (Assam aadi)",
    "HYD": "Telangana",
    "JPR": "Rajasthan",
    "LKO": "Uttar Pradesh",
    "NRO": "Delhi / Uttarakhand / Northern Region",
    "RNC": "Jharkhand",
    "RPR": "Chhattisgarh",
    "SRO": "Southern Region (Chennai, Tamil Nadu)",
    "TVC": "Kerala",
    "VAD": "Gujarat",
    "BZA": "Vijayawada / Andhra Pradesh",
    "VZG": "Andhra Pradesh",
    "WRO": "Western Region (Mumbai, Maharashtra)",
    "PTN": "Bihar",
}

UK_CITIES = [
    "DEHRADUN", "HARIDWAR", "ROORKEE", "HALDWANI", "NAINITAL", "PANTNAGAR",
    "RISHIKESH", "PAURI", "TEHRI", "UTTARKASHI", "CHAMOLI", "ALMORA",
    "PITHORAGARH", "SRINAGAR (UTTARAKHAND)", "KASHIPUR", "RUDRAPUR",
    "MUNI KI RETI", "GAIRSAIN", "BAGESHWAR", "CHAMPAWAT", "UTTARAKHAND",
]


def classify(principal, full_text):
    """Vibhag/company ke naam se category banao (khoj filter ke liye)."""
    t = (principal + " " + full_text).upper()
    if any(k in t for k in ["BSNL", "MTNL", "BHARAT SANCHAR", "MAHANAGAR TELEPHONE",
                            "TELECOM", "SANCHAR NIGAM"]):
        return "BSNL / Telecom"
    if any(k in t for k in ["ROADWAYS", "TRANSPORT", "DTC", "UPSRTC", "HRTC",
                            "RSRTC", "GSRTC", "KSRTC", "BMTC", "BEST",
                            "STATE TRANSPORT", "BUS DEPOT"]):
        return "Roadways / Transport"
    if "CUSTOMS" in t:
        return "Customs"
    if any(k in t for k in ["DEFENCE", "DRDO", "ORDNANCE", "MILITARY", "ARMY",
                            "NAVY", "AIR FORCE", "DEFENSE"]):
        return "Defence"
    if any(k in t for k in ["POLICE", "EXCISE", "NARCOTICS", "NCB",
                            "CRPF", "BSF", "ITBP", "COURT",
                            "JAIL", "HOME GUARD"]):
        return "Police / Suraksha"
    if any(k in t for k in ["POWER", "ELECTRIC", "VIDYUT", "NTPC", "NHPC", "GRID",
                            "DISCOM", "BIJLI", "UHBVN", "DHBVN", "BESCOM", "KSEB",
                            "MSEB", "TANGEDCO", "ENERGY", "THERMAL", "POWERGRID"]):
        return "Bijli / Energy"
    if "RAIL" in t or "IRCTC" in t:
        return "Railway"
    return "Annya Vibhag / Company"


def is_delhi_uk(item):
    hay = (item["n"] + " " + item["p"] + " " + item["city"]).upper()
    if "DELHI" in hay or "UTTARAKHAND" in hay:
        return True
    return any(c in hay for c in UK_CITIES)


def parse_dt(s):
    """'04-01-2027::15:00:00' -> datetime (IST)"""
    try:
        return datetime.strptime(s, "%d-%m-%Y::%H:%M:%S").replace(tzinfo=IST)
    except Exception:
        return None


def disp_dt(s):
    dt = parse_dt(s)
    if not dt:
        return s or "-"
    return dt.strftime("%d-%m-%Y %H:%M")


PRIORITY_CATS = {"Police / Suraksha", "BSNL / Telecom", "Roadways / Transport", "Bijli / Energy", "Customs", "Defence"}
LOT_URL = "https://www.mstcindia.co.in/TenderEntry/Lot_Item_Details_AucID.aspx?ARID={}"


def fetch_lot(item):
    """Ek auction ka lot-detail page lao: maal ke kuch lot, kul lot gintee, inspection tareekh."""
    try:
        req = urllib.request.Request(LOT_URL.format(item["id"]),
                                     headers={"User-Agent": "Mozilla/5.0", "Accept": "text/html"})
        with urllib.request.urlopen(req, timeout=20) as r:
            h = r.read().decode("utf-8", "ignore")
    except Exception:
        return {}
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", h, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\s+", " ", t)
    lots = []
    for m in re.finditer(r"Lot Name:\s*(.{15,260})", t):
        s = re.split(r"\s+(?:AS PER\b|Note\s*:|Lot Desc\b|Quantity\b|GST\b)", m.group(1))[0].strip()
        s = re.sub(r"\s+", " ", s)
        words = s.split()
        for i in range(1, len(words) // 2 + 1):  # naam do baar aaya ho to ek baar rakho
            if words[:i] == words[i:2 * i]:
                s = " ".join(words[:i] + words[2 * i:])
                break
        s = s.strip()[:115].strip()
        if s and s not in lots:
            lots.append(s)
        if len(lots) >= 3:
            break
    insp = re.search(r"Inspection Closing Date\s*(\d{2}-\d{2}-\d{4})", t)
    out = {}
    if lots:
        out["lots"] = lots
        out["lot_count"] = t.count("Lot No:")
    if insp:
        out["insp"] = insp.group(1)
    return out


def enrich_lots(auctions, now):
    """Delhi/UK ki saari + agle 48 ghanton me band hone wali priority-vibhag ki nilamiyon ka maal jodo."""
    selected = []
    for a in auctions:
        c = a["_close_dt"]
        soon = c is not None and now <= c <= now + timedelta(hours=48)
        if a["_delhi_uk"] or (soon and a["cat"] in PRIORITY_CATS):
            selected.append(a)
    selected = selected[:350]
    if not selected:
        return
    print(f"  maal detail la raha hoon: {len(selected)} nilamiyan...")
    with ThreadPoolExecutor(max_workers=10) as ex:
        results = list(ex.map(fetch_lot, selected))
    ok = 0
    for a, r in zip(selected, results):
        if r:
            a.update(r)
            ok += 1
    print(f"  maal detail mila: {ok}/{len(selected)} nilamiyon par")


def fetch_office(code, retries=2):
    url = API.format(code)
    last_err = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "Mozilla/5.0 (SarkariNilamiRadar update.py)",
                         "Accept": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=30) as r:
                data = json.loads(r.read().decode("utf-8", "ignore"))
            if data:
                return data[0]
            return None
        except Exception as e:
            last_err = e
            time.sleep(2 * (attempt + 1))
    print(f"  ! {code}: fetch fail ({last_err})")
    return None


def parse_auction(a, office_code, office_name):
    text = (a.get("text") or "").replace("\\/", "/")
    parts = [p.strip() for p in text.split("/") if p.strip() != ""]
    # Format aam taur par: MSTC / REGION / PRINCIPAL / LOT REF / SHEHER / SAAL / NUMBER
    principal = parts[2] if len(parts) > 2 else "?"
    city = parts[4] if len(parts) > 4 else ""
    state = OFFICE_STATE.get(office_code, office_code)
    item = {
        "id": str(a.get("id", "")),
        "n": text,
        "p": principal,
        "city": city,
        "office_code": office_code,
        "office_name": office_name,
        "office_label": f"{state} [{office_code}]",
        "state": state,
        "opening": a.get("opening", ""),
        "closing": a.get("Closing", ""),
        "open_disp": disp_dt(a.get("opening", "")),
        "close_disp": disp_dt(a.get("Closing", "")),
        "general": a.get("GeneralLots", ""),
        "rvsf": a.get("RVSFLots", ""),
        "haz": a.get("HazardousWaste", ""),
        "lots": [],
        "lot_count": 0,
        "insp": "",
    }
    item["cat"] = classify(principal, text)
    item["_close_dt"] = parse_dt(item["closing"])
    item["_delhi_uk"] = is_delhi_uk(item)
    return item


def main():
    now = datetime.now(IST)
    print(f"Sarkari Nilami Radar update — {now:%d-%m-%Y %H:%M} IST")
    auctions = []
    # 20 offices ek saath (parallel) mango — varna har office ka intezaar
    # milakar bahut der lagti hai, khaas taur par GitHub Actions par.
    with ThreadPoolExecutor(max_workers=10) as ex:
        futures = {code: ex.submit(fetch_office, code) for code in OFFICES}
        fetched = {code: futures[code].result() for code in OFFICES}
    # Koi office bilkul na mile to adhoori list commit mat karo —
    # purana page hi live rahega, agli baar phir try hoga.
    failed = [c for c in OFFICES if fetched.get(c) is None]
    if failed:
        raise SystemExit(f"ERROR: ye offices nahi mile: {failed}. Purana page barkarar rahega.")
    for code in OFFICES:
        d = fetched.get(code)
        if not d:
            print(f"  {code}: koi data nahi")
            continue
        office_name = d.get("OFFICE", code)
        lst = d.get("auction", []) or []
        for a in lst:
            auctions.append(parse_auction(a, code, office_name))
        print(f"  {code}: {len(lst)} nilamiyan")

    if not auctions:
        raise SystemExit("ERROR: MSTC se ek bhi nilami nahi mili. Internet / MSTC site check karo.")

    enrich_lots(auctions, now)

    # Jald band hone wali (aane wali tareekh) pehle, phir guzri hui tareekh wali
    def sort_key(x):
        dt = x["_close_dt"]
        if dt is None:
            return (2, 0)
        if dt >= now:
            return (0, dt.timestamp())
        return (1, -dt.timestamp())
    auctions.sort(key=sort_key)

    total = len(auctions)
    delhi_uk = [a for a in auctions if a["_delhi_uk"]]
    next48 = [a for a in auctions if a["_close_dt"] and now <= a["_close_dt"] <= now + timedelta(hours=48)]
    today_close = [a for a in auctions if a["_close_dt"] and a["_close_dt"].date() == now.date()
                   and a["_close_dt"] >= now]

    print(f"Kul: {total} | Delhi/UK: {len(delhi_uk)} | 48 ghante me band: {len(next48)}")

    # ---------- data.json ----------
    clean = []
    for a in auctions:
        c = {k: v for k, v in a.items() if not k.startswith("_")}
        c["du"] = bool(a["_delhi_uk"])  # Delhi/Uttarakhand quick-filter ke liye
        clean.append(c)
    (BASE / "data.json").write_text(
        json.dumps({"updated_at": now.strftime("%d-%m-%Y %H:%M IST"),
                    "source": "MSTC Limited " + MSTC_PAGE,
                    "total": total, "auctions": clean},
                   ensure_ascii=False, indent=1),
        encoding="utf-8")

    # ---------- index.html (template se) ----------
    tpl_path = BASE / "template.html"
    if not tpl_path.exists():
        raise SystemExit("ERROR: template.html nahi mila (update.py ke saath hona chahiye)")
    tpl = tpl_path.read_text(encoding="utf-8")
    # Page me sirf wahi fields jo dikhane/khojne ke kaam aate hain — phone par page halka rahega.
    SLIM_KEYS = ["n", "p", "city", "office_label", "cat", "closing", "open_disp", "close_disp",
                 "rvsf", "haz", "du", "lots", "lot_count", "insp"]
    slim = [{k: c[k] for k in SLIM_KEYS if k in c and c[k] not in ("", [], 0)} for c in clean]
    auctions_json = json.dumps(slim, ensure_ascii=False).replace("</", "<\\/")
    html = (tpl
            .replace("__TOTAL__", str(total))
            .replace("__DELHI_UK_COUNT__", str(len(delhi_uk)))
            .replace("__NEXT48_COUNT__", str(len(next48)))
            .replace("__UPDATED_AT__", now.strftime("%d %b %Y, %I:%M %p").replace("AM", "AM").replace("PM", "PM"))
            .replace("__PAGE_URL__", PAGE_URL)
            .replace("__AUCTIONS_JSON__", auctions_json))
    (BASE / "index.html").write_text(html, encoding="utf-8")
    print("index.html likha gaya")

    # ---------- aaj-ki-post.txt (roz ki WhatsApp post) ----------
    def line(a):
        s = (f"• {a['p']} ({a['city'] or '-'})\n"
             f"  Closes: {a['close_disp']} | {a['office_label']}\n"
             f"  Auction: {a['n']}")
        if a.get("lots"):
            s += f"\n  Material: {a['lots'][0][:90]}"
        return s

    def section(title, items, limit):
        out = [title]
        if not items:
            out.append("(none)")
        for a in items[:limit]:
            out.append(line(a))
        return "\n".join(out)

    by_cat = {}
    for a in auctions:
        by_cat.setdefault(a["cat"], []).append(a)

    extra_sections = ""
    if by_cat.get("Customs"):
        extra_sections += section("🛃 CUSTOMS (first 5):", by_cat["Customs"], 5) + "\n\n"
    if by_cat.get("Defence"):
        extra_sections += section("🎖️ DEFENCE (first 5):", by_cat["Defence"], 5) + "\n\n"

    post = f"""🚨 Today's Government Auctions — {now:%d %b %Y}

Old material from Police, Power, Roadways, BSNL and other departments is being auctioned. Today's fresh list:

📊 Total open/upcoming auctions: {total} (20 offices)
📍 Delhi / Uttarakhand: {len(delhi_uk)}
🛃 Customs: {len(by_cat.get("Customs", []))} | 🎖️ Defence: {len(by_cat.get("Defence", []))}
⏰ Closing in the next 48 hours: {len(next48)}
📅 Closing today: {len(today_close)}

Search your city auctions on the page by typing your city name — the soonest-closing ones are on top.

{section("⏰ CLOSING SOONEST (first 15):", next48, 15)}

{section("📍 DELHI / UTTARAKHAND (first 15):", delhi_uk, 15)}

{section("🚔 POLICE / SECURITY (first 5):", by_cat.get("Police / Suraksha", []), 5)}

{section("📞 BSNL / TELECOM (first 5):", by_cat.get("BSNL / Telecom", []), 5)}

{section("🚌 ROADWAYS / TRANSPORT (first 5):", by_cat.get("Roadways / Transport", []), 5)}

{section("⚡ POWER / ENERGY (first 5):", by_cat.get("Bijli / Energy", []), 5)}

{extra_sections}

👉 Search the full list on the page (by state, department, city): {PAGE_URL}

Please note: always check the full catalogue and details of a lot before bidding. Need help finding the catalogue? Message us on WhatsApp chat (no calls): {WHATSAPP_LINK} Vehicle-scrap (RVSF) auctions are only for registered scrapping centres.

How to start: 1) Search your city on the page 2) Check the full catalogue of the lot you like 3) Confirm EMD and closing date, then bid.

Need catalogue / registration help? Packages from Rs 499 — details: {PAGE_URL}#service

📲 The daily list also comes on our WhatsApp channel — join here: {CHANNEL_URL}

Useful? Forward this list to your dealer friends — it is free, unka bhi fayda hoga.

Source: MSTC Limited"""
    (BASE / "aaj-ki-post.txt").write_text(post, encoding="utf-8")
    print("aaj-ki-post.txt likha gaya")
    print("\nHo gaya ✅")


if __name__ == "__main__":
    main()
