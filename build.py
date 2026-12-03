from pathlib import Path
from html import escape

BASE = 'https://oluwatosin-project-delivery.vercel.app'
ROOT = Path(__file__).parent

CASES = [
    {
        'slug': 'lagos4rent', 'name': 'Lagos4Rent', 'heading': 'A clearer way <em>to rent.</em>',
        'type': 'PRODUCT / FOUNDER', 'period': '2026 – ongoing', 'status': 'Live product; further features planned',
        'one_liner': 'A Lagos rental service and developing marketplace designed around trustworthy information, clearer move-in costs and a better path from discovery to enquiry.',
        'summary': 'I defined the renter and agent journeys, tested registration and listing submission, and worked through the gaps between a listing and a real enquiry. The live site supports property discovery, enquiries and administration.',
        'tags': ['Product discovery', 'User journeys', 'Workflow testing'],
        'illustration': '''<div class="rental-ui"><div class="ui-top"><b>lagos<span>4</span>rent.</b><small>FIND A HOME &nbsp; · &nbsp; LIST A SPACE</small></div><div class="ui-title">Find your place<br>in Lagos.</div><div class="ui-search">Location, budget or property type <strong>Search</strong></div><div class="ui-listings"><div><i></i><span></span><span></span></div><div><i></i><span></span><span></span></div></div></div><div class="visual-note">THE PRODUCT QUESTION<strong>What will this place actually cost to move into?</strong></div>''',
        'visual_class': 'visual-rent',
        'links': [('Visit live site', 'https://lagosforrent.com'), ('View GitHub', 'https://github.com/adejumotosin/lagos4rent')],
        'brief': 'Renting in Lagos can leave a prospective renter piecing together the property details, agent interaction and total move-in cost across several conversations. Lagos4Rent starts with a practical question: how can someone move from browsing to an informed enquiry with fewer unknowns?',
        'ownership': [
            'Defined the initial service around clearer total move-in costs, reliable listing information and accountable agent interactions.',
            'Mapped and tested renter registration, agent registration, listing submission, individual property pages and administrative review.',
            'Identified registration and submission problems, reviewed fixes and prioritised improvements to the user journey.',
            'Developed location-specific property content; a related TikTok account grew beyond 1,200 followers organically in its first month.'
        ],
        'decisions': 'The initial release concentrates on property discovery, individual listing pages, WhatsApp-first enquiries and a Supabase-backed admin workflow. These form a working path from finding a listing to contacting the service and reviewing submitted properties. The live site also supports rental and sale listings.',
        'evidence': 'The public website and source repository are available to inspect. The current release has searchable listings, property pages, enquiries and listing administration. This is an evolving product, not a claim that every proposed marketplace feature has shipped.',
        'next': 'Roommate matching, trust profiles for renters and agents, and partner-led rent financing are proposed future features. Their user journeys and operational requirements need further validation before release.',
        'metric': '1,200+', 'metric_label': 'organic property-content followers in the first month'
    },
    {
        'slug': 'dangote-ipo-intelligence', 'name': 'Dangote IPO Intelligence', 'heading': 'Make assumptions <em>visible.</em>',
        'type': 'FINANCIAL MODELLING / SOFTWARE', 'period': '2026', 'status': 'Live educational prototype',
        'one_liner': 'An investor analysis app built during my FlyRank AI internship, combining my software work with financial modelling and valuation skills.',
        'summary': 'I independently built a React and TypeScript app that turns prospectus information and explicit operating assumptions into adjustable scenarios, valuation outputs and a sensitivity view.',
        'tags': ['React + TypeScript', 'Scenario modelling', 'FMVA skills'],
        'illustration': '''<div class="model-ui"><div class="ui-top"><b>IPO INTELLIGENCE</b><small>● ● ●</small></div><small>THE QUESTION</small><div class="model-question">What would need to<br>be true for this price?</div><div class="model-pills"><span>BASE</span><span>BULL</span><span>BEAR</span></div><div class="model-matrix"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div><small>UTILISATION × REFINING MARGIN</small></div>''',
        'visual_class': 'visual-model',
        'links': [('Open live app', 'https://dangote-ipo-intelligence.vercel.app'), ('View GitHub', 'https://github.com/adejumotosin/dangote-ipo-intelligence')],
        'brief': 'A single target price hides the assumptions that produced it. I wanted readers to see how capacity utilisation, gross refining margin, operating costs, debt, interest, tax and FX affect a simplified valuation, then test those assumptions for themselves.',
        'ownership': [
            'Turned an investor question into an app concept, a source methodology and an adjustable scenario model.',
            'Developed the client-side application with React and TypeScript; implemented the deterministic calculation model and interface.',
            'Added base, bull and bear presets, reverse expectations for the offer price, a utilisation and refining-margin sensitivity heatmap, an investment calculator and CSV export.',
            'Published the source on GitHub and deployed the live app on Vercel.'
        ],
        'decisions': 'The app separates prospectus-based information from explicitly labelled scenario inputs. It shows calculations for processed barrels, simplified refining contribution, EBITDA, earnings, EPS and P/E-based fair value, then asks what margin would justify the offer price under selected assumptions.',
        'evidence': 'The repository shows the model, data and interface implementation; the deployed app lets a reviewer change inputs and inspect outputs. This is a simplified, deterministic educational prototype. It does not use a trained AI model or a backend service, and its scenarios are not forecasts.',
        'next': 'A future version would need independently reviewed assumptions and broader valuation methods before it could support decisions beyond education. The current app does not provide investment advice.',
        'metric': '3', 'metric_label': 'scenario presets: base, bull and bear'
    },
    {
        'slug': 'nasscomp', 'name': 'NASSCOMP 2027', 'heading': 'From concept <em>to mandate.</em>',
        'type': 'BUSINESS ANALYSIS / PROGRAMME INITIATION', 'period': '2026', 'status': 'Initiation mandated; competition is future work',
        'one_liner': 'An initiation and requirements blueprint for a proposed nationwide secondary school computer science and mathematics competition.',
        'summary': 'As a contract Business Analyst with DIASO, I prepared a structure for turning a NIDO Africa concept into a governable, scoped and sequenced programme. DIASO received a written mandate to proceed with initiation.',
        'tags': ['Requirements', 'Governance', 'Delivery planning'],
        'illustration': '''<div class="blueprint-ui"><div class="ui-top"><b>NASSCOMP 2027</b><small>INITIATION / DIASO</small></div><div class="blueprint-title">An idea needs<br><em>a delivery structure.</em></div><div class="blueprint-steps"><span>Governance</span><span>Registration</span><span>Assessment</span><span>Delivery</span></div><div class="blueprint-lines"><i></i><i></i><i></i></div><small>MANDATE TO PROCEED WITH INITIATION</small></div>''',
        'visual_class': 'visual-blueprint',
        'links': [],
        'brief': 'NASSCOMP 2027 was conceived as a national competition for secondary school students in computer science and mathematics. Before delivery could begin, the idea needed clear roles, requirements, programme stages, risk controls and an initial route to implementation.',
        'ownership': [
            'Prepared an initiation and requirements blueprint for DIASO’s NIDO Africa client project.',
            'Mapped proposed governance and workstreams alongside registration and assessment needs.',
            'Set out logistics, sponsorship considerations, key risks and a proposed delivery schedule.',
            'Turned broad intent into a reviewable basis for a project initiation mandate.'
        ],
        'decisions': 'The blueprint treated the competition as a sequence of decisions and dependencies: who governs, how schools register, how assessments are designed, what delivery partners and sponsors must do, and what risks need owners. It distinguished early requirements from later execution.',
        'evidence': 'Following submission, NIDO Africa issued DIASO a written mandate to proceed with project initiation. The project document is client work and is not published here. The competition itself has not yet been delivered.',
        'next': 'Project initiation must establish agreed ownership, scope, resources and detailed delivery plans before a national competition can be run.',
        'metric': 'Mandate', 'metric_label': 'to proceed with project initiation'
    },
    {
        'slug': 'campaign-delivery', 'name': 'Campaign Delivery', 'heading': 'From brief to <em>business result.</em>',
        'type': 'CAMPAIGN MANAGEMENT / COORDINATION', 'period': 'Aug – Nov 2026', 'status': 'Completed client engagement',
        'one_liner': 'A measurable architectural design lead campaign delivered for a confidential architecture and construction client.',
        'summary': 'I planned and managed a Meta lead campaign, coordinated creative assets with content and design colleagues and tracked lead generation through to paying design clients.',
        'tags': ['Planning', 'Cross-functional coordination', 'Reporting'],
        'illustration': '''<div class="campaign-ui"><div class="campaign-big">77 <span>leads</span></div><div class="campaign-stats"><div><small>MEDIA SPEND</small><b>₦254,502</b></div><div><small>PAYING DESIGN CLIENTS</small><b>5</b></div><div><small>REPORTED DESIGN REVENUE</small><b>~₦10m</b></div></div></div>''',
        'visual_class': 'visual-campaign',
        'links': [],
        'brief': 'The client needed more architectural design enquiries and a campaign that could be coordinated across creative production, media delivery and performance reporting.',
        'ownership': [
            'Planned and managed the architectural design lead campaign on Meta.',
            'Coordinated campaign assets and publishing decisions with content and design colleagues.',
            'Tracked spend, lead volume and subsequent paying design clients.',
            'Summarised the work in a performance report for stakeholders.'
        ],
        'decisions': 'The campaign focused on architectural design enquiries rather than broad awareness. The work connected the brief, creative assets, campaign setup and measurement so the team could evaluate actual enquiries and client conversion.',
        'evidence': 'The campaign generated 77 leads from ₦254,502 in media spend. Five leads became paying design clients, representing approximately ₦10 million in reported design revenue. This is a client-reported commercial outcome, not a profit figure. The client is unnamed here.',
        'next': 'The useful lesson is to judge a lead programme by downstream client outcomes as well as lead volume, while keeping the attribution and revenue basis explicit.',
        'metric': '77', 'metric_label': 'leads; 5 became paying design clients'
    },
]


