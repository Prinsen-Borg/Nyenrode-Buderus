"""Ebook (20 pages A4) that tells the Buderus case, the proposed programme and how the presentation was built.
Run: python3 ebook/build.py <dir with pictures from ebook/shots.cjs>  -> ebook/buderus-ebook.html, then node ebook/pdf.cjs."""
import base64, json, pathlib, sys
APP = pathlib.Path(__file__).resolve().parents[1]
D = json.loads((APP / "src/data/buca.json").read_text())
SH = pathlib.Path(sys.argv[1])
W = APP / "node_modules/@ibm/plex-sans/fonts/complete/woff2"; S = APP / "node_modules/@ibm/plex-serif/fonts/complete/woff2"; M = APP / "node_modules/@ibm/plex-mono/fonts/complete/woff2"
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
font = lambda fam, wt, p, st="normal": f"@font-face{{font-family:{fam};font-weight:{wt};font-style:{st};src:url(data:font/woff2;base64,{b64(p)})}}"
def fig(name, cap, cls=""):
    return f'<figure class="{cls}"><img src="data:image/jpeg;base64,{b64(SH / (name + ".jpg"))}"><figcaption>{cap}</figcaption></figure>'
m = lambda v: ("−" if v < 0 else "") + f"€{abs(v):.1f}m"
I, T = D["invest_total"], D["invest_year"]; U = {u["name"]: u["value"] for u in D["usecases"]}; L = D["levers_full"]
assert (I, T, D["full_runrate"], D["payback"], D["npv5"], D["peak_exposure"]) == (55.3, [21.1, 24.4, 9.8], 57.8, 2.9, 66.6, -30.6)
assert round(L["output"], 1) == 43.4 and D["downside"]["payback"] == 6.4 and D["stop_gate1"]["exposure"] == 23.2

P = []  # (chapter label, html)
def page(ch, html): P.append((ch, html))

page("", f"""<div class=cover>
<div class=kick>Nyenrode Business University · Advanced IT Program no. 15 · Group 3</div>
<h1>One digital foundation,<br>local control</h1>
<p class=sub>The Buderus case, our answer to the board, and how we built the presentation together with AI agents</p>
{fig("film", "", "coverfig")}
<p class=ded>For Dad</p>
<p class=foot>16 December 2026 · Buderus is a fictional company · every figure in this book is an assumption, not a measured result</p></div>""")

page("Before you start", """<h2>Before you start</h2>
<p class=lead>This small book tells one story in three parts: a case we were given, the answer we gave, and the way we made it.</p>
<p>In the autumn of 2026 our group followed the Advanced IT Program at Nyenrode Business University. The final assignment was a case: step into the shoes of a Chief Information Officer, write a Point of View for the Executive Board of a company called Buderus, and present it to a professional jury on 16 December.</p>
<p>Two things are worth knowing before you read on.</p>
<p><b>The company is fictional.</b> The Buderus in the case resembles a real heating brand, but the situation, the people and the numbers are made up for the course. The case gave us no measured results at all. Every euro and every percentage in this book is therefore our own assumption, checked against public sources for plausibility and labelled as an assumption in everything we presented.</p>
<p><b>We did not work alone.</b> We built the paper, the business case and the presentation together with AI agents: software assistants that can read documents, write, calculate and criticise. The most interesting part was not that they wrote quickly. It was that we used them as reviewers: a strict professor, a factory architect, a security chief and a chief financial officer, who read our work cold and told us where it was weak. Chapters 7 and 8 tell that part.</p>
<div class=toc><h3>Contents</h3>
<table>
<tr><td>1</td><td>The assignment and the case</td><td>3</td></tr>
<tr><td>2</td><td>The problem in plain words</td><td>5</td></tr>
<tr><td>3</td><td>Our answer and the four innovations</td><td>6</td></tr>
<tr><td>4</td><td>The money, and how the board stays in control</td><td>8</td></tr>
<tr><td>5</td><td>Risks and the architecture that answers them</td><td>10</td></tr>
<tr><td>6</td><td>People, roadmap and the five decisions</td><td>12</td></tr>
<tr><td>7</td><td>How we built it</td><td>14</td></tr>
<tr><td>8</td><td>The AI agent reviews</td><td>16</td></tr>
<tr><td>9</td><td>Presentation day</td><td>19</td></tr>
<tr><td>10</td><td>Why it matters, and a short glossary</td><td>20</td></tr>
</table></div>""")

