#!/usr/bin/env python3
"""Generate service, areas and FAQ pages for Logan Plaster Repairs. Run from the site root."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

SITE = "https://nickau2020.github.io/logan-plaster"
PHONE_TEL = "+61405844343"
PHONE_SMS = "0405844343"
PHONE_SHOW = "0405 844 343"
MAPS = "https://maps.app.goo.gl/D4CAAuakdiNui2dQ9"
SAME_AS_PROFILES = [
    "https://www.localsearch.com.au/profile/logan-plaster-repairs/cmvxg36dh000102jmg88w4phr",
    "https://firmania.biz/eagleby/logan-plaster-repairs-2049160",
    "https://www.hotfrog.com.au/company/AaGVt8sjcW-V1d1v82iaAQ/logan-plaster-repairs/eagleby/painting-plastering",
    "https://www.cylex-australia.com/company/logan-plaster-repairs-25191137.html",
]
SMS_BODY = (
    "Hi%20Nick%2C%20I%20need%20a%20plaster%20repair%20in%20%5Bsuburb%5D.%20Job%20details%3A%20%5Bbrief%20description%5D."
    "%20%28Please%20attach%202-3%20photos%20of%20the%20damage%29"
)
SMS_HREF = f"sms:{PHONE_SMS}?&body={SMS_BODY}"
ABN = "ABN 41 672 072 518. Insured."
PRICE = "Small hole in a wall from $350, materials included."
PAINT_LINE = "Need painting after the repair? I can pass on the number of a local painter I trust."
EXAMPLE_CAPTION = "Example photo."

BIZ_DESC = (
    "Plasterer in Logan, QLD: plaster patching and hole in wall repair, water-damaged and sagging ceilings, "
    "water damage wall repairs, patching after electricians, plumbers and aircon installers, inspection holes, "
    "end of lease and pre-sale plaster repairs, cornice and kitchen bulkheads, new doorways, and termite and "
    "rotten stud repairs on small non-load-bearing sections. Small hole in a wall from $350, "
    "materials included. Free quote from photos."
)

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
    "Rochedale, QLD",
    "Rochedale South, QLD",
    "Eight Mile Plains, QLD",
    "Wishart, QLD",
    "Mansfield, QLD",
    "Sunnybank, QLD",
    "Sunnybank Hills, QLD",
    "Runcorn, QLD",
    "Kuraby, QLD",
    "Underwood, QLD",
    "Slacks Creek, QLD",
    "Woodridge, QLD",
    "Kingston, QLD",
    "Meadowbrook, QLD",
    "Tanah Merah, QLD",
    "Carbrook, QLD",
    "Bannockburn, QLD",
    "Bahrs Scrub, QLD",
    "Crestmead, QLD",
    "Regents Park, QLD",
    "Boronia Heights, QLD",
    "Park Ridge, QLD",
    "Heritage Park, QLD",
    "Hillcrest, QLD",
    "Berrinba, QLD",
    "Redland Bay, QLD",
    "South Brisbane, QLD",
]

AREA_GROUPS = [
    (
        "Around Eagleby and Beenleigh",
        ["Eagleby", "Beenleigh", "Bethania", "Edens Landing", "Holmview", "Mount Warren Park", "Windaroo", "Bannockburn", "Bahrs Scrub"],
    ),
    (
        "Loganholme and eastern Logan",
        ["Loganholme", "Tanah Merah", "Shailer Park", "Daisy Hill", "Cornubia", "Carbrook"],
    ),
    (
        "Central and northern Logan",
        ["Logan Central", "Woodridge", "Kingston", "Loganlea", "Meadowbrook", "Waterford", "Marsden", "Slacks Creek", "Underwood", "Springwood"],
    ),
    (
        "Western and southern Logan",
        ["Browns Plains", "Crestmead", "Regents Park", "Berrinba", "Heritage Park", "Hillcrest", "Boronia Heights", "Park Ridge", "Logan Reserve"],
    ),
    (
        "South Brisbane",
        ["Rochedale", "Rochedale South", "Eight Mile Plains", "Wishart", "Mansfield", "Sunnybank", "Sunnybank Hills", "Runcorn", "Kuraby"],
    ),
    (
        "Redland City",
        ["Redland Bay"],
    ),
    (
        "Northern Gold Coast",
        ["Yatala", "Ormeau", "Coomera"],
    ),
]


def join_names(names: list) -> str:
    return ", ".join(names[:-1]) + " and " + names[-1]


AREA_LIST_TEXT = (
    "Eagleby, Beenleigh, Bethania, Edens Landing, Holmview, Mount Warren Park, Windaroo, Bannockburn, Bahrs Scrub, "
    "Loganholme, Tanah Merah, Shailer Park, Daisy Hill, Cornubia, Carbrook, Logan Central, Woodridge, Kingston, "
    "Loganlea, Meadowbrook, Waterford, Marsden, Slacks Creek, Underwood, Springwood, Browns Plains, Crestmead, "
    "Regents Park, Berrinba, Heritage Park, Hillcrest, Boronia Heights, Park Ridge and Logan Reserve, "
    "plus South Brisbane suburbs Rochedale, Rochedale South, Eight Mile Plains, Wishart, Mansfield, Sunnybank, "
    "Sunnybank Hills, Runcorn and Kuraby, northern Gold Coast suburbs Yatala, Ormeau and Coomera, Redland Bay in Redland City, "
    "and nearby Logan suburbs."
)

# Homepage and services index use this order (conversion first, then trade and property leads).
SERVICES = [
    {
        "slug": "plaster-patching",
        "nav": "Plaster patching",
        "card_blurb": "Holes, cracks and dents in walls and ceilings, set and sanded. From $350.",
        "h1": "Plasterboard Repair and Hole in Wall Repair in Logan",
        "title": "Plasterboard Repair and Hole in Wall Repair in Logan | Logan Plaster Repairs",
        "description": "Plasterboard repair and hole in wall repair in Logan, including door handle and punched holes. Small hole from $350, materials included. Call 0405 844 343.",
        "service_name": "Plaster patching and hole in wall repair",
        "og": "Plaster patching and hole in wall repair in Logan. Quote from photos: 0405 844 343.",
        "photos": [
            {
                "src": "wall-sanding-work.jpg",
                "alt": "Nick sanding a plastered wall section on a ladder, wearing a respirator",
                "caption": "Sanding a plastered section so it is even and ready for paint.",
                "w": 750,
                "h": 1000,
            }
        ],
        "video": {
            "src": "wall-hole-patch-logan.mp4",
            "poster": "wall-hole-patch-logan.jpg",
            "caption": "Wall hole patch in Logan: cut out, new plasterboard, set and sanded \u2014 28 s.",
            "title": "Plaster wall repair, hole in wall patch in Logan: cut out, new plasterboard, set and sanded (28 s video)",
            "narrow": True,
            "w": 720,
            "h": 1280,
            "ld": {
                "name": "Wall hole patch in Logan: plaster wall repair process",
                "description": "28-second video of a plaster wall repair in Logan: a hole in a plaster wall is cut out, a new plasterboard piece is fitted, then two base coats (first with FibaFuse tape over the joints, then a second base coat), topcoat, hand sanding and vacuum clean-up, leaving a smooth finished wall.",
                "uploadDate": "2026-12-08T17:49:58+10:00",
                "duration": "PT28S",
            },
        },
        "extra_videos": [
            {
                "src": "wardrobe-removal-plaster-repair.mp4",
                "poster": "wardrobe-removal-plaster-repair.jpg",
                "caption": "Gyprock wall repair after built in wardrobe removal: new plasterboard on the wall and ceiling, top coat, sanding and the painted finish — 18 s.",
                "title": "Plaster and Gyprock wall repair after built in wardrobe removal: wall and ceiling repairs (18 s video)",
                "narrow": True,
                "w": 720,
                "h": 1280,
                "sound": True,
                "ld": {
                    "name": "Gyprock repair after built in wardrobe removal: wall and ceiling repairs",
                    "description": "18-second video of a Gyprock wall repair and Gyprock ceiling repair after built in wardrobe removal. The video shows the built-in wardrobe before removal, the exposed wall after the wardrobe was removed, new plasterboard, plaster repair with top coat, sanding and the painted finish.",
                    "uploadDate": "2026-12-31T08:19:02+10:00",
                    "duration": "PT18S"
                }
            },
        ],
        "faqs": [
            (
                "How much does a plaster repair cost?",
                "A small hole in a wall starts from $350, materials included. Larger patches, several holes, or ceiling work are quoted from photos.",
            ),
            (
                "Do you patch ceilings as well as walls?",
                "Yes. Holes, cracks and damaged sections in ceilings are cut back, patched or have a new piece of plasterboard fitted. Then I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand. If the ceiling is water-stained or sagging, that is a different job — see the water-damaged ceiling page.",
            ),
            (
                "How do I get a plaster repair quote?",
                "Text 2–3 photos (one close-up, one from further back), your suburb and a short description to 0405 844 343. I send a quote by text, usually the same evening.",
            ),
        ],
        "body": """
