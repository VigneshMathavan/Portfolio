# -*- coding: utf-8 -*-
"""
cases.py — the content of every case study, in one place.

Each entry follows the same product-management structure (problem framing,
jobs to be done, positioning, solution, decisions, scope, success metrics,
risks, lessons). The structure borrows the formats in Dean Peters'
Product-Manager-Skills (problem-statement, jobs-to-be-done,
positioning-statement, prd-development); the content is this portfolio's own.

Rule for editing: every figure and every "built" claim must trace to the
product's own docs, data or release record. Where something has not been
measured, the page says so.

Run  python tools/build-cases.py  after editing.
"""

CASES = [
    # ───────────────────────────────────────────────────────────────
    {
        "slug": "crosslens",
        "name": "Crosslens Studio Dashboard",
        "title": ("One place for every client,", "date and rupee."),
        "kind": "Client product · Payments",
        "year": "2026",
        "poster": ("₹2.9L", "booked in the first 3 days of its beta test"),
        "summary": "A private dashboard for a wedding photography studio that replaced a spreadsheet, a calendar, a personal payment QR and a WhatsApp inbox with one booking-to-payment flow.",
        "meta": [
            ("Role", "Product lead: discovery, spec, build, launch"),
            ("For", "Crosslens Studio, Thoothukudi"),
            ("Timeline", "Engagement from 25 Oct 2026; dashboard planning from 7 Nov; version 1.0.0 on 14 Nov, in beta test since; launch on 25 Dec 2026"),
            ("Commercial", "Paid client engagement, ₹50,000 to ₹75,000, paid in full"),
            ("Status", "In beta test at the studio; launching on 25 Dec 2026"),
            ("Built with", "Cloudflare Workers and D1, PWA, pdf-lib"),
        ],
        "figures": [
            ("₹2.9L", "booked through the flow in the first 3 days of the beta test"),
            ("432 of 432", "uptime checks passed, 23 Nov to 18 Dec 2026"),
            ("386 ms", "average response time over those checks"),
        ],
        "problem": {
            "iam": "The owner of a wedding photography studio, taking enquiries, scheduling shoots and collecting advances myself.",
            "trying": "Keep every client, shoot date and rupee owed in one place, so I can say yes to a booking with confidence.",
            "but": [
                "Clients, bookings and money owed sit in a Google Sheet; shoot dates in Google Calendar.",
                "Payments arrive by cash and a personal UPI QR, with nothing tying a payment to a booking.",
                "Enquiries and updates live in WhatsApp, separate from all of it.",
            ],
            "because": "The studio grew on four free tools that were never connected, so the same booking has to be kept in step by hand in four places.",
            "evidence": "From the planning sessions with the owner in November 2026, which listed the four tools and what each one held.",
        },
        "jobs": [
            "When an enquiry comes in, I want to see whether the date is already taken, so I can say yes without checking a second calendar.",
            "When a client asks what they owe, I want one figure per client for paid and outstanding, so I am not adding up a sheet mid-call.",
            "When a client says they have paid, I want the payment held until I have checked the bank, so I never deliver against money that did not arrive.",
            "When a booking is agreed, I want the quotation or invoice made from it, so nothing is retyped.",
            "When the photos are ready, I want the family to choose theirs on a private link, so no folder is public.",
        ],
        "positioning": {
            "for": "a studio owner who runs bookings and payments personally",
            "need": "to stop reconciling a spreadsheet, a calendar and a UPI app by hand",
            "category": "a private studio management dashboard",
            "benefit": "keeps each booking, its dates and its payments together, and only marks money as received once the owner has checked the bank",
            "unlike": "a payment gateway or an off-the-shelf CRM",
            "differ": "it costs nothing per transaction and matches the way the studio is actually paid: cash and personal UPI",
        },
        "built": [
            "Clients, enquiries from the public website, and events that move from enquiry to delivered.",
            "UPI pay links with an in-app QR that carries the exact amount and a booking reference.",
            "A 10/90 advance split, with the two parts going to separate accounts.",
            "Payment claims that stay pending until the owner confirms them against the bank app.",
            "Quotations and invoices as PDFs, generated from the booking.",
            "Client galleries on unguessable links, where family members pick their photos.",
            "Footage upload links for crew and freelancers.",
            "Owner and staff roles, two-step login, an audit log, and daily backups.",
        ],
        "decisions": [
            ("No payment gateway", "Every gateway payment carries a fee and the studio is paid mostly in cash and personal UPI. A UPI QR plus owner confirmation is free, and the owner's bank check is the control. Reopened in Dec 2026, when clients' payment apps began warning them about the link."),
            ("A customer's screenshot is never proof", "Money is marked paid only after the owner checks the bank or UPI app. The flow is built around that check instead of trying to skip it."),
            ("A web app, not a desktop installer", "Nothing to install or update on the studio's machines, and the owner can open it on a phone during a shoot."),
            ("No offline copy of client data", "Client data saved on a PC is the easiest thing to steal. It was dropped from the first version."),
            ("WhatsApp links, not a WhatsApp bot", "Click-to-send links are free and the owner still presses Send. The Cloud API charges per message and needs a business number."),
            ("Security before features", "Two-step login, roles, an audit log and daily backups came first in the plan, ahead of any feature that would hold client data."),
        ],
        "out": [
            "Automatic payment verification through a gateway.",
            "Automated WhatsApp reminders.",
            "Offline mode.",
        ],
        "metrics": [
            ("Money moving through the flow", "Every booking in the flow, with no parallel sheet, by launch on 25 Dec 2026", "₹2.9L booked in the first 3 days of the beta test; number of bookings not recorded"),
            ("Availability", "At least 99.5% of checks passing each month", "432 of 432 checks passed, 386 ms average"),
            ("Double-booked dates", "Zero in the first 90 days after launch", "Not measured yet: counted from launch on 25 Dec 2026, first review on 25 Jan 2027"),
            ("Clients can pay without friction", "No client reports a warning on the pay link", "Not met: payment apps sometimes warn clients about the link, reported in Dec 2026"),
            ("Payments marked paid without a bank check", "Zero, by design", "Enforced by the flow; not separately counted"),
        ],
        "after": "A studio guide and handover pack went out before the dashboard, so the team had written instructions on day one. The studio now gets a monthly report.",
        "risks": [
            "Every payment waits on one person. If volume grows, owner confirmation becomes the bottleneck and a gateway is worth its fee.",
            "The ₹2.9L figure covers three days, counts bookings and not money received, and has no baseline: the studio would have taken bookings without the dashboard.",
            "Uptime is sampled about 17 times a day from one machine, and monitoring began nine days after version 1.0.0.",
        ],
        "learned": [
            "The cheapest reliable check was a person. Designing around the owner's bank check beat automating it away.",
            "Cutting scope by cost per transaction, not by effort, kept the first version free to run.",
            "A decision can be right at launch and wrong a month later. “No payment gateway” held until clients' payment apps began warning them about the pay link. I reopened it instead of defending it.",
            "Next time I would record the baseline first: how long reconciling the four tools took each week, so the result could be compared.",
        ],
        "sources": "Dated planning and decision notes, the release record, monitoring data and the product's own schema.",
    },

    # ───────────────────────────────────────────────────────────────
    {
        "slug": "zoro",
        "name": "Zoro Gaming",
        "title": ("A counter system that times,", "bills and books."),
        "kind": "Client product · Operations",
        "year": "2026",
        "poster": ("223", "sessions timed and billed"),
        "summary": "A command centre for a gaming lounge that replaced hand-timed sessions: it starts, times and bills every station, and takes bookings from customers' phones.",
        "meta": [
            ("Role", "Product lead: discovery, spec, build, rollout"),
            ("For", "Zoro Gaming Multiverse"),
            ("Timeline", "Started 14 Nov 2026; in use from 15 Nov 2026"),
            ("Commercial", "Paid client engagement, ₹50,000 to ₹75,000"),
            ("Status", "In daily use at the lounge; no official launch date set"),
            ("Built with", "React, Electron, TypeScript, Cloudflare"),
        ],
        "figures": [
            ("223", "sessions timed and billed, 15 Nov to 7 Dec 2026"),
            ("₹73,040", "billed through the system in those 23 days"),
            ("₹328", "average bill per session"),
            ("15", "versions released in 24 days, 15 Nov to 8 Dec 2026"),
        ],
        "problem": {
            "iam": "The person behind the counter of a gaming lounge with several consoles running at once.",
            "trying": "Start each session, know when it ends, and charge the right amount without arguing about the clock.",
            "but": [
                "Sessions were timed by hand.",
                "Snacks, extra players and extensions had to be added up at the end.",
                "Customers had no way to book a slot before turning up.",
            ],
            "because": "Timing, billing and bookings were separate manual steps, so the bill depended on someone remembering when a session started.",
            "evidence": "From the owner's description of the hand-timed process, by phone. I did not watch the counter myself before launch.",
        },
        "jobs": [
            "When players sit down, I want to start their station in one action, so nobody argues about when the clock began.",
            "When a session ends, I want one bill for time, players and snacks, so nothing is added up by hand.",
            "When the day closes, I want the takings on screen, so I am not counting a drawer.",
            "When a regular wants a console or the theatre room, I want them to book from their phone, so they do not turn up to a full lounge.",
        ],
        "positioning": {
            "for": "a gaming lounge owner running four PS5 consoles and a racing sim from one counter",
            "need": "to stop timing sessions by hand",
            "category": "a counter system for station timing, billing and bookings",
            "benefit": "starts, times and bills every station from one screen",
            "unlike": "a general billing app, or a stopwatch and a notebook",
            "differ": "the bill is worked out from the session itself, and the same system takes bookings from customers' phones",
        },
        "built": [
            "A command centre on the shop PC that starts, times and bills each station.",
            "Billing for time, number of players, snacks and drinks, discounts and advances, paid by cash or UPI.",
            "Daily takings and an expenses record.",
            "A customer app, installed from the browser, to book game time or the theatre room and add snacks.",
            "The app shows the shop as open only while the counter system has checked in within the last two minutes; out-of-hours bookings wait for the owner to accept.",
        ],
        "decisions": [
            ("Pay at the counter", "Bookings are taken online but paid in person. It keeps the lounge's existing cash and UPI habits and avoids refunds for no-shows."),
            ("An installable web app, not an app-store app", "Customers install it from the browser in one tap, with no store listing to maintain."),
            ("Bookings wait for the owner when the shop is closed", "A booking should never be confirmed by a system the owner is not watching."),
            ("Its own cloud account", "The lounge's data is kept entirely separate from other clients'."),
            ("Fix on day one, same day", "Two problems found on the first day of real use were fixed and shipped that day."),
        ],
        "out": [
            "Online payment.",
            "Loyalty points or memberships.",
            "Multi-branch support.",
        ],
        "metrics": [
            ("Daily use", "Sessions recorded every day, with no gaps", "Sessions on 23 consecutive days, 15 Nov to 7 Dec 2026"),
            ("Sessions billed through the system", "100% of sessions, none on paper", "223 sessions, ₹73,040"),
            ("Payment mix", "Tracked, no target", "69% cash, 31% UPI (154 and 69 sessions)"),
            ("Peak days handled", "No fallback to hand timing", "Most sessions: 31 on 22 Nov 2026. Highest takings: ₹9,400 on 28 Nov"),
            ("Bookings from the customer app", "One session in ten booked ahead, within 60 days of the app going out", "None so far: no customer booking by 8 Dec 2026. The one request on record is my own test on 6 Dec"),
            ("Problems fixed quickly", "A fix released within a day of the owner reporting it", "15 versions in 24 days; four on the first day. Time from report to fix was not logged"),
        ],
        "after": "Two problems found on the first day were fixed and shipped that day. By early December the system had reached version 1.2, driven by what the counter needed day to day.",
        "risks": [
            "The figures come from a data export dated 8 Dec 2026, not a live feed.",
            "Whether the customer app changes how busy the quiet weekdays are is still unknown.",
        ],
        "learned": [
            "Weekends carry the week: the four highest-takings days were all Saturdays or Sundays, each above ₹7,000, while most weekdays stayed near or under ₹2,000. One exception: Monday 7 Dec took ₹6,620 from 17 sessions, and I have not yet found out why.",
            "Shipping fixes the same day bought more trust than any feature.",
            "Next time I would time a handful of hand-billed sessions before launch, so the saving at the counter could be stated.",
            "Next time I would write one line after every call from the owner, and release notes for every version. Fifteen releases went out with no note of why.",
        ],
        "sources": "The system's own session and daily-takings export, dated 8 Dec 2026, the public release list, and the product's documentation.",
    },

    # ───────────────────────────────────────────────────────────────
    {
        "slug": "quantedge",
        "name": "QuantEdge",
        "title": ("A trading co-pilot,", "measured honestly."),
        "kind": "MBA capstone · Fintech",
        "year": "2026",
        "poster": ("74% → 53%", "the win rate after I audited my own scoring"),
        "summary": "A decision-support desk for NIFTY and SENSEX options buyers. It never places an order. The main result was finding that its own headline numbers were wrong, and rebuilding it around exits.",
        "meta": [
            ("Role", "Sole builder and product owner"),
            ("For", "MBA capstone; my own trading"),
            ("Timeline", "May 2026 to present; version 2 from Nov 2026"),
            ("Status", "In use; no setup yet proven"),
            ("Built with", "Node.js, SQLite, Electron, Groww API"),
        ],
        "figures": [
            ("74%", "the win rate version 1 first reported"),
            ("53%", "version 1's true win rate, once 205K “no trade” results were no longer counted as wins"),
            ("44.1%", "winners among 487 trades in version 2's two-year replay: different rules, so not comparable with 53%"),
        ],
        "problem": {
            "iam": "A retail trader buying index options with a small account.",
            "trying": "Know when to hold, when to book profit and when to get out.",
            "but": [
                "My own real-money trades showed the losses came from late exits, not from entries.",
                "Tools and vendor pages advertise high win rates that do not survive costs.",
                "A signal with no exit plan leaves the hardest decision to the moment it is made.",
            ],
            "because": "Most retail tooling is built to find entries, and is judged on win rate instead of rupees after costs.",
            "evidence": "My own trade history, then tests on two years of stored market data.",
        },
        "jobs": [
            "When the market is open, I want its state on one screen, so I am not reading five charts.",
            "When a setup appears, I want an instruction with a stop and a target, so the exit is decided before I am in the trade.",
            "When I doubt a rule, I want to see what it did on past days after costs, so I trust the record and not the win rate.",
        ],
        "positioning": {
            "for": "a retail options buyer with a small account",
            "need": "an honest read on when to exit",
            "category": "a decision-support desk",
            "benefit": "states the trade, the stop and the target, and shows what the same rules did over two years",
            "unlike": "signal services that sell a win rate",
            "differ": "it never places an order, and it reports its own failures alongside its results",
        },
        "built": [
            "A live desk: index prices polled every second, option chain, a signal ticket with strike, lots, stop and target.",
            "A replay room that plays any stored day through the same logic as the live desk.",
            "A ledger that replays the rules over two years of data, trade by trade.",
            "A practice mode on a copy of the account, clearly labelled, that never touches the real one.",
        ],
        "decisions": [
            ("It never places an order", "The app states the instruction; the trader decides and places it. That keeps the risk, and the accountability, with a person."),
            ("Judge in rupees after costs, not win rate", "Random entries with a 3% target and a 30% stop won 78% of the time and still lost ₹95 a trade. Win rate comes from the shape of the exit."),
            ("Rebuild around exits", "With an even exit, every strategy tested won 42 to 51% of the time against 45% for random entries. No direction edge was found, so version 2 focuses on exits."),
            ("One code path for live and replay", "A result is only worth trusting if the replay runs exactly what the live desk runs."),
            ("Write down what failed", "A lessons file takes one line per finding, and only when it has been measured."),
        ],
        "out": [
            "Automatic order placement.",
            "Stocks, futures or option selling.",
            "Any claim of a guaranteed win rate.",
        ],
        "metrics": [
            ("Honest win rate", "Counted only on trades actually taken", "53% for version 1, corrected from a reported 74%"),
            ("Profit after costs", "Positive over an out-of-sample period", "Not proven: none of nine fitted exits held on the next six months"),
            ("Setups passing all six pass/fail checks", "At least one", "None so far"),
            ("Worst losing run at one lot", "Smaller than the account", "₹25,000 to ₹43,000 against a ₹10,000 account"),
        ],
        "after": "Version 2's two-year replay shows 487 trades with 44.1% winners. That is a backtest on stored data, not a live result, and the page treats it that way.",
        "risks": [
            "Backtested growth is not evidence of future profit. No setup has enough trades to be called proven.",
            "A candle built from one price a second can miss a high or low that lasted less than a second.",
        ],
        "learned": [
            "The most valuable release was the one that proved the earlier numbers wrong.",
            "A metric that can be gamed by its own definition, like win rate, should not be the headline.",
            "Next time I would write the pass/fail checks before building the first version, not after it.",
        ],
        "sources": "The project's documentation, its lessons file, and the capstone record.",
    },

    # ───────────────────────────────────────────────────────────────
    {
        "slug": "kadhaisolai-studio",
        "name": "KadhaiSolai Recording Studio",
        "title": ("Narration sessions,", "filed and checked."),
        "kind": "Internal product · Audio",
        "year": "2026",
        "poster": ("Not launched", "phase 1 built; live recorder check still open"),
        "summary": "A Windows desktop app that manages audiobook narration and drives Audacity: it tracks authors, books, sessions and chapter markers, and only says “Saved” after checking the file on disk.",
        "meta": [
            ("Role", "Product owner and builder"),
            ("For", "KadhaiSolai, a Tamil audiobook channel"),
            ("Timeline", "From 27 Oct 2026"),
            ("Status", "Phase 1 built; live-Audacity check still open"),
            ("Built with", "React, Electron, TypeScript, SQLite"),
        ],
        "figures": [],
        "problem": {
            "iam": "A narrator recording long Tamil audiobooks, chapter by chapter, over many sessions.",
            "trying": "Record a session and know exactly which book, chapter and take it belongs to.",
            "but": [
                "Audacity records well but knows nothing about authors, books or sessions.",
                "Files and project folders have to be named and organised by hand.",
                "If the recorder closes mid-session, nothing says what was lost.",
            ],
            "because": "The recording tool and the record-keeping are separate, so the link between a take and its chapter exists only in someone's head.",
            "evidence": "From running the channel's own recording process. Not yet validated with narrators outside it.",
        },
        "jobs": [
            "When I sit down to record, I want to start the right book from the app, so I never hunt for a project file or record into the wrong one.",
            "When a chapter ends, I want to mark it as I go, so I am not finding chapter breaks afterwards.",
            "When I finish a session, I want proof the file is on disk, so I can close the recorder without worry.",
            "When the recorder crashes, I want to be told next time what was interrupted, so I know what to check.",
        ],
        "positioning": {
            "for": "an audiobook narrator working in long sessions",
            "need": "every take filed against its book and chapter",
            "category": "a narration manager that controls Audacity",
            "benefit": "keeps authors, books, sessions and markers in one library and organises the files",
            "unlike": "recording in Audacity alone",
            "differ": "it confirms the save by checking the file on disk, and flags any session that ended unexpectedly",
        },
        "built": [
            "Authors and books, recorder controls, sessions and chapter markers.",
            "Start, pause, resume and stop, sent to Audacity as a fixed list of allowed commands.",
            "“Saved” shown only after the project file is found on disk, non-empty and freshly modified.",
            "Interrupted sessions flagged on the next launch; history is never rewritten.",
            "Backups with an integrity check.",
        ],
        "decisions": [
            ("Audacity still records the audio", "Replacing a trusted recorder was not the problem. The gap was everything around it."),
            ("Only allow-listed commands", "The interface never sends raw command text to Audacity, so a bug cannot issue an arbitrary command."),
            ("Verify, then say “Saved”", "A save message that can be wrong is worse than none."),
            ("Marker times shown as approximate", "They come from the app's clock, not Audacity's, so the interface marks them with a tilde instead of implying precision."),
            ("Local-first", "Recordings stay on the narrator's machine; nothing is uploaded."),
        ],
        "out": [
            "Editing and export workflow, QC reports and revisions (phase 2).",
            "Payments, calendar and analytics (phase 3).",
        ],
        "metrics": [
            ("Sessions lost to an unflagged crash", "Zero", "Not measured yet"),
            ("Takes filed against the right chapter", "All", "Not measured yet"),
            ("Phase 0: each command confirmed on the installed Audacity", "Complete before a real book", "Still open"),
        ],
        "after": "",
        "risks": [
            "It has not yet been checked against a live Audacity. Until that is done it should not be relied on for a real book.",
        ],
        "learned": [
            "Stating plainly what has not been verified is part of the product, not an apology for it.",
        ],
        "sources": "The product's own documentation, including its stated status.",
    },

    # ───────────────────────────────────────────────────────────────
    {
        "slug": "eskay",
        "name": "Eskay Therapeutics",
        "title": ("From a government tender", "to a quotation."),
        "kind": "Client product · Inventory",
        "year": "2026",
        "poster": ("Built", "awaiting its first real tender"),
        "summary": "Inventory management for a pharmaceutical distributor in Ghana. Upload a tender in almost any format and get a quotation of what can be supplied from current stock, with unavailable items highlighted.",
        "meta": [
            ("Role", "Product lead: spec and build"),
            ("For", "Eskay Therapeutics, a pharmaceutical distributor in Ghana"),
            ("Timeline", "From 12 Nov 2026"),
            ("Status", "Built and packaged for installation"),
            ("Built with", "Python, React, TypeScript, SQLite, offline OCR"),
        ],
        "figures": [],
        "problem": {
            "iam": "A sales or tender officer at a pharmaceutical distributor that answers government tenders.",
            "trying": "Answer a tender quickly with a quotation I can stand behind.",
            "but": [
                "Tenders arrive as PDFs, scans, photos, Word files and spreadsheets.",
                "Each line has to be matched to a medicine by name, strength and dosage form.",
                "Stock must also clear the tender's shelf-life rule, batch by batch.",
            ],
            "because": "Matching tender lines to stock and checking expiry is done by hand, so a quotation is slow and a wrong strength is an easy mistake.",
            "evidence": "From the client's description of the tender process. Time saved per tender has not been measured.",
        },
        "jobs": [
            "When a tender arrives, in whatever format, I want it turned into a list of lines, so I check it and do not retype it.",
            "When I review the lines, I want to see which can be supplied in full, in part or not at all, so I quote only what we hold.",
            "When stock is allocated, I want the earliest-expiring batches that still meet the shelf-life rule, so old stock moves without breaking the tender.",
            "When the quotation is ready, I want it as a PDF or spreadsheet, so I can send it as it is.",
        ],
        "positioning": {
            "for": "a pharmaceutical distributor answering government tenders",
            "need": "a quotation built from real stock, not from memory",
            "category": "an inventory and tender quotation system",
            "benefit": "reads the tender, matches each line to the catalogue and allocates stock by expiry",
            "unlike": "a spreadsheet or general inventory software",
            "differ": "it never matches a different strength automatically, and it runs on one office PC with no internet",
        },
        "built": [
            "Upload of PDF, scanned PDF, photo, Word, Excel or CSV; scans go through offline OCR.",
            "Parsing that finds the item table, quantities and, where possible, the reference, closing date and shelf-life rule.",
            "Matching scored on name, strength and dosage form, with every match confirmed by a person.",
            "Corrections remembered for the next tender.",
            "Stock allocated earliest-expiry-first, skipping batches that fail the shelf-life rule.",
            "Lines marked available, partly available or not available; download as PDF or Excel.",
            "A vehicle cost module: fuel, servicing, parts, trips, drivers, incidents and reminders.",
        ],
        "decisions": [
            ("A person confirms every match", "A wrong medicine in a tender quotation is not an acceptable error, so automation proposes and a person decides."),
            ("Never auto-match a different strength", "The most dangerous near-miss is the same drug at another strength."),
            ("Stock is a ledger", "Every change writes a row that is never edited or deleted, so any quantity can be traced."),
            ("Quotations are snapshots", "Details and prices are copied onto the quotation, so an issued document does not change when the catalogue does."),
            ("Runs on one PC, offline", "No paid services and no dependence on the office's internet connection."),
        ],
        "out": [
            "Proforma and tax invoices: the buttons are present but locked until their templates are added.",
            "Cloud hosting or multi-site sync.",
        ],
        "metrics": [
            ("Time from tender to quotation", "Half the manual time or less, on the same tender", "Not measured yet"),
            ("Lines matched without correction", "Four lines in five by the fifth tender", "Not measured yet"),
            ("Quotations issued with a wrong strength", "Zero", "Prevented by design; not yet counted in use"),
        ],
        "after": "",
        "risks": [
            "No usage data yet. Whether it has replaced the manual process is unverified.",
            "OCR on poor scans will need a person to correct more lines.",
            "The vehicle cost module sits outside the tender problem. It widened the first version before the core flow had run on one real tender.",
        ],
        "learned": [
            "In a regulated domain, the right role for automation is to propose, and to make the human check fast.",
        ],
        "sources": "The product's own documentation.",
    },

    # ───────────────────────────────────────────────────────────────
    {
        "slug": "kadhaisolai-live",
        "name": "KadhaiSolai Live",
        "title": ("An always-on radio stream,", "built for a free server."),
        "kind": "Internal product · Media",
        "year": "2026",
        "poster": ("Built", "a week of continuous running still to prove"),
        "summary": "A small server that keeps a Tamil audiobook channel playing as a continuous live stream on YouTube, in upload order, without downloading or storing a single file.",
        "meta": [
            ("Role", "Product owner and builder"),
            ("For", "KadhaiSolai, a Tamil audiobook channel"),
            ("Timeline", "From 8 Nov 2026"),
            ("Status", "Built; designed to run on a free cloud server"),
            ("Built with", "Python, Docker, React, TypeScript"),
        ],
        "figures": [],
        "problem": {
            "iam": "The person running an audiobook channel with a back catalogue of long, multi-part stories.",
            "trying": "Keep the channel playing around the clock so listeners can tune in at any time.",
            "but": [
                "A live stream needs a machine that is always on.",
                "Multi-part stories must play in order, and new uploads should join the queue.",
                "Long audiobooks outlast the six-hour links the platform issues.",
            ],
            "because": "Streaming from a home PC ties the channel to that PC being on, and re-hosting the audio would mean storing the whole catalogue.",
            "evidence": "From running the channel. Listener demand for a live stream has not been measured.",
        },
        "jobs": [
            "When I am away from my computer, I want the stream to stay live, so listeners can tune in at any hour.",
            "When a story has several parts, I want them played in order, so nobody hears part 3 before part 1.",
            "When I want a particular story next, I want to reorder the queue, so I do not have to stop the stream.",
        ],
        "positioning": {
            "for": "a channel owner with a long audio back catalogue",
            "need": "a continuous live stream without a machine left running at home",
            "category": "a self-hosted live radio server",
            "benefit": "plays the channel's own videos in order, around the clock",
            "unlike": "streaming from a desktop app",
            "differ": "nothing is downloaded or stored, and it fits inside a free cloud tier",
        },
        "built": [
            "Playback of the channel's videos in upload order, with new uploads added next.",
            "Audio read straight from the source at playback speed; long stories refreshed in parts before links expire.",
            "A vertical live scene: logo, clock, now-playing card, progress bar and what is next.",
            "A dashboard to go live, reorder the queue and change settings.",
            "An optional second destination on Instagram.",
        ],
        "decisions": [
            ("Store nothing", "Reading audio at playback speed avoids hosting a copy of the catalogue."),
            ("Free cloud tier", "The stream is estimated to use about 1 TB of traffic a month, inside the free allowance."),
            ("Dashboard not exposed to the internet", "It is reached through a secure tunnel, so there is no public login to attack."),
            ("Run it locally first", "The same container runs on a PC, so it can be proven before moving to a server."),
        ],
        "out": [
            "Live chat moderation.",
            "Scheduling specific stories for specific hours.",
        ],
        "metrics": [
            ("Hours live without intervention", "168 hours, one full week, with no restart", "Not measured yet"),
            ("Concurrent listeners", "Measured for the first month, then a target is set", "Not measured yet"),
            ("Monthly cost", "Zero", "Within the free tier by design"),
        ],
        "after": "",
        "risks": [
            "It depends on the source platform continuing to serve audio links the same way.",
            "A free tier can be reclaimed or changed by the provider.",
            "It reads audio from the platform with a third-party tool. Whether that fits the platform's terms, even for my own uploads, has to be checked before it runs unattended.",
            "It was built before demand was checked: no listener has asked for a live stream.",
        ],
        "learned": [
            "Constraints did the design work here: no budget and no storage led directly to the architecture.",
            "Next time I would test demand first: one evening streamed from a PC would have shown whether anyone tunes in.",
        ],
        "sources": "The product's own documentation.",
    },

    # ───────────────────────────────────────────────────────────────
    {
        "slug": "apex-control",
        "name": "Apex Control",
        "title": ("One dashboard for every project", "we look after."),
        "kind": "Internal product · Operations",
        "year": "2026",
        "poster": ("In daily use", "10 projects, one monthly client report so far"),
        "summary": "The tool Apex Digital Systems runs on: every project, its sites and uptime, releases, tasks, invoices and renewals in one place, with a monthly report for each client.",
        "meta": [
            ("Role", "Product owner and builder"),
            ("For", "Apex Digital Systems, internally"),
            ("Timeline", "From Nov 2026"),
            ("Status", "In daily use"),
            ("Built with", "React, TypeScript, Electron, Express, SQLite"),
        ],
        "figures": [
            ("10", "projects in the register"),
            ("432", "uptime checks recorded since 23 Nov 2026, all on one client's site so far"),
            ("1", "monthly client report produced, for November 2026"),
        ],
        "problem": {
            "iam": "The founder of a small software studio with several client products live at once.",
            "trying": "Know the state of every project without opening each one.",
            "but": [
                "Uptime, releases, tasks and invoices live in different places.",
                "A client asking “is it up, and what changed?” takes digging to answer.",
                "Domain and service renewals are easy to miss.",
            ],
            "because": "Each project was set up separately, so there was no single record of what we are responsible for.",
            "evidence": "From running the studio. This is my own problem, so the user research is first-hand.",
        },
        "jobs": [
            "When a client asks whether their site is up, I want the answer on one screen, so I am not opening each project.",
            "When something ships, I want it recorded with its date, so I can say what changed and when.",
            "When the month ends, I want a report of uptime and changes for each client, so they see it without asking.",
            "When a new project is quoted, I want prices from one list, so two clients are not quoted differently for the same thing.",
        ],
        "positioning": {
            "for": "a small studio maintaining several client products",
            "need": "one record of what it runs and owes",
            "category": "a project, uptime and maintenance dashboard",
            "benefit": "puts monitoring, releases, tasks and billing for every project on one screen",
            "unlike": "a mix of an uptime service, a task board and a spreadsheet",
            "differ": "it is built around the monthly client report, so the data it collects is the data clients ask for",
        },
        "built": [
            "A project register with stage, stack and links.",
            "Uptime checks for each monitored site, with response times and alerts.",
            "Site audits with a score.",
            "Releases, tasks, leads, invoices and renewals per project.",
            "A priced feature catalogue for quotations.",
            "A monthly report per client.",
        ],
        "decisions": [
            ("Build around the monthly report", "If a figure is not worth reporting to a client, it is not worth collecting."),
            ("A desktop app with a local database", "Client and billing data stays on the studio's own machine."),
            ("Monitoring in the same tool", "Uptime next to releases shows whether a change caused a problem."),
        ],
        "out": [
            "Client logins.",
            "Time tracking.",
        ],
        "metrics": [
            ("Monitored uptime", "Reported monthly", "100% of 432 checks on the first monitored client"),
            ("Monthly reports sent on time", "Every client, every month, in the first week", "First report produced for November 2026; delivery date not recorded"),
            ("Renewals missed", "Zero", "Not measured yet"),
        ],
        "after": "The uptime figures on this portfolio's homepage are read from Apex Control.",
        "risks": [
            "It monitors from one machine, so an outage of that machine looks like a gap in the data.",
        ],
        "learned": [
            "Starting from the report a client reads made it obvious which features mattered.",
        ],
        "sources": "The product's own data.",
    },

    # ───────────────────────────────────────────────────────────────
    {
        "slug": "kronos-command",
        "name": "Kronos Command",
        "title": ("A command centre", "for each client we market."),
        "kind": "Internal product · Marketing",
        "year": "2026",
        "poster": ("In development", "no usage data yet"),
        "summary": "The working tool of Kronos Digital, a marketing agency: choose a company, and open its own command centre with channels, content pipeline, playbooks and brand brief.",
        "meta": [
            ("Role", "Product owner and builder"),
            ("For", "Kronos Digital, internally"),
            ("Timeline", "2026"),
            ("Status", "In development"),
            ("Built with", "React, TypeScript, Electron"),
        ],
        "figures": [],
        "problem": {
            "iam": "Someone running marketing for several companies at once.",
            "trying": "Switch from one client to the next and pick up exactly where I left off.",
            "but": [
                "Each client has its own channels, brand voice and content in progress.",
                "Playbooks and tools are shared, but the work is not.",
                "Context is lost every time I switch.",
            ],
            "because": "General tools organise by channel or by task, not by client, so the client's whole picture is never on one screen.",
            "evidence": "From my own agency work. Not yet validated with other agencies.",
        },
        "jobs": [
            "When I start work, I want to choose the company first, so I see only that client's work.",
            "When I pick a client back up, I want to see what is planned, in progress and published, so I resume without rebuilding the picture.",
            "When a playbook works, I want to reuse it for another client, so nothing of the first client's is copied across.",
        ],
        "positioning": {
            "for": "a small marketing agency with several clients",
            "need": "each client's work kept whole and separate",
            "category": "a growth dashboard organised by client",
            "benefit": "opens on a company picker and gives each company its own command centre",
            "unlike": "a shared content calendar",
            "differ": "data, pipeline and brand brief are separate per company, while connections and playbooks are shared",
        },
        "built": [
            "A company picker as the first screen.",
            "A command centre per company: channels, content pipeline, playbooks and tools.",
            "A separate data file, pipeline and brand brief for each company.",
            "Connections shared across companies.",
        ],
        "decisions": [
            ("Organise by company first", "The switch between clients is the moment context is lost, so it became the first screen."),
            ("Separate data per company", "One client's material should never appear in another's workspace."),
            ("Shared connections", "Setting up the same integration once per client would be wasted work."),
            ("Design direction chosen from rendered previews", "I picked the visual style from rendered previews and recorded the reason for each choice."),
        ],
        "out": [
            "Client-facing logins.",
            "Billing.",
        ],
        "metrics": [
            ("Time to resume a client's work", "Under a minute from opening the app to the right client's pipeline", "Not measured yet"),
            ("Content shipped per client per week", "Counted weekly for a month, then a target is set", "Not measured yet"),
        ],
        "after": "",
        "risks": [
            "It is still in development and has no usage data.",
        ],
        "learned": [
            "Recording each design decision with its one reason made later changes faster to judge.",
        ],
        "sources": "The product's own design record.",
    },

    # ───────────────────────────────────────────────────────────────
    {
        "slug": "redmoon-tools",
        "name": "Red Moon production tools",
        "title": ("A production house", "that runs on its own tools."),
        "kind": "Internal products · Film and photo",
        "year": "2026",
        "poster": ("In use", "on our own productions; nothing measured yet"),
        "summary": "Three local tools built for The Red Moon Productions: a studio that turns a story prompt into a 2D animated video, a pipeline from narration to a finished YouTube video, and a batch editor for RAW photos.",
        "meta": [
            ("Role", "Product owner and builder"),
            ("For", "The Red Moon Productions, internally"),
            ("Timeline", "From Jul 2026"),
            ("Status", "In use for our own productions"),
            ("Built with", "Node, Python, FFmpeg, local AI models"),
        ],
        "figures": [
            ("8 of 8", "milestones complete in the animation studio"),
            ("16", "looks in the photo editor: seven hand-built, nine film stocks"),
        ],
        "problem": {
            "iam": "A small production house making story videos, animation and photo sets.",
            "trying": "Get from a script or a shoot to a finished piece without a studio's budget.",
            "but": [
                "Cloud AI tools charge per use and change their terms.",
                "Characters drift from scene to scene when generated one image at a time.",
                "Editing a full photo set to one consistent look takes hours by hand.",
            ],
            "because": "Each step used a different paid service, so cost and consistency were both out of our hands.",
            "evidence": "From our own productions. These tools were built to remove costs we were paying.",
        },
        "jobs": [
            "When I have a story, I want it taken through to a video I can publish, so no step depends on a paid service.",
            "When a story runs over many scenes, I want each character to look the same throughout, so it reads as one piece.",
            "When a shoot comes back, I want one consistent grade across the folder, so I am not editing frame by frame and the originals stay untouched.",
        ],
        "positioning": {
            "for": "a small production house",
            "need": "repeatable output without per-use fees",
            "category": "a set of local production tools",
            "benefit": "takes a story, a narration or a photo folder to a finished result on one machine",
            "unlike": "cloud generation services",
            "differ": "everything runs offline on one machine",
        },
        "built": [
            "Animation Studio: story, screenplay, scenes, characters, animation, voice and render, ending in an MP4.",
            "Production Studio: narration to a YouTube video, short clips, subtitles and thumbnail, with characters that stay consistent.",
            "Darkroom: scene grouping, four proposed looks shown on your own photos, then a uniform edit across the set.",
            "In all three, originals are never modified.",
        ],
        "decisions": [
            ("Offline first", "No cloud services and no paid APIs, so there is no fee per video. The costs are the machine, the electricity and my time."),
            ("Commercially licensed models only, in Production Studio", "A legal checklist is kept with the pipeline, because the output is published."),
            ("Characters as layered, riggable parts", "Parts that can be animated independently are what keep a character consistent."),
            ("Propose looks on the user's own photos", "A look is only meaningful on the pictures it will be applied to."),
            ("Each stage can run alone and skips finished work", "A long render can be resumed instead of restarted."),
        ],
        "out": [
            "Cloud rendering.",
            "Collaboration between several editors.",
        ],
        "metrics": [
            ("Cost per finished video", "No per-use fees", "No per-use fees by design; hardware and time not costed"),
            ("Time from narration to published video", "Measured on the next five productions, then a target is set", "Not measured yet"),
            ("Animation pipeline", "End to end, offline", "All eight milestones complete"),
        ],
        "after": "",
        "risks": [
            "Film looks are approximations of the stocks, not measured profiles.",
            "Local models need a capable machine; this does not travel to a laptop.",
        ],
        "learned": [
            "Owning the pipeline traded subscription cost for setup time, which only pays off if we produce often. I have not yet counted how often we do.",
        ],
        "sources": "Each tool's own documentation.",
    },
]