page("1 · The assignment and the case", """<h2>1 · The assignment and the case</h2>
<p class=lead>Buderus makes heat pumps and boilers. It has a factory problem that sounds technical and is really about who decides what.</p>
<p>In the case, Buderus is a multinational in the energy sector with several production and assembly plants. The energy transition has pushed demand up, and with it the pressure on production efficiency, quality and cost. The factories run on a mixture of old applications, industrial control systems, sensors and local solutions that each plant built for itself.</p>
<p>One plant ran a pilot. It put sensors on installations and products and watched the data online. The pilot was called successful: it showed that you can see a breakdown coming before it happens, keep machines available for longer and catch quality problems earlier. The Supervisory Board has since approved a budget for sensors, artificial intelligence, data platforms and training.</p>
<p>The case stops there, and that is where the real question starts. A pilot in one plant proves that the technology works. It does not prove that it can be repeated in ten plants, safely, without stopping production.</p>
<h3>The people in the room</h3>
<table class=grid>
<tr><th>Role</th><th>Name in the case</th><th>What they want</th></tr>
<tr><td>Chief Executive</td><td>Bert Smit</td><td>Asks the CIO for a Point of View</td></tr>
<tr><td>Chief Financial Officer</td><td>Hubert Zwiers</td><td>Interested, but critical about investment, payback and risk</td></tr>
<tr><td>Chief Information Officer</td><td>Louw Fokker</td><td>That is us: writes and presents the Point of View</td></tr>
<tr><td>Supervisory Board</td><td>not named</td><td>Has approved the budget and expects grip</td></tr>
</table>
<h3>The question we had to answer</h3>
<blockquote>How do you organise the governance of IT and OT so that data analytics, AI and connected sensors become a normal part of production and maintenance, with enough grip on safety, continuity and scalability?</blockquote>
<p>Underneath sits one tension: how do you standardise digitally for the whole group without ignoring what is special, and fragile, about each plant?</p>""")

page("1 · The assignment and the case", """<h3>What we had to hand in</h3>
<p>The case listed ten requirements. In plain words they were:</p>
<ol class=req>
<li>An updated business case that builds on the pilot.</li>
<li>Governance between Operations, the business, Finance, IT and the factory technology teams.</li>
<li>Clear decision rights, mandates and escalation lines.</li>
<li>An explicit architecture choice: what runs in the plant, what runs centrally.</li>
<li>The roles of group IT, plant management, engineering, agile teams and security.</li>
<li>A plan for talent and skills.</li>
<li>The main cyber, privacy, factory and supplier risks, with measures linked to a recognised control framework (COBIT 2019).</li>
<li>Use of the course frameworks where they fit, including a motivated top three from Gartner's technology trends for 2026.</li>
<li>An analysis of the impact on processes and factory technology, with advice on change management.</li>
<li>At most five decisions for the board to take.</li>
</ol>
<p>The format was strict as well: a paper of six to eight pages, and a presentation of at most ten slides in fifteen minutes.</p>
<div class=box><h4>Two limits that shaped everything</h4>
<p><b>No pilot figures.</b> The case says the pilot was successful and gives no numbers. We decided early that we would never present an invented number as a pilot result. Every figure carries one of three labels: <i>case</i> (it is in the text we were given), <i>public source</i> (with a reference) or <i>assumption</i> (ours).</p>
<p><b>Five decisions, no more.</b> A board cannot decide on twenty things in fifteen minutes. Forcing ourselves down to five made us choose what the presentation was really about.</p></div>
<p>The rest of this book follows the order of the presentation itself: first the problem, then the answer, the money, the risks, the design, the people and the plan. After that it turns to how the work was made.</p>""")

page("2 · The problem in plain words", f"""<h2>2 · The problem in plain words</h2>
<p class=lead>A factory has two kinds of computers, and they were never meant to talk to each other.</p>
<p><b>IT</b>, information technology, is what an office runs on: e-mail, planning, finance. If it stops for an hour, people are annoyed. <b>OT</b>, operational technology, is what makes the machines move: the controllers on a production line, the safety systems, the screens the operators watch. If OT stops, the factory stops, and in the worst case someone gets hurt.</p>
<p>For decades the two worlds were kept apart. The pilot changed that. To predict a breakdown you must take data from the machines (OT) and bring it to software that can learn from it (IT). The moment you connect the two, a problem in the office network can reach the factory floor.</p>
{fig("s7a", "From our presentation: the five things in today's situation that block scaling, each with its fix. This is our own reading of the case, labelled as an assumption.")}
<p>We described the starting point as five limitations. Office and machines share one flat network, so there is no door to close. Suppliers reach their machines through their own remote connections that nobody oversees. Eighteen production lines still run on Windows XP and cannot be patched. Data moves between systems by hand. And the pilot itself lives in a stand-alone test environment that cannot simply be copied.</p>
<p>So the real obstacle is not the artificial intelligence. A model that predicts a bearing failure is the easy part. The hard part is the boundary between office and factory, and the question of who is allowed to change what on a line that must keep running.</p>""")

page("3 · Our answer and the four innovations", f"""<h2>3 · Our answer and the four innovations</h2>
<p class=lead>Standardise the foundation for the whole group. Let each plant apply it within its own safety limits. Scale only after proof.</p>
<p>That one sentence is the spine of everything we presented. It has three parts, and each answers a fear of somebody in the boardroom.</p>
<p><b>One foundation at group level</b> answers the fear of ten plants each inventing their own solution, ten times the cost and nothing that fits together. Data platform, security rules and AI tooling are built once.</p>
<p><b>Local control</b> answers the plant manager's fear that head office will break the line. Whatever steers the machines stays in the plant and keeps running if the connection to the group fails. The plant manager keeps a veto.</p>
<p><b>Scale only after proof</b> answers the finance chief's fear of a large cheque for a promise. The money is released in three parts, and each next part only after the previous step has shown its value.</p>
{fig("s1", "Slide 1, the thirty-second pitch: why now, what, why it matters and how. The market scenario is dramatised and labelled as fiction.")}
<p>We opened with urgency. In our scenario the heat-pump market is turning after a dip and competitors are adding capacity and cutting prices. A heat pump only becomes cheaper to buy if it becomes cheaper to build and to service. That is what the four innovations on the next page are for.</p>""")