I do plasterboard repair around Logan. A hole from a door handle, a punched hole, a crack in a corner, a dent, or a plaster patch after a shelf came off: this is the plaster repair I do most often. Every hole in wall repair starts with cutting back to sound plasterboard (also called gyprock). Then I patch the hole, set and sand so the wall or ceiling is even.
<h2>Common jobs</h2>
<ul>
<li>Door handle holes: a door swings open and the handle goes into or through the plasterboard.</li>
<li>Punched or knocked holes: plasterboard broken by a knock from furniture or by an accidental impact.</li>
<li>Holes after an electrician: openings left after fitting or moving power points, switches or cables. See also <a href="../after-electricians-plumbers-aircon/">patching after electricians, plumbers and aircon</a>.</li>
<li>Holes after TV bracket removal: screw holes or damaged plasterboard left when a TV bracket comes off the wall.</li>
</ul>
<p>Below is one of my wall patch repairs in <a href="../../projects/wall-patch-repair-logan-reserve/">Logan Reserve</a>, before the repair and after sanding.</p>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:0 0 18px">
<figure class="pagephoto"><img src="../../assets/wall-patch-repair-logan-reserve-before.webp" width="900" height="1200" loading="lazy" alt="Before: damaged plasterboard wall marked out for a patch repair in Logan Reserve, QLD"><figcaption>Before: damaged plasterboard wall in Logan Reserve.</figcaption></figure>
<figure class="pagephoto"><img src="../../assets/wall-patch-repair-logan-reserve-after.webp" width="900" height="1200" loading="lazy" alt="After: plasterboard wall patch repair in Logan Reserve sanded smooth"><figcaption>After: the same wall patch, sanded smooth.</figcaption></figure>
</div>
<figure class="pagephoto" style="max-width:720px;margin:18px auto"><img src="../../assets/plasterboard-repair-wishart-before-after.webp" width="1200" height="1200" loading="lazy" alt="Plasterboard repair in Wishart: wall opening behind a toilet after plumbing work, before and after"><figcaption>Wishart: wall behind the toilet after plumbing work, before and after the plasterboard repair.</figcaption></figure>
<figure class="pagephoto" style="max-width:720px;margin:18px auto"><img src="../../assets/hole-in-wall-repair-before-after.webp" width="1200" height="1200" loading="lazy" alt="Hole in Wall Repair in Logan – before and after plasterboard patch"><figcaption>Hole in wall repair – before and after.</figcaption></figure>
<h2>How much does a plaster repair cost?</h2>
<p>A small hole in a wall starts from $350, materials included. Several holes, a larger cut-out or a ceiling patch are quoted from photos — I do not publish one price for those, because the size of the damage changes the work. Text 2–3 photos, your suburb and a short description to 0405 844 343 and I will send a quote by text, usually the same evening. If the job is a straightforward patch, I can often book it in the same week when the diary allows. I do not do same-day urgent call-outs.</p>
<h2>How the job runs</h2>
<p>I protect the floor, cut back to a clean edge, fit a patch or a new piece of board if the hole is large, then apply two base coats (first with FibaFuse tape over the joints, then a second base coat). After the top coat, I sand the repair flush. Small jobs are welcome: one hole, a few cracks, or a list of patches around the house in one visit. For holes left by an electrician, plumber or aircon installer, or for end of lease and pre-sale work, there are separate pages so you can send the right photos first time.</p>
""",
    },
    {
        "slug": "after-electricians-plumbers-aircon",
        "nav": "After electricians, plumbers and aircon",
        "card_blurb": "Downlight holes, power points, cable runs, pipe holes, and aircon pipe or bracket holes, patched and sanded.",
        "h1": "Plaster patching after electricians, plumbers and aircon installers in Logan",
        "title": "Plaster patching after electricians, plumbers and aircon installers in Logan | Logan Plaster Repairs",
        "description": "Patch downlight holes, power points, cable runs, pipe holes and aircon openings in Logan, for trades and their clients. Quote from photos or a call: 0405 844 343. Work on invoice for trades.",
        "service_name": "Plaster patching after electricians, plumbers and aircon installers",
        "og": "Downlight holes, pipe holes and aircon openings patched in Logan. Call or text photos: 0405 844 343.",
        "photos": [
            {
                "src": "ceiling-repair-access-opening-before-after.webp",
                "alt": "Ceiling repair after trades – access opening before and after",
                "caption": "Ceiling opened for access to wiring and ducting – before and after patching.",
                "w": 1080,
                "h": 1080,
            },
        ],
        "faqs": [
            (
                "Can you come the same day?",
                "I do not promise same-day call-outs. Call or text photos and I reply quickly, usually the same evening. Straightforward patches can often be booked in the same week when the diary allows.",
            ),
            (
                "Do you invoice electricians, plumbers and aircon installers?",
                "Yes. I can work on invoice for trades, and I also take jobs from their clients. Send photos or call 0405 844 343 and I will send a written quote.",
            ),
            (
                "The downlight hole is too big, or in the wrong place. Can you patch that?",
                "Yes. I close a downlight hole that was cut too big or in the wrong place, and I also patch power point cut-outs, cable runs, pipe holes, and aircon pipe or bracket holes. Send a close-up and a wider photo so I can quote.",
            ),
        ],
        "body": """
<p>When an electrician, plumber or aircon installer has been in, they often leave a hole that still needs a plasterer: a downlight hole in the wrong place, a downlight hole cut too big, a power point opening, a cable run, a pipe hole, or an aircon pipe and bracket hole. I patch those holes in Logan for the trades themselves and for their clients.</p>
<h2>What I patch after other trades</h2>
<p>For a ceiling opening I cut back to a sound edge and fit a backing piece or a new section of plasterboard. Then I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), followed by the top coat and sanding, so the surface is flat. Wall pipe holes and power point cut-outs are the same idea at a smaller scale. If the trade still has to finish a fitting, tell me when you send photos so I leave the right opening.</p>
<h2>Typical damage I repair after other trades</h2>
<p>These photos show typical examples of damage before repair.</p>
<h3>Patching after electricians</h3>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:0 0 18px">
<figure class="pagephoto"><img src="../../assets/ceiling-damage-after-electrician-downlight-hole-1.webp" width="750" height="1000" loading="lazy" alt="Patching after electricians – downlight hole in ceiling with exposed cables, next to another circular opening"><figcaption>Typical damage after an electrician: downlight hole cut in the wrong place – I patch holes like this.</figcaption></figure>
<figure class="pagephoto"><img src="../../assets/ceiling-damage-after-electrician-downlight-hole-2.webp" width="750" height="1000" loading="lazy" alt="Patching after electricians – downlight hole in ceiling above a window, next to a second circular cut-out"><figcaption>Typical damage after an electrician: downlight hole cut in the wrong place – I patch holes like this.</figcaption></figure>
</div>
<h3>Patching after plumbers</h3>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:12px;margin:0 0 18px">
<figure class="pagephoto"><img src="../../assets/wall-damage-after-plumber-1.webp" width="750" height="1000" loading="lazy" alt="Patching after plumbers – plasterboard wall cut-outs around plumbing pipes near the floor"><figcaption>Typical damage after a plumber: plasterboard cut out around pipes – I repair these.</figcaption></figure>
<figure class="pagephoto"><img src="../../assets/wall-damage-after-plumber-2.webp" width="750" height="1000" loading="lazy" alt="Patching after plumbers – wider view of holes in a plasterboard wall around three plumbing pipes"><figcaption>Typical damage after a plumber: plasterboard cut out around pipes – I repair these.</figcaption></figure>
<figure class="pagephoto"><img src="../../assets/wall-damage-after-plumber-3.webp" width="750" height="1000" loading="lazy" alt="Patching after plumbers – rectangular opening in a plasterboard wall exposing plumbing pipes and hoses"><figcaption>Typical damage after a plumber: plasterboard cut out around pipes – I repair these.</figcaption></figure>
</div>
<h2>Quotes, call-outs and invoices for trades</h2>
<p>Call or text photos to 0405 844 343. I reply quickly, usually the same evening, and I can work on invoice for trades. I do not promise same-day call-outs. A small hole in a wall starts from $350, materials included. Several holes or a larger ceiling opening are quoted from the photos you send.</p>
""",
    },
    {
        "slug": "inspection-holes",
        "nav": "Inspection holes",
        "card_blurb": "Closing holes left by building, pest and structural inspectors, then set and sanded.",
        "h1": "Inspection hole plaster repair in Logan",
        "title": "Inspection hole plaster repair in Logan | Logan Plaster Repairs",
        "description": "Plaster repair of inspection holes in Logan after building, pest and structural inspectors. Quote from photos: 0405 844 343.",
        "service_name": "Inspection hole plaster repair",
        "og": "Inspection holes patched after building, pest or structural inspections in Logan. Text photos: 0405 844 343.",
        "photos": [],
        "faqs": [
            (
                "Do you do the inspection itself?",
                "No. Building, pest and structural inspections stay with the inspector. I come in afterwards and close the hole they made.",
            ),
            (
                "Can you make the wall look even again?",
                "Yes. I back or frame the opening if needed and sheet it. Then I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand so the wall or ceiling is even and ready for paint.",
            ),
            (
                "What should I send for a quote?",
                "Send 2–3 photos of the inspection hole, one close-up and one from further back, your suburb, and a note on whether the inspector has finished, to 0405 844 343.",
            ),
        ],
        "body": """
<p>Building, pest and structural inspectors sometimes cut a hole to look at the frame, the subfloor or a wet area. Once they have finished, that inspection hole still needs a plasterer. I close those openings in Logan: I back or frame the patch if needed and sheet it. Then I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand so the wall or ceiling is even again.</p>
<h2>What I do, and what I do not do</h2>
<p>I do not carry out the inspection, and I do not treat termites or write a pest report. If an inspector has opened a wall to check for termite or rot damage and the timber then needs a small repair, that is a separate page. This page is only the hole they left behind.</p>
<h2>How to get a quote</h2>
<p>Text photos of the hole, your suburb and a short description to 0405 844 343. I send a quote by text, usually the same evening. A small hole in a wall starts from $350, materials included. A larger cut-out is quoted from the photos. I do not do same-day urgent call-outs.</p>
""",
    },
    {
        "slug": "end-of-lease-and-pre-sale",
        "nav": "End of lease and pre-sale",
        "card_blurb": "Plaster repairs for tenants moving out, real estate agents, property managers, landlords and owners before a sale.",
        "h1": "End of lease and pre-sale plaster repairs in Logan",
        "title": "End of lease and pre-sale plaster repairs in Logan | Logan Plaster Repairs",
        "description": "End of lease and pre-sale plaster repairs in Logan for real estate agents, property managers, landlords, tenants moving out and owners before a sale. Quote from photos: 0405 844 343.",
        "service_name": "End of lease and pre-sale plaster repairs",
        "og": "End of tenancy and pre-sale plaster repairs in Logan. Text photos: 0405 844 343.",
        "photos": [
            {
                "src": "examples/example-end-of-lease-nails.jpg",
                "alt": "Example photo of nails left in a painted wall",
                "caption": "Example photo.",
                "w": 1000,
                "h": 1333,
                "example": True,
            }
        ],
"faqs": [
            (
                "Can a real estate agent or property manager book this?",
                "Yes. Agents, property managers and landlords can send photos for a written quote, and I can work on invoice. Tenants moving out, and owners getting a house ready for sale, are welcome to contact me directly as well.",
            ),
            (
                "I am moving out soon. How quickly can you come?",
                "I do not promise same-day call-outs. Text photos and I reply, usually the same evening. Straightforward end of tenancy patches can often be booked in the same week when the diary allows.",
            ),
            (
                "What photos should I send?",
                "Send 2–3 photos of each damaged wall or ceiling, your suburb, and a short note on the handover or sale date, to 0405 844 343.",
            ),
        ],
        "body": """