# The research pieces live in tools/research.py.


# ═══════════════════════════════════════════════════════════════════════
# Before launch / launch / after launch
# Added per case. The same rule applies: nothing here that the product's
# own records do not support. "next" is either the real backlog ("backlog")
# or clearly labelled as proposed ("proposed").
# ═══════════════════════════════════════════════════════════════════════
LIFECYCLE = {
    "crosslens": {
        "discovery": [
            "The studio ran on four tools: a Google Sheet for clients and money owed, Google Calendar for shoot dates, a personal UPI QR and cash for payments, and WhatsApp for enquiries.",
            "The owner set three ground rules before any design: security comes first, nothing paid unless agreed, and the public website keeps its look and speed.",
            "He asked for backups he could open himself: copies on the studio PC and in Google Drive, as Excel.",
            "An earlier plan proposed a desktop installer, an offline copy of client data, a payment gateway and a WhatsApp bot. I reviewed each against cost and risk and changed all four.",
        ],
        "alternatives": [
            ("Keep the sheet and the calendar", "Free and familiar, but nothing connects a booking to its dates or its payments."),
            ("A payment gateway", "Checks payments automatically, at a fee on every one, for a studio paid mostly in cash and personal UPI."),
            ("A server we manage ourselves", "Most control, and the most chances to get security wrong: we would patch, firewall and back it up."),
        ],
        "phases": [
            ("Phase 0", "Foundations: where the data lives, two-step sign-in, roles, backups, audit log", "Shipped in 1.0.0"),
            ("Phase 1", "Clients, bookings and the shoot-date calendar", "Shipped in 1.0.0"),
            ("Phase 2", "Money: UPI payments, PDF bills and quote cards", "Shipped in 1.0.0"),
            ("Phase 3", "Services and packages managed from the dashboard", "In the plan"),
            ("Phase 4", "Private client galleries", "Built ahead of Phase 3"),
            ("Phase 5", "Optional paid automation, such as WhatsApp reminders", "Deferred on cost"),
        ],
        "stories": [
            ("the owner", "a pay link carrying the exact amount and a booking reference", "each payment is easy to match", "The QR opens the client's UPI app with the amount and reference already filled in."),
            ("the owner", "a payment to stay pending until I confirm it", "a screenshot is never treated as money", "Only the owner can mark a payment claim as paid."),
            ("a crew member", "to see the shoots assigned to me", "I know where to be", "Staff see the calendar and their own shoots, with no money and no export."),
            ("the owner", "a nightly backup I can open in Excel", "I am never locked out of my own data", "A password-protected workbook and a full database copy reach the studio's Google Drive every night."),
        ],
        "launch": {
            "status": "In beta test with the studio since version 1.0.0 on 14 Nov 2026; launching on 25 Dec 2026",
            "rollout": "Three releases in four days. The rebuilt public website went live on 11 Nov, the studio guide and handover pack followed on 12 Nov, and the dashboard reached version 1.0.0 on 14 Nov 2026. The studio has been beta testing it on real bookings since; launch is set for 25 Dec 2026. Every figure on this page comes from the beta test.",
            "readiness": [
                "Two-step sign-in set up for every team member.",
                "Backups running to the studio's own Google Drive.",
                "A guide for day-to-day use, written before the dashboard went live.",
                "A handover pack: who owns each account, where the keys are kept, and what to do if something goes wrong.",
                "The dashboard on its own private address, separate from the public website.",
            ],
        },
        "changes": [
            "Uptime monitoring began on 23 Nov 2026: 432 checks since, none failed.",
            "Site audits run from Apex Control, our own monitoring tool, on 23 Nov and 18 Dec 2026 scored the website 98 out of 100, and the studio app 88 out of 100 with no failures and six warnings.",
            "A monthly report to the studio started with November 2026.",
            "6 Dec 2026: album picks by family member went live. In use, one family member's photo picks were replacing another's on the same link. The owner chose one link with a “Who is picking?” step and a priority order that only the studio sets. It was checked with 76 local tests and 38 on the hosted version, and links already sent to clients were left as they were.",
            "17 Dec 2026: a second private link, for finished and edited photos, was agreed with the owner. Planned, not built.",
            "19 Dec 2026: clients' payment apps sometimes showed a warning on the pay link, because the studio is paid on personal payment IDs, not merchant ones. That cannot be fixed in code. I compared a payment gateway with a free merchant ID and recommended adding the gateway as a second way to pay. Nothing is built yet.",
        ],
        "feedback": "The owner gives feedback by phone and in planning sessions. Three sessions are kept as dated decision notes (6, 17 and 19 Dec 2026), and each is listed above. The calls have no transcript, so there are no quotes on this page.",
        "next_kind": "backlog",
        "next": [
            "A verified way to pay online, so clients' payment apps stop warning them.",
            "The final-photos link agreed on 17 Dec 2026.",
            "A pipeline board to drag bookings from enquiry to closed.",
            "Saved views such as “Owes money” and “Editing this week”.",
            "A client timeline: every note, message, payment and status change on one page.",
            "Tasks and notes assigned to a crew member.",
            "Spreadsheet import with a preview before anything is saved.",
            "Automatic reminders, such as a balance reminder three days before a shoot.",
            "Shoot dates kept in step with the studio's Google Calendar.",
        ],
    },

    "zoro": {
        "discovery": [
            "Sessions were started and timed by hand, and the bill was worked out at the end.",
            "The lounge runs four PS5 consoles and a racing sim from one counter.",
            "Customers pay at the counter, by cash or UPI.",
        ],
        "alternatives": [
            ("A stopwatch and a notebook", "What the lounge already did: free, and dependent on someone remembering each start time."),
            ("A general billing app", "Bills items well but has no idea a station is running, so time still has to be worked out by hand."),
        ],
        "phases": [
            ("First", "Counter system: start, time and bill each station; daily takings", "Shipped 15 Nov 2026"),
            ("Then", "Customer app: book game time or the theatre room, add snacks", "Built"),
            ("Not planned", "Online payment: customers pay at the counter", "Left out on purpose"),
        ],
        "stories": [
            ("the person at the counter", "to start a session on a station with one action", "the clock is never in dispute", "The station shows its running time and when it ends."),
            ("the person at the counter", "one bill for time, players, snacks, discounts and advances", "nothing is added up by hand", "Closing a session produces the total and records how it was paid."),
            ("a customer", "to book game time or the theatre room from my phone", "I do not turn up to a full lounge", "A booking shows free times and is confirmed by the shop."),
            ("the owner", "bookings made while the shop is closed to wait for me", "nothing is promised that I have not seen", "Bookings made while the shop is closed wait for the shop to confirm, even with instant confirmation on."),
        ],
        "launch": {
            "status": "In daily use from 15 Nov 2026; no official launch date set",
            "rollout": "It went straight onto the shop PC on 15 Nov 2026 and recorded sessions on each of the 23 days to 7 Dec 2026. There has been no official launch, and no date is set for one.",
            "readiness": [
                "Running on the shop PC at the counter.",
                "The shop's data kept in its own cloud account, with exports of sessions, takings and expenses.",
                "Two problems found on the first day, fixed and shipped the same day.",
            ],
        },
        "changes": [
            "15 versions were released between 15 Nov and 8 Dec 2026: four on the first day, and five across 7 and 8 Dec. The system is now on version 1.2.2.",
            "23 trading days of data now show the weekly pattern: the four highest-takings days were all Saturdays or Sundays.",
        ],
        "feedback": "The owner reports problems and requests by phone, and each became a release. The calls were not written down, so there are no quotes on this page and no record of which call led to which version.",
        "next_kind": "proposed",
        "next": [
            "Measure how many sessions arrive through the customer app.",
            "Use the weekday and weekend pattern to test an offer on quiet days.",
            "Replace the dated export with a live feed of the figures.",
        ],
    },

    "quantedge": {
        "discovery": [
            "My own real-money trades showed the losses came from late exits, not from entries.",
            "The first version reported a 74% win rate. Checking the scoring found 205K “no trade” results counted as wins; the true figure was 53%.",
            "Random entries with a 3% target and a 30% stop won 78% of the time and lost ₹95 a trade: win rate is produced by the exit.",
            "With an even exit, every strategy tested won between 42% and 51% of the time, against 45% for random entries.",
        ],
        "alternatives": [
            ("Signal services", "Sell a win rate, which the tests showed can be high while the account loses money."),
            ("A broker's charts alone", "Show the market, but give no instruction and no record of what a rule did in the past."),
        ],
        "phases": [
            ("Version 1", "A terminal that scores signals with a rule engine and machine-learning models", "Built"),
            ("Audit", "Found the mis-scored results and corrected the win rate", "Done"),
            ("Tests", "A strategy exam and pass/fail checks on two years of data", "Done, Nov 2026"),
            ("Version 2", "A desk, a replay room and a ledger, rebuilt around exits", "Built, Nov 2026"),
        ],
        "stories": [
            ("a trader", "an instruction with a strike, a stop and a target", "the exit is decided before the trade", "Every signal ticket shows lots, cost, stop, target and running profit or loss."),
            ("a trader", "to replay any stored day", "I can see what the rules would have done", "The replay uses the same code as the live desk."),
            ("a trader", "a practice mode", "I can rehearse without risk", "Practice runs on a copy of the account, is labelled everywhere, and never changes the real one."),
            ("a trader", "the app never to place an order", "the decision stays mine", "The app can only read prices, option chains and history."),
        ],
        "launch": {
            "status": "A personal tool; no public release",
            "rollout": "There was no launch in the usual sense. It runs on my own machine and is used for my own trading and for the capstone.",
            "readiness": [
                "One code path for the live desk and the replay.",
                "Practice mode separated from the real account.",
                "Access keys kept on the machine and never shown or logged.",
            ],
        },
        "changes": [
            "Live prices have come from Groww's API since 16 Nov 2026.",
            "Filling in missing index days on 15 Nov 2026 changed the two-year replay from 458 trades to 487, and lowered its result. The page reports the later, lower figure.",
            "A lessons file now records each finding, one line at a time, only once measured.",
        ],
        "feedback": "This has one user: me. It has not been tested with other traders.",
        "next_kind": "proposed",
        "next": [
            "Find one setup that passes all six pass/fail checks.",
            "Log 30 live trades taken on the app's instruction, then compare them with the replay of the same days. Until then no live result is claimed.",
            "Test it with a second trader before drawing any wider conclusion.",
        ],
    },

    "kadhaisolai-studio": {
        "discovery": [
            "Audacity records well but has no concept of authors, books or sessions.",
            "Files and project folders were named and organised by hand.",
            "A recorder closing mid-session left no record of what was lost.",
        ],
        "alternatives": [
            ("Audacity alone", "Reliable recording, with all the record-keeping left to the narrator."),
            ("A full audio workstation", "More editing power than needed, and still no model of books and chapters."),
        ],
        "phases": [
            ("Phase 0", "Confirm each Audacity command on the installed version", "Still open"),
            ("Phase 1", "Authors, books, recorder controls, sessions, markers, file organisation, backups", "Built"),
            ("Phase 2", "Editing and export workflow, QC reports, revisions", "Not built"),
            ("Phase 3", "Payments, calendar, analytics", "Not built"),
        ],
        "stories": [
            ("a narrator", "to start recording the right book from the app", "I never record into the wrong project", "Start opens the book's project in Audacity before recording begins."),
            ("a narrator", "“Saved” to mean saved", "I can close the session with confidence", "The message appears only after the project file is found on disk, non-empty and freshly modified."),
            ("a narrator", "an interrupted session flagged next time", "I know what to check", "A session that ended unexpectedly is shown on the dashboard at next launch."),
        ],
        "launch": {
            "status": "Not launched",
            "rollout": "It has not been used on a real book. The gate is Phase 0.",
            "readiness": [
                "Still to do: confirm every command against a live Audacity.",
                "Still to do: record one full chapter end to end and restore it from a backup.",
                "Done: backups with an integrity check.",
            ],
        },
        "changes": [],
        "feedback": "None yet: it has not been used in production.",
        "next_kind": "proposed",
        "next": [
            "Complete Phase 0 on the installed Audacity version.",
            "Run it on one real chapter before a whole book.",
        ],
    },

    "eskay": {
        "discovery": [
            "Tenders arrive in many formats: PDF, scanned PDF, photo, Word, Excel and CSV.",
            "Each line has to be matched on name, strength and dosage form.",
            "Stock must also clear the tender's shelf-life rule, batch by batch.",
        ],
        "alternatives": [
            ("A spreadsheet", "Flexible, but matching and expiry checks are done by eye."),
            ("General inventory software", "Tracks stock, but does not read a tender or allocate by expiry against a shelf-life rule."),
        ],
        "phases": [
            ("Core", "Tender upload, extraction, matching, review, quotation", "Built"),
            ("Added", "Vehicle costs: fuel, servicing, parts, trips, drivers, reminders", "Built"),
            ("Locked", "Proforma and tax invoices", "Buttons present, templates not added"),
        ],
        "stories": [
            ("a tender officer", "to upload a tender in whatever format it arrived", "I do not retype it", "Tables are read directly and scans go through offline OCR."),
            ("a tender officer", "to confirm or correct each match", "nothing wrong reaches a quotation", "No line is quoted until a person has confirmed it, and corrections are remembered."),
            ("an inventory manager", "stock allocated from the earliest expiry that still qualifies", "old stock moves first without breaking the tender's rule", "Batches failing the shelf-life rule are skipped."),
        ],
        "launch": {
            "status": "Built; use not yet confirmed",
            "rollout": "It is built to be installed on one office PC, with an option to reach it from other devices on the office network.",
            "readiness": [
                "Done: a demo mode with sample medicines and a sample tender, kept apart from real data.",
                "Done: one command to start it, and a first visit that sets up the administrator account.",
                "Still to do: load the real catalogue and stock, and run one real tender end to end.",
            ],
        },
        "changes": [],
        "feedback": "None recorded yet.",
        "next_kind": "proposed",
        "next": [
            "Time one real tender against the manual process.",
            "Track how many lines need correcting, tender by tender.",
            "Add the proforma and tax invoice templates.",
        ],
    },

    "kadhaisolai-live": {
        "discovery": [
            "A live stream needs a machine that is always on.",
            "Multi-part stories must play in order, with new uploads joining the queue.",
            "Long audiobooks outlast the six-hour links the platform issues.",
        ],
        "alternatives": [
            ("Streaming from a desktop app", "Works, as long as the home PC never sleeps or restarts."),
            ("A paid streaming service", "Removes the PC, at a monthly cost the channel does not carry today."),
        ],
        "phases": [
            ("Core", "Queue in upload order, audio read at playback speed, the live scene", "Built"),
            ("Control", "Dashboard: go live, reorder, settings", "Built"),
            ("Optional", "Instagram as a second destination", "Built"),
        ],
        "stories": [
            ("a channel owner", "the stream to keep playing with my PC off", "listeners can tune in at any hour", "The server runs in a container on a cloud machine."),
            ("a channel owner", "parts to play in order", "a story is never heard out of sequence", "Videos play in upload order and new uploads play next."),
            ("a channel owner", "to reorder the queue", "I can put a story on next", "The dashboard changes the order without stopping the stream."),
        ],
        "launch": {
            "status": "Built; continuous running not yet confirmed",
            "rollout": "The same container runs on a PC first, then on a free cloud server.",
            "readiness": [
                "Done: runs locally in one command.",
                "Done: the dashboard sits behind a password and is reached through a secure tunnel, not a public address.",
                "Still to do: a full week live without intervention.",
            ],
        },
        "changes": [],
        "feedback": "None recorded yet.",
        "next_kind": "proposed",
        "next": [
            "Log hours live and any restarts.",
            "Track concurrent listeners to see whether a live stream is wanted.",
        ],
    },

    "apex-control": {
        "discovery": [
            "Uptime, releases, tasks and invoices for each client lived in different places.",
            "Answering “is it up, and what changed?” meant looking in several of them.",
            "This is my own problem, so the research is first-hand and has no outside users.",
        ],
        "alternatives": [
            ("An uptime service, a task board and a spreadsheet", "Each good at one thing; none produces the monthly account a client reads."),
            ("A general project management tool", "Tracks tasks, but not monitoring, releases, renewals and billing together."),
        ],
        "phases": [
            ("First", "Project register, imported from the projects on disk", "Done 15 Nov 2026"),
            ("Then", "Uptime checks, audits and dependency checks", "Running from 23 Nov 2026"),
            ("Then", "Releases, tasks, invoices, renewals and the monthly report", "Built"),
        ],
        "stories": [
            ("the founder", "every project in one register", "I know what we are responsible for", "Ten projects imported with their stage, stack and location."),
            ("the founder", "each client site checked automatically", "I hear about an outage before the client does", "Checks record success, response time and any error."),
            ("the founder", "a monthly report per client", "they see uptime and changes without asking", "A report is produced for each month."),
        ],
        "launch": {
            "status": "In use from Nov 2026",
            "rollout": "It was put to work on the studio's own projects: imported on 15 Nov, monitoring from 23 Nov 2026.",
            "readiness": [
                "Projects imported from disk.",
                "A vault created for credentials.",
                "Monitoring switched on for the first live client.",
            ],
        },
        "changes": [
            "Dependency checks were added on 23 Nov 2026 and are tracked per project.",
            "Site audits were added: nine recorded so far.",
            "The first monthly client report was produced for November 2026.",
        ],
        "feedback": "It has one team as its user: ours.",
        "next_kind": "proposed",
        "next": [
            "Monitor from a second machine, so an outage of ours is not mistaken for a client's.",
            "Work through the dependency check results project by project.",
            "Track renewals and confirm none are missed.",
        ],
    },

    "kronos-command": {
        "discovery": [
            "Each client has its own channels, brand voice and content in progress.",
            "Playbooks and tools are shared, but the work is not.",
            "I wanted the first screen to be a choice of company, opening that company's own command centre.",
        ],
        "alternatives": [
            ("A shared content calendar", "Shows everything at once, which is the problem when working on one client."),
            ("A separate workspace per client in a general tool", "Keeps clients apart, and duplicates every playbook and connection."),
        ],
        "phases": [
            ("First", "Company picker and a command centre per company", "Built"),
            ("First", "Separate data, pipeline and brand brief per company", "Built"),
            ("Design", "Visual direction chosen from rendered previews", "Settled 9 Dec 2026"),
        ],
        "stories": [
            ("an agency lead", "to choose a company first", "I only ever see one client's work", "The first screen is the company picker."),
            ("an agency lead", "each company's data kept separate", "nothing leaks between clients", "Each company has its own data file, pipeline and brand brief."),
            ("an agency lead", "connections set up once", "I do not repeat setup per client", "Connections are shared by every company."),
        ],
        "launch": {
            "status": "In development",
            "rollout": "It has not been launched.",
            "readiness": [
                "Still to do: run one client's full week of content through it.",
                "Still to do: confirm data separation with two real companies.",
            ],
        },
        "changes": [],
        "feedback": "None yet.",
        "next_kind": "proposed",
        "next": [
            "Use it for one real client for a month.",
            "Measure the time to resume a client's work before and after.",
        ],
    },

    "redmoon-tools": {
        "discovery": [
            "Cloud generation tools charge per use and change their terms.",
            "Characters drift between scenes when generated one image at a time.",
            "Editing a full photo set to one look by hand takes hours.",
        ],
        "alternatives": [
            ("Cloud generation services", "Fast to start, with a cost on every video and no control over consistency."),
            ("Editing each photo by hand", "Full control, at hours per set."),
        ],
        "phases": [
            ("Animation Studio", "Story to finished 2D video, offline", "All eight milestones complete"),
            ("Production Studio", "Narration to a published video with consistent characters", "Built"),
            ("Darkroom", "Batch RAW editing to one consistent look", "Built"),
        ],
        "stories": [
            ("a producer", "a story prompt turned into a video", "I can publish without a studio", "The pipeline ends in a downloadable MP4."),
            ("a producer", "a character to look the same throughout", "a story reads as one piece", "An approved character sheet becomes the reference for every scene."),
            ("a photographer", "looks proposed on my own photos", "I choose from real results", "Four looks are shown on the set before any photo is edited."),
        ],
        "launch": {
            "status": "Used internally; not released to others",
            "rollout": "These are in-house tools for our own productions, not products offered to clients.",
            "readiness": [
                "Each stage can run alone and skips finished work.",
                "Originals are never modified.",
                "A legal checklist covers the models used in Production Studio.",
            ],
        },
        "changes": [],
        "feedback": "Internal use only; no outside feedback.",
        "next_kind": "proposed",
        "next": [
            "Count the videos actually published with these tools.",
            "Record time from narration to published video across several productions.",
            "Decide whether any of the three is worth offering outside the studio.",
        ],
    },
}

