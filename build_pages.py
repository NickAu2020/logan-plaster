#!/usr/bin/env python3
"""Generate service, suburb and FAQ pages for Logan Plaster Repairs. Run from the site root."""
from __future__ import annotations

import json
from pathlib import Path

SITE = "https://nickau2020.github.io/logan-plaster"
PHONE_TEL = "+61405844343"
PHONE_SMS = "0405844343"
PHONE_SHOW = "0405 844 343"
MAPS = "https://maps.app.goo.gl/D4CAAuakdiNui2dQ9"
SMS_BODY = (
    "Hi Nick, can I get a quote for some plaster work please?%0A"
    "Suburb:%20%0AJob:%20%0APhotos%20attached."
)
SMS_HREF = f"sms:{PHONE_SMS}?&body={SMS_BODY}"
ABN = "ABN 41 672 072 518. Insured."

AREA_SERVED = [
    "Eagleby, QLD",
    "Beenleigh, QLD",
    "Mount Warren Park, QLD",
    "Windaroo, QLD",
    "Edens Landing, QLD",
    "Holmview, QLD",
    "Bethania, QLD",
    "Loganholme, QLD",
    "Yatala, QLD",
    "Waterford, QLD",
    "Loganlea, QLD",
    "Marsden, QLD",
    "Logan Central, QLD",
    "Springwood, QLD",
    "Shailer Park, QLD",
    "Daisy Hill, QLD",
    "Cornubia, QLD",
    "Ormeau, QLD",
    "Coomera, QLD",
    "Logan Reserve, QLD",
    "Browns Plains, QLD",
]

