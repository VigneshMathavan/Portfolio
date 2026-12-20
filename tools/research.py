# -*- coding: utf-8 -*-
"""
research.py — the five research pieces, held in full inside the portfolio.

Each piece is a list of sections; each section is a list of blocks:
  ("p", text)                      a paragraph
  ("lead", text)                   a large statement
  ("list", [..])                   numbered points
  ("checks", [..])                 ticked points
  ("risks", [..])                  cautions
  ("alts", [(term, text), ..])     term and explanation
  ("cards", [(title, text), ..])   a grid of cards
  ("table", [headers], [rows])     a table; first cell of each row is its header
  ("sub", text)                    a small sub-heading
  ("note", label, text)            a boxed note

Rule: only what the original analysis or sheet contains. Third-party market
figures that could not be traced to a source are left out, and scores that
are judgement are labelled as judgement.

Run  python tools/build-cases.py  after editing.
"""

PAGES = [
    # ─────────────────────────────────────────────────────────────
    {
        "slug": "battlepass",
        "name": "Battle Pass Teardown",
        "kind": "Feature analysis · Gaming",
        "year": "2024",
        "title": ("Why battle passes lose players", "mid-season."),
        "summary": "A teardown of battle pass design across five games. Its argument: a battle pass is a behavioural system, and it loses players between tiers 20 and 50, when progress stops feeling meaningful.",
        "meta": [
            ("Type", "Self-initiated feature analysis"),
            ("Evidence", "Public game design and published commentary"),
            ("Games", "Clash Royale, Clash of Clans, Brawl Stars, BGMI, Fortnite"),
            ("Output", "A diagnosis, a proposed system and a metric model"),
        ],
        "sections": [
            ("The question", ("What it set out", "to answer."), [
                ("lead", "What separates a battle pass players feel compelled to finish from one they abandon by week three?"),
                ("p", "The thesis: a battle pass is not a reward system. It is a behavioural system. It drives early engagement well, then fails mid-season because the player's sense of progress slows, and effort stops matching reward."),
            ]),
            ("Core insights", ("Four things", "teams get wrong."), [
                ("cards", [
                    ("Players react before they evaluate", "The offer is judged at a glance, before the price is read."),
                    ("Clarity converts better than detail", "Complexity is friction in disguise."),
                    ("Visibility retains better than ownership", "A reward nobody else can see carries little weight."),
                    ("A pass is a funnel dressed as progression", "Progress is the wrapper. Spending is what it carries."),
                ]),
            ]),
            ("How a purchase happens", ("Four steps,", "in order."), [
                ("alts", [
                    ("Visual attention", "The eye catches silhouette, contrast and colour. If it does not catch, nothing else matters."),
                    ("Value perception", "The player asks one thing: is this worth it? It is answered before the price is processed."),
                    ("Social projection", "Will my squad see this? Identity multiplies perceived value."),
                    ("Purchase decision", "The decision is emotional and justified rationally afterwards."),
                ]),
            ]),
            ("The failure point", ("Where it breaks,", "and why."), [
                ("p", "The loop that should never break is engage, progress, reward, reinforce, repeat. It breaks mid-season, around tiers 20 to 50: XP requirements rise, the gaps between rewards widen, and progress becomes harder to see. Motivation drops, and players leave."),
                ("sub", "Three root causes"),
                ("list", [
                    "A static progression system. XP curves are fixed at the start of the season and cannot respond to how a player is behaving.",
                    "No adaptation. Inactive, behind and ahead players are all treated the same.",
                    "Weak short-term reinforcement. Mid-tier rewards are too far apart, so effort is not rewarded inside a session.",
                ]),
                ("sub", "What the big passes do today"),
                ("table", ["Game", "Reading", "Gap"], [
                    ["Fortnite", "Content-heavy, not adaptive", "Every player follows the same XP curve."],
                    ["Valorant", "Structured, but rigid", "Progression cannot react to a player's tempo."],
                    ["Warzone", "Hybrid, but inconsistent", "Mixes models without one behavioural signal."],
                ]),
            ]),
            ("The proposal", ("An adaptive", "battle pass."), [
                ("p", "A perception layer over the progression curve, in four parts."),
                ("cards", [
                    ("Progress bands", "Players are grouped as ahead, on track or behind. XP gain, mission difficulty and reward pacing adjust to the band."),
                    ("Dynamic XP", "Base XP, with a proposed 20% boost when inactive, 10% when behind, and 10% less when ahead."),
                    ("Churn recovery", "Detect inactivity, trigger bonus missions, and bring the player back before they are gone."),
                    ("Reward rebalancing", "Small rewards between tiers remove the dead zones."),
                ]),
                ("sub", "Constraints"),
                ("checks", ["It must stay fair.", "It must not be open to XP abuse.", "It must preserve the value of rewards."]),
                ("sub", "How it would be measured"),
                ("table", ["Role", "Metric"], [
                    ["North star", "Completion rate"],
                    ["Supporting", "Retention"],
                    ["Supporting", "Revenue per user"],
                    ["Supporting", "Conversion to the paid pass"],
                ]),
            ]),
            ("Five games, five loops", ("Each game runs", "on one motivation."), [
                ("table", ["Game", "Core loop", "What keeps players", "Its limit"], [
                    ["Clash Royale", "Readability: instant clarity, fast feedback, rapid iteration", "Learning speed", "Less depth for advanced players"],
                    ["Clash of Clans", "Persistence: investment, waiting, reward, reinvestment", "Time invested", "A slow early experience"],
                    ["Brawl Stars", "Expression: playstyle, identity, mastery, recognition", "Identity", "Balance is hard; shifts in the meta frustrate"],
                    ["BGMI", "Realism: immersion, survival, tension, victory", "Emotional intensity", "Long sessions and a high skill bar"],
                    ["Fortnite", "Culture: content, social, identity, relevance", "Social relevance", "Depends on constant, costly content"],
                ]),
                ("note", "The point.", "Retention is not driven by rewards. It is driven by how a product makes the player feel, repeatedly. A pass should reinforce the game's own loop."),
            ]),
            ("Value engine", ("What makes a pass", "worth buying."), [
                ("p", "Value is modelled as four things added together: visibility, identity, social signalling and reward clarity."),
                ("alts", [
                    ("Visibility", "Can other players see what you bought?"),
                    ("Identity", "Does it say something about who you are in the game?"),
                    ("Social signalling", "Does it create a reaction in the lobby?"),
                    ("Reward clarity", "Can a new player understand the offer in a couple of seconds?"),
                ]),
                ("sub", "The metric model"),
                ("table", ["Outcome", "Driven by", "Meaning"], [
                    ["Conversion", "Clarity × visibility", "How fast value is understood on a small screen."],
                    ["Retention", "Identity × progression", "Players return when what they own reflects who they want to be."],
                    ["Monetisation", "Conversion × retention", "The two multiply, so a weak one caps the result."],
                ]),
            ]),
            ("Trade-offs and failure modes", ("What each gain", "costs."), [
                ("alts", [
                    ("Clarity against detail", "Too much detail loses the silhouette. Too much clarity looks cheap."),
                    ("Monetisation against trust", "Pushing spend can cost the player's trust in the pass."),
                    ("Variety against identity", "More variety weakens a consistent look."),
                ]),
                ("sub", "Where passes break"),
                ("table", ["Cause", "Effect"], [
                    ["Low clarity", "Low conversion: players do not read the offer."],
                    ["Low visibility", "Low retention: cosmetics nobody sees lose their pull."],
                    ["High complexity", "Drop-off: too many tiers, currencies and choices."],
                    ["Weak identity", "Low long-term engagement: the pass becomes interchangeable."],
                ]),
                ("sub", "Which lever first, by type of game"),
                ("table", ["Game type", "Prioritise"], [
                    ["Casual", "Clarity"], ["Social", "Expression"], ["Competitive", "Realism"], ["Lifestyle", "Culture"],
                ]),
            ]),
            ("How far to trust it", ("What the evidence", "does not cover."), [
                ("risks", [
                    "Secondary research only. No player interviews and no access to any studio's data.",
                    "The original dashboard showed market figures for revenue impact, retention lift and conversion with no cited source. They are left out here.",
                    "The XP adjustments are proposed starting values, not tested ones.",
                    "It was not commissioned by any of the studios named.",
                ]),
            ]),
        ],
    },

    # ─────────────────────────────────────────────────────────────
    {
        "slug": "steam-analysis",
        "name": "Steam Positioning",
        "kind": "Competitive analysis · Gaming",
        "year": "2025",
        "title": ("Steam owns the PC.", "It is losing the pocket."),
        "summary": "A competitive analysis of Steam as gaming moves to phones. Its argument: Steam is a trust-driven discovery system, and its gap is how often people open it, not how many games it holds.",
        "meta": [
            ("Type", "Self-initiated competitive analysis"),
            ("Evidence", "Public information on each platform"),
            ("Compared with", "Epic Games Store, PlayStation Store, Xbox Game Pass, mobile"),
            ("Output", "A diagnosis, a RICE-scored plan and a phased roadmap"),
        ],
        "sections": [
            ("The question", ("What it set out", "to answer."), [
                ("lead", "When a player's main gaming device becomes a phone, what keeps them inside Steam?"),
                ("p", "The thesis: Steam is not a game store. It is a trust-driven discovery system. As the number of games grows, its ability to surface the right one weakens, which opens a gap between discovering a game and deciding to buy it."),
            ]),
            ("Product context", ("Steam as", "four layers."), [
                ("alts", [
                    ("Distribution", "Where games live and ship from."),
                    ("Social network", "Friends, groups, presence, chat and events."),
                    ("Discovery engine", "Tags, recommendations, lists, sales and trending."),
                    ("Signal system", "Reviews, playtime and wishlists: trust generated by users."),
                ]),
                ("note", "Core insight.", "Steam does not sell games. It reduces the uncertainty of buying one. The loop is browse, discover, evaluate, purchase, play, review."),
            ]),
            ("The shift", ("What winning", "now means."), [
                ("table", ["Dimension", "Traditional gaming", "Modern gaming"], [
                    ["Value driver", "Ownership", "Engagement"],
                    ["Behaviour", "Long sessions", "Frequent sessions"],
                    ["Platform strength", "Content library", "Interaction loops"],
                    ["Competitive edge", "Depth", "Frequency"],
                    ["Retention model", "Purchases", "Daily return"],
                ]),
                ("p", "Steam was built for the left column. The market is moving to the right. This is not a platform gap but an engagement gap: discovery, retention and social activity increasingly happen outside Steam."),
            ]),
            ("Who is playing", ("Three archetypes,", "three behaviours."), [
                ("table", ["Archetype", "Sessions", "Spend", "What it means for Steam"], [
                    ["Core PC gamer", "Long, a few times a week", "High: full-price games and add-ons", "High value, low frequency. Does not return daily."],
                    ["Casual mobile gamer", "Minutes long, several times a day", "Small in-game purchases", "Steam is invisible. The gaming day starts on a phone."],
                    ["Social gamer", "Driven by which friends are online", "Follows the group", "Logs in for people, not games. Steam has no presence layer."],
                ]),
                ("p", "Steam was built for the first. Growth sits with the other two."),
            ]),
            ("Root cause", ("Why discovery", "breaks down."), [
                ("list", [
                    "Content overload. Thousands of new games a year dilute every signal.",
                    "Weak personalisation. Recommendations are generic.",
                    "No trust hierarchy. All reviews are treated alike, with no weight for credible sources.",
                    "Fragmented signals. Tags, reviews, friends and trends are not joined into one system.",
                ]),
                ("note", "Core insight.", "Steam has strong signals but no system to prioritise them."),
            ]),
            ("Competition", ("Each platform solves", "one part of the decision."), [
                ("table", ["Platform", "System", "Strength", "Weakness"], [
                    ["Epic Games Store", "Curation", "A limited catalogue and free games remove choice overload", "Weak trust signals, no deep evaluation"],
                    ["PlayStation Store", "Quality gatekeeping", "A controlled ecosystem with high perceived quality", "Little discovery diversity or personalisation"],
                    ["Xbox Game Pass", "Consumption", "Subscription removes the risk of trying a game", "No ownership, so less commitment"],
                    ["Steam today", "Trust", "The deepest evaluation layer and strongest user signals", "Signal overload, no prioritisation"],
                ]),
                ("p", "Every competitor solves one part of the decision problem. Steam tries to solve all of them, and fails not for lack of capability but for lack of hierarchy among its signals. The opportunity is to move from collecting trust signals to ranking, filtering and explaining them."),
            ]),
            ("The proposal", ("Do not port the store.", "Build the loop."), [
                ("sub", "A personalised trust engine"),
                ("alts", [
                    ("Trust graph", "Rank signals by playtime, review history and similar taste."),
                    ("Personalised discovery feed", "Curated by past behaviour, friends' activity and trusted reviewers."),
                    ("Contextual ranking", "Order games by relevance, trust and behavioural similarity."),
                    ("Decision simplification", "Show why a game fits this player."),
                    ("Feedback loop", "What users do improves the ranking."),
                ]),
                ("sub", "A presence layer beyond the PC"),
                ("checks", [
                    "Discovery: a short, creator-driven feed tied to the wishlist and library.",
                    "Social: always-on presence and activity away from the desk.",
                    "Cloud play: resume a session on any device.",
                ]),
            ]),
            ("Prioritisation", ("What Steam should", "build first."), [
                ("p", "Scored with RICE: reach times impact times confidence, divided by effort. The scores are my own estimates."),
                ("table", ["Initiative", "Reach", "Impact", "Confidence", "Effort", "Score", "Verdict"], [
                    ["Activity and presence system", "9", "3", "90%", "2", "12.2", "Build now"],
                    ["Social layer: watch and play together", "8", "3", "80%", "5", "3.8", "Build next"],
                    ["Mobile companion app", "9", "3", "70%", "8", "2.4", "Plan"],
                    ["Full mobile gaming expansion", "10", "5", "40%", "13", "1.5", "Defer"],
                ]),
                ("note", "The insight.", "The fastest way to grow engagement is not new content. It is new interaction loops."),
            ]),
            ("Roadmap and metrics", ("A phased path", "to frequency."), [
                ("table", ["Phase", "When", "What ships", "Goal"], [
                    ["Foundation", "0 to 3 months", "Friends activity feed, presence, basic messaging tied to sessions", "More daily returns with little friction"],
                    ["Engagement", "3 to 6 months", "Watch and play together, shared lobbies, real-time reactions", "From solo use to shared experiences"],
                    ["Expansion", "6 to 12 months", "Mobile companion, notifications, cross-platform loops", "Attention outside the main session"],
                ]),
                ("sub", "How it would be measured"),
                ("table", ["Role", "Metric"], [
                    ["North star", "Conversion from view to purchase"],
                    ["Supporting", "Time to purchase; wishlist to purchase rate; engagement per session"],
                    ["Leading", "Click-through rate; review interaction rate"],
                ]),
            ]),
            ("Trade-offs and risks", ("What each decision", "costs."), [
                ("table", ["Trade-off or risk", "The concern", "Decision or mitigation"], [
                    ["Depth against frequency", "Chasing engagement could weaken deep play", "Prioritise frequency while preserving the core"],
                    ["Platform complexity", "Mobile and social layers add complexity", "Start with lightweight features"],
                    ["User experience", "Too much social may put off solo players", "Keep social features optional"],
                    ["Adoption risk", "Users may not take up social features at once", "Start with passive features such as activity feeds"],
                    ["Execution risk", "Cross-platform systems are technically hard", "Roll out in phases and validate each"],
                ]),
            ]),
            ("How far to trust it", ("What the evidence", "does not cover."), [
                ("risks", [
                    "Secondary research only. The three players are archetypes I wrote, not interviewed users.",
                    "The original piece quoted third-party market and engagement figures. I could not trace each one to its source, so they are left out here.",
                    "The RICE scores are judgement, not measurement.",
                    "It was not commissioned by Valve.",
                ]),
            ]),
        ],
    },

    # ─────────────────────────────────────────────────────────────
    {
        "slug": "guvi-analysis",
        "name": "GUVI Strategy",
        "kind": "Competitive strategy · EdTech",
        "year": "2025",
        "title": ("EdTech is not lost at enrolment.", "It is lost by day five."),
        "summary": "A competitive strategy for GUVI, a vernacular coding-education platform, looking ahead to 2026. Its argument: GUVI wins on access but loses learners in the first week, and the winner will be whoever builds the strongest habit, not the best content.",
        "meta": [
            ("Type", "Self-initiated competitive strategy"),
            ("Evidence", "Public information on each platform"),
            ("Compared with", "NxtWave, Scaler, UpGrad"),
            ("Output", "A diagnosis, a proposed system and a decision matrix"),
        ],
        "sections": [
            ("The question", ("What it set out", "to answer."), [
                ("lead", "Every competitor now claims vernacular teaching and job outcomes. What can GUVI do that they cannot copy?"),
                ("p", "The thesis: GUVI wins on accessibility through vernacular learning, but underperforms on engagement and completion because it has weak behavioural loops and no accountability. That leaves a gap between acquiring a learner and that learner succeeding."),
            ]),
            ("The learning loop", ("Where the funnel", "breaks."), [
                ("list", [
                    "Discover: ads, social and search.",
                    "Enrol: sign-up and intent.",
                    "Learn: video and theory.",
                    "Practise: apply the knowledge.",
                    "Then either drop or complete.",
                ]),
                ("p", "Every platform runs this loop. The winner is decided by what happens between practising and completing. The analysis places the break between day two and day five, so the product question is not how to get more sign-ups but how to move learners from practice to completion."),
            ]),
            ("Market map", ("Each platform owns", "a different stage."), [
                ("table", ["Platform", "Owns", "Advantage", "Weakness"], [
                    ["GUVI", "Access", "Vernacular reach and a low barrier to entry", "Nothing enforces the habit"],
                    ["NxtWave", "Structured entry", "Daily discipline and task-driven learning", "A rigid system"],
                    ["Scaler", "Career growth", "Cohort pressure and mentorship", "Expensive; hard to scale to the mass market"],
                    ["UpGrad", "Professional transformation", "Credentials and structured programmes", "Less engaging"],
                ]),
                ("note", "Core insight.", "This is not a content battle. All four teach similar skills. They differ in who they reach, how they price, and whether learners convert to jobs."),
            ]),
            ("Segments", ("Behaviour and intent,", "not demographics."), [
                ("alts", [
                    ("Explorers", "Trying things out, with no fixed goal yet."),
                    ("Career switchers", "Moving into technology from something else."),
                    ("Outcome seekers", "Want a job at the end and judge everything by it."),
                ]),
            ]),
            ("Why motivation collapses", ("Four gaps", "in the habit."), [
                ("cards", [
                    ("No goal pressure", "Nothing is at stake if a day is missed."),
                    ("No accountability loop", "Nobody notices when a learner stops."),
                    ("A weak reward loop", "Progress does not feel rewarding soon enough."),
                    ("No identity formation", "The learner never comes to see themselves as a developer."),
                ]),
            ]),
            ("The proposal", ("A vernacular", "behaviour engine."), [
                ("p", "Five layers that bring each competitor's strength into GUVI's own system."),
                ("table", ["Layer", "What it does", "Borrowed from"], [
                    ["Language-based cohorts", "Tamil, Hindi and Telugu cohorts: the same language brings comfort and bonding", "GUVI's own strength"],
                    ["Daily execution system", "Required tasks and daily streaks", "NxtWave"],
                    ["Accountability layer", "Peer groups and mentor check-ins", "Scaler"],
                    ["Outcome layer", "Career milestones and placement readiness", "UpGrad"],
                    ["Recovery engine", "Missed progress triggers a recovery path", "New"],
                ]),
            ]),
            ("Trade-offs and pricing", ("Pricing is", "positioning."), [
                ("alts", [
                    ("Accessibility against depth", "GUVI scales access widely, and gives up depth at the advanced end."),
                    ("Affordability against an outcome guarantee", "A lower price reduces the learner's risk, and also the certainty they feel about the outcome."),
                    ("Scale against personalisation", "Mass distribution helps the economics and thins out individual attention."),
                ]),
                ("table", ["Price band", "What it signals", "Who sits there"], [
                    ["Low", "Accessibility: less risk for the learner, a wider top of the funnel", "GUVI"],
                    ["Middle", "Structure: credibility and a guided path", "NxtWave"],
                    ["High", "Outcome confidence: depth and placement", "Scaler, UpGrad"],
                ]),
            ]),
            ("Decision matrix", ("What GUVI should", "do next."), [
                ("p", "Ratings are my own judgement."),
                ("table", ["Initiative", "Impact", "Feasibility", "Strategic value"], [
                    ["Placement transparency dashboard (recommended)", "Very high", "High", "Outcome visibility unlocks trust and defends pricing"],
                    ["AI learning assistant", "High", "Medium", "High"],
                    ["Community learning layer", "Medium", "High", "Medium"],
                    ["Global expansion", "High", "Low", "Very high"],
                ]),
                ("note", "Where it lands.", "GUVI should move from selling accessibility to showing outcomes. The next phase of the category will be decided by proof: measurable outcomes, verified placements and continuous skill validation."),
            ]),
            ("How far to trust it", ("What the evidence", "does not cover."), [
                ("risks", [
                    "Secondary research only. No learner interviews.",
                    "The day-two-to-day-five drop-off and the completion targets are the analysis's assumptions. They are not GUVI's data.",
                    "The original dashboard showed user counts, growth rates and “live signals” with no cited source. They are left out here, as are exact prices.",
                    "It was not commissioned by GUVI.",
                ]),
            ]),
        ],
    },

    # ─────────────────────────────────────────────────────────────
    {
        "slug": "customerlabs",
        "name": "CustomerLabs CDP",
        "kind": "Competitive brief · MarTech",
        "year": "2025",
        "title": ("The problem is not data.", "It is wrong decisions."),
        "summary": "A competitive brief on CustomerLabs, a no-code customer data platform, against Google Analytics, Triple Whale and Elevar. Its argument: buyers pay for marketing decisions they can trust, not for tracking.",
        "meta": [
            ("Type", "Self-initiated competitive brief"),
            ("Evidence", "Public product and positioning information"),
            ("Compared with", "Google Analytics, Triple Whale, Elevar"),
            ("Output", "Buyer profiles, a SWOT, and a decision matrix"),
        ],
        "sections": [
            ("The question", ("What it set out", "to answer."), [
                ("lead", "Every customer data platform sells first-party data. Where does CustomerLabs actually win, and for whom?"),
                ("p", "The thesis: since tracking changed on phones and browsers, attribution does not only leave gaps. It produces wrong calls: budgets are misallocated, winning campaigns are cut and losing ones are scaled. CustomerLabs is not solving for tracking. It is solving for decision accuracy."),
            ]),
            ("Who pays", ("Three buyers where bad data", "costs real money."), [
                ("table", ["Buyer", "Situation", "Pain"], [
                    ["Scaling Shopify brand", "Spending across Meta and Google and needing to split budget with confidence", "Cannot measure return on ad spend accurately, so misallocates budget every week"],
                    ["Performance marketing team", "Many channels and several attribution tools", "Conflicting numbers across tools, so low confidence in every decision"],
                    ["Growth agency", "Runs several clients and needs tracking that scales", "Manual setup leads to inconsistent reporting and a risk of losing clients"],
                ]),
                ("note", "Insight.", "CustomerLabs is bought when bad data starts costing money, not by teams that want another dashboard."),
            ]),
            ("The cost of bad attribution", ("A worked", "example."), [
                ("table", ["Line", "Value"], [
                    ["Monthly ad spend", "$100,000"],
                    ["Attribution error", "20%"],
                    ["Misallocated each month", "$20,000"],
                    ["Misallocated each year", "$240,000"],
                ]),
                ("p", "This is an illustration, not a measurement: a 20% error on a $100,000 monthly budget points $240,000 a year at the wrong campaigns. The more a company spends on ads, the more accurate attribution is worth, which is why pricing follows spend."),
            ]),
            ("How the product works", ("From raw signal", "to activated audience."), [
                ("list", [
                    "Sources: web, CRM, ads and offline data.",
                    "Identity resolution: the same person stitched across devices.",
                    "Segmentation: an audience builder that needs no code.",
                    "Activation: audiences sent on to marketing and analytics tools.",
                ]),
                ("p", "CustomerLabs sits between data sources and marketing platforms, as a control layer for attribution."),
            ]),
            ("SWOT", ("Where it wins, lags", "and can grow."), [
                ("cards", [
                    ("Strengths", "Ownership of first-party data. No-code setup across ingestion, identity and activation. Built for agencies with many brands. Transparent pricing."),
                    ("Weaknesses", "Less native analytics and visualisation than Triple Whale. Lower brand awareness than Segment or Google Analytics. Gaps in documentation for advanced flows. Few public proof points at enterprise scale."),
                    ("Opportunities", "A privacy-first, cookieless future. Growth of direct-to-consumer and performance marketing. The Shopify and partner ecosystem. AI-assisted attribution."),
                    ("Threats", "Dependence on Meta, Google and Shopify. Strong infrastructure competitors such as Segment, RudderStack and mParticle. Tighter privacy regulation. A crowded category where features become commodities."),
                ]),
            ]),
            ("Competitors", ("Why choose", "CustomerLabs."), [
                ("table", ["Competitor", "Strength", "Weakness"], [
                    ["Google Analytics", "Free, everywhere, deeply tied to Google Ads", "Light on cross-channel attribution"],
                    ["Triple Whale", "Polished attribution and forecasting dashboards for Shopify brands", "Limited control over the underlying first-party data"],
                    ["Elevar", "Accurate server-side tracking", "Heavier setup that often needs engineering help"],
                ]),
                ("p", "CustomerLabs wins when a team needs control without depending on engineers."),
                ("sub", "The verdict, by buyer"),
                ("table", ["Buyer", "Best fit", "Why"], [
                    ["Small and direct-to-consumer brands", "CustomerLabs", "No-code setup, a low entry price, agency-grade segmentation"],
                    ["Enterprise", "Google Analytics or Segment", "Ecosystem, governance and proven scale"],
                    ["Shopify-first brands", "Triple Whale", "Attribution and creative analytics built for Shopify"],
                ]),
            ]),
            ("Recommendation", ("What CustomerLabs should", "do next."), [
                ("p", "Ratings are my own judgement."),
                ("table", ["Initiative", "Why", "Impact", "Feasibility", "Strategic value"], [
                    ["Free entry plan", "Lowers the first purchase decision against Google Analytics' free anchor", "Very high", "High", "Medium"],
                    ["Lightweight analytics layer", "Closes the dashboard gap with Triple Whale", "High", "Medium", "High"],
                    ["Expanded integrations", "Keeps CustomerLabs central in the marketing stack", "Medium", "High", "High"],
                    ["AI-assisted attribution", "A long-term moat built on trust", "High", "Low", "Very high"],
                ]),
                ("note", "Where it lands.", "Prioritise the free plan and onboarding to speed adoption, and own “trust in attribution” as the category story. CustomerLabs is not competing in analytics. It is competing in trust."),
            ]),
            ("How far to trust it", ("What the evidence", "does not cover."), [
                ("risks", [
                    "Secondary research only, and not commissioned by CustomerLabs.",
                    "The original dashboard had simulated “live” panels, estimated customer and traffic comparisons, forecasts and fit scores. None of those are measurements, and they are left out here, as are exact prices.",
                    "The $240,000 example is arithmetic on assumed inputs.",
                ]),
            ]),
        ],
    },

    # ─────────────────────────────────────────────────────────────
    {
        "slug": "product-roadmap",
        "name": "Art Pipeline Roadmap",
        "kind": "Roadmapping · Capacity planning",
        "year": "2025",
        "title": ("A game's art roadmap,", "planned as a capacity problem."),
        "summary": "A planning model for the art team of a cross-platform zombies RPG. Change the scope, and it shows whether the schedule still holds. The whole model is set out below.",
        "meta": [
            ("Type", "Planning model"),
            ("Built in", "A five-tab spreadsheet"),
            ("Evidence", "Scope and capacity assumptions set in the model"),
            ("Covers", "Scope, assets, team capacity, timeline and a stress test"),
        ],
        "figures": [
            ("427", "art assets in the launch scope"),
            ("141", "assets a month the team can produce"),
            ("61", "assets a month the schedule needs"),
            ("Healthy", "the model's schedule verdict"),
        ],
        "sections": [
            ("The question", ("What it set out", "to answer."), [
                ("lead", "If the scope of the game changes, does the art team still make the launch date?"),
                ("p", "A roadmap is only credible if scope is an input that can be changed, not a fixed list. This model takes the game's scope, works out every art asset it implies, compares that with what the team can produce each month, and gives a verdict on the schedule."),
            ]),
            ("Tab 1: control panel", ("The scope,", "as inputs."), [
                ("table", ["Input", "Value"], [
                    ["Months to soft launch", "9"],
                    ["Months of live operations", "6"],
                    ["Biomes at launch", "1"],
                    ["Playable legends (sharing one humanoid rig)", "3"],
                    ["Skins per legend", "3"],
                    ["Zombie types", "6"],
                    ["Weapons", "12"],
                    ["Levels of detail per asset", "4"],
                    ["Environment modules per biome", "40"],
                    ["Props per biome", "65"],
                    ["Environment assets reused in a new biome", "70%"],
                ]),
                ("sub", "What the inputs produce"),
                ("table", ["Projection", "Value"], [
                    ["Total art assets, launch scope", "427"],
                    ["Monthly asset capacity", "141"],
                    ["Assets required per month", "61"],
                    ["Schedule health", "Healthy"],
                    ["Art team size", "13"],
                    ["Additional assets from scope changes", "79"],
                    ["Overall project risk", "Low"],
                    ["Adjusted total assets, with risk", "506"],
                ]),
                ("sub", "Key assumptions"),
                ("checks", ["Shared humanoid rigs.", "70% reuse between biomes.", "Conservative artist throughput.", "One level-of-detail strategy across platforms."]),
            ]),
            ("Tab 2: art assets", ("Every asset", "the scope implies."), [
                ("p", "Total assets are base quantity times multiplier times levels of detail."),
                ("table", ["Category", "Asset type", "Base", "Multiplier", "Levels of detail", "Total"], [
                    ["Characters", "Hero base", "3", "1", "4", "12"],
                    ["Character cosmetics", "Hero skins", "3", "3", "4", "36"],
                    ["Enemies", "Zombie modular parts", "6", "6", "1", "36"],
                    ["Weapons", "Firearms", "12", "2", "4", "96"],
                    ["Environment", "Modules", "1", "40", "1", "40"],
                    ["Environment", "Props", "1", "65", "1", "65"],
                    ["User interface", "", "", "", "", "92"],
                    ["Visual effects", "", "", "", "", "50"],
                    ["Total", "", "", "", "", "427"],
                ]),
            ]),
            ("Tab 3: production", ("What the team", "can make."), [
                ("p", "Monthly output is the number of artists times their average assets per month."),
                ("table", ["Role", "Artists", "Assets a month each", "Monthly output"], [
                    ["Character artist", "4", "6", "24"],
                    ["Environment artist", "4", "15", "60"],
                    ["Weapon artist", "2", "10", "20"],
                    ["UI artist", "1", "25", "25"],
                    ["VFX artist", "1", "12", "12"],
                    ["Technical artist", "1", "0", "0"],
                    ["Total", "13", "", "141"],
                ]),
            ]),
            ("Tab 4: timeline", ("Whether the schedule", "holds."), [
                ("table", ["Phase", "Months", "What happens"], [
                    ["Pre-production", "2", "Art direction, concepts, blockouts"],
                    ["Production", "7", "Asset creation"],
                    ["Integration and polish", "2", "Optimisation, levels of detail, fixes"],
                    ["Live operations", "6", "Skins, events, variants"],
                ]),
                ("p", "427 assets over seven months of production is 61 a month, against a capacity of 141. The model compares the two and flags the schedule as healthy, tight or unachievable. Here it is healthy: this is the main go or no-go signal."),
            ]),
            ("Tab 5: stress test", ("What a scope change", "costs."), [
                ("table", ["Scenario", "Change", "Extra assets", "Mitigation"], [
                    ["Add a hero", "1", "16", "Outsource skins, or add half a character artist"],
                    ["Add a biome", "2", "63", "Reuse 70% of assets, build 30% new"],
                    ["Add a level of detail", "0", "0", "A technical-art pass and texture downscaling"],
                    ["Total", "", "79", ""],
                ]),
                ("p", "With those changes the total rises from 427 to 506 assets, and the model still rates the project risk as low."),
            ]),
            ("How far to trust it", ("What the model", "does not cover."), [
                ("risks", [
                    "The inputs are planning assumptions, not production actuals.",
                    "It models art production only. Engineering, design and testing capacity are outside it.",
                    "The timeline's first three phases add up to 11 months, while the control panel sets soft launch at 9. The model does not say how the two relate.",
                    "It is a capacity plan. It does not prioritise features against user evidence.",
                ]),
            ]),
        ],
    },
]

RESEARCH = [(p["name"], p["kind"], p["year"], "work/%s.html" % p["slug"]) for p in PAGES]
