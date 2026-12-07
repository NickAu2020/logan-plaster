#!/usr/bin/env python3
"""Generate service, areas and FAQ pages for Logan Plaster Repairs. Run from the site root."""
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
PRICE = "Small hole in a wall from $350 incl. GST, materials included."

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

AREA_LIST_TEXT = (
    "Eagleby, Beenleigh, Mount Warren Park, Windaroo, Edens Landing, Holmview, "
    "Bethania, Loganholme, Yatala, Waterford, Loganlea, Marsden, Logan Central, "
    "Springwood, Shailer Park, Daisy Hill, Cornubia, Ormeau, Coomera, Logan Reserve "
    "and Browns Plains, plus nearby Logan and northern Gold Coast suburbs."
)

# Photos are paths relative to the site root, used from depth=2 service pages as ../../assets/...
SERVICES = [
    {
        "slug": "termite-and-rotten-stud-repair",
        "nav": "Termite and rotten stud repair",
        "card_blurb": "Small non-load-bearing wall sections after termites or rot: lining, studs and plaster, then set and sanded.",
        "h1": "Termite damage and rotten stud repair in Logan",
        "title": "Termite damage and rotten stud repair in Logan | Logan Plaster Repairs",
        "description": "Repair of wall linings, studs and plaster after termites or rot in Logan, on small non-load-bearing sections. I do not treat termites. Quote from photos: 0405 844 343.",
        "service_name": "Termite damage and rotten stud repair",
        "og": "Wall linings and plaster repaired after termites or rot, on small non-load-bearing sections. Text photos: 0405 844 343.",
        "photos": [],
        "faqs": [
            (
                "Do you treat termites?",
                "No. Termite treatment is pest control, not plastering. I come in after a pest controller has treated the area, or after you already know the rot is dry, and I repair the wall lining and the damaged timber in a small non-load-bearing section.",
            ),
            (
                "Can you repair a load-bearing wall?",
                "No. I only open up and repair non-load-bearing walls. If the wall is holding up the house, you need an engineer or a builder first.",
            ),
            (
                "What photos should I send?",
                "Send 2–3 photos of the damaged wall, including any open section if the lining is already off, your suburb, and a short note if a pest report has been done. Text them to 0405 844 343.",
            ),
        ],
        "body": """
<p>If a wall feels soft, the bottom looks swollen, or a pest controller has already opened a section, the next job is often the lining and the timber behind it. I repair wall linings, studs and plaster after termites or rot, on small non-load-bearing sections.</p>
<p>I do not treat termites and I do not do pest inspections. That work stays with a pest controller. Once the timber is dry and the infestation has been treated, I open up a small section of the wall, replace the damaged bottom plate, studs or boards as needed, then re-sheet, set and sand so the wall is even again. Painting after the plaster work is available on request.</p>
<p>This is small repair work, not a whole-house restump or a structural rebuild. If the wall is load-bearing, I will tell you to get an engineer or a builder before anyone opens it up.</p>
<p>There is no published price for this, because the size of the damaged section changes the job. Other work starts from a small hole in a wall at $350 incl. GST, materials included. For termite or rot damage, text 2–3 photos (one close-up, one from further back), your suburb and a short description to 0405 844 343 and I will send a quote by text, usually the same evening.</p>
""",
    },
    {
        "slug": "new-doorways",
        "nav": "New doorways and old openings",
        "card_blurb": "New doorways, closing old openings, or moving a doorway in a non-load-bearing wall.",
        "h1": "New doorways and patching old door openings in Logan",
        "title": "New doorways and patching old door openings in Logan | Logan Plaster Repairs",
        "description": "New doorways, closing old door openings and moving a doorway in non-load-bearing walls in Logan. Framed, sheeted, set and sanded. Quote from photos: 0405 844 343.",
        "service_name": "New doorways and patching old door openings",
        "og": "New doorways and old openings patched in non-load-bearing walls. Text photos: 0405 844 343.",
        "photos": [
            {
                "src": "new-wall-wide-opening.jpg",
                "alt": "New plasterboard wall with a wide opening through to the next room, sheeted and set",
                "caption": "New wall with a wide opening, sheeted and set.",
                "w": 915,
                "h": 1200,
            }
        ],
        "faqs": [
            (
                "Can you open or close a doorway in any wall?",
                "Only in non-load-bearing walls. If the wall is holding up the house, you need an engineer or a builder first. I can then do the plaster work once that is settled.",
            ),
            (
                "Can you close up an old doorway?",
                "Yes. I frame the old opening, sheet it, set and sand it so the wall reads as one surface, ready for paint. Painting after the plaster work is available on request.",
            ),
            (
                "What photos should I send?",
                "Send photos of both sides of the wall, the existing doorway or the place you want a new one, your suburb and a short description to 0405 844 343.",
            ),
        ],
        "body": """
<p>A new doorway, an old opening that needs to be closed, or a doorway that has to move is plaster and framing work, not a full renovation. I do this in non-load-bearing walls only: frame the opening or close the old one, sheet it, set the joints and sand so the wall is ready for paint.</p>
<p>That includes creating a new doorway, patching an old door opening so the wall is solid again, and moving a doorway along the same wall. If you also want a cavity sliding door in the new opening, that is a separate page — I frame the sliding unit into the wall as well.</p>
<p>I do not open or remove load-bearing walls. If you are not sure whether the wall is load-bearing, say so when you send photos and I will tell you honestly if it needs an engineer or a builder first.</p>
<p>There is no single published price, because the size of the opening and whether an old doorway has to be closed as well all change the work. A small hole in a wall starts from $350 incl. GST, materials included. For a doorway job, text photos of both sides of the wall, your suburb and a short description to 0405 844 343.</p>
""",
    },
    {
        "slug": "cavity-sliding-doors",
        "nav": "Cavity sliding doors",
        "card_blurb": "Cavity sliding door units framed into the wall, then sheeted, set and sanded.",
        "h1": "Cavity sliding door installation in Logan",
        "title": "Cavity sliding door installation in Logan | Logan Plaster Repairs",
        "description": "Cavity sliding door units installed in Logan: framed into a non-load-bearing wall, sheeted, set and sanded. Quote from photos: 0405 844 343.",
        "service_name": "Cavity sliding door unit installation",
        "og": "Cavity sliding door framed into the wall, sheeted and set. Text photos: 0405 844 343.",
        "photos": [
            {
                "src": "new-doorway-before-after.jpg",
                "alt": "Two photos stacked: top shows a new doorway with a cavity sliding door frame installed in a bedroom wall next to ducting; bottom shows the same doorway sheeted with plasterboard, set smooth, with skirting fitted",
                "caption": "Cavity sliding door framed into the wall, then sheeted, set and sanded.",
                "w": 1080,
                "h": 1350,
            }
        ],
        "faqs": [
            (
                "What is a cavity sliding door?",
                "It is a sliding door that disappears into a pocket in the wall, instead of swinging into the room. I frame the factory unit into a non-load-bearing wall, then sheet, set and sand the plaster around it.",
            ),
            (
                "Do I need to buy the door unit first?",
                "You can buy the cavity unit yourself, or ask me when you send photos and I will tell you what I need on site. Send photos of both sides of the wall and say whether you already have the unit.",
            ),
            (
                "Can this go in a load-bearing wall?",
                "No. I only install cavity units in non-load-bearing walls. A load-bearing wall needs an engineer or a builder first.",
            ),
        ],
        "body": """
<p>A cavity sliding door slides into a pocket inside the wall, so it does not swing into the room. I install the cavity unit in a non-load-bearing wall: frame it in, sheet both sides, set the joints and sand the plaster so the wall is ready for paint or for the door to be hung and finished.</p>
<p>This is the same kind of work as a new doorway, with the extra step of fitting the sliding unit into the frame. I do not install cavity units in load-bearing walls. If the wall has ducting, wiring or plumbing in the way, send photos of both sides so I can see whether there is room for the pocket.</p>
<p>Painting after the plaster work is available on request. The photo above is one of my jobs: the unit framed in, then the wall sheeted, set and sanded, with skirting fitted.</p>
<p>There is no published price for a cavity unit, because the wall, the size of the door and whether you already have the unit all change the job. Text 2–3 photos of both sides of the wall, your suburb and a short description to 0405 844 343 and I will send a quote by text, usually the same evening.</p>
""",
    },
    {
        "slug": "plaster-patching",
        "nav": "Plaster patching",
        "card_blurb": "Holes, cracks and dents in walls and ceilings, set and sanded. From $350 incl. GST.",
        "h1": "Plaster patching for walls and ceilings in Logan",
        "title": "Plaster patching for walls and ceilings in Logan | Logan Plaster Repairs",
        "description": "Plaster patching in Logan for holes, cracks and dents in walls and ceilings. Small hole from $350 incl. GST, materials included. Call or text photos: 0405 844 343.",
        "service_name": "Plaster patching for walls and ceilings",
        "og": "Holes, cracks and dents patched, set and sanded. Small hole from $350 incl. GST. Text photos: 0405 844 343.",
        "photos": [
            {
                "src": "ceiling-hole-before.jpg",
                "alt": "Open hole in a plasterboard ceiling with timber, ducting and wiring visible above",
                "caption": "A ceiling opening before it is patched.",
                "w": 750,
                "h": 1000,
            },
            {
                "src": "ceiling-patch-after.jpg",
                "alt": "Ceiling patches set with compound, ready for sanding",
                "caption": "Ceiling patches set and ready for sanding.",
                "w": 750,
                "h": 1000,
            },
            {
                "src": "wall-sanding-work.jpg",
                "alt": "Nick sanding a plastered wall section on a ladder, wearing a respirator",
                "caption": "Sanding a plastered section so it is even and ready for paint.",
                "w": 750,
                "h": 1000,
            },
        ],
        "faqs": [
            (
                "How much does a small hole cost?",
                "A small hole in a wall starts from $350 incl. GST, materials included. Larger patches, several holes, or ceiling work are quoted from photos.",
            ),
            (
                "Do you patch ceilings as well as walls?",
                "Yes. Holes, cracks and damaged sections in ceilings are cut back, patched or have a new piece of plasterboard fitted, then set and sanded.",
            ),
            (
                "What photos should I send?",
                "Send 2–3 photos: one close-up of the hole, crack or dent, and one from further back so I can see the wall or ceiling. Add your suburb and a short description, and text them to 0405 844 343.",
            ),
        ],
        "body": """
<p>A hole from a door handle, a crack in a corner, a dent in the wall, or a patch after an electrician or plumber has been in: this is the plaster repair I do most often. I cut back to sound plasterboard, patch it, then set and sand so the surface is even.</p>
<p>This covers holes, dents and cracks in walls and ceilings, door handle holes, and patching after other trades. If a larger section of board is broken, I cut that piece out and replace it rather than filling over damaged board. Ceilings are the same process, just slower, because the finish has to stay flat overhead.</p>
<p>A small hole in a wall starts from $350 incl. GST, materials included. Several holes, a ceiling patch, or a larger cut-out are quoted from photos. Painting after the plaster work — just the patched area, or the whole wall — is available on request.</p>
<p>Text 2–3 photos (one close-up, one from further back), your suburb and a short description to 0405 844 343. I send a price back by text, usually the same evening. I do not do same-day urgent call-outs.</p>
""",
    },
    {
        "slug": "cornice-and-kitchen-bulkheads",
        "nav": "Cornice and kitchen bulkheads",
        "card_blurb": "New cornice, cornice repairs, and bulkheads over kitchens, laundries and cupboards.",
        "h1": "Cornice and kitchen bulkheads in Logan",
        "title": "Cornice and kitchen bulkheads in Logan | Logan Plaster Repairs",
        "description": "Cornice installation and kitchen bulkheads in Logan: new cornice, repairs, and bulkheads over kitchens, laundries and cupboards. Quote from photos: 0405 844 343.",
        "service_name": "Cornice and kitchen bulkheads",
        "og": "Cornice and bulkheads for new kitchens, laundries and cupboards. Text photos: 0405 844 343.",
        "photos": [
            {
                "src": "laundry-bulkhead-before-after.jpg",
                "alt": "Two photos stacked: top shows a timber frame for a bulkhead built over laundry cupboards; bottom shows the same bulkhead sheeted with plasterboard, set and sanded",
                "caption": "Laundry bulkhead framed in timber, then sheeted, set and sanded.",
                "w": 1080,
                "h": 1350,
            },
            {
                "src": "ceiling-bulkhead-before-after.jpg",
                "alt": "Two photos stacked: top shows a timber bulkhead frame on a ceiling with a ducted air vent inside; bottom shows the same bulkhead sheeted with plasterboard and set",
                "caption": "Ceiling bulkhead around a duct, framed, sheeted and set.",
                "w": 1080,
                "h": 1350,
            },
            {
                "src": "wall-resheeted-new-cornice.jpg",
                "alt": "Wall resheeted with new plasterboard and set, with new cornice at the ceiling",
                "caption": "Wall resheeted and set, with new cornice.",
                "w": 1200,
                "h": 872,
            },
        ],
        "faqs": [
            (
                "Do you build bulkheads as well as fit cornice?",
                "Yes. I can build the timber frame, sheet it with plasterboard, fit the cornice, then set and sand the whole thing, including bulkheads over kitchens, laundries and cupboards, and bulkheads around ducts.",
            ),
            (
                "Can you match existing cornice?",
                "A short damaged length can often be cut out and replaced if that profile is still available. Send a clear photo of the existing cornice and the damaged section and I will tell you what is possible.",
            ),
            (
                "What photos should I send?",
                "Send photos of the kitchen, laundry or cupboard run, the ceiling line where the bulkhead or cornice will go, your suburb and a short description to 0405 844 343.",
            ),
        ],
        "body": """
<p>Cornice is the trim between the wall and the ceiling. A bulkhead is a boxed-down section of plaster, often built over a new kitchen, a laundry or a row of cupboards, or around a duct. I install new cornice, repair or replace damaged lengths, and build bulkheads from the timber frame through to set and sanded plaster.</p>
<p>On a new kitchen this usually means the bulkhead is built to the cupboards, the plasterboard is sheeted, the cornice is fitted, and the joints are set and sanded so a painter can go straight over it. Painting after the plaster work is available on request.</p>
<p>There is no single published price, because the length of cornice, the size of the bulkhead and whether a frame has to be built all change the job. A small hole in a wall starts from $350 incl. GST, materials included. For cornice or a bulkhead, text photos of the room, your suburb and a short description to 0405 844 343.</p>
""",
    },
    {
        "slug": "water-damage",
        "nav": "Water damage plaster repair",
        "card_blurb": "Water-damaged walls and ceilings repaired once the leak is fixed, then set and sanded.",
        "h1": "Water damage plaster repair in Logan",
        "title": "Water damage plaster repair in Logan | Logan Plaster Repairs",
        "description": "Water damage plaster repair in Logan for walls and ceilings, once the leak is fixed. Damaged plasterboard is cut out, replaced, set and sanded. Invoice work available. Call 0405 844 343.",
        "service_name": "Water damage plaster repair",
        "og": "Water-damaged walls and ceilings repaired once the leak is fixed. Text photos: 0405 844 343.",
        "photos": [],
        "faqs": [
            (
                "Can you patch it if the leak is still going?",
                "No. If water is still getting in, a new patch will fail. The leak needs to be fixed first. Then I cut out the damaged plasterboard, replace it, and set and sand it ready for paint.",
            ),
            (
                "Can you invoice for insurance?",
                "Yes. I can work on invoice for insurance and water damage jobs. Send photos first and you get a written price.",
            ),
            (
                "What photos should I send?",
                "Send 2–3 photos of the stain or the damaged board, one close-up and one from further back, your suburb, and a note on whether the leak has already been fixed, to 0405 844 343.",
            ),
        ],
        "body": """
<p>A brown stain on the ceiling, soft plasterboard, or a bubbling patch of paint usually means the board has to come out, not just be painted over. I repair water-damaged walls and ceilings once the leak itself has been fixed.</p>
<p>The damaged plasterboard is cut back to a sound edge, the wet or mould-damaged section is replaced, and the joints are set and sanded. That can be a small patch or a larger section, depending on how far the water has travelled. Painting after the plaster work is available on request.</p>
<p>I can work on invoice for insurance and water damage jobs. Send photos first and you get a written price. I do not do mould treatment as a separate service. If the leak is not yet repaired, say so when you text — I will tell you if it is too early to patch.</p>
<p>There is no published price for water damage, because the size of the damaged area changes the job. A small hole in a wall starts from $350 incl. GST, materials included. For a water stain or a soft ceiling, text 2–3 photos, your suburb and a short description to 0405 844 343. I reply by text, usually the same evening. No same-day urgent call-outs.</p>
""",
    },
    {
        "slug": "painting-after-plaster-repair",
        "nav": "Painting after plaster repair",
        "card_blurb": "Painting the patched area or the whole wall, on request, after my plaster work.",
        "h1": "Painting after plaster repair in Logan",
        "title": "Painting after plaster repair in Logan | Logan Plaster Repairs",
        "description": "Painting after plaster repair in Logan, on request: the patched area or the whole wall, after the plaster is set and sanded. Quote from photos: 0405 844 343.",
        "service_name": "Painting after plaster repair",
        "og": "Painting the patched area or the whole wall after plaster repair, on request. Text photos: 0405 844 343.",
        "photos": [
            {
                "src": "bulkhead-painted.jpg",
                "alt": "A plaster bulkhead and ceiling painted, with the door and floor protected",
                "caption": "Bulkhead and ceiling painted after the plaster work was set and sanded.",
                "w": 1200,
                "h": 900,
            }
        ],
        "faqs": [
            (
                "Do you paint as a standalone service?",
                "I paint on request after my plaster work: the patched area, or the whole wall, so the new plaster does not show. I am not a general house painter for rooms I have not plastered.",
            ),
            (
                "Should you paint only the patch or the whole wall?",
                "A patch on its own can still show, even with a careful colour match, because the sheen is different. Painting the whole wall, from corner to corner, usually gives a cleaner result. Send photos and I will say what I recommend.",
            ),
            (
                "What should I send for a quote?",
                "Send photos of the plaster work or the wall to be painted, your suburb, and say whether you want just the patched area or the whole wall. Text them to 0405 844 343.",
            ),
        ],
        "body": """
<p>After a patch, a new doorway or a bulkhead, the plaster is set and sanded first. Painting can come next, on request: just the patched area, or the whole wall from corner to corner, so the repair does not show once it is dry.</p>
<p>A fresh patch often needs a sealer on the new compound before the colour coats, otherwise the spot can flash when the light hits it. I can colour-match at the trade counter from a sample of the existing paint. I do not advertise house painting as a separate business — this is painting after my plaster work, when you ask for it.</p>
<p>There is no published painting price, because the size of the wall and whether it is one patch or the whole surface change the job. A small hole in a wall, for the plaster work itself, starts from $350 incl. GST, materials included. For painting after a repair, text photos, your suburb and a short description to 0405 844 343 and I will quote the painting as well.</p>
""",
    },
]

