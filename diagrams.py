"""
Diagrams that replace paragraphs. Plain HTML and inline SVG, no scripts, no
external files - so they ship inside the pages they sit in and the publication
allowlist does not change. HTML diagrams reflow on a phone; the one SVG uses
large type so it still reads when scaled down.
"""
from html import escape as esc


def week():
    home = [("Accredited video lessons", "Grade 4"),
            ("One main subject at a time", "block schedule"),
            ("Bible, reading, writing, spelling", "every day"),
            ("Short mornings", "about 15.5&ndash;17 hrs a week")]
    out = [("Math and Korean tutoring, small group", "3&times; a week &middot; 9&ndash;12 hrs"),
           ("Scouting", "1.5&ndash;2 hrs"),
           ("Korean sports club", "1.5&ndash;2 hrs"),
           ("Youth sports, seasonal", "3&ndash;4.5 hrs")]
    def col(kicker, title, rows, cls):
        r = "".join(f'<li><span>{a}</span><i>{b}</i></li>' for a, b in rows)
        return (f'<div class="dia-col {cls}"><p class="dia-k">{kicker}</p>'
                f'<h3>{title}</h3><ul>{r}</ul></div>')
    return ('<figure class="dia" aria-label="How our week works: the school day at home, '
            'and structured activity with other children outside it">'
            '<div class="dia-cols">'
            + col("At home &middot; the school day", "Homeschool", home, "in")
            + col("Outside the house &middot; with other kids", "Activities", out, "out")
            + '</div><figcaption>Hours by category, never days or times. Activity hours are '
            'the parent&rsquo;s estimates of session lengths.</figcaption></figure>')


def phases():
    a = ["History", "Science", "Language", "Arithmetic", "Bible &middot; Reading", "Writing &middot; Spelling"]
    row_a = '<span class="sw">&rsaquo;</span>'.join(f'<b>{x}</b>' for x in a)
    return ('<figure class="dia" aria-label="Two ways to plan a school day">'
            '<div class="ph"><p class="dia-k">Every subject, every day</p>'
            f'<div class="ph-row slices">{row_a}</div>'
            '<p class="ph-note">Six switches a morning, and every big subject gets a thin slice.</p></div>'
            '<div class="ph"><p class="dia-k">Block schedule &middot; how we run it</p>'
            '<div class="ph-row block"><b class="main">One main subject<em>for a few days, then the next</em></b>'
            '<b>Bible &middot; Reading</b><b>Writing &middot; Spelling</b></div>'
            '<p class="ph-note">The small skills stay every day. Same lessons and tests, in a different order.</p></div>'
            '</figure>')


def roles():
    box = lambda who, does, never: (f'<div class="fl-box"><p class="dia-k">{who}</p>'
                                    f'<p><b>Does:</b> {does}</p>' + (f'<p class="never"><b>Never:</b> {never}</p>' if never else '') + '</div>')
    return ('<figure class="dia" aria-label="Who does what: student, supervisor, marker">'
            '<div class="fl">'
            + box("Student", "works down one packet", "sees an answer key")
            + '<span class="fl-arrow" aria-hidden="true">&rarr;</span>'
            + box("Supervisor", "runs the day, times tests, checks work", "assigns a grade, guesses, allows a re-do")
            + '<span class="fl-arrow" aria-hidden="true">&rarr;</span>'
            + box("Marker", "grades everything, keeps the record", None)
            + '</div><p class="fl-esc"><b>If something goes wrong:</b> the supervisor stops and calls the '
            'marker. No guessing at a grade, no re-do, nothing looked up during a test.</p>'
            '<figcaption>Supervisor and marker are different people here, and do not share a first '
            'language. If one person does both, keep the split on paper anyway.</figcaption></figure>')


def place_time():
    # Three circles. Any two together are inert; all three locate a child.
    ink, acc, grey, tint = "#1a1a1a", "#24552f", "#73716a", "#eef2ec"
    f = "font-family=\"'Source Sans 3',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif\""
    svg = f'''<svg viewBox="0 0 560 430" width="100%" role="img" aria-label="A place, a time and a way to recognize her: any two are inert, all three together locate a child" xmlns="http://www.w3.org/2000/svg" {f}>
<circle cx="200" cy="160" r="125" fill="{tint}" stroke="{grey}" stroke-width="2" fill-opacity=".9"/>
<circle cx="360" cy="160" r="125" fill="{tint}" stroke="{grey}" stroke-width="2" fill-opacity=".6"/>
<circle cx="280" cy="290" r="125" fill="{tint}" stroke="{grey}" stroke-width="2" fill-opacity=".5"/>
<text x="150" y="120" text-anchor="middle" font-size="22" font-weight="700" fill="{ink}">A place</text>
<text x="410" y="120" text-anchor="middle" font-size="22" font-weight="700" fill="{ink}">A time</text>
<text x="280" y="350" text-anchor="middle" font-size="22" font-weight="700" fill="{ink}">A way to</text>
<text x="280" y="376" text-anchor="middle" font-size="22" font-weight="700" fill="{ink}">recognize her</text>
<circle cx="280" cy="205" r="44" fill="{acc}"/>
<text x="280" y="200" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">all three</text>
<text x="280" y="220" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">= never</text>
<text x="280" y="122" text-anchor="middle" font-size="16" fill="{grey}">two = inert</text>
<text x="212" y="254" text-anchor="middle" font-size="16" fill="{grey}">two = inert</text>
<text x="348" y="254" text-anchor="middle" font-size="16" fill="{grey}">two = inert</text>
</svg>'''
    return (f'<figure class="chart">{svg}<figcaption>What locates a child is the combination, '
            'not any one detail. The site publishes the region; it never publishes the schedule '
            'or her name, so the middle stays empty.</figcaption></figure>')