page("3 · Our answer and the four innovations", f"""<h3>The four innovations</h3>
<table class=grid>
<tr><th>Innovation</th><th>What it does</th><th>Worth per year at full rollout</th></tr>
<tr><td><b>Predictive maintenance</b></td><td>Sensors warn before a machine fails, so repairs are planned instead of suffered.</td><td>{m(U['Predictive maintenance'])}</td></tr>
<tr><td><b>Live OEE per line</b></td><td>A screen per line that shows, in real time, how much of the planned time becomes good product, and why every stop happened.</td><td>{m(U['Live OEE per line'])}</td></tr>
<tr><td><b>AI quality inspection</b></td><td>Cameras and software catch faults on the line, so less scrap and fewer failures at the customer.</td><td>{m(U['AI quality inspection'])}</td></tr>
<tr><td><b>AI energy optimisation</b></td><td>Software advises how to run the plant with less energy per unit.</td><td>{m(U['AI energy optimisation'])}</td></tr>
</table>
<p class=note>All four values are our assumptions. Together they add up to {m(D['full_runrate'])} a year from 2030.</p>
{fig("s4", "Slide 4: the four use cases add up to the yearly benefit. On the right, the three Gartner 2026 trends we chose.")}
<div class=box><h4>What OEE means</h4>
<p>OEE stands for Overall Equipment Effectiveness. It answers one question: of all the time a line was supposed to produce, how much became good product? It multiplies three things: was the line running (availability), was it running at speed (performance), and was the product good (quality). According to a public industry benchmark, a typical factory scores around two thirds, and 85% counts as world class. We assume Buderus moves from 65% to 70%. Five points sounds small, but it means 7.7% more output from the same machines and the same people.</p></div>
<p>In every one of the four, the AI advises and a person acts. We drew a hard line: software never steers a machine by itself.</p>""")

page("4 · The money, and how the board stays in control", f"""<h2>4 · The money, and how the board stays in control</h2>
<p class=lead>We ask for {m(I)}. It comes back in {D['payback']} years, but only if Sales actually sells what the factories can now make.</p>
{fig("s3", f"Slide 3: cumulative cash flow. The line goes down to {m(D['peak_exposure'])} in 2028, crosses zero in 2029 and keeps rising.")}
<p>The investment is {m(I)} over three years, in three parts: {m(T[0])} in 2027, {m(T[1])} in 2028 and {m(T[2])} in 2029. From 2030 the programme brings {m(D['full_runrate'])} a year, against running costs of {m(D['run_year'][-1])} a year.</p>
<p>The benefit has two very different halves, and we were careful to show them apart.</p>
<p><b>{m(L['onderhoud'] + L['kwaliteit'] + L['energie'])} is saving:</b> lower maintenance cost ({m(L['onderhoud'])}), less scrap ({m(L['kwaliteit'])}) and less energy ({m(L['energie'])}). These are in the company's own hands.</p>
<p><b>{m(L['output'])} is margin on extra volume.</b> Lines that run better produce 7.7% more. We assume 60% of that extra output finds a buyer, at a margin of 47%. This part is three quarters of the case, and it depends on the market and on Sales, not on IT.</p>
<p>That is why the title of the slide carries a condition, and why the small bars on the right matter more than the big curve. If only 25% of the extra output is sold, the payback becomes {next(s for s in D['sensitivity'] if s['key'] == 'verkoopbaar_25')['payback']} years. If none is sold, more than eight. We put Sales in the steering group for this reason: the people who must sell the volume confirm it before each next release of money.</p>""")

page("4 · The money, and how the board stays in control", f"""<h3>Gates: no proof, no money</h3>
<p>A board that releases {m(I)} in one go has no way back. So we split it. Today the board releases only the first part, {m(T[0])}. The second and third parts wait behind two <b>gates</b>: fixed moments, in December 2027 and December 2028, where the programme must show results before more money is released.</p>
{fig("s5", "Slide 5: three tests feed each gate. The Steering Group advises, the Executive Board decides. Two people can always say no.")}
<p>At each gate three questions are asked, each by the people who have something to lose:</p>
<ul>
<li><b>Value.</b> Finance checks the improvement with the group's own definition; Sales confirms that the extra volume can be sold.</li>
<li><b>Risk.</b> The security chief and the factory engineers confirm that the programme caused no incident and that recovery has been tested.</li>
<li><b>Readiness.</b> The plant manager confirms that the plant and its people are ready for the next step.</li>
</ul>
<p>The board can then continue, adjust, scale up or stop. Two vetoes sit outside the gate: a plant manager can always stop a change in the own plant, and the security chief can block when the risk is too high.</p>
<div class=box><h4>And if it goes wrong?</h4>
<p>We calculated that too, and kept it ready as a backup slide. In a bad scenario (only 25% sold, a year's delay, costs 15% higher) the payback is {D['downside']['payback']} years. If the board stops at the first gate, the loss is limited to {m(D['stop_gate1']['exposure'])}, and two things remain: the first three plants keep running, and all ten plants keep their new security baseline.</p></div>""")