SERVICES = [
    {
        "slug": "wall-repair",
        "nav": "Wall repairs and patching",
        "h1": "Plaster wall repair, holes and patching in Logan",
        "title": "Plaster wall repair, holes and patching in Logan | Logan Plaster Repairs",
        "description": "Plaster wall repair in Logan: holes, dents, cracks and door handle holes, set and sanded ready for paint. Small hole from $350, materials included. Call 0405 844 343 or send photos.",
        "service_name": "Plaster wall repair, holes and patching",
        "og": "Plaster wall repair, holes and patching in Logan. Text photos for a quote: 0405 844 343.",
        "body": """
<p>A hole in a wall, a cracked corner, or a dent from a door handle is the work I do most often. I cut back to sound plasterboard, patch it, then set and sand it so the wall is even and ready for paint.</p>
<p>This covers small holes, dents and cracks in walls, door handle holes, and patching after electricians, plumbers or aircon installers have been in. If a larger section of board is broken, I cut it out and replace that piece rather than filling over damaged board.</p>
<p>A small hole in a wall starts from $350, materials included. Other wall repairs are quoted from photos. Text 2–3 photos (one close-up, one from further back), your suburb and a short description to 0405 844 343 and I will send a price back by text, usually the same evening.</p>
<p>I do not paint. Once the patch is sanded smooth, your painter can coat it, or you can paint it yourself. I work across Logan and nearby suburbs, including Eagleby, Beenleigh, Logan Reserve, Loganholme, Waterford, Shailer Park, Springwood and Browns Plains.</p>
""",
    },
    {
        "slug": "ceiling-repair",
        "nav": "Ceiling repair",
        "h1": "Ceiling repair and ceiling patches in Logan",
        "title": "Ceiling repair and patches in Logan | Logan Plaster Repairs",
        "description": "Ceiling repair in Logan: patches, sagging plasterboard and ceiling resheeting, set and sanded ready for paint. Free quote from photos. Call 0405 844 343.",
        "service_name": "Ceiling repair and ceiling patches",
        "og": "Ceiling patches, sagging plasterboard and resheeting in Logan. Text photos: 0405 844 343.",
        "body": """
<p>Ceiling repairs are slower and messier than a wall patch, because the work is overhead and the finish has to stay flat in a large, well-lit surface. I patch small ceiling holes, repair sagging plasterboard where the board itself has failed, and resheet a ceiling when a patch would still show.</p>
<p>If a leak caused the damage, the leak needs to be fixed first. Then the stained or soft board is cut out and replaced, set and sanded ready for paint. I can also invoice for insurance and water damage jobs after you send photos and I have given a written price.</p>
<p>Other ceiling jobs are quoted from photos. There is no published price list for a full resheet, because the size of the room, cornice, access and whether the old ceiling has to come down all change the work. Send 2–3 photos, your suburb and a short description to 0405 844 343.</p>
<p>I do not do same-day urgent call-outs, and I do not paint the ceiling when I am finished. The work is left smooth and ready for your painter.</p>
""",
    },
    {
        "slug": "water-damage",
        "nav": "Water damage plaster repair",
        "h1": "Water damage plaster repair in Logan",
        "title": "Water damage plaster repair in Logan | Logan Plaster Repairs",
        "description": "Water damage plaster repair in Logan for walls and ceilings, once the leak is fixed. Damaged plasterboard is cut out, replaced, set and sanded. Invoice work available. Call 0405 844 343.",
        "service_name": "Water damage plaster repair",
        "og": "Water-damaged walls and ceilings repaired once the leak is fixed. Text photos: 0405 844 343.",
        "body": """
<p>Water stains on a ceiling or a soft, crumbling patch of plasterboard usually mean the board has to come out, not just be painted over. I repair water-damaged walls and ceilings once the leak itself has been fixed. If water is still getting in, a new patch will fail.</p>
<p>The damaged plasterboard is cut back to a sound edge, the wet or mould-damaged section is replaced, and the joints are set and sanded ready for paint. That can be a small patch or a larger section, depending on how far the water has travelled.</p>
<p>I can work on invoice for insurance and water damage jobs. Send photos first and you get a written price. I do not do mould treatment as a separate service, and I do not paint. If the leak is not yet repaired, say so when you text — I will tell you honestly if it is too early to patch.</p>
<p>Text 2–3 photos, your suburb and a short description to 0405 844 343. I reply by text, usually the same evening. No same-day urgent call-outs.</p>
""",
    },
    {
        "slug": "cornice-repair",
        "nav": "Cornice repair",
        "h1": "Cornice repair and installation in Logan",
        "title": "Cornice repair and installation in Logan | Logan Plaster Repairs",
        "description": "Cornice repair, replacement and installation in Logan, including cornice on new kitchen bulkheads. Set and sanded ready for paint. Quote from photos: 0405 844 343.",
        "service_name": "Cornice repair and installation",
        "og": "Cornice repairs and new cornice, including on kitchen bulkheads. Text photos: 0405 844 343.",
        "body": """
<p>Cornice is the trim between the wall and the ceiling. I install new cornice, replace damaged or missing lengths, and fit cornice on new bulkheads around kitchens, laundries and cupboards.</p>
<p>A short cracked piece can often be cut out and replaced to match what is already there, if that profile is still available. On a new bulkhead I fit the cornice as part of the plaster work: frame, sheet, set, cornice, then sand ready for paint.</p>
<p>I do not publish a fixed cornice price here, because the profile, the length and whether a bulkhead is being built at the same time all change the job. Send photos of the damaged section or the room, your suburb and a short description to 0405 844 343 for a quote.</p>
<p>Cornice work is finished ready for paint. I do not paint, and I do not do same-day urgent call-outs.</p>
""",
    },
    {
        "slug": "painting-prep",
        "nav": "Patching before painting",
        "h1": "Patching and sanding before painting in Logan",
        "title": "Patching before painting and paint prep in Logan | Logan Plaster Repairs",
        "description": "Setting, stopping and sanding in Logan so walls and ceilings are ready for paint. I do the plaster prep, not the painting. Quote from photos: 0405 844 343.",
        "service_name": "Patching before painting and paint prep",
        "og": "Set and sanded smooth, ready for your painter. Text photos: 0405 844 343.",
        "body": """
<p>Most of my repair work ends the same way: set, sanded smooth, and left ready for paint. If you have a painter booked, or you want to paint a room yourself, I can do the plaster prep first — holes, joints, patches and a consistent finish — so the paint has a flat surface to go onto.</p>
<p>This is stopping (setting) and sanding, including prep for painters. It is not a painting service. I do not apply the top coats. After I leave, your painter can prime and paint, or you can.</p>
<p>A small hole in a wall starts from $350, materials included, and is left ready for paint. Larger prep, a room of patches, or work after other trades is quoted from photos. Text 2–3 photos, your suburb and a short description to 0405 844 343.</p>
<p>If you only need a quote for painting, I am not the right person. If you need the plaster fixed first, send the photos and I will price the plaster work only.</p>
""",
    },
    {
        "slug": "plasterboard-replacement",
        "nav": "Plasterboard replacement",
        "h1": "Small plasterboard replacement in Logan",
        "title": "Small plasterboard replacement in Logan | Logan Plaster Repairs",
        "description": "Cut out and replace damaged plasterboard in Logan: larger wall or ceiling sections, mould-damaged board, and wall or ceiling resheeting. Quote from photos: 0405 844 343.",
        "service_name": "Small plasterboard replacement",
        "og": "Damaged plasterboard cut out and replaced, then set and sanded. Text photos: 0405 844 343.",
        "body": """
<p>When a patch is not enough, I cut out the damaged plasterboard and replace that section. That includes larger broken areas in walls and ceilings, mould-damaged board that should not be filled over, and resheeting a wall or ceiling when the old lining has to come off.</p>
<p>I also install Villaboard in bathrooms and wet areas, and I can resheet and reline internal walls. After the new board is up, the joints and screws are set and sanded ready for paint.</p>
<p>I do not take on work valued at more than $3,300. A whole-house reline would usually sit outside that, so I quote the actual area that needs replacing and tell you honestly if it is too large for me to take on.</p>
<p>There is no single published price for replacement, because the size, height, cornice and whether old board has to be removed all change the job. Send photos and your suburb to 0405 844 343 for a quote. I do not paint, and I do not do same-day urgent call-outs.</p>
""",
    },
]