<p>End of lease repairs and pre-sale plaster work are usually a list of small jobs: picture-hook holes, a door-handle hole, dents, or a patch after a TV or shelf came off. Real estate agents, property managers, landlords, tenants moving out and owners preparing a house for sale all use this kind of work so the walls look tidy for an exit inspection or a viewing.</p>
<h2>Who this is for</h2>
<p>If you manage rentals in Logan, send photos and I will send a written quote you can keep on file. If you are a tenant getting the place ready to hand back, or an owner getting a house ready to sell, the same process applies. I patch the plaster. For plasterboard joints, I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), followed by the top coat. Then I sand the repair, ready for paint. I do not give advice on bonds or fair wear and tear — that stays between you, the agent and the tenancy rules.</p>
<h2>Cost and timing</h2>
<p>A small hole in a wall starts from $350, materials included. A list of patches around the house is quoted from photos, as one visit is usually cheaper than booking each hole on its own. Text 2–3 photos, your suburb and the handover or sale date to 0405 844 343. I reply by text, usually the same evening.</p>
""",
    },
    {
        "slug": "ceiling-water-damage",
        "nav": "Water-damaged and sagging ceilings",
        "card_blurb": "Water stains, soft or sagging ceilings, storm damage and mould-affected plasterboard, repaired once the leak is fixed, often by replacing the sheet.",
        "h1": "Water-damaged and sagging ceiling repair in Logan",
        "title": "Water-damaged and sagging ceiling repair in Logan | Logan Plaster Repairs",
        "description": "Water-damaged and sagging ceiling repair in Logan: storm, roof, pipe and aircon leaks, glue failure, mould-affected plasterboard. Leak fixed first. Call 0405 844 343.",
        "service_name": "Water-damaged and sagging ceiling repair",
        "og": "Water stain, sagging or water-damaged ceiling repair in Logan, including storm damage and glue failure. Quote from photos: 0405 844 343.",
        "photos": [
            {
                "src": "living-room-ceiling-resheeted.jpg",
                "alt": "A living room ceiling resheeted with new plasterboard and set at the joints and screws",
                "caption": "A living room ceiling resheeted and set, the usual finish after damaged sheets are replaced.",
                "w": 912,
                "h": 1200,
            }
        ],
        "faqs": [
            (
                "Can you patch the ceiling if the leak is still going?",
                "No. If water is still getting in, a new sheet will fail. The leak needs to be fixed first. Then I cut out the damaged plasterboard and replace it. I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand it.",
            ),
            (
                "Will insurance cover a water-damaged ceiling?",
                "I cannot promise that, and I do not decide your claim. I can send a written quote from photos and work on invoice for an insurance claim. Cover stays with your insurer and your policy — sudden damage is often treated differently from a slow leak you could have noticed.",
            ),
            (
                "Is a sagging ceiling dangerous?",
                "It can be. A wet ceiling sheet can sag under its own weight, and it may come down. If the ceiling is bulging or sagging, keep people out of the room and send photos to 0405 844 343. A flat water stain is less urgent, but the board behind it may still need to be replaced.",
            ),
            (
                "Can a ceiling sag without a leak?",
                "Yes. Older plasterboard ceilings were often glued to the timber, and the glue can fail over time, so the sheet drops away from the joists or trusses. Popped nails can show at the fixing points. I check whether the sheets can be fixed back or need replacing, and I can replace cornice that has come away with them.",
            ),
            (
                "Do you repair ceilings damaged by storms?",
                "Yes, the plasterboard part. Once the roof is repaired and the ceiling is dry, I cut out and replace the storm-damaged plasterboard and cornice. Then I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand it ready for paint. Roof repairs stay with a roofer.",
            ),
            (
                "Do you replace mould-affected ceiling plasterboard?",
                "Yes, once the leak or damp problem is fixed. I cut out and replace the mould-affected plasterboard, apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand it, ready for paint. I do not do mould remediation, mould testing or mould treatment.",
            ),
            (
                "Which suburbs do you cover for ceiling repairs?",
                "I am based in Eagleby and repair ceilings across Logan and South Brisbane, including Beenleigh, Bethania, Edens Landing, Holmview, Loganholme, Tanah Merah, Waterford, Loganlea, Meadowbrook, Marsden, Logan Central, Woodridge, Kingston, Slacks Creek, Underwood, Springwood, Shailer Park, Daisy Hill, Browns Plains, Crestmead and Logan Reserve, plus Rochedale, Eight Mile Plains, Wishart, Sunnybank and nearby suburbs, as well as Redland Bay in Redland City.",
            ),
        ],
        "body": """
<p>A brown water stain on the ceiling, a soft or bubbling patch, or a sagging ceiling usually means the plasterboard has taken on water. This is a different job from a water-damaged wall. A wet ceiling sheet can sag under its own weight, so it usually cannot just be filled. The damaged board is cut out and a new sheet is fitted, and wet insulation above often has to come out as well. A water stain can also show through paint if the damaged board is left in place.</p>
<h2>How the repair runs, after the leak is fixed</h2>
<p>I only start once the leak itself has been repaired. Then I cut back to a sound edge and replace the damaged plasterboard. I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand the ceiling flat. If the ceiling is visibly sagging or bulging, keep people out of the room and send photos first so I can tell you what I see.</p>
<p>For other ceiling problems, see <a href="../ceiling-repairs/">ceiling repairs in Logan and Brisbane's southside</a>, including ceiling cracks, joint re-taping and sagging ceilings.</p>
<h2>Where the water comes from</h2>
<p>Water usually reaches a ceiling from a roof leak, often after a storm, from a leaking pipe or bathroom upstairs, or from an air conditioning unit. I do not repair roofs, plumbing or air conditioning. Once the leak is fixed, I replace the water-damaged plasterboard and any damaged cornice, and leave the ceiling set and sanded, ready for paint.</p>
<h2>Sagging ceilings from glue failure and popped nails</h2>
<p>Not every sagging ceiling is caused by water. Older plasterboard ceilings were often glued to the underside of the ceiling joists or the bottom chord of the roof trusses, and over time that glue can fail, so the sheet drops away from the timber. Popped nails can show at the fixing points, and the cornice can crack or pull away where it meets the wall. If the sheets are still sound, they may be able to be fixed back. If they are soft, broken or will not hold, they are replaced, and cornice that has come away is replaced as well. Send photos of the sagging area and of any popped nails, and I will tell you what I see.</p>
<h2>Mould-affected ceiling plasterboard</h2>
<p>After a leak, plasterboard can show mould. Once the leak or damp problem is fixed, I cut out and replace the mould-affected plasterboard. I do not do mould remediation, mould testing or mould treatment.</p>
<h2>Storm-damaged ceilings</h2>
<p>Storms can damage a ceiling through a roof leak or broken roof tiles. Once the roof is repaired and the ceiling is dry, I cut out and replace the damaged plasterboard and cornice. Then I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand it ready for paint. Roof repairs stay with a roofer.</p>
<h2>Ceiling repairs around Logan</h2>
<p>I am based in Eagleby and repair water-damaged and sagging ceilings across Logan and South Brisbane, including Beenleigh, Bethania, Edens Landing, Holmview, Loganholme, Tanah Merah, Waterford, Loganlea, Meadowbrook, Marsden, Logan Central, Woodridge, Kingston, Slacks Creek, Underwood, Springwood, Shailer Park, Daisy Hill, Browns Plains, Crestmead and Logan Reserve, plus Rochedale, Eight Mile Plains, Wishart, Sunnybank and nearby suburbs, as well as Redland Bay in Redland City. The full list is on the <a href="../../areas/">areas</a> page.</p>
<p>Local pages: <a href="../../areas/eagleby/">ceiling and wall repairs in Eagleby</a> &middot; <a href="../../areas/beenleigh/">Beenleigh</a> &middot; <a href="../../areas/loganholme/">Loganholme</a> &middot; <a href="../../areas/springwood/">Springwood</a> &middot; <a href="../../areas/woodridge/">Woodridge</a></p>
<h2>Insurance quotes and invoices</h2>
<p>I can send a written quote from photos and work on invoice for an insurance claim. I do not decide, and I cannot promise, that the insurer will pay — that stays with your insurer and your policy. There is no published price for a water-damaged ceiling, because the size of the damaged area changes the job. A small hole in a wall starts from $350, materials included, as a guide for smaller work. For a water stain or a sagging ceiling, text 2–3 photos, your suburb, and a note on whether the leak has already been fixed, to 0405 844 343.</p>
""",
    },
    {
        "slug": "water-damage",
        "nav": "Water damage wall repair",
        "card_blurb": "Water-damaged walls repaired once the leak is fixed, then set and sanded.",
        "h1": "Water damage wall repair in Logan",
        "title": "Water damage wall repair in Logan | Logan Plaster Repairs",
        "description": "Water damage wall repair in Logan after the leak is fixed. Written quotes and invoices for insurance claims. Your insurer decides cover. Call 0405 844 343.",
        "service_name": "Water damage wall repair",
        "og": "Water-damaged walls repaired in Logan once the leak is fixed. Quote from photos: 0405 844 343.",
        "photos": [
            {
                "src": "examples/example-water-damage-wall.jpg",
                "alt": "Example photo of peeling paint on a wall",
                "caption": "Example photo.",
                "w": 1200,
                "h": 1200,
                "example": True,
            }
        ],
"faqs": [
            (
                "Can you patch the wall if the leak is still going?",
                "No. If water is still getting in, a new patch will fail. The leak needs to be fixed first. Then I cut out the damaged plasterboard and replace it. I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand it.",
            ),
            (
                "Can you invoice for an insurance claim?",
                "Yes. I can send a written quote from photos and work on invoice for insurance and water damage jobs. I cannot promise that the insurer will pay — your insurer decides cover.",
            ),
            (
                "What if the damage is on the ceiling?",
                "A wet ceiling is a different job, because the sheet can sag and usually has to be replaced. That is on the water-damaged and sagging ceiling page. Send photos if you are not sure which you have.",
            ),
        ],
        "body": """
<p>Bubbling paint, a soft or swollen patch, or a stain on a wall after a leak or a burst pipe usually means a section of plasterboard has to come out, not just be painted over. I repair water-damaged walls in Logan once the leak itself has been fixed: I cut the damaged board back to a sound edge and fit a new piece. Then I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand.</p>
<p>This page is for walls. A water-stained, soft or sagging ceiling is a different repair, because a wet ceiling sheet can sag under its own weight and usually needs a new sheet, sometimes with the insulation replaced as well. That work is on the <a href="../ceiling-water-damage/">water-damaged and sagging ceiling</a> page.</p>
<h2>Insurance quotes and invoices</h2>
<p>I can send a written quote from photos and work on invoice for an insurance claim. I do not decide, and I cannot promise, that the insurer will pay. There is no published price for water damage, because the size of the damaged area changes the job. A small hole in a wall starts from $350, materials included. Text 2–3 photos, your suburb, and a note on whether the leak has already been fixed, to 0405 844 343. I reply by text, usually the same evening. No same-day urgent call-outs.</p>
""",
    },
    {
        "slug": "cornice-and-kitchen-bulkheads",
        "nav": "Cornice and kitchen bulkheads",
        "card_blurb": "Cornice repairs, new cornice, and bulkheads over kitchens, laundries and cupboards.",
        "h1": "Cornice repair and kitchen bulkheads in Logan",
        "title": "Cornice repair and kitchen bulkheads in Logan | Logan Plaster Repairs",
        "description": "Cornice repair, new cornice and kitchen bulkheads in Logan, set and sanded. Quote from photos: 0405 844 343. A small hole in a wall starts from $350.",
        "service_name": "Cornice repair and kitchen bulkheads",
        "og": "Cornice repair and kitchen bulkheads in Logan. Text photos: 0405 844 343.",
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
                "video": {
            "src": "bulkhead-promo.mp4",
            "poster": "bulkhead-promo.jpg",
            "caption": "A kitchen bulkhead being framed, sheeted and set, filmed on one of my jobs.",
            "w": 720,
            "h": 1280,
        },
        "faqs": [
            (
                "How much does cornice repair cost?",
                "There is no single published price, because the length, the profile and whether a short piece can be matched all change the job. Send photos and I will send a quote. A small hole in a wall starts from $350, materials included, as a guide for smaller plaster work.",
            ),
            (
                "Do you build kitchen bulkheads as well as fit cornice?",
                "Yes. I can build the timber frame, sheet it with plasterboard and fit the cornice, including bulkheads over kitchens, laundries and cupboards, and bulkheads around ducts. Then I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand the whole thing.",
            ),
            (
                "Can you match existing cornice?",
                "A short damaged length can often be cut out and replaced if that profile is still available. Send a clear photo of the existing cornice and the damaged section and I will tell you what is possible.",
            ),
        ],
        "body": """