page("5 · Risks and the architecture that answers them", """<h2>5 · Risks and the architecture that answers them</h2>
<p class=lead>Ten risks on one page, and one that we followed through time.</p>
"""+fig("s6", "Slide 6: ten programme risks by likelihood and impact. Five sit in the top row. The assessment is the group's own.")+"""
<p>A risk matrix is a simple picture. The further right a dot sits, the more likely the risk; the higher, the more damage. Ours has ten dots. Five are in the top row, which means high impact if they happen.</p>
<p>The most dangerous one is number 1: a cyber attack that enters through the office network, or through a supplier's remote connection, and reaches the machines. Today that risk is high on both counts in every plant. On the slide we followed it for three groups of plants through three moments in time. In 2027 every plant gets a security baseline: monitoring, a guarded zone between office and factory, and one controlled entrance for suppliers. That takes all plants out of the worst corner within a year. By the end of 2029 the risk is low in likelihood and medium in impact everywhere.</p>
<p>The other nine are less dramatic and just as real: a production stop caused by a careless change, benefits that cannot be proven, old lines that cannot be connected safely, too few skilled people, unreliable data, dependence on one platform supplier, and the duties of the European cyber law NIS2, which makes the board itself accountable.</p>
<p>Each risk has a measure, and each measure is tied to an objective in COBIT 2019, a widely used framework for governing IT. That link was a requirement of the case; for the board it means every measure has an owner and can be audited.</p>
<p>The last view of this slide turns the risks into a to-do list for the next two chapters. That bridge was added late, after a group member asked what the risks actually meant for the design.</p>""")

page("5 · Risks and the architecture that answers them", """<h3>The architecture: only data crosses the bridge</h3>
"""+fig("s7", "Slide 7: the target for 2029. Read it from the bottom up: machines and their control stay local, one guarded zone per plant, one platform for the group.")+"""
<p>The case asked for an explicit choice between three options: everything in the plant (edge), everything in a central data centre (cloud), or a mix (hybrid). We chose the mix, and said why the other two fail. Cloud only fails on continuity: if the connection drops, a factory cannot wait. Every plant for itself fails on scale: ten solutions, ten times the cost.</p>
<p>The picture has three layers.</p>
<p><b>At the bottom, the machines.</b> The controllers, the safety systems and the software that schedules production stay inside the plant. They do not depend on anything outside it.</p>
<p><b>In the middle, a guarded zone.</b> Engineers call it an OT-DMZ. Think of the lock on a canal: nothing passes straight through. It is the only bridge between the factory and the rest of the company, and every plant gets one.</p>
<p><b>At the top, one platform for the group.</b> Data from all plants comes together here, and this is where the AI models are trained.</p>
<p>The rule that holds it together: <b>data goes up, almost nothing comes down.</b> What does travel from the office side to the factory side, such as a new version of a model, is signed, tested offline first and can always be rolled back.</p>
<p>The eighteen old Windows XP lines get their own sealed compartment in 2027 and are replaced in 2029. Until then they can be watched but not reached.</p>""")

page("6 · People, roadmap and the five decisions", """<h2>6 · People, roadmap and the five decisions</h2>
<p class=lead>Technology was the smaller half. The larger half was who does what.</p>
"""+fig("s8", "Slide 8, last view: the organisation. Central teams on top, each plant below. The security chief stands apart, in red, and can block.")+"""
<p>The case named a skills gap, so we answered three questions.</p>
<p><b>What do we build, buy or borrow?</b> We build ourselves whatever touches the machines: connecting IT and OT, securing the factory, handling the data. We buy what is standard: the platform, the hardware, the sensors. We borrow scarce AI specialists, on the condition that they transfer their knowledge.</p>
<p><b>Who sits where?</b> Centrally, the CIO leads one delivery organisation, a data and AI team, platform teams and an architecture and security board. The security chief is deliberately independent. In each plant, the plant manager keeps the final go or no-go, supported by a digital champion who carries the change on the floor and an engineer dedicated to factory technology. Those two work daily with the central teams; the dotted lines on the chart show that.</p>
<p><b>How do people learn?</b> In 2027 the factory engineers are assessed and trained on the security baseline. In 2028 training follows each batch of plants. In 2029 it becomes part of normal personnel policy, with a career path from technician to someone who understands both worlds.</p>
<p>The idea behind the champion is simple. A new screen on a production line changes nothing if the operators do not trust it. Someone they know has to stand next to it.</p>""")