FAQ = [
    (
        "How much does a plaster repair cost?",
        "A small hole in a wall starts from $350 incl. GST, materials included. Other jobs are quoted from photos, because size, height and access change the work. Text 2–3 photos (one close-up, one from further back), your suburb and a short description to 0405 844 343 and you get a price back by text.",
    ),
    (
        "Do prices include GST?",
        "Yes. Prices on this site include GST. A small hole in a wall starts from $350 incl. GST, materials included. Other jobs are quoted from photos, also incl. GST.",
    ),
    (
        "Do you fix water damaged ceilings and walls?",
        "Yes. Once the leak is fixed, the damaged plasterboard is cut out and replaced, from a small patch to a larger section, then set and sanded. Painting after the plaster work is available on request.",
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
        "Do you install cornice and kitchen bulkheads?",
        "Yes. New cornice and cornice repairs, and bulkheads over kitchens, laundries and cupboards, from the timber frame to plasterboard, set and sanded.",
    ),
    (
        "Do you paint?",
        "Yes, on request, after my plaster work: the patched area or the whole wall. I am not a general house painter for rooms I have not plastered. Send photos and I will quote the painting with the plaster work.",
    ),
    (
        "Do you treat termites?",
        "No. Termite treatment is pest control. After the area has been treated, I can repair the wall lining, damaged studs and plaster on a small non-load-bearing section.",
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
        "Based in Eagleby. Servicing " + AREA_LIST_TEXT,
    ),
    (
        "How do I get a quote?",
        "Text 2–3 photos, your suburb and a short description of the job to 0405 844 343, or use the photo form on the website. I send a price back by text, usually the same evening.",
    ),
]