<p>Cornice is the trim between the wall and the ceiling. A cracked or missing length is a cornice repair; a new run is often needed on a bulkhead. A bulkhead is a boxed-down section of plaster, commonly built over a new kitchen, a laundry or a row of cupboards, or around a duct. I repair and replace cornice in Logan, and I build kitchen bulkheads from the timber frame through to set and sanded plaster.</p>
<h2>Cornice repair cost, and how to get a quote</h2>
<p>There is no single published cornice repair cost, and no published price to replace a longer run, because the length, the profile and whether a frame has to be built all change the work. A small hole in a wall starts from $350, materials included, as a guide for smaller plaster jobs. For cornice or a kitchen bulkhead, text photos of the room, your suburb and a short description to 0405 844 343 and I will send a quote by text, usually the same evening.</p>
<h2>How the job runs</h2>
<p>On a new kitchen the bulkhead is built to the cupboards. I sheet the plasterboard and fit the cornice, then apply two base coats (first with FibaFuse tape over the joints, then a second base coat). After the top coat, I sand so a painter can go straight over it. A short damaged length of existing cornice can often be cut out and replaced if that profile is still available.</p>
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
        "og": "New doorways and old openings patched in non-load-bearing walls in Logan. Text photos: 0405 844 343.",
        "photos": [
            {
                "src": "new-wall-wide-opening.jpg",
                "alt": "New plasterboard wall with a wide opening through to the next room, sheeted and set",
                "caption": "New wall with a wide opening, sheeted and set.",
                "w": 915,
                "h": 1200,
            }
        ],
                "video": {
            "src": "new-doorway-promo.mp4",
            "poster": "new-doorway-promo.jpg",
            "caption": "A new doorway being sheeted, set and sanded, filmed on one of my jobs.",
            "w": 720,
            "h": 1280,
        },
        "faqs": [
            (
                "Can you open or close a doorway in any wall?",
                "Only in non-load-bearing walls. If the wall is holding up the house, you need an engineer or a builder first. I can then do the plaster work once that is settled.",
            ),
            (
                "Can you close up an old doorway?",
                "Yes. I frame the old opening and sheet it, then apply two base coats (first with FibaFuse tape over the joints, then a second base coat). I apply the top coat and sand so the wall reads as one surface, ready for paint.",
            ),
            (
                "What photos should I send?",
                "Send photos of both sides of the wall, the existing doorway or the place you want a new one, your suburb and a short description to 0405 844 343.",
            ),
        ],
        "body": """
<p>A new doorway, an old opening that needs to be closed, or a doorway that has to move is plaster and framing work, not a full renovation. I do this in non-load-bearing walls only, around Logan: I frame the opening or close the old one and sheet it. Then I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand so the wall is ready for paint.</p>
<p>That includes creating a new doorway, patching an old door opening so the wall is solid again, and moving a doorway along the same wall. I do not open or remove load-bearing walls. If you are not sure whether the wall is load-bearing, say so when you send photos and I will tell you honestly if it needs an engineer or a builder first.</p>
<h2>How to get a quote</h2>
<p>There is no single published price, because the size of the opening and whether an old doorway has to be closed as well all change the work. A small hole in a wall starts from $350, materials included. For a doorway job, text photos of both sides of the wall, your suburb and a short description to 0405 844 343. I send a quote by text, usually the same evening.</p>
""",
    },
    {
        "slug": "termite-and-rotten-stud-repair",
        "nav": "Termite and rotten stud repair",
        "card_blurb": "Small non-load-bearing wall sections after termites or rot: lining, studs and plaster, then set and sanded.",
        "h1": "Termite damage and rotten stud repair in Logan",
        "title": "Termite damage and rotten stud repair in Logan | Logan Plaster Repairs",
        "description": "Termite damage wall repair and rotten stud repair in Logan, on small non-load-bearing sections. I do not treat termites. Quote from photos: 0405 844 343.",
        "service_name": "Termite damage and rotten stud repair",
        "og": "Termite damage to plaster walls and rotten studs repaired on small non-load-bearing sections in Logan. Text photos: 0405 844 343.",
        "photos": [],
        "faqs": [
            (
                "Do you treat termites?",
                "No. Termite treatment is pest control, not plastering. I come in after a pest controller has treated the area, or after you already know the rot is dry, and I repair the wall lining and the damaged timber in a small non-load-bearing section.",
            ),
            (
                "Can termite damage in a wall be repaired?",
                "Often yes, if the damage is in a small non-load-bearing section: I take off the damaged lining, replace damaged studs or a bottom plate as needed, then re-sheet the wall. I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand. If the wall is load-bearing, you need an engineer or a builder first.",
            ),
            (
                "What photos should I send?",
                "Send 2–3 photos of the damaged wall, including any open section if the lining is already off, your suburb, and a short note if a pest report has been done. Text them to 0405 844 343.",
            ),
        ],
        "body": """
<p>If a wall feels soft, the bottom looks swollen, or a pest controller has already opened a section, the next job is often the lining and the timber behind it. I do termite damage wall repair and rotten stud repair in Logan on small non-load-bearing sections: I take off the damaged plaster walls, replace damaged studs or a bottom plate as needed, then re-sheet the wall. I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand.</p>
<h2>What I repair, and what stays with a pest controller</h2>
<p>I do not treat termites and I do not do pest inspections. That work stays with a pest controller. Once the timber is dry and the infestation has been treated, I open up a small section of the wall, replace the damaged timber as needed, then re-sheet and set so the wall is even again. This is small repair work, not a whole-house restump or a structural rebuild. If the wall is load-bearing, I will tell you to get an engineer or a builder before anyone opens it up.</p>
<h2>How to get a quote</h2>
<p>There is no published price for this, because the size of the damaged section changes the job. Other work starts from a small hole in a wall at $350, materials included. For termite or rot damage, text 2–3 photos (one close-up, one from further back), your suburb and a short description to 0405 844 343 and I will send a quote by text, usually the same evening.</p>
""",
    },
]

FAQ = [
    (
        "How much does a plaster repair cost?",
        "A small hole in a wall starts from $350, materials included. Other jobs are quoted from photos. Text 2–3 photos (one close-up, one from further back), your suburb and a short description to 0405 844 343 and I send a quote by text, usually the same evening.",
    ),
    (
        "Do you fix water-damaged ceilings and walls?",
        "Yes, once the leak is fixed. A water-stained, soft or sagging ceiling usually needs the sheet replaced, and wet insulation may have to come out as well. A water-damaged wall is often a smaller cut-out. They are quoted separately from photos.",
    ),
    (
        "Can you provide a quote or invoice for an insurance claim?",
        "Yes. I can send a written quote from photos and work on invoice for insurance and water damage jobs. I cannot promise that the insurer will pay — your insurer decides whether the claim is covered.",
    ),
    (
        "Can you move or remove a wall, or build a new one?",
        "Yes, for non-load-bearing walls: new stud walls, moving or removing a non-load-bearing wall, closing up or creating a doorway. Load-bearing walls need an engineer or a builder.",
    ),
    (
        "How much does cornice repair cost?",
        "There is no single published price, because the length and the profile change the job. Send photos and I will send a quote. I also build kitchen bulkheads and fit new cornice.",
    ),
    (
        "Do you paint after the repair?",
        PAINT_LINE,
    ),
    (
        "Do you treat termites?",
        "No. Termite treatment is pest control. After the area has been treated, I can repair the wall lining, damaged studs and plaster on a small non-load-bearing section.",
    ),
    (
        "Do you patch holes left by other trades or inspectors?",
        "Yes. I patch downlight holes, power points, cable runs, pipe holes and aircon openings for electricians, plumbers, aircon installers and their clients, and I close inspection holes after building, pest or structural inspections. I also do end of lease and pre-sale plaster repairs.",
    ),
    (
        "Do you do urgent same-day call-outs?",
        "No same-day urgent call-outs. Send photos and you will get a reply, usually the same evening. Straightforward patches can often be booked in the same week when the diary allows.",
    ),
    (
        "Are you insured?",
        "Yes, insured. ABN 41 672 072 518.",
    ),
    (
        "Do prices include GST?",
        "Prices include GST. Tax invoice after the job.",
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
        "description": BIZ_DESC,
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
        "sameAs": [MAPS] + SAME_AS_PROFILES,
        "mainEntityOfPage": page_url,
    }


def service_ld(svc: dict, page_url: str) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": svc["service_name"],
        "provider": {"@id": f"{SITE}/#business"},
        "areaServed": ["Logan, QLD", "Brisbane Southside, QLD"] if svc["slug"] == "ceiling-repairs" else "Logan, QLD",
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


def video_block(video: dict | None, depth: int) -> str:
    if not video:
        return ""
    p = "../" * depth
    title = f' title="{video["title"]}" aria-label="{video["title"]}"' if video.get("title") else ""
    cls = "pagephoto pagevideo" + (" narrow" if video.get("narrow") else "")
    sound = "" if video.get("sound") else " muted"
    return (
        f'<figure class="{cls}">'
        f'<video controls{sound} playsinline preload="none" poster="{p}assets/videos/{video["poster"]}"{title} '
        f'width="{video["w"]}" height="{video["h"]}">'
        f'<source src="{p}assets/videos/{video["src"]}" type="video/mp4">'
        f'</video>'
        f'<figcaption>{video["caption"]}</figcaption>'
        f'</figure>\n'
    )


def faq_html(items: list) -> str:
    return "\n".join(
        f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items
    )


def page(path: str, title: str, description: str, og: str, depth: int, crumbs: str, h1: str, inner: str, ld_objs: list, photos=None, video=None, extra_videos=None) -> str:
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
        + video_block(video, depth)
        + ''.join(video_block(v, depth) for v in (extra_videos or []))
        + ctas("../" * depth)
        + "</div></div>\n"
        + f'<section><div class="w prose">\n{inner}\n</div></section>\n'
        + "</main>\n"
        + footer(depth)
        + sticky()
        + tracking()
        + "</body></html>\n"
    )


def video_ld(video: dict | None) -> list:
    if not video or not video.get("ld"):
        return []
    ld = video["ld"]
    return [
        {
            "@context": "https://schema.org",
            "@type": "VideoObject",
            "name": ld["name"],
            "description": ld["description"],
            "thumbnailUrl": f"{SITE}/assets/videos/{video['poster']}",
            "uploadDate": ld["uploadDate"],
            "contentUrl": f"{SITE}/assets/videos/{video['src']}",
            "duration": ld["duration"],
        }
    ]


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


def service_cards(href_prefix: str) -> str:
    items = "\n".join(
        f'<a class="svccard" href="{href_prefix}{s["slug"]}/"><h3>{s["nav"]}</h3><p>{s["card_blurb"]}</p></a>'
        for s in SERVICES
    )
    return f'<div class="svcgrid">\n{items}\n</div>'


WISHART_LINK_SLUGS = {
    "plaster-patching",
    "after-electricians-plumbers-aircon",
    "inspection-holes",
}