# Brand logos (each brand's own file) and product images (real screens or the
# product's own design files). A case without an entry simply shows none.
LOGOS = {
    "crosslens": ("crosslens.svg", "Crosslens Studio"),
    "zoro": ("zoro.webp", "Zoro Gaming"),
    "quantedge": ("quantedge.png", "QuantEdge"),
    "kadhaisolai-studio": ("kadhaisolai.png", "KadhaiSolai"),
    "kadhaisolai-live": ("kadhaisolai.png", "KadhaiSolai"),
    "apex-control": ("apex.svg", "Apex Digital Systems"),
    "kronos-command": ("kronos.svg", "Kronos Digital"),
    "redmoon-tools": ("redmoon.webp", "The Red Moon Productions"),
}
SHOTS = {
    "crosslens": [
        ("crosslens-today.webp", 1440, 900, "The owner's Today screen. Design prototype from 7 Nov 2026, with sample names and figures."),
        ("crosslens-calendar.webp", 1440, 900, "The shoot-date calendar. Design prototype, sample data."),
    ],
    "quantedge": [
        ("quantedge-v2-live.webp", 1600, 1000, "Version 2, the Live desk on 20 Dec 2026 with the market closed and the practice book shown."),
        ("quantedge-v2-replay.webp", 1600, 1000, "Version 2, the Replay room: a stored day replayed minute by minute. Replayed results, not real trades."),
    ],
    "kadhaisolai-live": [
        ("kadhaisolai-live.webp", 720, 1280, "The Live Radio scene: live clock, now playing and next up. Design preview."),
    ],
    "zoro": [
        ("zoro-floor.webp", 1600, 1000, "The counter's Floor screen: every station, its rate and its state. Captured from the app with no sessions running."),
    ],
    "kadhaisolai-studio": [
        ("kadhaisolai-studio-home.webp", 1600, 1000, "The narrator's Home screen, including the warning for a recording that may not have saved. The app's built-in demo data."),
    ],
    "eskay": [
        ("eskay-dashboard.webp", 1600, 1000, "The dashboard: stock value, what needs attention, and batches closest to expiry. Demo mode, sample data."),
        ("eskay-tender.webp", 1600, 1000, "Reviewing a tender: each line matched to the catalogue and checked against free stock. Demo mode, sample data."),
    ],
    "apex-control": [
        ("apex-control-overview.webp", 1600, 1000, "The Overview: the year, uptime, retainers and what needs attention. Sample projects, not client data."),
        ("apex-control-monitor.webp", 1600, 1000, "The Monitor: each site's last 40 checks, uptime and response time. Sample sites."),
    ],
    "kronos-command": [
        ("kronos-picker.webp", 1600, 1000, "The company picker, the first screen. Sample companies."),
        ("kronos-command.webp", 1600, 1000, "One company's command centre, with the app's own sample data switched on."),
    ],
    "redmoon-tools": [
        ("darkroom-looks.webp", 1440, 900, "Darkroom proposing looks on the photographer's own frames. Sample photo."),
        ("darkroom-review.webp", 1440, 900, "Darkroom's before and after review for one frame. Sample photo."),
    ],
}