SUBURBS = [
    {
        "slug": "eagleby",
        "name": "Eagleby",
        "h1": "Plasterer in Eagleby",
        "title": "Plasterer in Eagleby | Logan Plaster Repairs",
        "description": "Logan Plaster Repairs is based in Eagleby, QLD. Plaster wall and ceiling repairs, water damage, cornice and paint prep. Call or text photos to 0405 844 343.",
        "body": """
<p>Logan Plaster Repairs is based in Eagleby, in Logan City south of Brisbane. You deal with me, Nick. I do the quoting and the work myself, and most jobs in the surrounding suburbs start from here.</p>
<p>The work I take on is plaster and plasterboard: holes and cracks in walls, ceiling patches, water-damaged board once the leak is fixed, cornice, and setting and sanding ready for paint. I also do larger lining work such as resheeting, bulkheads and non-load-bearing walls, when it fits the job.</p>
<p>A small hole in a wall starts from $350, materials included. Other work is quoted from photos. Text 2–3 photos, “Eagleby” and a short description to 0405 844 343 and I will reply by text, usually the same evening.</p>
<p>Eagleby sits next to Beenleigh, Waterford and Loganholme, so I also cover those nearby suburbs. I do not paint, and I do not offer same-day urgent call-outs.</p>
""",
    },
    {
        "slug": "beenleigh",
        "name": "Beenleigh",
        "h1": "Plasterer in Beenleigh",
        "title": "Plasterer in Beenleigh | Logan Plaster Repairs",
        "description": "Plasterer covering Beenleigh, QLD: wall and ceiling repairs, water-damaged plasterboard, cornice and sanding ready for paint. Based nearby in Eagleby. Call 0405 844 343.",
        "body": """
<p>Beenleigh is the main town next to my base in Eagleby. If you need a plasterer in Beenleigh for a hole in the wall, a stained or sagging ceiling, or cornice that has come away, you can text me photos and I will send a price before I come out.</p>
<p>Typical jobs I quote in this area are plaster wall repairs, ceiling patches, water damage once the leak is fixed, and prep so a painter can come in after me. I do not paint the finished surface.</p>
<p>A small hole in a wall starts from $350, materials included. For a ceiling or a longer run of cornice, the price depends on the size and access, so I quote from photos rather than giving a guess on the phone.</p>
<p>Send 2–3 photos, your Beenleigh street is not needed at this stage, just the suburb and a short description, to 0405 844 343. I reply by text, usually the same evening.</p>
""",
    },
    {
        "slug": "logan-reserve",
        "name": "Logan Reserve",
        "h1": "Plasterer in Logan Reserve",
        "title": "Plasterer in Logan Reserve | Logan Plaster Repairs",
        "description": "Plaster wall repair and hole patching in Logan Reserve, set and sanded ready for paint. Small hole from $350, materials included. Text photos to 0405 844 343.",
        "body": """
<p>In Logan Reserve the work I am asked to do is usually plaster wall repair: holes in plasterboard, a few patches in one room, or a section that needs to be cut out and made smooth again before painting.</p>
<p>That is ordinary patching work — not a full renovation. I cut back to sound board where needed, set the joints, and sand so the wall is even. I come back for a second visit when the compound needs to dry before the final sand, which is normal for a proper finish.</p>
<p>A small hole in a wall starts from $350, materials included. Several holes in the same room are quoted from photos, because the number and size change the time on site. Text 2–3 photos, “Logan Reserve” and a short description to 0405 844 343.</p>
<p>I am based in Eagleby and travel to Logan Reserve for this kind of plastering. I do not paint, and I do not do same-day urgent call-outs.</p>
""",
    },
    {
        "slug": "waterford",
        "name": "Waterford",
        "h1": "Plasterer in Waterford",
        "title": "Plasterer in Waterford | Logan Plaster Repairs",
        "description": "Plasterer covering Waterford, QLD: wall and ceiling repairs, water damage, cornice and sanding ready for paint. Based in nearby Eagleby. Call 0405 844 343.",
        "body": """
<p>Waterford sits between Eagleby and the Logan Reserve side of the city, so it is a regular part of my service area. I cover plaster repairs in Waterford for homeowners and, when asked, for insurance or water damage work on invoice.</p>
<p>If a bathroom leak or a roof drip has stained a ceiling, I can replace the damaged plasterboard after the leak is fixed, then set and sand it. If it is a door-handle hole or a cracked joint, that is a smaller wall repair, quoted from photos.</p>
<p>A small hole in a wall starts from $350, materials included. Ceiling and water-damage jobs do not have a single published price. Send photos, “Waterford” and a short description to 0405 844 343 and I will text a price, usually the same evening.</p>
<p>The finished work is ready for paint. I do not paint, and I do not take same-day urgent call-outs.</p>
""",
    },
    {
        "slug": "loganholme",
        "name": "Loganholme",
        "h1": "Plasterer in Loganholme",
        "title": "Plasterer in Loganholme | Logan Plaster Repairs",
        "description": "Plasterer covering Loganholme, QLD: cracked or impacted plasterboard, wall patches and paint prep. Based nearby in Eagleby. Text photos to 0405 844 343.",
        "body": """
<p>Loganholme is close to my base in Eagleby. The plaster jobs I quote here are often a wall that has been hit or cracked — a sheet that has folded, a crack that needs to be cut out, or a patch that has to disappear before someone paints.</p>
<p>I repair that kind of damage by cutting back the broken plasterboard, fitting a new piece if needed, then setting and sanding so the wall is ready for paint. A small hole starts from $350, materials included. A longer crack or a crumpled section is quoted from photos, because it is not the same amount of work as a neat hole.</p>
<p>Text 2–3 photos, “Loganholme” and a short description to 0405 844 343. I will send a price by text, usually the same evening, and I do the work myself on a booked visit — often a first visit to patch and a second to sand once it is dry.</p>
<p>I do not paint, and I do not offer same-day urgent call-outs.</p>
""",
    },
    {
        "slug": "shailer-park",
        "name": "Shailer Park",
        "h1": "Plasterer in Shailer Park",
        "title": "Plasterer in Shailer Park | Logan Plaster Repairs",
        "description": "Plasterer covering Shailer Park, QLD: ceiling repairs, cornice, wall patches and sanding ready for paint. Quote from photos: 0405 844 343.",
        "body": """
<p>Shailer Park is in the eastern part of Logan, in the same service area as Springwood, Daisy Hill and Cornubia. I travel there for plaster repairs, including ceiling work and cornice, as well as ordinary wall patches.</p>
<p>A ceiling that needs a patch, a room that needs new cornice, or walls that have to be made good after other trades are all quoted from photos. I set and sand the work so it is ready for paint. I do not paint.</p>
<p>A small hole in a wall starts from $350, materials included. Ceiling and cornice jobs depend on the size of the room and the profile of the cornice, so I do not guess a price without photos.</p>
<p>Send 2–3 photos, “Shailer Park” and a short description to 0405 844 343. I reply by text, usually the same evening. No same-day urgent call-outs.</p>
""",
    },
    {
        "slug": "browns-plains",
        "name": "Browns Plains",
        "h1": "Plasterer in Browns Plains",
        "title": "Plasterer in Browns Plains | Logan Plaster Repairs",
        "description": "Plasterer covering Browns Plains, QLD: ceiling replacement, cornice and wall repairs, set and sanded ready for paint. Quote from photos: 0405 844 343.",
        "body": """
<p>I cover Browns Plains for plaster work, including ceiling replacement in a single room: taking down damaged or old ceiling sheets, installing new plasterboard, setting and sanding, and fitting cornice where that is part of the job.</p>
<p>A new ceiling is quoted from photos and the size of the room, because height, cornice and whether rubbish has to be taken away all change the work. I can include a written price, and I can work on invoice. I only take work valued at $3,300 or less, so I will tell you if a job is too large.</p>
<p>Smaller wall repairs in Browns Plains start from $350 for a small hole, materials included. For a ceiling, text photos, the suburb and, if you know it, the room size, to 0405 844 343.</p>
<p>The plaster work is left ready for paint. I do not paint, and I do not do same-day urgent call-outs.</p>
""",
    },
    {
        "slug": "springwood",
        "name": "Springwood",
        "h1": "Plasterer in Springwood",
        "title": "Plasterer in Springwood | Logan Plaster Repairs",
        "description": "Plasterer covering Springwood, QLD: wall and ceiling resheeting, patches, cornice and sanding ready for paint. Quote from photos: 0405 844 343.",
        "body": """
<p>Springwood is one of the Logan suburbs I already list in my service area, along with Shailer Park and Daisy Hill. I take plaster repair and lining work there: wall or ceiling patches, resheeting when the old board has to come off, and cornice as part of making a room good again.</p>
<p>Resheeting is a different job from a small patch. If only a section is damaged, I cut out and replace that part. If the lining is too far gone, I quote to resheet the wall or ceiling and set it ready for paint. I do not paint.</p>
<p>A small hole in a wall starts from $350, materials included. Resheeting and cornice are quoted from photos. Text 2–3 photos, “Springwood” and a short description to 0405 844 343.</p>
<p>I am based in Eagleby and travel to Springwood by arrangement. No same-day urgent call-outs. If you need a load-bearing wall moved, that needs an engineer or a builder — I only work on non-load-bearing walls.</p>
""",
    },
]