def wishart_link(slug: str, prefix: str) -> str:
    """Internal link to the Wishart 5-stage case study from relevant pages."""
    if slug not in WISHART_LINK_SLUGS and slug != "services-index":
        return ""
    return (
        f'<p class="recentexample">Recent example: <a href="{prefix}projects/plaster-repair-wishart/">'
        "Plasterboard wall repair after plumbing work in Wishart (all 5 stages) &rarr;</a></p>\n"
        f'<p class="recentexample">Recent example: <a href="{prefix}projects/wall-patch-repair-logan-reserve/">'
        "Wall patch repair in Logan Reserve (all 5 stages) &rarr;</a></p>\n"
        f'<p class="recentexample">Recent example: <a href="{prefix}projects/patch-and-paint-loganholme/">'
        "Patch and paint repair in Loganholme (all 5 stages) &rarr;</a></p>\n"
    )


def service_index() -> str:
    url = SITE + "/services/"
    inner = f"""<p>{PRICE} Other jobs: free quote from photos. You deal with me, Nick, from the first photo to the finished job.</p>
{service_cards("")}
{wishart_link("services-index", "../")}<p><a href="../areas/">Suburbs I cover</a> &middot; <a href="../faq/">Questions and prices</a></p>
"""
    crumbs = '<p class="crumbs"><a href="../">Home</a> &rsaquo; Services</p>\n'
    return page(
        "/services/",
        "Plastering services in Logan | Logan Plaster Repairs",
        "Plasterer in Logan: plaster patching, water-damaged ceilings, wall repairs, work after trades, end of lease and pre-sale repairs, cornice and kitchen bulkheads. From $350. Call 0405 844 343.",
        "Plastering services in Logan. Text photos for a quote: 0405 844 343.",
        1,
        crumbs,
        "Plastering services in Logan",
        inner,
        [business_ld(url)],
    )


SUBURB_PAGES = [
    {
        "slug": "eagleby",
        "name": "Eagleby",
        "title": "Plasterer in Eagleby, QLD | Logan Plaster Repairs",
        "description": "Plasterer based in Eagleby, QLD: holes, dents and cracks in walls and ceilings, water-damaged ceilings and cornice repair. Small hole from $350. Call 0405 844 343.",
        "og": "Plasterer based in Eagleby, QLD. Text photos for a free quote: 0405 844 343.",
        "h1": "Plasterer in Eagleby, QLD",
        "photo": {
            "src": "wall-sanding-work.jpg",
            "alt": "Nick sanding a plastered wall section on a ladder, wearing a respirator",
            "caption": "Sanding a plastered section so it is even and ready for paint.",
            "w": 750,
            "h": 1000,
        },
        "body": """
<p>Logan Plaster Repairs is based right here in Eagleby, so a repair in Eagleby is a short trip for me. You deal with me, Nick, from the first photo to the finished job. I patch holes, dents and cracks in plasterboard walls and ceilings, repair water-damaged and sagging ceilings once the leak is fixed, and fix or replace cornice. On every plasterboard repair I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand it, ready for paint.</p>
<h2>Plaster repairs I do in Eagleby homes</h2>
<ul>
<li>Holes in walls from door handles, furniture and accidents, plus dents and cracks. See <a href="../../services/plaster-patching/">plaster patching and hole in wall repair</a>.</li>
<li>Holes left by electricians, plumbers and aircon installers, and <a href="../../services/inspection-holes/">inspection holes</a> after building and pest inspections.</li>
<li><a href="../../services/ceiling-water-damage/">Water-damaged and sagging ceilings</a>, including ceilings that have dropped because the glue holding the sheets to the timber has failed, and <a href="../../services/water-damage/">water-damaged walls</a>.</li>
<li>Cracked, loose or damaged <a href="../../services/cornice-and-kitchen-bulkheads/">cornice</a>, and cornice on new bulkheads.</li>
<li><a href="../../services/end-of-lease-and-pre-sale/">End of lease and pre-sale repairs</a> for tenants, landlords, property managers and owners getting ready to sell.</li>
</ul>
<h2>Price and quote</h2>
<p>Small hole in a wall from $350, materials included. Other jobs are quoted from photos: text 2&ndash;3 photos (one close-up and one from further back), your suburb and a short description to 0405 844 343. I send a price back by text, usually the same evening. Straightforward patches can often be booked in the same week when the diary allows.</p>
<h2>Nearby suburbs</h2>
<p>From Eagleby I also work in <a href="../beenleigh/">Beenleigh</a>, Bethania, Edens Landing, Holmview, Mount Warren Park, Windaroo, Bannockburn and Bahrs Scrub, and across Logan. The full list is on the <a href="../">areas</a> page.</p>
""",
        "cases": [
            ("wall-patch-repair-logan-reserve", "Wall patch repair in Logan Reserve (all 5 stages)"),
            ("plaster-repair-wishart", "Plasterboard wall repair after plumbing work in Wishart (all 5 stages)"),
        ],
        "faqs": [
            ("Are you based in Eagleby?", "Yes. Logan Plaster Repairs is based in Eagleby, QLD 4207, and I work across Logan and South Brisbane."),
            ("How much does it cost to fix a small hole in a wall in Eagleby?", "A small hole in a wall starts from $350, materials included. For other jobs, text photos to 0405 844 343 and I will send a price back by text."),
            ("Can you repair a sagging ceiling in Eagleby?", "Yes. Once any leak is fixed, I check whether the sheets can be fixed back or need replacing, and I can replace cornice that has come away. Send photos of the sagging area first."),
            ("Do you paint after the repair?", "Need painting after the repair? I can pass on the number of a local painter I trust."),
        ],
    },
    {
        "slug": "beenleigh",
        "name": "Beenleigh",
        "title": "Plasterer in Beenleigh for wall and ceiling repairs | Logan Plaster Repairs",
        "description": "Plaster repairs in Beenleigh, QLD: holes, dents and cracks in walls, water-damaged ceilings, cornice and end of lease repairs. Small hole from $350. Call 0405 844 343.",
        "og": "Plasterer for wall and ceiling repairs in Beenleigh, QLD. Text photos: 0405 844 343.",
        "h1": "Plasterer in Beenleigh, QLD",
        "photo": {
            "src": "ceiling-patch-after.jpg",
            "alt": "A plasterboard ceiling patch set and sanded smooth",
            "caption": "Ceiling patches set, ready for sanding.",
            "w": 750,
            "h": 1000,
        },
        "body": """
<p>Beenleigh is right next to Eagleby, where I am based, so it is one of the easiest suburbs for me to get to. I repair plasterboard walls and ceilings in Beenleigh houses, townhouses and rental properties: holes, dents and cracks, patches after other trades, water-damaged ceilings and cornice. You deal with me, Nick. I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand the repair, ready for paint.</p>
<h2>Common plaster repairs in Beenleigh</h2>
<ul>
<li>Door handle holes, dents and cracks in walls and ceilings. See <a href="../../services/plaster-patching/">plaster patching</a>.</li>
<li>Ceilings with water stains, soft patches or sagging, repaired after the leak is fixed. See <a href="../../services/ceiling-water-damage/">water-damaged and sagging ceilings</a>.</li>
<li>Holes cut for downlights, power points, pipes and aircon lines. See <a href="../../services/after-electricians-plumbers-aircon/">patching after electricians, plumbers and aircon</a>.</li>
<li>Walls and ceilings before a lease ends or a sale. See <a href="../../services/end-of-lease-and-pre-sale/">end of lease and pre-sale repairs</a>.</li>
<li>Small non-load-bearing wall sections damaged by termites or rot, repaired after treatment. See <a href="../../services/termite-and-rotten-stud-repair/">termite and rotten stud repair</a>.</li>
</ul>
<h2>Price and quote</h2>
<p>Small hole in a wall from $350, materials included. For anything else, text 2&ndash;3 photos, your suburb and a short description to 0405 844 343, and I send a price back by text, usually the same evening.</p>
<h2>Nearby suburbs</h2>
<p>Near Beenleigh I also work in <a href="../eagleby/">Eagleby</a>, Bethania, Edens Landing, Holmview, Mount Warren Park, Windaroo, Bannockburn and Bahrs Scrub, and in <a href="../loganholme/">Loganholme</a>. The full list is on the <a href="../">areas</a> page.</p>
""",
        "cases": [
            ("wall-patch-repair-logan-reserve", "Wall patch repair in Logan Reserve (all 5 stages)"),
            ("patch-and-paint-loganholme", "Patch and paint repair in Loganholme (all 5 stages)"),
        ],
        "faqs": [
            ("Do you come to Beenleigh?", "Yes. I am based in Eagleby, next to Beenleigh, and Beenleigh is one of the suburbs I cover."),
            ("How much is a plaster repair in Beenleigh?", "A small hole in a wall starts from $350, materials included. Other jobs are quoted from photos sent to 0405 844 343."),
            ("Can you fix holes before a rental inspection or sale in Beenleigh?", "Yes. I patch holes, dents and cracks in walls and ceilings and leave them set and sanded, ready for paint."),
            ("Can you give a quote for an insurance claim?", "Yes. I can send a written quote from photos and work on invoice for an insurance claim. The insurer decides whether a claim is covered."),
        ],
    },
    {
        "slug": "loganholme",
        "name": "Loganholme",
        "title": "Plasterer in Loganholme, QLD | Wall and ceiling repairs",
        "description": "Plasterer in Loganholme, QLD: wall patching, holes and cracks, water-damaged ceilings and cornice. See a real Loganholme wall repair in 5 stages. From $350. Call 0405 844 343.",
        "og": "Plasterer in Loganholme, QLD, with a real Loganholme wall repair shown in 5 stages. Text photos: 0405 844 343.",
        "h1": "Plasterer in Loganholme, QLD",
        "photo": {
            "src": "patch-and-paint-loganholme-sanded.webp",
            "alt": "A patched plasterboard wall in Loganholme sanded smooth, before painting",
            "caption": "A wall patch in Loganholme, sanded smooth.",
            "w": 900,
            "h": 1200,
        },
        "body": """
<p>I repair plasterboard walls and ceilings in Loganholme, a short drive north of Eagleby, where I am based. One recent job was a damaged section of plasterboard wall in a Loganholme home: I cut out the damaged section and fitted a new plasterboard patch. I applied two base coats (first with FibaFuse tape over the joints, then a second base coat), applied the top coat and sanded it smooth. You can see all 5 stages in the <a href="../../projects/patch-and-paint-loganholme/">Loganholme wall repair case study</a>.</p>
<h2>Plaster repairs I do in Loganholme</h2>
<ul>
<li>Damaged sections of wall, like the Loganholme job above, plus holes, dents and cracks. See <a href="../../services/plaster-patching/">plaster patching</a>.</li>
<li>Water-stained or sagging ceilings and water-damaged walls, once the leak is fixed. See <a href="../../services/ceiling-water-damage/">water-damaged and sagging ceilings</a> and <a href="../../services/water-damage/">water damage wall repair</a>.</li>
<li>Cornice that is cracked, loose or damaged. See <a href="../../services/cornice-and-kitchen-bulkheads/">cornice and kitchen bulkheads</a>.</li>
<li>Old doorways closed up, and new doorways and openings. See <a href="../../services/new-doorways/">new doorways and old openings</a>.</li>
<li>Holes left after inspections, and repairs before the end of a lease or a sale.</li>
</ul>
<h2>Price and quote</h2>
<p>Small hole in a wall from $350, materials included. Other jobs are quoted from photos: text 2&ndash;3 photos, your suburb and a short description to 0405 844 343. I reply by text, usually the same evening.</p>
<h2>Nearby suburbs</h2>
<p>Near Loganholme I also work in Tanah Merah, Shailer Park, Daisy Hill, Cornubia and Carbrook, and in <a href="../beenleigh/">Beenleigh</a> and <a href="../eagleby/">Eagleby</a>. The full list is on the <a href="../">areas</a> page.</p>
""",
        "cases": [
            ("patch-and-paint-loganholme", "Patch and paint repair in Loganholme (all 5 stages)"),
            ("wall-patch-repair-logan-reserve", "Wall patch repair in Logan Reserve (all 5 stages)"),
        ],
        "faqs": [
            ("Have you done plaster repairs in Loganholme?", "Yes. A recent job was a damaged section of plasterboard wall in a Loganholme home, shown in 5 stages on this website."),
            ("How much does a wall patch cost in Loganholme?", "A small hole in a wall starts from $350, materials included. Larger patches and other jobs are quoted from photos sent to 0405 844 343."),
            ("Can you repair a water-damaged ceiling in Loganholme?", "Yes, once the leak is fixed. I cut out the damaged plasterboard and fit a new sheet. Then I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand the ceiling ready for paint."),
            ("Do you paint after the repair?", "Need painting after the repair? I can pass on the number of a local painter I trust."),
        ],
    },
    {
        "slug": "springwood",
        "name": "Springwood",
        "title": "Plasterer in Springwood, Logan | Logan Plaster Repairs",
        "description": "Plaster repairs in Springwood, QLD: holes, dents and cracks, patches after trades, water-damaged ceilings, cornice and pre-sale repairs. Small hole from $350. Call 0405 844 343.",
        "og": "Plasterer for wall and ceiling repairs in Springwood, Logan. Text photos: 0405 844 343.",
        "h1": "Plasterer in Springwood, QLD",
        "photo": {
            "src": "plasterboard-wall-repair-wishart-sheeting.webp",
            "alt": "New gyprock screwed to the studs to close a cut-out in a plasterboard wall",
            "caption": "New gyprock screwed to the studs to close a cut-out in a wall.",
            "w": 900,
            "h": 1200,
        },
        "body": """
<p>I take plaster repair jobs in Springwood, in northern Logan, from my base in Eagleby. Springwood has plenty of established houses, townhouses and units, and the jobs I get asked about are usually holes and cracks in walls, patches after plumbers or electricians, and ceilings with water stains. You deal with me, Nick. I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand the repair, ready for paint.</p>
<h2>Plaster repairs I do in Springwood</h2>
<ul>
<li>Holes, dents and cracks in walls and ceilings, including door handle holes. See <a href="../../services/plaster-patching/">plaster patching</a>.</li>
<li>Cut-outs made to reach pipes or wiring, like the <a href="../../projects/plaster-repair-wishart/">Wishart wall repair after plumbing work</a>. See <a href="../../services/after-electricians-plumbers-aircon/">patching after electricians, plumbers and aircon</a>.</li>
<li>Water-damaged and sagging ceilings, after the leak is fixed. See <a href="../../services/ceiling-water-damage/">water-damaged and sagging ceilings</a>.</li>
<li>Repairs before a sale or at the end of a lease, for owners, agents and property managers. See <a href="../../services/end-of-lease-and-pre-sale/">end of lease and pre-sale repairs</a>.</li>
<li>Cornice repair and replacement, and kitchen bulkheads. See <a href="../../services/cornice-and-kitchen-bulkheads/">cornice and kitchen bulkheads</a>.</li>
</ul>
<h2>Price and quote</h2>
<p>Small hole in a wall from $350, materials included. For other jobs, text 2&ndash;3 photos, your suburb and a short description to 0405 844 343, and I send a price back by text, usually the same evening.</p>
<h2>Nearby suburbs</h2>
<p>Near Springwood I also work in Slacks Creek, Underwood, Shailer Park, Daisy Hill and Logan Central, in <a href="../woodridge/">Woodridge</a>, and in South Brisbane suburbs such as Rochedale South, Eight Mile Plains and <a href="../../projects/plaster-repair-wishart/">Wishart</a>. The full list is on the <a href="../">areas</a> page.</p>
""",
        "cases": [
            ("plaster-repair-wishart", "Plasterboard wall repair after plumbing work in Wishart (all 5 stages)"),
            ("wall-patch-repair-logan-reserve", "Wall patch repair in Logan Reserve (all 5 stages)"),
        ],
        "faqs": [
            ("Do you work in Springwood?", "Yes. I am based in Eagleby and take plaster repair jobs in Springwood and nearby northern Logan and South Brisbane suburbs."),
            ("How much does a plaster repair cost in Springwood?", "A small hole in a wall starts from $350, materials included. Other jobs are quoted from photos sent to 0405 844 343."),
            ("Can you patch a wall after a plumber or electrician?", "Yes. I close cut-outs and holes left for pipes, wiring, downlights and power points. Then I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand them ready for paint."),
            ("Do you do same-day urgent call-outs?", "No same-day urgent call-outs. Send photos and you will get a reply, usually the same evening."),
        ],
    },
    {
        "slug": "woodridge",
        "name": "Woodridge",
        "title": "Plasterer in Woodridge, QLD | Ceiling and wall repairs",
        "description": "Plasterer in Woodridge, QLD: sagging ceilings, cracked ceiling joints, holes and cracks in walls, and cornice repair. Small hole from $350. Call 0405 844 343.",
        "og": "Plasterer for sagging ceilings and wall repairs in Woodridge, QLD. Text photos: 0405 844 343.",
        "h1": "Plasterer in Woodridge, QLD",
        "photo": {
            "src": "living-room-ceiling-resheeted.jpg",
            "alt": "A living room ceiling resheeted with new plasterboard and set at the joints and screws",
            "caption": "A living room ceiling resheeted and set, the usual finish after damaged sheets are replaced.",
            "w": 912,
            "h": 1200,
        },
        "body": """
<p>I repair plasterboard ceilings and walls in Woodridge, in central Logan, from my base in Eagleby. If a building inspection has noted a sagging ceiling, cracked ceiling joints or popped nails, send me the report and photos. I can look at the ceilings in person and tell you what I see before you decide on the repair.</p>
<h2>Sagging ceilings and cracked ceiling joints</h2>
<p>Older plasterboard ceilings were often glued to the underside of the ceiling joists or roof trusses, and over time that glue can fail, so the sheet drops away from the timber. When a ceiling sags, the joints between sheets can become more visible, and popped nails can show at the fixing points. If the sheets are still sound, they may be able to be fixed back with screws and the joints set again. If they are soft, broken or will not hold, the sheets are replaced. To finish plasterboard joints, I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), then apply the top coat. Cornice that has cracked or pulled away from the wall is replaced as well. More detail is on the <a href="../../services/ceiling-water-damage/">water-damaged and sagging ceilings</a> page.</p>
<p>If a ceiling is visibly sagging or bulging, keep people out from under it and send photos first.</p>
<h2>Other plaster repairs in Woodridge</h2>
<ul>
<li>Holes, dents and cracks in walls and ceilings. See <a href="../../services/plaster-patching/">plaster patching</a>.</li>
<li>Water-stained ceilings and walls, once the leak is fixed. See <a href="../../services/water-damage/">water damage wall repair</a>.</li>
<li>Holes left by inspectors. See <a href="../../services/inspection-holes/">inspection holes</a>.</li>
<li>Repairs before a sale or at the end of a lease. See <a href="../../services/end-of-lease-and-pre-sale/">end of lease and pre-sale repairs</a>.</li>
</ul>
<h2>Price and quote</h2>
<p>Small hole in a wall from $350, materials included. Ceiling repairs are quoted from photos, or after a look at the ceilings, because the size and condition of the area changes the job. Text 2&ndash;3 photos, your suburb and a short description to 0405 844 343.</p>
<h2>Nearby suburbs</h2>
<p>Near Woodridge I also work in Logan Central, Kingston, Loganlea, Meadowbrook, Marsden and Waterford, and in <a href="../springwood/">Springwood</a> and <a href="../eagleby/">Eagleby</a>. The full list is on the <a href="../">areas</a> page.</p>
""",
        "cases": [
            ("wall-patch-repair-logan-reserve", "Wall patch repair in Logan Reserve (all 5 stages)"),
            ("plaster-repair-wishart", "Plasterboard wall repair after plumbing work in Wishart (all 5 stages)"),
        ],
        "faqs": [
            ("Can you look at a sagging ceiling in Woodridge before quoting?", "Yes. Send the photos and any inspection report to 0405 844 343, and I can arrange to look at the ceilings in person before you decide on the repair."),
            ("Can a sagging ceiling be fixed without replacing the sheets?", "Sometimes. If the sheets are still sound, they may be able to be fixed back with screws and the joints set again. If they are soft, broken or will not hold, they are replaced."),
            ("Why do ceiling joints become more visible?", "When a ceiling sheet sags away from the timber, the joints between sheets can show more. I check the cause and whether the joints can be set again or the sheets need replacing."),
            ("How much does a plaster repair cost in Woodridge?", "A small hole in a wall starts from $350, materials included. Ceiling repairs are quoted from photos or after a look at the ceilings."),
        ],
    },
]