def head(title, description, canonical):
    title = escape(title)
    description = escape(description, quote=True)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#182019"><meta name="description" content="{description}"><meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{description}"><meta property="og:url" content="{canonical}"><link rel="canonical" href="{canonical}"><link rel="icon" type="image/svg+xml" href="/assets/mark.svg"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet"><link rel="stylesheet" href="/style.css"><script defer src="/script.js"></script><title>{title}</title></head><body><a class="skip-link" href="#main">Skip to content</a>'''

NAV = '''<header class="site-header"><div class="wrap nav-wrap"><a class="logo" href="/" aria-label="Oluwatosin Adejumo home"><span>oa<i>.</i></span><b>OLUWATOSIN<br>ADEJUMO</b></a><button class="menu-trigger" aria-label="Open navigation" aria-expanded="false" aria-controls="nav-links"><span></span><span></span></button><nav class="nav-links" id="nav-links" aria-label="Main navigation"><a href="/#work">Work</a><a href="/#approach">Approach</a><a href="/#about">About</a><a class="nav-cta" href="mailto:adejumoking@gmail.com">Let's talk ↗</a></nav></div></header>'''
FOOT = '''<footer class="footer"><div class="wrap footer-grid"><div><strong>Oluwatosin Adejumo</strong><small>© <span data-year>2026</span> · Lagos, Nigeria</small></div><div><a href="https://github.com/adejumotosin" target="_blank" rel="noopener noreferrer">GitHub ↗</a><a href="https://www.linkedin.com/in/oluwatosin-adejumo/" target="_blank" rel="noopener noreferrer">LinkedIn ↗</a><a href="mailto:adejumoking@gmail.com?subject=CV%20request">Request CV ↗</a></div><a href="#main">Back to top ↑</a></div></footer></body></html>'''