def area_ld():
    return [{"@type": "Place", "name": n} for n in AREA_SERVED]


def business_ld(page_url: str) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": ["HomeAndConstructionBusiness", "LocalBusiness"],
        "@id": f"{SITE}/#business",
        "name": "Logan Plaster Repairs",
        "url": SITE + "/",
        "telephone": PHONE_TEL,
        "image": f"{SITE}/assets/media-wall-fireplace-tv-niche.jpg",
        "description": "Plasterer in Logan, QLD: plaster patching, water damage, cornice and kitchen bulkheads, cavity sliding doors, new doorways, termite and rotten stud repairs on small non-load-bearing sections, and painting after plaster repair on request. Small hole in a wall from $350 incl. GST, materials included. Free quote from photos.",
        "priceRange": "From $350 incl. GST",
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


def faq_ld(items=None) -> dict:
    items = items or FAQ
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in items
        ],
    }


def scripts(*objs: dict) -> str:
    return "\n".join(
        '<script type="application/ld+json">'
        + json.dumps(o, ensure_ascii=False, indent=1)
        + "</script>"
        for o in objs
    )


def head(title: str, description: str, canonical: str, og: str, depth: int, ld: str) -> str:
    prefix = "../" * depth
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
<meta property="og:image" content="{SITE}/assets/media-wall-fireplace-tv-niche.jpg">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta name="theme-color" content="#0f766e">
<link rel="stylesheet" href="{prefix}css/site.css">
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