for _c in CASES:
    _c["logo"] = LOGOS.get(_c["slug"])
    _c["shots"] = SHOTS.get(_c["slug"], [])
# Tech stack per case, read from each project's dependency files and docs.
STACK = {
    "crosslens": [
        ("Runtime", "Cloudflare Workers"),
        ("Data", "Cloudflare D1, a SQLite database"),
        ("Access", "Cloudflare Access in front of the app, two-step sign-in, owner and staff roles"),
        ("Interface", "Installable web app (PWA) for the studio PC and phones"),
        ("Documents", "pdf-lib for bills and quote cards"),
        ("Backups", "Nightly Excel workbook and database copy to the studio's Google Drive"),
    ],
    "zoro": [
        ("Counter app", "React, TypeScript, Vite, Zustand"),
        ("Desktop shell", "Electron, with automatic updates"),
        ("Customer app", "React and TypeScript, installable on a phone (PWA)"),
        ("Cloud", "Cloudflare Workers"),
    ],
    "quantedge": [
        ("Engine", "Node.js 24, with no runtime dependencies"),
        ("Data", "SQLite, through Node's built-in driver"),
        ("Desktop shell", "Electron"),
        ("Prices", "Groww Trading API, read only"),
        ("Tests", "Node's built-in test runner"),
    ],
    "kadhaisolai-studio": [
        ("Interface", "React, TypeScript, Vite"),
        ("Desktop shell", "Electron"),
        ("Recorder", "Audacity, driven through its scripting pipe"),
        ("Data", "SQLite"),
        ("Validation", "Zod"),
    ],
    "eskay": [
        ("Backend", "Python, FastAPI, SQLAlchemy, Alembic"),
        ("Interface", "React, TypeScript, Tailwind CSS, TanStack Query"),
        ("Reading tenders", "pdfplumber, pypdfium2, RapidOCR, python-docx, openpyxl"),
        ("Matching", "RapidFuzz"),
        ("Documents", "ReportLab for PDF, openpyxl for Excel"),
        ("Data", "SQLite"),
    ],
    "kadhaisolai-live": [
        ("Server", "Python, FastAPI"),
        ("Audio", "yt-dlp"),
        ("Dashboard", "React, TypeScript, Vite"),
        ("Packaging", "Docker, built for x86-64 and ARM"),
        ("Hosting", "Designed for Oracle Cloud's free tier"),
    ],
    "apex-control": [
        ("Interface", "React, TypeScript, Vite, React Router"),
        ("Desktop shell", "Electron"),
        ("Local server", "Node.js, Express"),
        ("Data", "SQLite"),
        ("Email", "Nodemailer"),
    ],
    "kronos-command": [
        ("Interface", "React, TypeScript, Vite"),
        ("Desktop shell", "Electron"),
        ("Content", "marked and DOMPurify"),
        ("Email", "Nodemailer"),
        ("Publishing", "Postiz, shared by every company"),
    ],
    "redmoon-tools": [
        ("Animation Studio", "Electron desktop app, fully offline"),
        ("Production Studio", "Python pipeline, FLUX.2 klein for scene images, YuNet and SFace for the face check"),
        ("Darkroom", "Python, PySide6, rawpy, lensfunpy, OpenCV, ONNX Runtime, MediaPipe"),
    ],
}