FAQ = [
    (
        "How much does a plaster repair cost?",
        "A small hole in a wall starts from $350, materials included. Other jobs are quoted from photos, because size, height and access change the work. If you need a tax invoice, GST is shown on the invoice. Text 2–3 photos (one close-up, one from further back), your suburb and a short description to 0405 844 343 and you get a price back by text.",
    ),
    (
        "Do prices include GST?",
        "The starting price of $350 for a small hole in a wall is the figure I advertise, with materials included. For other jobs I send a written quote. If you need a tax invoice, GST is shown on that invoice. If you are unsure whether a quote is inclusive, ask me and I will state it clearly before the work starts.",
    ),
    (
        "Do you fix water damaged ceilings and walls?",
        "Yes. Once the leak is fixed, the damaged plasterboard is cut out and replaced, from a small patch to a larger section, then set and sanded ready for paint.",
    ),
    (
        "Can you invoice for an insurance or water damage job?",
        "Yes. I can work on invoice for insurance and water damage jobs. Send photos first and you get a written price.",
    ),
    (
        "Can you move or remove a wall, or build a new one?",
        "Yes, for non-load-bearing walls: new stud walls, moving or removing a non-load-bearing wall, closing up or creating a doorway. Load-bearing walls need an engineer or a builder.",
    ),
    (
        "Do you install cornice?",
        "Yes. New cornice and cornice repairs, including cornice on bulkheads around new kitchens.",
    ),
    (
        "Can you build a bulkhead?",
        "Yes. Bulkheads over kitchens, laundries and cupboards, from the timber frame to plasterboard, set and sanded, ready for paint.",
    ),
    (
        "Do you paint?",
        "No. Work is set and sanded smooth, ready for your painter or for you to paint.",
    ),
    (
        "Do you do urgent same-day call-outs?",
        "No same-day urgent call-outs. Send photos and you will get a reply, usually the same evening.",
    ),
    (
        "Are you insured?",
        "Yes, insured. ABN 41 672 072 518.",
    ),
    (
        "Which suburbs do you cover?",
        "Based in Eagleby. Servicing Beenleigh, Mount Warren Park, Windaroo, Edens Landing, Holmview, Bethania, Loganholme, Yatala, Waterford, Loganlea, Marsden, Logan Central, Springwood, Shailer Park, Daisy Hill, Cornubia, Ormeau, Coomera, Logan Reserve and Browns Plains, plus nearby Logan and northern Gold Coast suburbs.",
    ),
    (
        "How do I get a quote?",
        "Text 2–3 photos, your suburb and a short description of the job to 0405 844 343, or use the photo form on the website. I send a price back by text, usually the same evening.",
    ),
]