page("6 · People, roadmap and the five decisions", f"""<h3>The roadmap: three years, three steps</h3>
{fig("s9", "Slide 9: the roadmap. Security baseline first, in all ten plants. Then three batches of plants, the second and third each behind a gate.")}
<p><b>2027</b> is the year of the foundation. All ten plants get the security baseline. At the same time the first batch (the pilot plant and two more, thirty lines) goes live in the third quarter. <b>Gate 1</b> in December 2027 releases {m(T[1])} for the next seven plants in 2028. <b>Gate 2</b> in December 2028 releases {m(T[2])} for the eighteen old lines in 2029. By the end of 2029, 120 lines in ten plants are connected.</p>
<p>Management in the case had chosen an agile method called SAFe to run the change, so we showed the same governance in those terms: the board funds, one delivery organisation builds, and all teams plan together every quarter.</p>
<h3>The five decisions</h3>
<table class=grid>
<tr><th></th><th>Decision</th><th>In plain words</th></tr>
<tr><td>1</td><td><b>Architecture</b></td><td>One data and AI platform for the group, a guarded zone per plant, machine control stays local.</td></tr>
<tr><td>2</td><td><b>Governance</b></td><td>A steering group with Operations, Sales, Finance, IT, factory technology and Security; plant managers keep a veto.</td></tr>
<tr><td>3</td><td><b>Funding</b></td><td>{m(I)} in three tranches; today only {m(T[0])}; the rest after the gates.</td></tr>
<tr><td>4</td><td><b>Risk limits</b></td><td>The board sets how much risk is acceptable, accepts its duties under NIS2, and rules that AI advises while people decide.</td></tr>
<tr><td>5</td><td><b>People</b></td><td>Capacity and training: a central team, plus a digital champion in every plant.</td></tr>
</table>
<p>The presentation ends on these five, in full, and they stay on screen during the questions.</p>""")

page("7 · How we built it", """<h2>7 · How we built it</h2>
<p class=lead>Seven versions of the business case, four rounds of review and one shared workspace where nothing was ever thrown away.</p>
<p>We all have day jobs, at different employers. We could not sit in one room for six weeks. So at the start we set up a shared digital workspace, a repository, that held everything: the case text, each person's drafts, the readings, and every version of every deliverable. Three habits made it work.</p>
<p><b>Nothing is overwritten.</b> Every new version is saved next to the old one with the next number. Anyone could try something bold, because any state could be brought back. We told each other: you cannot break it.</p>
<p><b>Every figure has a label.</b> Case, public source or assumption. A number without a label did not go in.</p>
<p><b>One model, one truth.</b> All figures in the paper, the slides, the film and the cheat sheets come from a single calculation model. A script compares every number on every slide with that model. In the final version it checks 154 figures.</p>
<h3>How the business case grew up</h3>
<table class=grid>
<tr><th>When</th><th>Version</th><th>What changed</th></tr>
<tr><td>October</td><td>1</td><td>The group's first concept: ten plants, 120 lines, and revenue scenarios of €300–500m. Ambitious, and not yet defensible.</td></tr>
<tr><td>5 Nov</td><td>2</td><td>Benefits rebuilt from avoided downtime, maintenance and quality, with public sources.</td></tr>
<tr><td>12 Nov</td><td>3–5</td><td>Calibrated against published figures of comparable heating companies; a first board version with an investment of €37m.</td></tr>
<tr><td>3 Dec</td><td>6</td><td>Aligned with the roadmap: three batches, two gates, benefits only after a line is live, and €11m of costs the earlier version had missed. Investment €48m.</td></tr>
<tr><td>4 Dec</td><td>7</td><td>A full year of security baseline in all ten plants first. Investment €55.3m, payback 2.9 years.</td></tr>
</table>
<p>The investment went <i>up</i> with almost every version. That is what happens when people keep asking "and who pays for that?" A case that grows more expensive and more honest at the same time is, we think, a better case.</p>""")

page("7 · How we built it", """<h3>Working with AI agents</h3>
<p>An AI agent is an AI assistant that does more than answer a question. It can read a folder of documents, run a calculation, build a slide, check its own result and report back. The workspace was set up so that assistants from different makers could work in it, and so that each could pick up where another had stopped.</p>
<p>That only works with rules. The first file in our workspace is not about Buderus at all. It is a set of instructions for any AI agent that enters, and it reads like house rules for a new colleague:</p>
<ul>
<li><b>Start from the case.</b> Everything must trace back to one of the ten requirements.</li>
<li><b>Keep the central message.</b> Do not drift from "one foundation, local control, scale after proof" unless the group decides so.</li>
<li><b>Separate facts from assumptions.</b> Never present an invented number as a pilot result.</li>
<li><b>Fiction stays fiction.</b> Do not suggest the case describes a real company, and do not name real people.</li>
<li><b>Respect the limits.</b> Ten slides, five decisions, eight pages.</li>
<li><b>Write plainly.</b> Short sentences, concrete numbers, no hype.</li>
</ul>
<p>We also gave the agents a checklist they could run by themselves before any draft was shared: are all ten requirements covered, are the limits respected, is every figure labelled, does the draft agree with the latest business case?</p>
<div class=box><h4>What the humans did</h4>
<p>The agents were fast and tireless, and they were wrong often enough to keep us awake. The division of labour settled into this: people decided what the story was, which assumptions we were willing to defend and what a board would accept. Agents drafted, calculated, built the slides and checked consistency across thousands of details. And then, the part we had not planned at the start, agents reviewed the work of other agents and of ourselves, in roles we gave them. That is the next chapter.</p></div>
<p>One group member's request could become a new version within an hour, visible to everyone. In the last week alone the cinematic presentation went through more than a dozen such requests: add the risk names, explain that term, show the organisation chart, make it one click per slide.</p>""")

