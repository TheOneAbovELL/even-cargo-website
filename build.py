"""Builds index.html and impact.html so the header and footer live in one place."""
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://theoneabovell.github.io/even-cargo-website/"
MEDIA = "https://evencargo.in/static/media/"
LOGO = MEDIA + "even-cargo-logo.c9ecb4a2e0830bea9a45.png"
TEAM = MEDIA + "delivery-team.e20f68cca89de51fb8f2.jpg"
RIDERS = MEDIA + "service1.c0b6504897e6da1b6947.jpg"
ROAD = MEDIA + "service4.16e976f98336a44cc02a.jpg"
TRAINING = MEDIA + "service5.54a71cce3a7320682ee4.jpg"
SORTING = MEDIA + "service6.7fb002bd0b43a520b84e.jpg"
RIDER = MEDIA + "service7.719fef950445644b56c3.jpg"
MAP = MEDIA + "map.f96d341ff6cebd56493f.png"
MAIL = "mailto:contact@evencargo.in?subject=Partnering%20with%20Even%20Cargo"


def img(src, alt, extra=""):
    return f'<img src="{src}" alt="{alt}"{extra}>'


def page(filename, title, description, body):
    def nav(href, label):
        current = ' aria-current="page"' if href == filename else ""
        return f'<a href="{href}"{current}>{label}</a>'

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" href="{LOGO}">
<meta name="theme-color" content="#132a4a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Even Cargo">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{SITE}{'' if filename == 'index.html' else filename}">
<meta property="og:image" content="{TEAM}">
<meta property="og:image:alt" content="The Even Cargo team with their scooters">
<meta name="twitter:card" content="summary_large_image">
<script>document.documentElement.classList.add("js")</script>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anek+Latin:wdth,wght@75..100,400..800&display=swap">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="header">
  <div class="wrap">
    <a class="brand" href="index.html">{img(LOGO, "")}Even Cargo</a>
    <button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav class="nav" id="nav" aria-label="Main">
      {nav("index.html", "Home")}
      <a href="index.html#what-we-do">What we do</a>
      {nav("impact.html", "Our impact")}
      <a href="index.html#partners">Partners</a>
      <a href="#contact">Contact</a>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<section class="contact mist" id="contact" aria-labelledby="contact-h">
  <div class="wrap">
    <div>
      <h2 id="contact-h">Partner with us</h2>
      <p>Write or call to talk about employment, training or research partnerships.</p>
    </div>
    <div>
      <p><a class="reach" href="{MAIL}">contact@evencargo.in</a></p>
      <p><a class="reach" href="tel:+919310156985">+91 93101 56985</a></p>
      <button type="button" class="btn copy" data-copy="contact@evencargo.in" hidden>Copy email address</button>
      <p class="copied" aria-live="polite"></p>
    </div>
  </div>
</section>
<footer class="footer">
  <div class="wrap">
    <div><h3>Even Cargo</h3><p>Making the gig economy work for women.</p></div>
    <address>630, Lane No. 4, Westend Marg,<br>Saket, New Delhi 110030</address>
    <p><a href="#main">Back to top</a></p>
  </div>
</footer>
<script src="script.js"></script>
</body>
</html>
"""
    (ROOT / filename).write_text(html, encoding="utf-8")


def closing(heading, paragraphs, buttons):
    text = "".join(f"<p>{p}</p>" for p in paragraphs)
    return f"""<section class="section navy closing">
  <div class="wrap"><h2>{heading}</h2>{text}<div class="actions">{buttons}</div></div>