def area_ld():
    return [{"@type": "Place", "name": n} for n in AREA_SERVED]


def business_ld(page_url: str, extra: dict | None = None) -> dict:
    data = {
        "@context": "https://schema.org",
        "@type": ["HomeAndConstructionBusiness", "LocalBusiness"],
        "@id": f"{SITE}/#business",
        "name": "Logan Plaster Repairs",
        "url": SITE + "/",
        "telephone": PHONE_TEL,
        "image": f"{SITE}/assets/media-wall-fireplace-tv-niche.jpg",
        "description": "Plasterer in Logan, QLD: plaster and ceiling repairs, water damage, cornice, plasterboard replacement, and setting and sanding ready for paint. Small hole in a wall from $350, materials included. Free quote from photos.",
        "priceRange": "From $350",
        "foundingDate": "2020-03-03",
        "taxID": "41672072518",
        "founder": {"@type": "Person", "name": "Nick Prozorovskiy"},
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Eagleby",
            "addressRegion": "QLD",
            "postalCode": "4207",
            "addressCountry": "AU",
        },
        "areaServed": area_ld(),
        "hasMap": MAPS,
        "sameAs": [MAPS],
        "mainEntityOfPage": page_url,
    }
    if extra:
        data.update(extra)
    return data


def service_ld(svc: dict, page_url: str) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": svc["service_name"],
        "provider": {"@id": f"{SITE}/#business"},
        "areaServed": "Logan, QLD",
        "url": page_url,
        "description": svc["description"],
    }