def suburb_links_html(prefix: str) -> str:
    cards = "\n".join(
        f'<a class="svccard" href="{prefix}{s["slug"]}/"><h3>{s["name"]}</h3><p>Plaster repairs in {s["name"]}</p></a>'
        for s in SUBURB_PAGES
    )
    return f'<div class="svcgrid">\n{cards}\n</div>'


def breadcrumb_ld(items: list) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": url}
            for i, (name, url) in enumerate(items)
        ],
    }


def suburb_service_ld(s: dict, page_url: str) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": f"Plaster repairs in {s['name']}, QLD",
        "serviceType": "Plaster repair",
        "provider": {"@id": f"{SITE}/#business"},
        "areaServed": {"@type": "Place", "name": f"{s['name']}, QLD"},
        "url": page_url,
        "description": s["description"],
    }


def suburb_page(s: dict) -> str:
    path = f"/areas/{s['slug']}/"
    url = SITE + path
    cases = "\n".join(
        f'<p class="recentexample">Recent example: <a href="../../projects/{slug}/">{label} &rarr;</a></p>'
        for slug, label in s["cases"]
    )
    others = " &middot; ".join(
        f'<a href="../{o["slug"]}/">{o["name"]}</a>' for o in SUBURB_PAGES if o["slug"] != s["slug"]
    )
    inner = (
        s["body"].strip("\n")
        + "\n<h2>Recent work</h2>\n"
        + cases
        + f"\n<p>{PAINT_LINE}</p>\n"
        + "<h2>Questions</h2>\n"
        + faq_html(s["faqs"])
        + f'\n<p>Other local pages: {others} &middot; <a href="../">All suburbs</a> &middot; <a href="../../services/">All services</a></p>'
    )
    crumbs = f'<p class="crumbs"><a href="../../">Home</a> &rsaquo; <a href="../">Areas</a> &rsaquo; {s["name"]}</p>\n'
    return page(
        path,
        s["title"],
        s["description"],
        s["og"],
        2,
        crumbs,
        s["h1"],
        inner,
        [
            business_ld(url),
            suburb_service_ld(s, url),
            faq_ld(s["faqs"]),
            breadcrumb_ld([("Home", SITE + "/"), ("Areas", SITE + "/areas/"), (s["name"], url)]),
        ],
        photos=[s["photo"]],
    )