</section>"""


def bars(items):
    return '<ul class="bars">' + "".join(
        f'<li><strong>{shown}</strong><div>{text}<span class="track" aria-hidden="true"><i style="--v:{v}%"></i></span></div></li>'
        for shown, v, text in items
    ) + "</ul>"


def people(items):
    """One figure per woman out of 100, so a percentage can be seen."""
    def grid(n):
        dots = "".join(
            f'<g class="{"on" if i < n else "off"}" transform="translate({i % 10 * 12} {i // 10 * 16})">'
            '<circle cx="5" cy="3" r="3"/><path d="M0 14c0-10 10-10 10 0z"/></g>'
            for i in range(100))
        return f'<svg viewBox="0 0 118 158" aria-hidden="true">{dots}</svg>'

    return '<ul class="people">' + "".join(
        f'<li>{grid(n)}<strong>{n}%</strong><p>{text}</p></li>' for n, text in items
    ) + "</ul>"


# ---------- Homepage ----------
rows = [
    (SORTING, "A woman sorting parcels with colleagues", "Employment and platform economy",
     "Connecting women with employment opportunities across logistics, delivery and the wider gig economy."),
    (TRAINING, "Women in helmets during scooter training", "Mobility and skills",
     "Building women's access to mobility and industry-relevant skills."),
    (TEAM, "The Even Cargo team with their scooters", "Advisory and ecosystem development",
     "Working with governments, development institutions and businesses to develop inclusive workforce strategies and scalable employment models."),
]
row_html = "".join(f'<div class="row">{img(s, a, " loading=lazy")}<h3>{h}</h3><p>{p}</p></div>' for s, a, h, p in rows)

partners = [
    ("business.e0e5cc144dc8ba2707af.png", "Business partners", "Delhivery, Amazon, Clovia, Flyrobe, Flipkart and Myntra"),
    ("funding.b23a33af4ae0575abcf8.png", "Funding partners", "DBS Foundation, Social Alpha and RPG Foundation"),
    ("knowledge.963a6a8451273ebcc4e8.png", "Knowledge partners", "Harvard University, TISS and Bain &amp; Company"),
    ("resoure.816255d4f48045df5435.png", "Resource partners", "Hero Electric and Tata Capital"),
]
partner_html = "".join(f'<figure>{img(MEDIA + f, alt, " loading=lazy")}<figcaption>{c}</figcaption></figure>' for f, c, alt in partners)

home = f"""<section class="hero">
  <div class="wrap split">
    <div>
      <h1>Empowering women. Delivering change.</h1>
      <p class="lead">Making the gig economy work for women.</p>
      <p>Since 2016, we have been working to create dignified employment opportunities for women in India's logistics and delivery ecosystem.</p>
      <p>We believe every woman deserves the opportunity to work, earn and build an independent future.</p>
      <div class="actions"><a class="btn primary" href="#what-we-do">Explore our work</a><a class="btn" href="#contact">Partner with us</a></div>
    </div>
    <div class="collage">
      {img(TEAM, "Even Cargo delivery associates standing with their scooters in front of a mural")}
      {img(RIDER, "An Even Cargo rider in a helmet on her scooter")}
      {img(ROAD, "Delivery associates riding out with parcel bags")}
    </div>
  </div>
</section>

<section class="section navy" aria-labelledby="ten">
  <div class="wrap">
    <div class="split top">
      <div class="head">
        <h2 id="ten">Ten years. Countless journeys.</h2>
        <p class="lead">A decade of breaking barriers. A decade of building pathways. A decade of moving women forward.</p>
      </div>
      <div>
        <p>Started in 2016 as India's first all-women logistics company, Even Cargo set out to challenge traditional assumptions about women's participation in logistics and delivery.</p>
        <p>Over the last ten years, we have built pathways for women to access mobility, skills and employment, working across cities and communities in India.</p>
      </div>
    </div>
    <div class="strip">
      <div><span class="big" data-count="10000" data-suffix="+">10,000+</span>Women employed</div>
      <div><span class="big" data-count="18">18</span>Cities across India</div>
      <div><span class="big">10</span>Years of creating opportunities for women</div>
    </div>
    <div class="photo-band">
      {img(RIDERS, "Women on scooters lined up and smiling", " loading=lazy")}
      {img(TRAINING, "Women in helmets during scooter training", " loading=lazy")}
      {img(SORTING, "A woman sorting parcels for delivery", " loading=lazy")}
    </div>
  </div>
</section>