page("8 · The AI agent reviews", """<h2>8 · The AI agent reviews</h2>
<p class=lead>We asked three artificial experts to read our work the way a jury would: cold, critical and without our excuses.</p>
<p>The weakness of any team is that it reads its own work with its own knowledge. We know what we meant, so we do not see what is missing. A jury does not have that problem. So before the jury saw anything, we built one.</p>
<h3>The set-up</h3>
<p>Three reviewer agents each got a persona:</p>
<table class=grid>
<tr><th>Reviewer</th><th>Persona</th><th>Looks for</th></tr>
<tr><td>A</td><td>A professor of IT strategy</td><td>Is the argument sound? Does the money logic survive a critical finance chief?</td></tr>
<tr><td>B</td><td>An enterprise architect for IT and factory technology</td><td>Can this actually be built in this order?</td></tr>
<tr><td>C</td><td>A head of factory cyber security</td><td>Where is the plant exposed, and when?</td></tr>
</table>
<p>The important design choice was what they did <i>not</i> get. Each reviewer received only the case text, our paper and our slides. No access to our workspace, our notes or our calculation model. They could not be kind to us because they knew how hard we had worked.</p>
<p>The review ran in three steps. First each reviewer worked alone. Then each read the other two reviews and responded, which is where the best findings appeared, because the architect and the security chief started correcting each other. Finally they took positions on the points where they disagreed and signed a joint statement.</p>
<p>We made one more rule for ourselves: the findings were written down in full and not softened, and the work was not quietly changed to match. Each review is kept, per round, next to the version it judged.</p>
<h3>Round one: 6.0 to 6.5 out of 10</h3>
<p>The verdict was "ready for the board after fixes". The reviewers liked the position and the architecture choice and found the arithmetic correct. Then they took it apart. The preparation for the second batch of plants was missing from the plan. The gates had no numbers, so nobody could fail one. Sales, who must sell three quarters of the benefit, was not in the governance. And security came too late: we were connecting factories before we had protected them.</p>""")

page("8 · The AI agent reviews", """<h3>What we changed, and round two: 7.0 to 7.5</h3>
<p>The biggest change in the whole project came out of that first round. We made 2027 a funded security year for all ten plants, before any large rollout. That one decision is why the investment rose to €55.3m, and it is now the opening line of our roadmap. We also gave the gates numbers, put Sales in the steering group and showed the labels in the text itself.</p>
<p>The same three reviewers then read the new version, together with their own earlier review, so they could see whether we had really fixed things or only reworded them.</p>
<table class=grid>
<tr><th>Reviewer</th><th>Round 1</th><th>Round 2</th></tr>
<tr><td>A · IT strategy professor</td><td>6.5</td><td>7.5</td></tr>
<tr><td>B · IT/OT architect</td><td>6.0</td><td>7.0</td></tr>
<tr><td>C · factory cyber security lead</td><td>6.5</td><td>7.5</td></tr>
</table>
<p>Better, and still not gentle. Their second list was sharper than the first:</p>
<ul>
<li><b>The payback rests on optimistic assumptions.</b> The professor pointed out that our headline of 2.9 years used assumptions the group had raised without new evidence, and that a prudent version gave 3.9 years. A critical finance chief, the reviewer wrote, would take the 2.9 years apart in two questions.</li>
<li><b>Risk ratings claimed more than the plan delivered.</b> We had called the old Windows XP lines "migrated" when the plan only shielded them.</li>
<li><b>The cyber law is not a future project.</b> The security reviewer insisted that the NIS2 duties apply now and belong in the board decision.</li>
<li><b>Things were used before they existed.</b> The supplier entrance was due in February, but the zone it depends on only arrived later in the year for seven plants.</li>
</ul>
<div class=box><h4>What we did with the hardest one</h4>
<p>We kept 2.9 years, and stopped presenting it as a fact. In the final presentation the number never appears without its condition, "at 60% sold". The slide title itself says "but only if Sales actually sells the extra volume", the sensitivity sits next to the curve, and the bad scenario is one click away. The reviewers did not make our case more cautious. They made us say out loud what it depends on.</p></div>
<p>The other three points went straight into the plan: the XP lines are isolated in 2027 and replaced in 2029, NIS2 is part of decision 4, and the supplier connections close one by one after a test.</p>""")