for _c in CASES:
    _c.update(LIFECYCLE[_c["slug"]])
    _c["stack"] = STACK[_c["slug"]]

# Homepage order. The first FLAGSHIP cases have a client or real data behind
# them; the rest are internal tools or not yet launched, and are grouped apart.
ORDER = ["crosslens", "zoro", "quantedge", "apex-control"]
# Written up but not published: redmoon-tools, eskay, kadhaisolai-studio,
# kronos-command (unfinished or unmeasured) and kadhaisolai-live (on hold).
CASES = [c for c in CASES if c["slug"] in ORDER]
CASES.sort(key=lambda c: ORDER.index(c["slug"]))
FLAGSHIP = 3

# The one metric each product is judged on. Shown above its metrics table.
NORTH_STAR = {
    "crosslens": "Share of the studio's bookings that run through the dashboard from enquiry to final payment.",
    "zoro": "Share of sessions timed and billed through the system, with none on paper.",
    "quantedge": "Profit after costs on a period the rules were not fitted to. Win rate is deliberately not the measure.",
    "apex-control": "Monthly client reports sent on time, each with nothing filled in by hand.",
    "redmoon-tools": "Finished videos published with no per-use fee paid.",
    "eskay": "Time from a tender arriving to a quotation going out, with no wrong strength quoted.",
    "kadhaisolai-studio": "Sessions that end with a verified file on disk, filed against the right chapter.",
    "kadhaisolai-live": "Hours live in a week with no one touching it.",
    "kronos-command": "Time from opening the app to working in the right client's pipeline.",
}
for _c in CASES:
    _c["northstar"] = NORTH_STAR[_c["slug"]]