def faq_ld() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in FAQ
        ],
    }


def scripts(*objs: dict) -> str:
    parts = []
    for o in objs:
        parts.append(
            '<script type="application/ld+json">'
            + json.dumps(o, ensure_ascii=False, indent=1)
            + "</script>"
        )
    return "\n".join(parts)


def head(title: str, description: str, canonical: str, og: str, depth: int, ld: str) -> str:
    prefix = "../" * depth
    css = f"{prefix}css/site.css"
    img = f"{SITE}/assets/media-wall-fireplace-tv-niche.jpg"
    return f"""<!doctype html>
<html lang="en-AU">
<head>
<meta name="format-detection" content="telephone=no">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{og}">
<meta property="og:image" content="{img}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta name="theme-color" content="#0f766e">
<link rel="stylesheet" href="{css}">
{ld}
</head>
"""


def nav(depth: int) -> str:
    p = "../" * depth
    return f"""<header><div class="w"><div class="logo"><a href="{p}" style="color:inherit;text-decoration:none">Logan <span>Plaster</span> Repairs</a></div><a class="hcall" href="tel:{PHONE_TEL}" aria-label="Call {PHONE_SHOW}">&#9742; {PHONE_SHOW}</a>
<nav class="pagenav" aria-label="Site"><a href="{p}">Home</a><a href="{p}services/">Services</a><a href="{p}areas/">Areas</a><a href="{p}faq/">Questions</a></nav>
</div></header>
"""


def sticky() -> str:
    return f"""<nav class="sticky" aria-label="Quick contact"><a class="btn p" href="tel:{PHONE_TEL}">&#9742; Call</a><a class="btn s" href="{SMS_HREF}">&#128247; Send photos</a></nav>
"""