def areas_page() -> str:
    url = SITE + "/areas/"
    svc_links = " &middot; ".join(
        f'<a href="../services/{s["slug"]}/">{s["nav"]}</a>' for s in SERVICES
    )
    groups = []
    for heading, names in AREA_GROUPS:
        items = []
        for n in names:
            slug = n.lower().replace(" ", "-")
            if any(s["slug"] == slug for s in SUBURB_PAGES):
                items.append(f'<li><a href="{slug}/">{n}</a></li>')
            else:
                items.append(f"<li>{n}</li>")
        groups.append(f"<h3>{heading}</h3>\n<ul>\n" + "\n".join(items) + "\n</ul>")
    groups_html = "\n".join(groups)
    inner = f"""<p>Looking for a plasterer near you in Logan or South Brisbane? Logan Plaster Repairs is based in Eagleby, south of Brisbane. I take jobs across Logan, South Brisbane and nearby northern Gold Coast suburbs, including Loganholme. You deal with me, Nick, and the work is the same wherever it is: I apply two base coats (first with FibaFuse tape over the joints, then a second base coat), apply the top coat and sand.</p>
<p>{PRICE} Other jobs: free quote from photos, sent to {PHONE_SHOW}.</p>
<h2>Local pages</h2>
<p>These pages have more about plaster repairs in each suburb, with recent work and answers to common questions.</p>
{suburb_links_html("")}
<h2>Suburbs I cover</h2>
{groups_html}
<p>I also take nearby Logan and northern Gold Coast jobs when they are a sensible drive from Eagleby. If your suburb is not listed, text me and ask.</p>
<p>Services: {svc_links}</p>
"""
    crumbs = '<p class="crumbs"><a href="../">Home</a> &rsaquo; Areas</p>\n'
    return page(
        "/areas/",
        "Plasterer in Logan and South Brisbane suburbs | Logan Plaster Repairs",
        "Plasterer in Logan and South Brisbane, based in Eagleby, covering Beenleigh, Loganholme, Woodridge, Springwood, Browns Plains, Wishart, Sunnybank and nearby suburbs. Call 0405 844 343.",
        "Plasterer in Logan and South Brisbane suburbs, based in Eagleby. Text photos: 0405 844 343.",
        1,
        crumbs,
        "Where I work in Logan and South Brisbane",
        inner,
        [business_ld(url)],
    )


def faq_page() -> str:
    url = SITE + "/faq/"
    inner = f"""<p>Short answers about plaster repair cost, GST, water damage, insurance quotes, and how to get a quote from photos. If your question is about a specific job, send photos to {PHONE_SHOW}.</p>
{faq_html(FAQ)}
<p class="maps">Find Logan Plaster Repairs on <a href="{MAPS}">Google</a>.</p>
"""
    crumbs = '<p class="crumbs"><a href="../">Home</a> &rsaquo; Questions</p>\n'
    return page(
        "/faq/",
        "Plaster repair cost, insurance quotes and questions | Logan Plaster Repairs",
        "Plaster repair cost in Logan: small hole from $350, materials included. Insurance quotes and invoices, suburbs, and how to get a quote from photos. Call 0405 844 343.",
        "Questions and prices for plaster repairs in Logan. Text photos: 0405 844 343.",
        1,
        crumbs,
        "Questions and prices",
        inner,
        [business_ld(url), faq_ld()],
    )


SERVICES.insert(1, {'slug': 'ceiling-repairs',
 'nav': 'Ceiling repairs',
 'card_blurb': 'Ceiling cracks, joint re-taping, sagging ceilings and water-damaged ceilings. Quotes from '
               'photos.',
 'h1': 'Ceiling Repairs Logan & Brisbane Southside',
 'title': 'Ceiling Repairs Logan & Brisbane Southside | Logan Plaster Repairs',
 'description': "Ceiling repairs in Logan and Brisbane's southside: ceiling crack repair, joint re-taping, "
                'sagging ceilings and water-damaged plasterboard. Quotes from photos. Call 0405 844 343.',
 'service_name': 'Ceiling repairs',
 'og': "Ceiling repairs in Logan and Brisbane's southside: cracks, joints, sagging and water-damaged "
       'ceilings. Quote from photos: 0405 844 343.',
 'photos': [{'src': 'living-room-ceiling-resheeted.jpg',
             'alt': 'A living room ceiling resheeted with new plasterboard and set at the joints and screws',
             'caption': 'A living room ceiling resheeted and set at the joints and screws.',
             'w': 912,
             'h': 1200}],
 'faqs': [('How much does ceiling repair cost?',
           'I quote ceiling repairs from photos. Send 2–3 photos (one close-up, one from further back), your '
           'suburb and a short description to 0405 844 343. Small hole in a wall from $350, materials '
           'included.'),
          ('How many visits does a plasterboard ceiling repair take?',
           'Two visits. On the first visit I replace damaged plasterboard where needed, put FibaFuse tape on '
           'the joins, and apply the base coat, second coat and top coat on the same day. On the second '
           'visit, once the plaster is fully dry, I sand the repair.'),
          ('How do you repair ceiling joints where the paper tape has failed?',
           'On the first visit I remove the failed paper tape, apply new FibaFuse tape, then apply the base '
           'coat, second coat and top coat. The next day, once dry, I sand the repair.'),
          ('Can a sagging ceiling be re-fixed?',
           'If the ceiling sheets are still sound, I can re-fix and re-screw them. If sections are soft, '
           'broken or damaged, I cut them out and replace them with new plasterboard.'),
          ('Which areas do you cover for ceiling repairs?',
           "I am based in Eagleby and service Logan and Brisbane's southside.")],
 'omit_paint_line': True,
 'body': '\n'
         "<p>I'm Nick from Logan Plaster Repairs. I do ceiling repairs in Logan and Brisbane's southside: "
         'ceiling crack repair, re-taping ceiling joints, sagging ceiling repair and water-damaged ceilings. '
         'For plasterboard ceiling repair, I replace damaged sections where needed. I am based in Eagleby, '
         "servicing Logan and Brisbane's southside.</p>\n"
         '<p>Over 10 years of experience · 16 five-star Google reviews.</p>\n'
         '<figure class="pagephoto" style="max-width:720px;margin:18px auto"><img '
         'src="../../assets/ceiling-repair-large-opening-before-after.webp" width="889" height="1080" '
         'loading="lazy" alt="Ceiling repair: large open plasterboard ceiling showing joists, cables and '
         'ducting, and the same ceiling after patching with a downlight hole"><figcaption>Ceiling repair: '
         'large opening in a plasterboard ceiling, before and after the patch.</figcaption></figure>\n'
         '<h2>Ceiling crack repair</h2>\n'
         '<p>I repair cracks in plasterboard ceilings, including cracks along ceiling joints. Cracks that '
         'form a zigzag pattern can be a sign that the house is moving, and sometimes it is better to see '
         'the ceiling on site before deciding on the repair. An expansion joint may be needed, for example '
         'where a hallway opens into the living room.</p>\n'
         '<h2>Ceiling joint re-taping</h2>\n'
         '<p>When the paper tape on a ceiling joint has failed, I remove the failed paper tape and apply new '
         'FibaFuse tape. On the same visit I apply the base coat, second coat and top coat. The next day, '
         'once dry, I sand the joint.</p>\n'
         '<h2>Sagging ceiling repair</h2>\n'
         '<p>A ceiling can sag after water damage, or because the glue holding older plasterboard to the '
         'ceiling framing has failed. I check the ceiling to see which sheets can be kept. Where the '
         'plasterboard is still sound, I re-fix and re-screw the sheets. Where sections are damaged, I cut '
         'them out and replace them with new plasterboard.</p>\n'
         '<h2>Water-damaged ceiling repair</h2>\n'
         '<p>If a leak has damaged the ceiling, I cut out and replace the damaged plasterboard once the leak '
         'is fixed and the ceiling is dry. Read more about <a href="../ceiling-water-damage/">water-damaged '
         'ceiling repair</a>.</p>\n'
         '<figure class="pagephoto" style="max-width:720px;margin:18px auto"><img '
         'src="../../assets/ceiling-repair-next-to-skylight-before-after.webp" width="1080" height="1350" '
         'loading="lazy" alt="Ceiling repair next to a skylight: open ceiling section with timber framing, '
         'and the same area closed with plasterboard"><figcaption>Ceiling repair next to a skylight, before '
         'and after.</figcaption></figure>\n'
         '<h2>Cornice repair and installation</h2>\n'
         '<p>I also repair, replace and install cornice where the ceiling meets the wall. See <a '
         'href="../cornice-and-kitchen-bulkheads/">cornice repair and installation</a> for details.</p>\n'
         '<figure class="pagephoto" style="max-width:720px;margin:18px auto"><img '
         'src="../../assets/ceiling-repair-bulkhead-timber-frame-plasterboard.webp" width="1080" '
         'height="1350" loading="lazy" alt="Ceiling repair and bulkhead work: timber frame built below the '
         'ceiling, and the same bulkhead finished in plasterboard"><figcaption>Ceiling bulkhead: timber '
         'frame, then finished in plasterboard.</figcaption></figure>\n'
        '<figure class="pagephoto" style="max-width:560px;margin:18px auto"><img '
        'src="../../assets/nick-framing-ceiling-bulkhead.webp" width="900" height="1200" loading="lazy" '
        'alt="Nick from Logan Plaster Repairs framing a ceiling bulkhead before plasterboard"><figcaption>'
        'Framing a ceiling bulkhead before the plasterboard goes on.</figcaption></figure>\n'
         '<h2>How the job runs</h2>\n'
         '<p><strong>Visit 1:</strong> I cut out and replace damaged plasterboard where needed, apply '
         'FibaFuse tape on the joins, then apply the base coat, second coat and top coat on the same '
         'day.</p>\n'
         '<p><strong>Visit 2:</strong> Once the plaster is fully dry, I sand the repair.</p>\n'
         '<h2>Recent ceiling repairs</h2>\n'
         '<p class="recentexample"><a href="../../projects/patio-ceiling-water-damage-repair/">Patio ceiling '
         'water damage repair in Meadowbrook &rarr;</a> I replaced a water-damaged section of the patio '
         'ceiling with new plasterboard.</p>\n'
         '<figure class="pagephoto" style="max-width:720px;margin:18px auto"><img '
         'src="../../assets/ceiling-repair-meadowbrook-patio-water-damage.webp" width="1200" height="1598" '
         'loading="lazy" alt="Ceiling repair in Meadowbrook: water-damaged patio ceiling with new '
         'plasterboard, followed by plastering and the finished ceiling"><figcaption>Meadowbrook: '
         'water-damaged patio ceiling — new plasterboard fitted in the corner, top coat and finished '
         'ceiling.</figcaption></figure>\n'
         '<p class="recentexample"><a href="../../projects/wall-ceiling-repair-after-wardrobe-removal/">Wall '
         'and ceiling repair after wardrobe removal &rarr;</a> I fitted new plasterboard to the wall and '
         'ceiling after a built-in wardrobe was removed.</p>\n'
         '<figure class="pagephoto" style="max-width:720px;margin:18px auto"><img '
         'src="../../assets/ceiling-repair-after-wardrobe-removal.webp" width="780" height="1407" '
         'loading="lazy" alt="Ceiling repair after wardrobe removal: original built-in wardrobe, open wall '
         'and ceiling, new plasterboard with top coat, and finished room"><figcaption>Wall and ceiling '
         'repair after a built-in wardrobe was removed.</figcaption></figure>\n'
         '<h2>Wall repairs</h2>\n'
         '<p>For damage from a door handle or holes left after a TV bracket was removed, see <a '
         'href="../plaster-patching/">plasterboard repair and hole in wall repair</a>.</p>\n'
         '<h2>Ceiling repair quotes</h2>\n'
         '<p>Ceiling repairs are quoted from photos. Text 2–3 photos (one close-up, one from further back), '
         'your suburb and a short description to 0405 844 343 and I will send a quote by text.</p>\n'
         '<p>Small hole in a wall from $350, materials included.</p>\n'
         "<h2>Ceiling repairs across Logan and Brisbane's southside</h2>\n"
         "<p>I am based in Eagleby and service Logan and Brisbane's southside, including Springwood, "
         'Rochedale, Wishart, Carina Heights and Salisbury. See the full list on the <a '
         'href="../../areas/">areas page</a>.</p>\n'
         '<div class="ctas"><a class="btn p" href="tel:+61405844343">&#9742; Call 0405 844 343</a></div>\n'})