def figures(photos: list, depth: int) -> str:
    if not photos:
        return ""
    p = "../" * depth
    bits = []
    for ph in photos:
        bits.append(
            f'<figure class="pagephoto"><img src="{p}assets/{ph["src"]}" width="{ph["w"]}" height="{ph["h"]}" alt="{ph["alt"]}"><figcaption>{ph["caption"]}</figcaption></figure>'
        )
    return "\n".join(bits) + "\n"


def faq_html(items: list) -> str:
    return "\n".join(
        f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items
    )


def page(path: str, title: str, description: str, og: str, depth: int, crumbs: str, h1: str, inner: str, ld_objs: list, photos=None) -> str:
    url = SITE + path
    return (
        head(title, description, url, og, depth, scripts(*ld_objs))
        + "<body>\n"
        + nav(depth)
        + "<main>\n"
        + '<div class="hero"><div class="w">\n'
        + crumbs
        + f"<h1>{h1}</h1>\n"
        + figures(photos or [], depth)
        + ctas("../" * depth)
        + "</div></div>\n"
        + f'<section><div class="w prose">\n{inner}\n</div></section>\n'
        + "</main>\n"
        + footer(depth)
        + sticky()
        + tracking()
        + "</body></html>\n"
    )


def write(rel: str, content: str) -> None:
    dest = Path(rel)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content, encoding="utf-8")
    print("wrote", dest)