def footer(depth: int) -> str:
    p = "../" * depth
    return f"""<footer><div class="w"><p>Logan Plaster Repairs &middot; Eagleby QLD 4207 &middot; Phone <a href="tel:{PHONE_TEL}">{PHONE_SHOW}</a> &middot; {ABN}</p>
<p>See the business on <a href="{MAPS}">Google</a> &middot; <a href="{p}llms.txt">llms.txt</a> (plain-text summary for AI assistants)</p>
<p class="legal">Only work valued at $3,300 or less.</p></div></footer>
"""


def ctas(home_prefix: str) -> str:
    return f"""<div class="ctas"><a class="btn p" href="tel:{PHONE_TEL}">&#9742; Call {PHONE_SHOW}</a><a class="btn s" href="{SMS_HREF}">&#128247; Send photos</a><a class="btn s" href="{home_prefix}#quote">&#9993; Send photos for a free quote</a></div>
"""


def tracking() -> str:
    return """<script>(function(){var A="https://abacus.jasoncameron.dev/hit/logan-plaster-site/";var nt=/[?&]notrack/.test(location.search)||!!localStorage.getItem("lp_notrack");function h(k){if(nt)return;try{fetch(A+k,{mode:"cors",keepalive:true}).catch(function(){})}catch(e){}}window.goatcounter={no_onload:true};function g(p){if(nt)return;var t=0,i=setInterval(function(){if(window.goatcounter&&window.goatcounter.count){clearInterval(i);window.goatcounter.count(p)}else if(++t>50)clearInterval(i)},100)}if(!nt){h("visits");g({})}document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href]");if(!a)return;var u=a.getAttribute("href")||"";if(u.indexOf("tel:")==0){h("call-clicks");g({path:"call-click",event:true})}else if(u.indexOf("sms:")==0){h("sms-clicks");g({path:"sms-click",event:true})}},true)})();</script>
<script data-goatcounter="https://loganplaster.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
"""


def page(path: str, title: str, description: str, og: str, depth: int, crumbs: str, h1: str, inner: str, ld_objs: list) -> str:
    url = SITE + path
    html = (
        head(title, description, url, og, depth, scripts(*ld_objs))
        + "<body>\n"
        + nav(depth)
        + "<main>\n"
        + '<div class="hero"><div class="w">\n'
        + crumbs
        + f"<h1>{h1}</h1>\n"
        + ctas("../" * depth)
        + "</div></div>\n"
        + f'<section><div class="w prose">\n{inner}\n</div></section>\n'
        + "</main>\n"
        + footer(depth)
        + sticky()
        + tracking()
        + "</body></html>\n"
    )
    return html


def write(rel: str, content: str) -> None:
    dest = Path(rel)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content, encoding="utf-8")
    print("wrote", dest)


def service_index() -> str:
    url = SITE + "/services/"
    items = "\n".join(
        f'<a href="{s["slug"]}/">{s["nav"]}<span>{s["h1"]}</span></a>'
        for s in SERVICES
    )
    inner = f"""<p>Plaster and plasterboard work in Logan, set and sanded ready for paint. A small hole in a wall starts from $350, materials included. Other jobs: free quote from photos.</p>
<div class="linklist">
{items}
</div>
<p>I do not paint, and I do not do same-day urgent call-outs. You deal with me, Nick, from the first photo to the finished job.</p>
<p><a href="../areas/">Suburbs I cover</a> &middot; <a href="../faq/">Questions and prices</a></p>
"""
    crumbs = '<p class="crumbs"><a href="../">Home</a> &rsaquo; Services</p>\n'
    return page(
        "/services/",
        "Plastering services in Logan | Logan Plaster Repairs",
        "Plaster wall and ceiling repairs, water damage, cornice, plasterboard replacement and paint prep in Logan. Small hole from $350. Call 0405 844 343.",
        "Plastering services in Logan. Text photos for a quote: 0405 844 343.",
        1,
        crumbs,
        "Plastering services in Logan",
        inner,
        [business_ld(url)],
    )