<section class="section" aria-labelledby="journey">
  <div class="wrap split top">
    <div class="head">
      <h2 id="journey">Our journey</h2>
      <p class="lead">From a bold idea in 2016 to a bigger ambition for the future.</p>
    </div>
    <ol class="route">
      <li><span class="stop" aria-hidden="true"></span><h3>2016–2025: Breaking barriers in logistics</h3><p>Building pathways for women in last-mile delivery, mobility and logistics.</p></li>
      <li><span class="stop now" aria-hidden="true"></span><h3>2026 onwards: Making the gig economy work for women</h3><p>Taking our experience beyond logistics to address the larger barriers that prevent women from accessing employment opportunities in the gig economy.</p></li>
    </ol>
  </div>
</section>

<section class="section mist" aria-labelledby="philosophy">
  <div class="wrap">
    <div class="head">
      <h2 id="philosophy">Mobility + skills = dignified livelihoods</h2>
      <p>We believe that training alone cannot create sustainable employment. Women need access to mobility, relevant skills and actual employment opportunities.</p>
    </div>
    <div class="equation">
      <div><h3>Mobility</h3><p>Making transportation and mobility accessible to women.</p></div>
      <span class="sign" aria-hidden="true">+</span>
      <div><h3>Skills</h3><p>Building capabilities relevant to today's and tomorrow's workforce.</p></div>
      <span class="sign" aria-hidden="true">=</span>
      <div><h3>Dignified livelihoods</h3><p>Connecting women to meaningful employment and income opportunities.</p></div>
    </div>
  </div>
</section>

<section class="section" id="what-we-do" aria-labelledby="wwd">
  <div class="wrap">
    <div class="head"><h2 id="wwd">What we do</h2><p class="lead">Creating pathways from skills to employment.</p></div>
    <div class="rows">{row_html}</div>
  </div>
</section>

<section class="section mist" aria-labelledby="next">
  <div class="wrap split">
    <div>
      <h2 id="next">Making the gig economy work for women.</h2>
      <p class="lead" style="margin-block:22px">The world of work is changing. We want women to be part of that change.</p>
      <p>Our experience in logistics has given us an understanding of the barriers women face in accessing employment. We are taking this experience forward to build a more inclusive gig economy.</p>
      <div class="actions"><a class="btn primary" href="impact.html">Explore our work</a></div>
    </div>
    {img(RIDERS, "Women riders with their scooters", ' class="quad" loading=lazy')}
  </div>
</section>

<section class="section" id="partners" aria-labelledby="partners-h">
  <div class="wrap">
    <div class="head"><h2 id="partners-h">Our partners</h2><p class="lead">Building change through partnerships.</p></div>
    <div class="partners">{partner_html}</div>
  </div>
</section>

