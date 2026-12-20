# -*- coding: utf-8 -*-
"""
research.py — the five research pieces, described from the artefacts themselves.

Each entry says what the linked piece argues, what is in it, and how far its
evidence goes. Rule: describe only what the linked dashboard or sheet shows,
and say plainly where its figures are estimates or simulated.

Run  python tools/build-cases.py  after editing.
"""

PAGES = [
    {
        "slug": "battlepass",
        "name": "Battle Pass Teardown",
        "kind": "Feature analysis · Gaming",
        "year": "2024",
        "title": ("Why battle passes lose players", "mid-season."),
        "summary": "A teardown of battle pass design across five games. Its argument: a battle pass is a behavioural system, and it loses players between tiers 20 and 50, when progress stops feeling meaningful.",
        "meta": [
            ("Type", "Self-initiated feature analysis"),
            ("Format", "Interactive dashboard"),
            ("Evidence", "Public game design and published commentary"),
            ("Games", "Clash Royale, Clash of Clans, Brawl Stars, BGMI, Fortnite"),
        ],
        "link": ("Open the analysis", "https://battlepass-feature-analysis.lovable.app"),
        "question": "What separates a battle pass players feel compelled to finish from one they abandon by week three?",
        "argument": [
            "Players react before they evaluate, so clarity sells a pass more than detail does.",
            "Visibility drives retention more than ownership: a reward nobody else sees carries little weight.",
            "Early engagement works. Mid-season, XP requirements rise, the gaps between rewards widen, and progress becomes harder to see.",
            "The progression curve is fixed at the start of a season, so players who are behind, ahead or inactive are all treated the same.",
        ],
        "inside": [
            ("Player behaviour model", "The purchase decision broken into four steps: attention, perceived value, how it looks to others, and commitment."),
            ("PM case study", "Thesis, the core loop, the failure point at tiers 20 to 50, three root causes, and a proposal with a north-star metric and supporting signals."),
            ("Game analysis", "Five games read as behavioural systems, with how each one monetises and where it sits against the others."),
            ("Value engine and metric model", "A model of what drives pass value, with levers to move and see the effect."),
            ("Trade-offs and failure modes", "What each gain costs, and where battle passes break."),
        ],
        "recommend": [
            "Put a perception layer over the progression curve, so pacing responds to how a player is actually progressing.",
            "Shorten the distance between mid-tier rewards, so effort is rewarded inside the same session.",
            "Judge the pass on its loop of engage, progress, reward and reinforce, not on the reward list.",
        ],
        "limits": [
            "Secondary research only. No player interviews and no access to any studio's data.",
            "The dashboard's headline figures (revenue impact, retention lift, adoption) and its decision timings carry no cited source. Read them as illustrative.",
            "It was not commissioned by any of the studios named.",
        ],
    },
    {
        "slug": "steam-analysis",
        "name": "Steam Positioning",
        "kind": "Competitive analysis · Gaming",
        "year": "2025",
        "title": ("Steam owns the PC.", "It is losing the pocket."),
        "summary": "A competitive analysis of Steam as gaming moves to phones. Its argument: Steam is a trust-driven discovery system, and its gap is how often people open it, not how many games it holds.",
        "meta": [
            ("Type", "Self-initiated competitive analysis"),
            ("Format", "Interactive case study"),
            ("Evidence", "Public market figures, credited in the piece to Sensor Tower and Newzoo"),
            ("Scope", "Steam against mobile-first and subscription platforms"),
        ],
        "link": ("Open the analysis", "https://steam-competitiv-analysis.lovable.app"),
        "question": "When a player's main gaming device becomes a phone, what keeps them inside Steam?",
        "argument": [
            "Steam does not just sell games. Reviews, playtime and wishlists reduce the uncertainty of buying one.",
            "Platforms used to compete on catalogue, and Steam won. They now compete on how often a player comes back.",
            "This is an engagement gap, not a platform gap: discovery, retention and social activity happen outside Steam.",
            "Growth sits with casual mobile players and social players, not only with the core PC player Steam was built for.",
        ],
        "inside": [
            ("Product context", "Steam as four layers: distribution, social network, discovery engine and signal system."),
            ("Market shift and size", "How the market moved from desktops to phones, with the figures the piece cites."),
            ("Three player archetypes", "A core PC gamer, a casual mobile gamer and a social gamer, compared on session length, frequency and spend."),
            ("Competition", "Three platform philosophies set side by side, each solving a different part of the buying decision."),
            ("Prioritisation and roadmap", "A RICE-scored answer to what Steam should build first, a phased path, and the metrics that would show it working."),
            ("Trade-offs and risks", "What each decision costs and where the plan could break."),
        ],
        "recommend": [
            "Do not port the store to mobile. Build a reason to open Steam every day.",
            "Extend engagement beyond the PC: presence, friends and discovery that work from a phone.",
            "Roll it out in phases, measured on frequency of use.",
        ],
        "limits": [
            "Secondary research only. The three players are archetypes I wrote, not interviewed users.",
            "Market figures are quoted from third-party estimates, not from Valve.",
            "The “live data” section is a dashboard device, not a feed from Steam.",
            "It was not commissioned by Valve.",
        ],
    },
    {
        "slug": "guvi-analysis",
        "name": "GUVI Strategy",
        "kind": "Competitive strategy · EdTech",
        "year": "2025",
        "title": ("EdTech is not lost at enrolment.", "It is lost by day five."),
        "summary": "A competitive strategy for GUVI, a vernacular coding-education platform, looking ahead to 2026. Its argument: platforms lose learners in the first week, and the winner will be whoever builds the strongest habit, not the best content.",
        "meta": [
            ("Type", "Self-initiated competitive strategy"),
            ("Format", "Interactive dashboard"),
            ("Evidence", "Public information on each platform's reach, pricing and outcomes"),
            ("Horizon", "2026"),
        ],
        "link": ("Open the analysis", "https://guvi-competitiveanalysis.lovable.app"),
        "question": "Every competitor now claims vernacular teaching and job outcomes. What can GUVI do that they cannot copy?",
        "argument": [
            "This is not a content battle. Platforms differ on who they reach, how they price and whether learners finish.",
            "Each platform owns a different stage of the learner's path, so learners move between them.",
            "Segment by behaviour and intent, not demographics: explorers, career switchers and outcome seekers.",
            "Motivation collapses for four reasons: no goal pressure, no accountability, a weak reward loop, and no sense of identity as a learner.",
        ],
        "inside": [
            ("Market and comparison", "The market in brief, and the platforms side by side."),
            ("Segments", "Three learner groups defined by what they are trying to do."),
            ("Where learners are lost", "Where each platform loses people, and why motivation drops."),
            ("The proposal", "A vernacular behaviour engine in five layers: language-based cohorts, a daily execution system, accountability, outcomes, and recovery for learners who fall behind."),
            ("Trade-offs and pricing", "Accessibility against depth, affordability against an outcome guarantee, scale against personalisation; and pricing as positioning."),
            ("What GUVI should do next", "The recommended moves, with a before and after."),
        ],
        "recommend": [
            "Compete on completion, not catalogue: design for the days when learners stop.",
            "Build the behaviour layers in order, starting with language-based cohorts and a daily routine.",
            "Add a recovery path, so a learner who misses days is pulled back in and not lost.",
        ],
        "limits": [
            "Secondary research only. No learner interviews.",
            "The day-two-to-day-five drop-off is the analysis's hypothesis. It is not drawn from GUVI's own data.",
            "It was not commissioned by GUVI.",
        ],
    },
    {
        "slug": "customerlabs",
        "name": "CustomerLabs CDP",
        "kind": "Competitive brief · MarTech",
        "year": "2025",
        "title": ("The problem is not data.", "It is wrong decisions."),
        "summary": "A competitive brief on CustomerLabs, a no-code customer data platform, against Google Analytics, Triple Whale and Elevar. Its argument: buyers pay for marketing decisions they can trust, not for tracking.",
        "meta": [
            ("Type", "Self-initiated competitive brief"),
            ("Format", "Interactive dashboard"),
            ("Evidence", "Public product, pricing and positioning information"),
            ("Compared with", "Google Analytics, Triple Whale, Elevar"),
        ],
        "link": ("Open the analysis", "https://customerlabs-competitiveanalysis.lovable.app"),
        "question": "Every customer data platform sells first-party data. Where does CustomerLabs actually win, and for whom?",
        "argument": [
            "Since tracking changes on phones and browsers, bad attribution does not only leave gaps. It leads teams to cut campaigns that work and scale ones that do not.",
            "CustomerLabs is bought when unreliable data starts costing real money, so the pitch is decision accuracy.",
            "The answer changes with the buyer: small e-commerce brands, enterprise teams and agencies weigh price, speed and depth differently.",
        ],
        "inside": [
            ("Decision engine", "A recommendation that changes as you switch the buyer: small and direct-to-consumer brands, enterprise, or agencies."),
            ("Who pays", "Three buyer profiles: a scaling Shopify brand, a performance marketing team and a growth agency."),
            ("Cost of bad attribution", "How wrong data turns into misallocated spend, and how pricing follows that."),
            ("Strengths and gaps", "Where CustomerLabs wins, where it lags, and where it can grow against each competitor."),
            ("Outlook", "What is likely to happen next in the category, with cause and effect by audience."),
        ],
        "recommend": [
            "Build a lightweight analytics layer, to close the gap with attribution dashboards.",
            "Introduce a free plan to remove the first purchase decision.",
            "Sharpen the positioning around attribution, and widen integrations.",
        ],
        "limits": [
            "The “live” activity panels are simulated, and the dashboard labels them so.",
            "Traffic and customer comparisons are estimates. The fit scores are my own scoring, not measured results.",
            "Secondary research only, and not commissioned by CustomerLabs.",
        ],
    },
    {
        "slug": "product-roadmap",
        "name": "Art Pipeline Roadmap",
        "kind": "Roadmapping · Capacity planning",
        "year": "2025",
        "title": ("A game's art roadmap,", "planned as a capacity problem."),
        "summary": "A planning model in Google Sheets for the art team of a cross-platform zombies RPG. Change the scope, and it shows whether the schedule still holds.",
        "meta": [
            ("Type", "Planning model"),
            ("Format", "Google Sheets, five tabs"),
            ("Evidence", "Scope and capacity assumptions set in the sheet"),
            ("Covers", "Art assets, production, timeline and a risk stress test"),
        ],
        "link": ("Open the roadmap", "https://docs.google.com/spreadsheets/d/1sodWwFE0D0F70gw6u4Fkr4AZknyqXh8WBcRlkdgirBo/edit?gid=0#gid=0"),
        "question": "If the scope of the game changes, does the art team still make the launch date?",
        "argument": [
            "A roadmap is only credible if scope is an input that can be changed, not a fixed list.",
            "The useful comparison is assets needed per month against what the team can produce per month.",
            "Reuse is a lever: at the sheet's current inputs, 70% of environment assets are reused when a biome is added.",
            "Scope changes should be tested before they are agreed, so their cost in assets is visible.",
        ],
        "inside": [
            ("Control panel", "Scope inputs such as launch months, playable characters, skins, enemy types, weapons and environment modules, with the projections they produce."),
            ("Art assets", "The asset list those inputs generate."),
            ("Production", "Team capacity against the assets required."),
            ("Timeline", "The schedule, and whether it is feasible."),
            ("Testing", "A stress test for scope changes."),
        ],
        "recommend": [
            "At the current inputs the model shows 427 launch assets, 61 needed per month against a capacity of 141, and a healthy schedule.",
            "Its stress test adds 79 assets for scope changes, for an adjusted total of 506, and still rates the risk as low.",
        ],
        "limits": [
            "The inputs are planning assumptions set in the sheet, not production actuals.",
            "It models art production only: engineering, design and testing capacity are outside it.",
            "It is a capacity plan. It does not prioritise features against user evidence.",
        ],
    },
]

RESEARCH = [(p["name"], p["kind"], p["year"], "work/%s.html" % p["slug"]) for p in PAGES]