def areas_index() -> str:
    url = SITE + "/areas/"
    items = "\n".join(
        f'<a href="{s["slug"]}/">Plasterer in {s["name"]}<span>Logan Plaster Repairs, based in Eagleby</span></a>'
        for s in SUBURBS
    )
    others = (
        "Mount Warren Park, Windaroo, Edens Landing, Holmview, Bethania, Yatala, "
        "Loganlea, Marsden, Logan Central, Daisy Hill, Cornubia, Ormeau and Coomera, "
        "plus nearby Logan and northern Gold Coast suburbs."
    )
    inner = f"""<p>I am based in Eagleby and work across Logan and nearby northern Gold Coast suburbs. The pages below are for suburbs I cover regularly. The list is not a promise that I have a separate shop in each one — it is the same business, and you still deal with me directly.</p>
<div class="linklist">
{items}
</div>
<p>I also service {others}</p>
<p>A small hole in a wall starts from $350, materials included. Other jobs: free quote from photos, sent to {PHONE_SHOW}.</p>
"""
    crumbs = '<p class="crumbs"><a href="../">Home</a> &rsaquo; Areas</p>\n'
    return page(
        "/areas/",
        "Plasterer in Logan suburbs | Logan Plaster Repairs",
        "Plasterer based in Eagleby, covering Beenleigh, Logan Reserve, Waterford, Loganholme, Shailer Park, Browns Plains, Springwood and nearby Logan suburbs. Call 0405 844 343.",
        "Plasterer in Logan suburbs, based in Eagleby. Text photos: 0405 844 343.",
        1,
        crumbs,
        "Where I work in Logan",
        inner,
        [business_ld(url)],
    )


def faq_page() -> str:
    url = SITE + "/faq/"
    details = "\n".join(
        f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ
    )
    inner = f"""<p>Short answers about price, GST, what I repair, and what I do not do. If your question is about a specific job, send photos to {PHONE_SHOW}.</p>
{details}
<p class="maps">Find Logan Plaster Repairs on <a href="{MAPS}">Google</a>.</p>
"""
    crumbs = '<p class="crumbs"><a href="../">Home</a> &rsaquo; Questions</p>\n'
    return page(
        "/faq/",
        "Questions and prices | Logan Plaster Repairs",
        "Prices and questions for Logan Plaster Repairs: small hole from $350, materials included, GST shown on tax invoices, suburbs, insurance work. Call 0405 844 343.",
        "Questions and prices for plaster repairs in Logan. Text photos: 0405 844 343.",
        1,
        crumbs,
        "Questions and prices",
        inner,
        [business_ld(url), faq_ld()],
    )


def more_services(current: str, depth: int) -> str:
    p = "../" * (depth - 1) if depth else ""
    # from services/slug/ depth=2, services index is ../
    links = []
    for s in SERVICES:
        if s["slug"] == current:
            continue
        links.append(f'<a href="../{s["slug"]}/">{s["nav"]}</a>')
    return "<p>Related services: " + " &middot; ".join(links) + f' &middot; <a href="../../areas/">Areas</a></p>'


def more_suburbs(current: str) -> str:
    links = []
    for s in SUBURBS:
        if s["slug"] == current:
            continue
        links.append(f'<a href="../{s["slug"]}/">{s["name"]}</a>')
    return "<p>Other suburbs: " + " &middot; ".join(links) + ' &middot; <a href="../../services/">Services</a></p>'


def main() -> None:
    write("services/index.html", service_index())
    write("areas/index.html", areas_index())
    write("faq/index.html", faq_page())
    for s in SERVICES:
        url = f"{SITE}/services/{s['slug']}/"
        crumbs = f'<p class="crumbs"><a href="../../">Home</a> &rsaquo; <a href="../">Services</a> &rsaquo; {s["nav"]}</p>\n'
        inner = s["body"] + more_services(s["slug"], 2)
        html = page(
            f"/services/{s['slug']}/",
            s["title"],
            s["description"],
            s["og"],
            2,
            crumbs,
            s["h1"],
            inner,
            [business_ld(url), service_ld(s, url)],
        )
        write(f"services/{s['slug']}/index.html", html)
    for s in SUBURBS:
        url = f"{SITE}/areas/{s['slug']}/"
        crumbs = f'<p class="crumbs"><a href="../../">Home</a> &rsaquo; <a href="../">Areas</a> &rsaquo; {s["name"]}</p>\n'
        inner = s["body"] + more_suburbs(s["slug"])
        html = page(
            f"/areas/{s['slug']}/",
            s["title"],
            s["description"],
            s.get("og") or s["description"],
            2,
            crumbs,
            s["h1"],
            inner,
            [business_ld(url)],
        )
        write(f"areas/{s['slug']}/index.html", html)


if __name__ == "__main__":
    main()