{closing("The future of work must work for women.",
         ["Join us in creating a more inclusive and accessible employment ecosystem."],
         f'<a class="btn primary" href="#contact">Partner with us</a><a class="btn" href="#contact">Get in touch</a>')}"""

# ---------- Our impact ----------
cities = ["Delhi", "Noida", "Chandigarh", "Ludhiana", "Jodhpur", "Ajmer", "Udaipur", "Ahmedabad",
          "Nagpur", "Hyderabad", "Indore", "Beed", "Cuttack"]
city_html = "".join(f"<li>{c}</li>" for c in cities)

mobility = people([
    (88, "of women did not own a vehicle before joining Even Cargo."),
    (93, "had their driving licences facilitated by Even Cargo."),
    (90, "had never received formal digital literacy training."),
    (72, "owned an Android smartphone but did not have an active internet or data plan before employment."),
])
agency = bars([
    ("89%", 89, "average family earnings growth among deployed women."),
    ("78%", 78, "reported greater influence in household decision-making."),
    ("91%", 91, "initially believed logistics was a man's job."),
])

steps = [
    ("Identify and mobilise", "Identification and mobilisation of women from resource-poor communities."),
    ("Assess", "Needs assessment and skill mapping."),
    ("Ride", "Mobility and driving training."),
    ("Learn the industry", "Logistics and industry-specific training."),
    ("Build confidence", "Soft skills and self-defence training."),
    ("Place and support", "Employer matching, onboarding and post-placement support."),
]
step_html = "".join(f'<li><span class="stop" aria-hidden="true">{n}</span><h3>{h}</h3><p>{p}</p></li>'
                    for n, (h, p) in enumerate(steps, 1))

editions = [("800+", 800, 2), ("2,100+", 2100, 3), ("4,400+", 4400, 5), ("10,000", 10000, 10)]
chart_html = "".join(f'<li><strong>{shown}</strong><i style="--n:{n}" aria-hidden="true"></i><span>Edition {e}<br>{states} states</span></li>'
                     for e, (shown, n, states) in enumerate(editions, 1))

projects = [
    ("2024", "Don Bosco Mondo", "Gender inclusion in EV skills training.",
     "Research on barriers to women's participation in EV technician training across four vocational centres."),
    ("2025", "Lodha Industrial &amp; Logistics Park", "Needs assessment for women's workforce participation.",
     "Research to identify barriers and develop a roadmap for gender-inclusive policies, infrastructure, recruitment and workplace practices."),
    ("2026", "GIZ India", "Gender-inclusive employment in transport and logistics.",
     "A multi-city study across Surat and Bhubaneswar examining barriers to employment for women and transgender persons, informing stakeholder discussions and recommendations."),
]
project_html = "".join(f'<li><span class="year">{y}</span><h3>{n}</h3><p><strong>{s}</strong></p><p>{d}</p></li>'
                       for y, n, s, d in projects)

impact = f"""<section class="hero">
  <div class="wrap split">
    <div>
      <h1>10 years. Countless journeys.</h1>
      <p class="lead">A decade of breaking barriers, building pathways and creating opportunities for women.</p>
      <p>Our impact goes beyond employment numbers. It is reflected in the women who gained mobility, the families whose incomes improved, the workplaces that became more inclusive and the opportunities we helped open up.</p>
    </div>
    <div class="collage">
      {img(TEAM, "Even Cargo delivery associates standing with their scooters")}
      {img(TRAINING, "Women in helmets during scooter training")}
      {img(RIDERS, "Women riders with their scooters")}
    </div>
  </div>
</section>

<section class="section navy" aria-labelledby="numbers">
  <div class="wrap">
    <div class="head"><h2 id="numbers">Our impact by the numbers</h2></div>
    <div class="numbers">
      <div><span class="big" data-count="10821">10,821</span>Women placed in last-mile logistics and supply chain roles across India.</div>
      <div><span class="big" data-count="89" data-suffix="%">89%</span>Average family income growth among deployed women.</div>
      <div><span class="big" data-count="85" data-suffix="%">85%</span>Retention rate.</div>
    </div>
    <div class="map">
      {img(MAP, "Map of India marking Even Cargo cities in north, west and central India and Hyderabad", " loading=lazy")}
      <div>
        <span class="big">18 cities</span>
        <p class="lead">Our employment footprint across India.</p>
        <ul class="cities">{city_html}</ul>
        <p class="note">13 of the 18 cities are listed here.</p>
      </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="mobility">
  <div class="wrap">
    <div class="head">
      <h2 id="mobility">Mobility: the first step towards employment</h2>
      <p class="lead">Before women can earn, they must be able to move.</p>
      <p>Our experience has shown that mobility is one of the most important barriers to women's participation in employment.</p>
    </div>
    <p class="note">Each group shows 100 women.</p>
    {mobility}
    <p>These numbers demonstrate why employment programmes need to address barriers beyond conventional skilling.</p>
  </div>
</section>