def more_services(current: str) -> str:
    links = [
        f'<a href="../{s["slug"]}/">{s["nav"]}</a>'
        for s in SERVICES
        if s["slug"] != current
    ]
    return "<p>Related services: " + " &middot; ".join(links) + ' &middot; <a href="../../areas/">Areas</a></p>'


def service_index() -> str:
    url = SITE + "/services/"
    items = "\n".join(
        f'<a class="svccard" href="{s["slug"]}/"><h3>{s["nav"]}</h3><p>{s["card_blurb"]}</p></a>'
        for s in SERVICES
    )
    inner = f"""<p>{PRICE} Other jobs: free quote from photos. You deal with me, Nick, from the first photo to the finished job.</p>
<div class="svcgrid">
{items}
</div>
<p><a href="../areas/">Suburbs I cover</a> &middot; <a href="../faq/">Questions and prices</a></p>
"""
    crumbs = '<p class="crumbs"><a href="../">Home</a> &rsaquo; Services</p>\n'
    return page(
        "/services/",
        "Plastering services in Logan | Logan Plaster Repairs",
        "Plaster patching, water damage, cornice and kitchen bulkheads, cavity sliding doors, new doorways, termite and rot repairs, and painting after plaster work in Logan. From $350 incl. GST. Call 0405 844 343.",
        "Plastering services in Logan. Text photos for a quote: 0405 844 343.",
        1,
        crumbs,
        "Plastering services in Logan",
        inner,
        [business_ld(url)],
    )