page("8 · The AI agent reviews", """<h3>Rounds three and four: can a stranger follow it?</h3>
<p>By 10 December the content held. The next reviews were about being understood.</p>
<p><b>A title review.</b> An agent tested every slide title against one standard: is it a complete sentence that states a conclusion, with a number, that the slide then proves? Someone who reads only the ten titles should get the whole argument. A label such as "Business case" does not pass that test. Ours reads: "€55.3m pays back in 2.9 years, but only if Sales actually sells the extra volume".</p>
<p><b>A cold-reader test.</b> A fresh agent with no knowledge of the case had to explain back what the pilot was, why the company must act, what we recommend and what the board is asked to do. Where it stumbled, we rewrote. This round gave us the opening that explains the situation before the answer, and a glossary of 28 terms.</p>
<h3>The cinematic version: two new critics</h3>
<p>For presentation day we rebuilt the slides as an animated presentation with a one-minute opening film. That got its own review. Two fresh agents saw only the case text, thirty frames from the film and nineteen screenshots.</p>
<table class=grid>
<tr><th>Reviewer</th><th>Typical findings</th><th>What we did</th></tr>
<tr><td><b>A creative director</b></td><td>The closing card is a wall of text. Cards look cut off. The small labels are unreadable. The colours on the risk slide mark the column, not the risk.</td><td>Re-laid the card, fixed sizes, enlarged the labels, coloured by risk level.</td></tr>
<tr><td><b>A chief financial officer</b></td><td>The case rests on a hidden 60% assumption. The loss when stopping at gate 1 does not add up on screen. Running costs are never stated. "The pilot proved" overstates the case.</td><td>Put "at 60% sold" next to every payback, showed the build-up of the €23.2m, stated the running costs, changed the wording to "the pilot showed".</td></tr>
</table>
<p>Both reviewers, independently, caught the same small thing: during a count-up animation the film briefly showed "payback in 1.8 years" on its way to 2.9. For half a second our own film told a lie. The number is now static.</p>
<div class=box><h4>What we learned about AI reviewers</h4>
<p>Give them a role and a reader to represent. Give them only what the real audience will get. Let them argue with each other. Keep their reports unedited. And have people decide what to do with the findings, because a reviewer that is always obeyed is just a second author.</p></div>""")

page("9 · Presentation day", """<h2>9 · Presentation day</h2>
<p class=lead>Fifteen minutes, ten slides, and a plan for everything that could go wrong with the technology.</p>
"""+fig("end", "The closing card: the five decisions in full. It stays on screen during the questions.")+"""
<p>The presentation opens with a one-minute film without a voice: a signal line, the turning market, the question, the answer and the ask. Then ten slides, about seventy seconds each, and the closing card with the five decisions.</p>
<p>The presentation is a single file that runs in a web browser without an internet connection. In the last days, requests from the group shaped how it is operated. Clicking through every small animation turned out to disturb the speaker, so there are now three ways to run it: every step on a click (42 clicks), one click per picture (17), or one click per slide, with the rest appearing by itself.</p>
<p>Because a live demonstration can fail, there is a fallback for each failure: the film as a video file, the slides as a document, and a PowerPoint in two sizes. Seven backup slides wait behind the closing card for the questions we expected: the gate criteria, the sensitivities, the bad scenario, the risk limits.</p>
<p>For the speaker there is a two-page cheat sheet and a version for the phone that follows the slides one by one. Each card gives one line to say and a few more for an audience that starts from zero, with terms such as OT and OEE explained where they first appear. That last addition came on the day itself, with the remark that the audience is a blank sheet.</p>
<p>And when it was done, a 36-second after-movie for the group chat, with one line we are quietly proud of: <i>0 invented pilot figures</i>.</p>""")

page("10 · Why it matters", f"""<h2>10 · Why it matters</h2>
<p class=lead>Buderus does not exist. The problem does.</p>
<p>Almost every manufacturer now stands where the company in our case stands: a promising pilot with data and AI in one plant, factories full of equipment that was never designed to be connected, and a board that must decide how much to spend and how fast to go. The temptation is to treat it as a technology purchase. Our argument is that it is a governance question first. Who may change what on a running line, who can say stop, and what must be proven before the next euro is spent.</p>
<p>The answer we gave is deliberately unspectacular: build the foundation once, protect the factories before you connect them, leave control where the consequences are felt, and let each step earn the next. It is slower than a big bang. It is also the version in which a mistake costs one gate instead of the company.</p>
<p>The way we worked carries the same lesson. The AI agents made us faster, but the value came from the discipline around them: label every assumption, keep every version, let critics read the work cold, and keep the decisions with people.</p>
<h3>A short glossary</h3>
<table class="grid gl">
<tr><td><b>IT / OT</b></td><td>Office computing / the technology that runs the machines.</td></tr>
<tr><td><b>Pilot</b></td><td>A small first trial, here in one plant.</td></tr>
<tr><td><b>OEE</b></td><td>Overall Equipment Effectiveness: the share of planned time that becomes good product.</td></tr>
<tr><td><b>Predictive maintenance</b></td><td>Repairing a machine just before it fails, based on sensor data.</td></tr>
<tr><td><b>OT-DMZ</b></td><td>A guarded zone between the office network and the factory network.</td></tr>
<tr><td><b>Tranche / gate</b></td><td>A part of the budget / the checkpoint where the next part is released.</td></tr>
<tr><td><b>Payback / NPV</b></td><td>The time until the investment has been earned back / its value in today's money ({m(D['npv5'])} over five years).</td></tr>
<tr><td><b>CIO, CFO, CISO</b></td><td>The chiefs of information technology, finance and information security.</td></tr>
<tr><td><b>COBIT 2019</b></td><td>A widely used framework for governing and controlling IT.</td></tr>
<tr><td><b>NIS2</b></td><td>European cyber security law that makes boards accountable.</td></tr>
<tr><td><b>SAFe</b></td><td>A method for running large change programmes in short, planned cycles.</td></tr>
<tr><td><b>AI agent</b></td><td>An AI assistant that can carry out tasks: read, calculate, build, check and report.</td></tr>
</table>
<p class=colophon>Group 3 · Advanced IT Program no. 15 · Nyenrode Business University · 16 December 2026. Buderus and all persons in the case are fictional. All figures are the group's assumptions from business-case model version 7.</p>""")