<section class="section navy" aria-labelledby="workplaces">
  <div class="wrap">
    <div class="head">
      <h2 id="workplaces">When women enter the workforce, workplaces change</h2>
      <p class="lead">We gathered the data. The data made the case.</p>
      <p>Our experience across delivery operations showed measurable changes when women entered the workforce.</p>
    </div>
    <div class="workplace">
      <div><span class="big">18%</span>reduction in losses at stations where women entered the workforce.</div>
      <div><span class="big">95%+</span>delivery success rate among women delivery executives.</div>
      <div><span class="big">9 in 10</span>customers preferred the delivery experience when a woman delivered to their door.</div>
    </div>
    <p>These findings illustrate the contribution women can make to operational performance and workplace culture.</p>
  </div>
</section>

<section class="section mist" aria-labelledby="agency">
  <div class="wrap split top">
    <div class="head">
      <h2 id="agency">Beyond income: greater agency and independence</h2>
      <p class="lead">Employment changes more than a woman's income. It changes her choices.</p>
      <p>The impact of employment extends beyond income to confidence, agency and participation in household decisions.</p>
    </div>
    <div><h3 style="margin-bottom:28px">Our ten-year learning highlights</h3>{agency}</div>
  </div>
</section>

<section class="section" aria-labelledby="model">
  <div class="wrap">
    <div class="head">
      <h2 id="model">Our employment model</h2>
      <div class="outcome"><span class="from">Unemployed and underconfident</span> to <span class="to">skilled, employed and confident</span></div>
    </div>
    <ol class="route model">{step_html}</ol>
    <div class="ride" hidden>
      <button type="button" class="btn primary">Ride to the next stop</button>
      <p aria-live="polite"></p>
    </div>
  </div>
</section>

<section class="section mist" aria-labelledby="mrm">
  <div class="wrap">
    <div class="head">
      <h2 id="mrm">Mahila Rozgar Maah</h2>
      <p class="lead">Taking employment opportunities to women across India.</p>
      <p>Launched in 2023, Mahila Rozgar Maah is Even Cargo's annual pan-India employment mobilisation campaign.</p>
    </div>
    <div class="stages">
      <div><h3>Mobilise</h3><p>Community outreach and identification of women.</p></div>
      <div><h3>Train</h3><p>Industry-ready mobility and logistics training, supported by financial and digital literacy.</p></div>
      <div><h3>Place</h3><p>Employer matching, documentation, onboarding and post-placement support.</p></div>
    </div>
    <h3 style="margin-bottom:24px">Women reached through mobilisation, by edition</h3>
    <ol class="chart">{chart_html}</ol>
    <p class="callout"><strong>Reached is not the same as employed.</strong> These figures count women contacted through campaign outreach. The 10,821 women placed in roles is a separate figure, covering all of our work.</p>
  </div>
</section>

<section class="section" aria-labelledby="inclusion">
  <div class="wrap">
    <div class="head">
      <h2 id="inclusion">Institutionalising inclusion</h2>
      <p class="lead">Equipping organisations to absorb more women into the workforce.</p>
      <p>Over the years, our work has expanded beyond direct employment to supporting organisations in building more inclusive workplaces.</p>
    </div>
    <ul class="route projects">{project_html}</ul>
  </div>
</section>

<section class="section mist" aria-labelledby="stories">
  <div class="wrap">
    <div class="head"><h2 id="stories">Women's stories</h2><p class="lead">Every number has a story.</p></div>
    <p class="pending" id="story-note" hidden>Photos, stories and quotes to be added from the coffee-table book.</p>
    <ul class="stories" id="story-list"></ul>
  </div>
</section>

{closing("Ten years of learning, building and opening doors for women in spaces where they were once unseen.",
         ["Our journey continues.", "We want to take what we have learnt over the last decade and make the wider gig economy work for women."],
         f'<a class="btn primary" href="#contact">Partner with us</a><a class="btn" href="index.html#what-we-do">Explore our work</a>')}
<script src="stories.js"></script>"""

page("index.html", "Even Cargo: Empowering women, delivering change",
     "Since 2016, Even Cargo has worked to create dignified employment for women in India's logistics and delivery ecosystem.", home)
page("impact.html", "Our impact: 10 years, countless journeys | Even Cargo",
     "Even Cargo's ten-year impact: women placed, income growth, retention, mobility, campaigns and stories.", impact)