def areas_page() -> str:
    url = SITE + "/areas/"
    names = [n.replace(", QLD", "") for n in AREA_SERVED]
    listed = ", ".join(names[:-1]) + " and " + names[-1]
    svc_links = " &middot; ".join(
        f'<a href="../services/{s["slug"]}/">{s["nav"]}</a>' for s in SERVICES
    )
    inner = f"""<p>Logan Plaster Repairs is based in Eagleby, in Logan City, south of Brisbane. I travel to jobs across Logan and nearby northern Gold Coast suburbs. You deal with me, Nick, and the work is the same wherever it is: plastering, then set and sanded, with painting after the repair available on request.</p>
<p>Suburbs I cover: {listed}. I also take nearby Logan and northern Gold Coast jobs when they are a sensible drive from Eagleby.</p>
<p>{PRICE} Other jobs: free quote from photos, sent to {PHONE_SHOW}.</p>
<p>Services: {svc_links}</p>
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
    inner = f"""<p>Short answers about price, GST, what I repair, and how to get a quote. If your question is about a specific job, send photos to {PHONE_SHOW}.</p>
{faq_html(FAQ)}
<p class="maps">Find Logan Plaster Repairs on <a href="{MAPS}">Google</a>.</p>
"""
    crumbs = '<p class="crumbs"><a href="../">Home</a> &rsaquo; Questions</p>\n'
    return page(
        "/faq/",
        "Questions and prices | Logan Plaster Repairs",
        "Prices and questions for Logan Plaster Repairs: small hole from $350 incl. GST, materials included, suburbs, insurance work, painting after plaster repair. Call 0405 844 343.",
        "Questions and prices for plaster repairs in Logan. Text photos: 0405 844 343.",
        1,
        crumbs,
        "Questions and prices",
        inner,
        [business_ld(url), faq_ld()],
    )


def main() -> None:
    write("services/index.html", service_index())
    write("areas/index.html", areas_page())
    write("faq/index.html", faq_page())
    for s in SERVICES:
        url = f"{SITE}/services/{s['slug']}/"
        crumbs = f'<p class="crumbs"><a href="../../">Home</a> &rsaquo; <a href="../">Services</a> &rsaquo; {s["nav"]}</p>\n'
        faqs = s["faqs"]
        inner = s["body"] + "<h2>Questions</h2>\n" + faq_html(faqs) + "\n" + more_services(s["slug"])
        html = page(
            f"/services/{s['slug']}/",
            s["title"],
            s["description"],
            s["og"],
            2,
            crumbs,
            s["h1"],
            inner,
            [business_ld(url), service_ld(s, url), faq_ld(faqs)],
            photos=s["photos"],
        )
        write(f"services/{s['slug']}/index.html", html)


if __name__ == "__main__":
    main()