assert len(P) == 20, len(P)
body = ""
for i, (ch, h) in enumerate(P, 1):
    foot = "" if i == 1 else f"<footer><span>{ch}</span><span>{i}</span></footer>"
    body += f"<section class='page{' first' if i == 1 else ''}'><div class=in>{h}</div>{foot}</section>\n"
css = "\n".join([font("Sans", 400, W / "IBMPlexSans-Regular.woff2"), font("Sans", 600, W / "IBMPlexSans-SemiBold.woff2"), font("Sans", 300, W / "IBMPlexSans-Light.woff2"),
                 font("Sans", 400, W / "IBMPlexSans-Italic.woff2", "italic"), font("Mono", 400, M / "IBMPlexMono-Regular.woff2")]) + """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; background: #888; font-family: Sans, sans-serif; color: #1b1b1b; font-size: 10.4pt; line-height: 1.52; }
.page { width: 210mm; height: 297mm; background: #fbfaf7; position: relative; overflow: hidden; page-break-after: always; margin: 0 auto; }
.in { position: absolute; left: 22mm; right: 22mm; top: 20mm; bottom: 20mm; overflow: hidden; }
footer { position: absolute; left: 22mm; right: 22mm; bottom: 10mm; display: flex; justify-content: space-between; font-family: Mono; font-size: 7.5pt; color: #8d8d8d; letter-spacing: .04em; text-transform: uppercase; }
h2 { font-weight: 300; font-size: 25pt; line-height: 1.15; margin: 0 0 4mm; letter-spacing: -.01em; }
h3 { font-weight: 600; font-size: 13pt; margin: 6mm 0 2mm; }
.in > h3:first-child { margin-top: 0; }
h4 { font-size: 10.4pt; margin: 0 0 1.5mm; }
p { margin: 0 0 2.6mm; }
.lead { font-size: 13pt; line-height: 1.4; font-weight: 300; color: #0f62fe; margin-bottom: 5mm; }
ul, ol { margin: 0 0 2.6mm; padding-left: 5.5mm; } li { margin-bottom: 1.2mm; }
figure { margin: 4mm 0 4mm; } figure img { display: block; width: 100%; border-radius: 1.5mm; }
figcaption { font-size: 8.3pt; color: #6f6f6f; margin-top: 1.5mm; line-height: 1.35; }
blockquote { margin: 3mm 0; padding: 3mm 5mm; border-left: 1mm solid #0f62fe; font-size: 12pt; line-height: 1.4; font-weight: 300; }
.box { background: #edf2fb; border-radius: 2mm; padding: 4mm 5mm 2mm; margin: 4mm 0; }
table { border-collapse: collapse; width: 100%; margin: 2mm 0 3.5mm; font-size: 9.4pt; line-height: 1.38; }
.grid th { text-align: left; font-weight: 600; font-size: 8pt; text-transform: uppercase; letter-spacing: .05em; color: #6f6f6f; border-bottom: .3mm solid #1b1b1b; padding: 1mm 2mm 1mm 0; }
.grid td { border-bottom: .2mm solid #d6d3cc; padding: 1.5mm 2mm 1.5mm 0; vertical-align: top; }
.gl td:first-child { width: 42mm; } .gl { font-size: 8.9pt; } .gl td { padding: 1mm 2mm 1mm 0; }
.note { font-size: 8.6pt; color: #6f6f6f; }
.toc { margin-top: 7mm; } .toc td { padding: 1.4mm 0; border-bottom: .2mm solid #d6d3cc; } .toc td:first-child { width: 9mm; color: #0f62fe; font-weight: 600; } .toc td:last-child { text-align: right; width: 10mm; color: #6f6f6f; }
.req li { margin-bottom: .8mm; }
.colophon { font-size: 8pt; color: #8d8d8d; margin-top: 4mm; }
.first { background: #0b0b0b; color: #f4f4f4; } .first .in { left: 24mm; right: 24mm; top: 30mm; }
.cover .kick { font-family: Mono; font-size: 8.5pt; letter-spacing: .08em; text-transform: uppercase; color: #78a9ff; }
.cover h1 { font-weight: 300; font-size: 44pt; line-height: 1.06; letter-spacing: -.02em; margin: 14mm 0 8mm; }
.cover .sub { font-size: 15pt; line-height: 1.4; font-weight: 300; color: #c6c6c6; max-width: 135mm; }
.coverfig { margin-top: 16mm; } .coverfig img { border: .2mm solid #393939; }
.cover .ded { font-size: 15pt; font-style: italic; margin-top: 14mm; }
.cover .foot { position: absolute; bottom: 0; font-family: Mono; font-size: 7.5pt; color: #8d8d8d; letter-spacing: .03em; }
"""
out = APP / "ebook/buderus-ebook.html"
out.write_text(f"<!doctype html><html lang=en><head><meta charset=utf-8><title>One digital foundation, local control · the Buderus case</title><style>{css}</style></head><body>{body}</body></html>")
print("written", out, len(P), "pages")