def tags(case):
    return '<div class="tags">' + ''.join(f'<span>{escape(t)}</span>' for t in case['tags']) + '</div>'


def card(case, index):
    links = f'<a class="underlink" href="/work/{case["slug"]}/">Read the case study ↗</a>'
    if case['links']:
        links += f'<a class="secondary-link" href="{case["links"][0][1]}" target="_blank" rel="noopener noreferrer">{case["links"][0][0]} ↗</a>'
    return f'''<article class="project project-{case['slug']}"><div class="project-visual {case['visual_class']}" aria-label="Illustrative visual for {escape(case['name'])}"><div class="visual-meta"><span>{escape(case['type'])}</span><span>ILLUSTRATIVE VIEW</span></div>{case['illustration']}</div><div class="project-copy"><div class="micro-row"><span>{escape(case['type'])}</span><span>{escape(case['period'])}</span></div><h3>{escape(case['name'])}<span class="accent-dot">.</span></h3><p class="project-intro">{escape(case['one_liner'])}</p><p class="project-summary">{escape(case['summary'])}</p>{tags(case)}<div class="project-links">{links}</div></div></article>'''


def home():
    cards = '\n'.join(card(c, i) for i, c in enumerate(CASES))
    return head('Oluwatosin Adejumo — Business Analysis & Project Delivery', 'Portfolio of Oluwatosin Adejumo: business analysis, project management and product delivery. Lagos4Rent, Dangote IPO Intelligence, NASSCOMP 2027 and campaign delivery.', BASE + '/') + NAV + f'''
<main id="main"><section class="hero"><div class="wrap hero-layout"><div class="hero-copy"><p class="kicker"><i></i> BUSINESS ANALYSIS / PROJECT DELIVERY / PRODUCTS</p><h1>Making the<br><em>ambiguous</em><br>actionable<span>.</span></h1><p class="hero-lede">I turn early ideas into clear requirements, practical delivery plans and working products. From a nationwide competition blueprint to a live Lagos rental platform, I do the work between <strong>“what if”</strong> and <strong>“what's next.”</strong></p><div class="hero-actions"><a class="button button-lime" href="#work">Explore the work <span>↗</span></a><a class="underlink light-link" href="mailto:adejumoking@gmail.com?subject=CV%20request">Request my CV ↗</a></div><p class="location"><i></i> Lagos, Nigeria · Project management / business analysis</p></div><div class="hero-art" aria-label="An illustration of a project workflow"><div class="workboard"><div class="board-label"><span>THE WORKBOARD</span><span>✳</span></div><h2>A good idea needs<br><em>a route to reality.</em></h2><div class="board-bar"></div><div class="board-item"><b>A</b><div><strong>Understand</strong><small>Problem · people · context</small></div><span>✓</span></div><div class="board-item"><b>B</b><div><strong>Define</strong><small>Scope · requirements · risks</small></div><span>✓</span></div><div class="board-item"><b>C</b><div><strong>Deliver</strong><small>Workflows · handoffs · release</small></div><span>✓</span></div><div class="board-item"><b>D</b><div><strong>Learn</strong><small>Evidence · feedback · next step</small></div><span>●</span></div><div class="board-project"><small>CURRENT BUILD</small><strong>Lagos4Rent ↗</strong></div></div><span class="art-sticker">PROBLEM → PLAN → PROGRESS</span></div></div><div class="wrap hero-footer"><span>SCROLL TO EXPLORE</span><span>PROJECT DELIVERY / 2026</span></div></section>
<section class="proof"><div class="wrap proof-row"><div><strong>2</strong><span>live products and<br>analysis tools</span></div><div><strong>77</strong><span>campaign leads from<br>₦254,502 in spend</span></div><div><strong>10 <small>acres</small></strong><span>founder-led agricultural<br>operations project</span></div><p>“The details matter<br>because delivery does.”</p></div></section>
<section class="section work-section" id="work"><div class="wrap"><div class="section-heading"><div><p class="kicker dark-kicker">SELECTED WORK <span>✳</span> 2026</p><h2>Work with a<br><em>real-world shape.</em></h2></div><p>Each project starts with a different question. The common thread is making the work clear enough for people to act on it.</p></div><div class="project-list">{cards}</div></div></section>
<section id="approach" class="section approach"><div class="wrap"><p class="kicker">HOW I WORK</p><div class="approach-title"><h2>A route from<br><em>question to outcome.</em></h2><p>The discipline stays the same across projects: understand, define, deliver and learn.</p></div><div class="steps"><div><span>◌</span><small>DISCOVER</small><h3>Understand the actual problem.</h3><p>Listen to users and stakeholders; identify what is known and what needs validation.</p><b>IJede buyer journey audit</b></div><div><span>⌗</span><small>DEFINE</small><h3>Make the work legible.</h3><p>Turn the problem into scope, requirements, dependencies and a decision sequence.</p><b>NASSCOMP initiation blueprint</b></div><div><span>✳</span><small>DELIVER</small><h3>Move from plan to use.</h3><p>Build or coordinate the workflow, test it and close the gaps that matter.</p><b>Lagos4Rent public and admin flows</b></div><div><span>↗</span><small>LEARN</small><h3>Let evidence shape the next step.</h3><p>Look at outcomes and friction; make the next iteration a considered choice.</p><b>77 leads → 5 design clients</b></div></div></div></section>
<section class="section about" id="about"><div class="wrap about-grid"><div><p class="kicker dark-kicker">THE PERSON BEHIND THE PLANS</p><h2>An analyst who<br><em>likes to build.</em></h2><div class="monogram" aria-hidden="true">OA<small>LAGOS / NIGERIA</small></div></div><div class="about-body"><p class="about-intro">I'm Oluwatosin Adejumo. My work sits at the meeting point of business questions, people and technology.</p><p>As a contract Business Analyst at DIASO, I have worked on programme initiation and a real estate buyer journey. I am building Lagos4Rent and training in software engineering with Learn2Earn. At FlyRank AI, I independently built an investor analysis app connecting code with financial modelling.</p><p>Earlier, I founded and managed a 10-acre cucumber venture. Communications and campaign roles taught me how to coordinate contributors, follow through on approvals and measure outcomes.</p><div class="about-facts"><div><span>FOCUS</span><strong>Business analysis · Project planning · Product delivery</strong></div><div><span>FOUNDATION</span><strong>Agile Project Management certificate · FMVA · Finance studies</strong></div><div><span>TOOLS</span><strong>Requirements documentation · React · TypeScript · Python · Git</strong></div></div><a class="underlink" href="https://www.linkedin.com/in/oluwatosin-adejumo/" target="_blank" rel="noopener noreferrer">Full experience on LinkedIn ↗</a></div></div></section>
<section class="section experience"><div class="wrap experience-grid"><div><p class="kicker">EXPERIENCE / EDUCATION</p><h2>A wider toolkit.<br><em>One throughline.</em></h2><p>From field operations and communications to requirements and working software.</p></div><div class="roles"><div><strong>DIASO Management Limited</strong><span>Business Analyst, contract · NASSCOMP and Ijede City Paradiso</span><time>2026—present</time></div><div><strong>Lagos4Rent</strong><span>Builder · Rental service and developing marketplace</span><time>2026—present</time></div><div><strong>FlyRank AI</strong><span>Backend AI Engineer Intern · Independent investor analysis app</span><time>2026—present</time></div><div><strong>Confidential architecture & construction client</strong><span>Brand & Communications Strategist, contract</span><time>2026</time></div><div><strong>Greenpower Nigeria</strong><span>Founder & Project Manager · Agricultural venture</span><time>2019—2020</time></div><aside><strong>CONTINUING DEVELOPMENT</strong><p>Learn2Earn software engineering · University of Lagos DLI, B.Sc. Finance (ongoing) · YABATECH, ND Banking & Finance (completed).</p></aside></div></div></section>
<section class="contact" id="contact"><div class="wrap contact-grid"><div><p class="kicker dark-kicker">LET'S MAKE IT HAPPEN</p><h2>Have a complex idea?<br><em>Let's make it clear.</em></h2><p>I'm interested in project management, business analysis and product delivery opportunities with a real-world outcome.</p></div><div><a class="button button-dark" href="mailto:adejumoking@gmail.com?subject=Let%27s%20talk%20about%20a%20project">Email me <span>↗</span></a><a class="email" href="mailto:adejumoking@gmail.com">adejumoking@gmail.com</a></div></div></section></main>''' + FOOT


