SECTION = {
    "key": "work", "hero": ("/assets/hackathon.jpg", "Illustration: teams coding on laptops at a night-time hackathon in a Toronto event space, with string lights and the CN Tower through the windows"), "title": "Open tools",
    "summary": "Working open-source software from ALENZA CODES for accessibility, housing, transit, personal finance, learning and science. Our public track record.",
    "intro": """
Every project here is public, so anyone can see how it works. Most run entirely in your browser and send nothing anywhere. Each one says plainly what it can and cannot do, which is the same discipline we bring to [assessing other people's AI](/services/).
""",
}

def W(slug, title, tag, summary, body, links):
    return dict(slug=slug, title=title, tag=tag, summary=summary, body=body, sources=links)

GH = "https://github.com/ALENZACODES/"

PAGES = [
W("access", "Access", "Accessibility",
"An offline-first accessibility prototype for Ontario, starting with people who live with spinal cord injury.",
"""
**Access** helps people find accessibility information they can trust. Preferences stay on the device, and every record shows its **source, licence, date and verification tier**, so users can judge how much to rely on it.

**Design choices that matter for governance:** provenance on every record, offline-first privacy, and verification tiers that make uncertainty visible rather than hiding it. It was shaped with people who have lived experience of spinal cord injury.
""", [("Demo","https://alenzacodes.github.io/access-main/"),("Code on GitHub",GH+"access-main")]),

W("renewal-radar", "Renewal Radar", "Personal finance",
"Understand a Canadian mortgage renewal before you sign: read the letter, compare offers and estimate penalties.",
"""
**Renewal Radar** helps homeowners understand a Canadian mortgage renewal: read the renewal letter, compare offers, check the stress-test question when switching lenders, and estimate the prepayment penalty using each lender's published method.

It shows its working, cites the lender's published method, and tells users where an official source or their lender has the final word.
""", [("Live demo","https://renewal-radar-nplp.onrender.com"),("Code on GitHub",GH+"renewal-radar")]),

W("wait-or-walk", "Wait or Walk", "Transit",
"Subway stopped? See how often comparable TTC delays lasted ten minutes or more, and which buses are nearby.",
"""
Paste a TTC service alert and **Wait or Walk** shows how often comparable recorded delays lasted ten minutes or more, and which timetabled buses are nearby, so riders can decide whether to wait or walk.

It uses historical delay records and published schedules, and is clear that past delays are a guide, not a prediction.
""", [("Live","https://alenzacodes.github.io/wait-or-walk/"),("Code on GitHub",GH+"wait-or-walk")]),

W("fixfile", "FixFile", "Housing",
"For Toronto tenants with a repair that isn't getting fixed: find the City provision that may apply, keep a dated log and draft a request letter.",
"""
**FixFile** helps Toronto tenants with an unresolved repair see which City provision may apply, keep a **dated repair log**, and leave with a **draft request letter**. It is explicit that it is not legal advice and points to official resources.
""", [("Live","https://alenzacodes.github.io/fixfile/"),("Code on GitHub",GH+"fixfile")]),

W("calm-companion", "Calm Companion", "Assistive robotics",
"A hands-free assistive robot prototype designed for people who cannot easily use their hands.",
"""
**Calm Companion** is a hands-free assistive robot prototype, built for people who cannot easily use touchscreens or buttons. It reflects our focus on mobility and accessibility, and on AI that runs locally where possible.

The project is open source; see the repository for current status and documentation.
""", [("Code on GitHub",GH+"calm-companion")]),

W("aleph", "Aleph", "Learning",
"An interactive Hebrew course with a companion book, built for reading Torah and prayers aloud and for getting around in Israel.",
"""
**Aleph** is an interactive Hebrew course with a companion book, built for reading Torah and prayers aloud and for practical travel in Israel. It is a static web app that works offline.
""", [("Live","https://alef-review.onrender.com/"),("Code on GitHub",GH+"Al-Heb")]),

W("beljour", "BELJOUR", "Beauty",
"A beauty studio for trying looks on your own photo, where photos never leave the browser.",
"""
**BELJOUR** lets people try looks on their own photo. Everything runs on the device, so **photos never leave the browser**: privacy by design for sensitive images of people's faces.
""", [("Try it","https://alenzacodes.github.io/beljour-app/")]),

W("move-in-mark", "Move-In Mark", "Renting",
"A Snap Spectacles Lens prototype that turns a new apartment into a hands-free move-in checklist.",
"""
**Move-In Mark** is an augmented-reality Lens prototype for Snap Spectacles that turns a new apartment into a checklist: eight hands-free move-in checks and a summary of recorded issues, useful evidence for tenants at move-in.
""", [("Code on GitHub",GH+"move-in-mark")]),

W("gem-check", "Gem Check", "Science tools",
"Tools for saving and checking sweeps from an open-source NV-diamond magnetometer.",
"""
**Gem Check** provides tools for saving and checking measurement sweeps from an open-source nitrogen-vacancy (NV) diamond magnetometer. It is a working prototype, tested on simulated and published data, and says so.
""", [("Try it","https://alenzacodes.github.io/gem-check/"),("Code on GitHub",GH+"gem-check")]),
]