SITEMAP_LASTMOD = {
    "/projects/patch-and-paint-loganholme/": "2027-01-02",
    "/projects/plaster-repair-wishart/": "2027-01-02",
    "/projects/wall-patch-repair-logan-reserve/": "2027-01-02",
    "/services/ceiling-repairs/": "2027-01-02",
    "/projects/wall-ceiling-repair-after-wardrobe-removal/": "2027-01-02",
    "/projects/patio-ceiling-water-damage-repair/": "2027-01-02",
    "/services/water-damage/": "2026-12-31",
    "/services/termite-and-rotten-stud-repair/": "2026-12-31",
    "/services/new-doorways/": "2026-12-31",
    "/services/inspection-holes/": "2026-12-31",
    "/services/end-of-lease-and-pre-sale/": "2026-12-31",
    "/services/cornice-and-kitchen-bulkheads/": "2026-12-31",
    "/services/after-electricians-plumbers-aircon/": "2026-12-31",
    "/": "2027-01-02",
    "/services/plaster-patching/": "2027-01-02",
    "/services/": "2027-01-02",
    "/services/ceiling-water-damage/": "2027-01-02",
    "/llms.txt": "2026-12-31",
    "/areas/": "2026-12-31",
    "/faq/": "2026-12-31",
    "/areas/eagleby/": "2026-12-31",
    "/areas/beenleigh/": "2026-12-31",
    "/areas/loganholme/": "2026-12-31",
    "/areas/springwood/": "2026-12-31",
    "/areas/woodridge/": "2026-12-31",
}


def write_sitemap() -> None:
    paths = ["/", "/services/"] + [f"/services/{s['slug']}/" for s in SERVICES] + ["/areas/"] + [f"/areas/{s['slug']}/" for s in SUBURB_PAGES] + ["/faq/", "/projects/plaster-repair-wishart/", "/projects/wall-patch-repair-logan-reserve/", "/projects/patch-and-paint-loganholme/", "/projects/wall-ceiling-repair-after-wardrobe-removal/", "/projects/patio-ceiling-water-damage-repair/", "/llms.txt"]
    rows = "\n".join(
        f"<url><loc>{SITE}{p}</loc><lastmod>{SITEMAP_LASTMOD.get(p, '2026-12-23')}</lastmod></url>"
        for p in paths
    )
    write(
        "sitemap.xml",
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{rows}\n"
        "</urlset>\n",
    )


def write_llms() -> None:
    page_lines = "\n".join(
        f"- {s['nav']}: {SITE}/services/{s['slug']}/" for s in SERVICES
    )
    suburb_lines = "\n".join(
        f"- Plasterer in {s['name']}: {SITE}/areas/{s['slug']}/" for s in SUBURB_PAGES
    )
    content = f"""# Logan Plaster Repairs

> Plasterer based in Eagleby, QLD (Logan City, south of Brisbane). Owner: Nick Prozorovskiy. Call or SMS: 0405 844 343 (+61405844343). Fastest contact: SMS photos or call.

## Wall and ceiling patching
Wall patching, ceiling patching, gyprock and plasterboard patching, and hole in wall repair (door handle holes, dents, cracks) in Eagleby, Beenleigh, Loganholme, Shailer Park, Marsden and nearby Logan suburbs, QLD. Details: {SITE}/services/plaster-patching/

## Services

### Plaster and plasterboard repairs
- Holes, dents and cracks in walls and ceilings (plaster patching, including gyprock)
- Door handle holes and hole in wall repair
- Patching after electricians, plumbers and aircon installers: downlight holes, power points, cable runs, pipe holes, aircon pipe and bracket holes
- Inspection holes after building, pest and structural inspectors
- End of lease and pre-sale plaster repairs for real estate agents, property managers, landlords, tenants moving out and owners before a sale

### Water damage
- Water-damaged and sagging ceiling repair, after the leak is fixed (sheet replacement, wet insulation, water stains)
- Sagging ceilings from glue failure and popped nails, including cornice that has come away
- Storm-damaged ceiling plasterboard and cornice replacement, once the roof is repaired
- Mould-affected ceiling plasterboard cut out and replaced, once the leak or damp problem is fixed (no mould remediation or mould treatment)
- Water damage wall repair, after the leak is fixed
- Written quotes and invoices for insurance claims. The insurer decides whether a claim is covered.

### Ceilings and wall lining
- Ceiling resheeting
- Wall resheeting and relining
- Villaboard installation in bathrooms and wet areas
- Square set ceilings and corners
- VJ panelling on internal walls (supply and install)

### Cornice and bulkheads
- Cornice repair and replacement
- Cornice on new bulkheads around kitchens
- Kitchen bulkheads, and bulkheads over laundries and cupboards
- Bulkheads around ducts

### Walls, doorways and openings
- New stud walls and partitions
- Rotten or termite-damaged wall frame repair (non-load-bearing): wall opened up, bottom plate, studs and boards replaced, then re-sheeted and set
- Moving or removing non-load-bearing walls
- Closing up old doorways
- New doorways and openings
- Moving a doorway
- Shaped and curved openings, e.g. a ceiling opening for a home lift
- Removing old plaster cupboards or structures, then patching walls and fitting cornice

### Feature work
- Media walls and TV niches
- Fireplace surrounds
- VJ boards (VJ panelling) installed or replaced

### Finishing
- Setting (stopping): two base coats (first with FibaFuse tape over the joints, then a second base coat), followed by top coat and sanding, ready for paint
- Prep for painters
- Help with renovations and layout changes for homeowners, renovators, builders and property managers

## Prices
- {PRICE}
- Other jobs: free quote from photos.
- Written quotes and invoices for insurance and water damage jobs. The insurer decides cover.

## How to get a quote
Text 2-3 photos (close-up and from further back), your suburb and a short description of the job to 0405 844 343. A price is sent back by text, usually the same evening. Straightforward patches can often be booked in the same week when the diary allows.

## Not offered
- Same-day urgent call-outs
- Work on load-bearing walls (needs an engineer or builder)
- Termite treatment (pest control). I repair linings and plaster after treatment, on small non-load-bearing sections.

## Painting
{PAINT_LINE}

## Service area
Eagleby (base), Beenleigh, Bethania, Edens Landing, Holmview, Mount Warren Park, Windaroo, Bannockburn, Bahrs Scrub, Loganholme, Tanah Merah, Shailer Park, Daisy Hill, Cornubia, Carbrook, Logan Central, Woodridge, Kingston, Loganlea, Meadowbrook, Waterford, Marsden, Slacks Creek, Underwood, Springwood, Browns Plains, Crestmead, Regents Park, Berrinba, Heritage Park, Hillcrest, Boronia Heights, Park Ridge and Logan Reserve, plus South Brisbane suburbs Rochedale, Rochedale South, Eight Mile Plains, Wishart, Mansfield, Sunnybank, Sunnybank Hills, Runcorn and Kuraby, northern Gold Coast suburbs Yatala, Ormeau and Coomera, Redland Bay in Redland City, and nearby Logan suburbs, QLD, Australia.

## Business details
- ABN 41 672 072 518
- Insured
- Over 10 years of experience
- Google Business Profile opening date: 3 March 2020

## Website pages
- Home: {SITE}/
- Services: {SITE}/services/
{page_lines}
- Areas (suburbs grouped by area): {SITE}/areas/
{suburb_lines}
- Questions and prices: {SITE}/faq/

## Contact
- Call or SMS: 0405 844 343
- Website: {SITE}/
- Google Business Profile: {MAPS}

## Reviews
- Google Business Profile: 5.0 rating from 16 Google reviews (as of 1 January 2027)

## Other listings
- Localsearch: https://www.localsearch.com.au/profile/logan-plaster-repairs/cmvxg36dh000102jmg88w4phr
- Firmania: https://firmania.biz/eagleby/logan-plaster-repairs-2049160
- Hotfrog: https://www.hotfrog.com.au/company/AaGVt8sjcW-V1d1v82iaAQ/logan-plaster-repairs/eagleby/painting-plastering
- Cylex: https://www.cylex-australia.com/company/logan-plaster-repairs-25191137.html
"""
    write("llms.txt", content)


def cleanup_removed_services() -> None:
    for slug in ("cavity-sliding-doors", "painting-after-plaster-repair"):
        path = Path("services") / slug
        if path.exists():
            shutil.rmtree(path)
            print("removed", path)


def main() -> None:
    cleanup_removed_services()
    write("services/index.html", service_index())
    write("areas/index.html", areas_page())
    for s in SUBURB_PAGES:
        write(f"areas/{s['slug']}/index.html", suburb_page(s))
    write("faq/index.html", faq_page())
    for s in SERVICES:
        url = f"{SITE}/services/{s['slug']}/"
        crumbs = f'<p class="crumbs"><a href="../../">Home</a> &rsaquo; <a href="../">Services</a> &rsaquo; {s["nav"]}</p>\n'
        faqs = s["faqs"]
        inner = (
            s["body"]
            + wishart_link(s["slug"], "../../")
            + ("" if s.get("omit_paint_line") else f"<p>{PAINT_LINE}</p>\n")
            + "<h2>Questions</h2>\n"
            + faq_html(faqs)
            + "\n"
            + more_services(s["slug"])
        )
        html = page(
            f"/services/{s['slug']}/",
            s["title"],
            s["description"],
            s["og"],
            2,
            crumbs,
            s["h1"],
            inner,
            [business_ld(url), service_ld(s, url), faq_ld(faqs)] + video_ld(s.get("video")) + [ld for v in s.get("extra_videos", []) for ld in video_ld(v)],
            photos=s["photos"],
            video=s.get("video"),
            extra_videos=s.get("extra_videos"),
        )
        write(f"services/{s['slug']}/index.html", html)
    write_sitemap()
    write_llms()


if __name__ == "__main__":
    main()