def detail(case):
    links = ''.join(f'<a href="{url}" target="_blank" rel="noopener noreferrer">{escape(label)} ↗</a>' for label, url in case['links'])
    ownership = ''.join(f'<li>{escape(item)}</li>' for item in case['ownership'])
    return head(f"{case['name']} Case Study — Oluwatosin Adejumo", case['one_liner'], f"{BASE}/work/{case['slug']}/") + NAV + f'''<main id="main" class="detail-page"><section class="detail-hero"><div class="wrap"><a class="back-link" href="/#work">← Back to selected work</a><p class="kicker">{escape(case['type'])}</p><h1>{case['heading']}</h1><p class="detail-lede">{escape(case['one_liner'])}</p><div class="detail-meta"><div><span>PROJECT</span><strong>{escape(case['name'])}</strong></div><div><span>PERIOD</span><strong>{escape(case['period'])}</strong></div><div><span>STATUS</span><strong>{escape(case['status'])}</strong></div></div></div></section><div class="detail-banner {case['visual_class']}" aria-label="Illustrative representation of this project">{case['illustration']}</div><section class="section detail-body"><div class="wrap detail-layout"><aside class="detail-aside"><p class="kicker dark-kicker">THE WORK</p>{links}<a href="mailto:adejumoking@gmail.com?subject=CV%20request">Request CV ↗</a></aside><div><section class="detail-block"><p class="section-label">CONTEXT</p><h2>The question.</h2><p class="lead">{escape(case['brief'])}</p></section><section class="detail-block"><p class="section-label">ROLE & CONTRIBUTION</p><h2>What I owned.</h2><ul>{ownership}</ul></section><section class="detail-block"><p class="section-label">DELIVERY</p><h2>Decisions into action.</h2><p>{escape(case['decisions'])}</p></section><section class="detail-block"><p class="section-label">EVIDENCE & STATUS</p><h2>What happened.</h2><p>{escape(case['evidence'])}</p><div class="detail-highlight"><small>SELECTED SIGNAL</small><strong>{escape(case['metric'])}</strong><span>{escape(case['metric_label'])}</span></div></section><section class="detail-block"><p class="section-label">WHAT COMES NEXT</p><h2>Scope, honestly.</h2><p>{escape(case['next'])}</p></section></div></div></section><section class="next-project"><div class="wrap"><div><p class="kicker dark-kicker">MORE WORK</p><h2>See the whole picture.</h2></div><a class="button button-dark" href="/#work">Explore selected projects <span>↗</span></a></div></section></main>''' + FOOT


(ROOT / 'index.html').write_text(home(), encoding='utf-8')
for case in CASES:
    dest = ROOT / 'work' / case['slug'] / 'index.html'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(detail(case), encoding='utf-8')
print('Generated homepage and', len(CASES), 'case studies.')
