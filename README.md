<!-- Every image here is drawn by assets/src/build.py -->

<p align="center">
  <a href="https://menna3lwan.github.io/portfolio/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" width="520" alt="Menna Elwan, software engineer. Limited edition. Unlimited updates."></picture></a><a href="#user-content-offline-mode"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/offline-dark.svg"><img src="assets/offline-light.svg" width="296" alt="An invoice app loses its connection, keeps taking invoices in a queue, then syncs them when the network returns."></picture></a>
</p>

<p align="center">
  <a href="https://menna3lwan.github.io/portfolio/"><img src="assets/tab-portfolio.svg" alt="My portfolio"></a>
  <a href="https://menna3lwan.github.io/portfolio/Menna-Elwan-CV.pdf"><img src="assets/tab-cv.svg" alt="Read my CV"></a>
  <a href="https://www.linkedin.com/in/menna-elwan/"><img src="assets/tab-linkedin.svg" alt="LinkedIn"></a>
  <a href="mailto:menna3lwan@gmail.com"><img src="assets/tab-email.svg" alt="Email me"></a>
</p>

I'm **Menna Elwan**, a software engineer with four years of Flutter and Dart: two in training and internships, two in professional work. At **XPER** I built the [Offline Mode](#user-content-offline-mode) of an ERP and published two linked apps that share 1,500+ customers: [Xper Stock](https://play.google.com/store/apps/details?id=com.dataheros.jard) on Google Play and [Xper Data](https://apps.apple.com/app/id6754386308) on the App Store.

**Right now** I lead mobile development at **UXPERIA** on contract, build Flutter features for a medical product as an intern at **B&nbsp;Developer**, and keep working on the ERP at **XPER**.

## Selected work <picture><source media="(prefers-color-scheme: dark)" srcset="assets/note-work-dark.svg"><img src="assets/note-work-light.svg" alt="Tap a photo to read its story"></picture>

<p align="center">
  <a href="#user-content-xper"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/work-xper.webp"><img src="assets/work-xper-moving.webp" width="32%" alt="XPER ERP: an invoice taken offline, and its queue syncing on reconnection"></picture></a>
  <a href="#user-content-hen-lehen"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/work-hen.webp"><img src="assets/work-hen-moving.webp" width="32%" alt="Hen Lehen: a doctor accepts a booking, beside the patient's next appointment"></picture></a>
  <a href="#user-content-flower"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/work-flower.webp"><img src="assets/work-flower-moving.webp" width="32%" alt="Flower App: a bouquet, the cart, a placed order and its live map"></picture></a>
  <a href="#user-content-tracking"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/work-tracking.webp"><img src="assets/work-tracking-moving.webp" width="32%" alt="Tracking App: incoming orders, the driver's route and a completed delivery"></picture></a>
  <a href="#user-content-mentorx"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/work-mentorx.webp"><img src="assets/work-mentorx-moving.webp" width="32%" alt="MentorX: a student's courses and attendance code"></picture></a>
  <a href="#user-content-exams"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/work-exams.webp"><img src="assets/work-exams-moving.webp" width="32%" alt="Online Exams: a timed question and the review of its answers"></picture></a>
</p>

<details name="work" open>
<summary><b>XPER ERP</b> · professional, private code</summary>

<a id="xper"></a>XPER ERP covers Gold ERP for gold and jewelry trading, an [Offline Mode](#user-content-offline-mode) that syncs on reconnection, and CRM. I built the editable data grids and integrated Paymob payments end to end, tracking the state of each transaction so the app knows where an interrupted one stopped.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-payment-dark.svg"><img src="assets/case-payment-light.svg" width="560" alt="A payment is cut off after pending. The app reads that state, resumes from it and reaches paid."></picture>
</details>

<details name="work">
<summary><b>Hen Lehen</b> · freelance</summary>

<a id="hen-lehen"></a>Hen Lehen is telemedicine for women: a patient app for booking and consultations, a doctor app for appointments and schedules. I built both, delivered them to the client, and the platform was later sold as a product on Kafeel. [See it in my portfolio](https://menna3lwan.github.io/portfolio/)

A doctor stays on the pending screen until the license is approved. That rule lives in the router, so no route leads around it.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-license-dark.svg"><img src="assets/case-license-light.svg" width="560" alt="The router sends a doctor to the pending screen twice. Once her license is approved, the same route lets her in."></picture>
</details>

<details name="work">
<summary><b>Flower App</b> · training at Elevate · <i>start here if you want to read code</i></summary>

<a id="flower"></a>Flower App is the customer's side of a flower delivery service: OTP sign-in, catalogue, cart, Stripe payments and order tracking on a .NET microservices backend. It began as a team project and I now maintain it on my own. [Read the code](https://github.com/menna3lwan/Flower-App)

When the login token expires, one refresh runs while the other requests wait, then they all replay with the new token: [`TokenRefreshCoordinator`](https://github.com/menna3lwan/Flower-App/blob/main/lib/core/network/token_refresh_coordinator.dart) and its [tests](https://github.com/menna3lwan/Flower-App/blob/main/test/core/network/token_refresh_coordinator_test.dart).

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-token-dark.svg"><img src="assets/case-token-light.svg" width="560" alt="Three requests are refused, one refreshes the token while the others wait, then all three are sent again and succeed."></picture>
</details>

<details name="work">
<summary><b>Tracking App</b> · training at Elevate</summary>

<a id="tracking"></a>Tracking App is the driver's side of the same flower delivery service: live location, distance and order status. It is also a team project that I now maintain on my own. [Read the code](https://github.com/menna3lwan/Tracking_app)
</details>

<details name="work">
<summary><b>MentorX</b> · team project</summary>

<a id="mentorx"></a>MentorX is a pair of learning apps, for students and for parents, in one Melos workspace. My part was the shared localization layer, the notification-service boundary, and the parent app's authentication and financial repositories. [Read the code](https://github.com/menna3lwan/mentor-x-app)
</details>

<details name="work">
<summary><b>Online Exams</b> · training at Elevate, solo</summary>

<a id="exams"></a>In Online Exams you choose a subject, sit a timed exam and review the answers. Elevate supplied the API and the designs. The app is my work. [Read the code](https://github.com/menna3lwan/exam_app)
</details>

## Collab <picture><source media="(prefers-color-scheme: dark)" srcset="assets/note-collab-dark.svg"><img src="assets/note-collab-light.svg" alt="Two names on this one"></picture>

[JOBY](https://joby-web.joby-webmenna-jobyworkersdev.workers.dev/) is a place for jobs I checked myself, made with [Ismail Magdy](https://www.linkedin.com/in/ismailmagdy021/). Most jobs now go through someone you know, and that is unfair to a lot of people. I have those connections, so I put the jobs I can reach on one website that anyone can search. No account needed.

<p align="center">
  <a href="https://joby-web.joby-webmenna-jobyworkersdev.workers.dev/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/work-joby.webp"><img src="assets/work-joby-moving.webp" width="408" alt="The JOBY website in a browser and on a phone, in English and in Arabic: a search field and job categories"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="assets/collab-team-dark.svg"><img src="assets/collab-team-light.svg" width="408" alt="Who did what. Menna: the website, the dashboard, the API with its database, and the daily automation. Ismail: JOBY, the mobile app. The idea for this collab started there."></picture>
</p>

<p align="center">
  <a href="https://joby-web.joby-webmenna-jobyworkersdev.workers.dev/"><img src="assets/tab-joby.svg" alt="Open JOBY"></a>
  <a href="https://github.com/Ismail-Magdy/joby/tree/feat/deployment"><img src="assets/tab-joby-code.svg" alt="Read the code"></a>
  <a href="https://www.linkedin.com/posts/menna-elwan_flutter-nextjs-cloudflare-share-7539824357527814144-zQpj/"><img src="assets/tab-joby-story.svg" alt="The story on LinkedIn"></a>
</p>

<details name="collab" open>
<summary><b>Nothing goes live on its own</b> · <i>your turn: is this job real?</i></summary>

Every morning at 9 I get new jobs, and the last word is mine. Take my seat.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/desk-1-dark.svg"><img src="assets/desk-1-light.svg" width="560" alt="My desk at 9 in the morning. The first job on the pile: Flutter Developer, Cairo, on site. The company confirmed it."></picture>

<details name="job-1">
<summary><picture><img src="assets/do-throw.svg" align="middle" alt="Throw away"></picture></summary>

Wait, that one is real.
</details>

<details name="job-1">
<summary><picture><img src="assets/do-publish.svg" align="middle" alt="Publish"></picture></summary>

It's live! Next one:

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/desk-2-dark.svg"><img src="assets/desk-2-light.svg" loading="lazy" width="560" alt="The Flutter job gets a stamp that says REAL and flies to JOBY. Next on the pile: Work from home!!! Huge salary, no skills, pay a small fee first."></picture>

<details name="job-2">
<summary><picture><img src="assets/do-publish.svg" align="middle" alt="Publish"></picture></summary>

No way. Real jobs don't ask you to pay.
</details>

<details name="job-2">
<summary><picture><img src="assets/do-throw.svg" align="middle" alt="Throw away"></picture></summary>

Right. Real jobs don't ask you to pay. Next one:

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/desk-3-dark.svg"><img src="assets/desk-3-light.svg" width="560" alt="That one is crumpled up and thrown in the bin. Next on the pile: Data Analyst, remote, closed yesterday."></picture>

<details name="job-3">
<summary><picture><img src="assets/do-publish.svg" align="middle" alt="Publish"></picture></summary>

Too late, it closed yesterday.
</details>

<details name="job-3">
<summary><picture><img src="assets/do-throw.svg" align="middle" alt="Throw away"></picture></summary>

Good eye. It closed yesterday. Last one:

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/desk-4-dark.svg"><img src="assets/desk-4-light.svg" width="560" alt="It goes in the bin too. Next on the pile: UI Designer, Alexandria, hybrid. The Apply link works."></picture>

<details name="job-4">
<summary><picture><img src="assets/do-throw.svg" align="middle" alt="Throw away"></picture></summary>

Wait, that one is real.
</details>

<details name="job-4">
<summary><picture><img src="assets/do-publish.svg" align="middle" alt="Publish"></picture></summary>

It's live, and that was the last one.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/desk-5-dark.svg"><img src="assets/desk-5-light.svg" width="560" alt="The design job gets the stamp and goes live. The pile is empty and the coffee is hot. All real. See you tomorrow at 9."></picture>
</details>
</details>
</details>
</details>
</details>

<details name="collab">
<summary><b>Four parts working together</b> · for the curious ones</summary>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/collab-parts-dark.svg"><img src="assets/collab-parts-light.svg" width="560" alt="The automation sends a job to the API and the database, only as a draft. It waits there until I say yes on the dashboard. Then it is live on the website."></picture>

<table>
<tr><th align="left">Website</th><td><b>Next.js</b>, so search engines can read it and a shared link shows the job itself. In Arabic and English.</td></tr>
<tr><th align="left">Dashboard</th><td><b>Flutter Web.</b> How many people saw each job and how many pressed Apply. Feedback lands here, and every change is logged.</td></tr>
<tr><th align="left">API and database</th><td><b>Cloudflare Workers and D1.</b> The only door to the data. The rules live here, so nothing gets around them.</td></tr>
<tr><th align="left">Automation</th><td><b>Gemini and Claude.</b> Collects jobs every day, skips the ones already there, and leaves the rest to me as drafts.</td></tr>
</table>
</details>

## What happens when… <picture><source media="(prefers-color-scheme: dark)" srcset="assets/note-cases-dark.svg"><img src="assets/note-cases-light.svg" alt="Tap a question"></picture>

Twelve things every product runs into sooner or later. Tap one for the tempting fix, the one I'd pick, and what it costs.

<p align="center">
  <a href="#user-content-offline-mode"><img src="assets/ask-network.svg" alt="the network drops?"></a>
  <a href="#user-content-payments"><img src="assets/ask-reply.svg" alt="the reply never arrives?"></a>
  <a href="#user-content-same-record"><img src="assets/ask-edit.svg" alt="two people edit one record?"></a>
  <a href="#user-content-late-answer"><img src="assets/ask-late.svg" alt="an old answer arrives last?"></a>
  <a href="#user-content-outage"><img src="assets/ask-outage.svg" alt="a service goes down?"></a>
  <a href="#user-content-bad-release"><img src="assets/ask-friday.svg" alt="a release breaks on a Friday?"></a>
  <a href="#user-content-migration"><img src="assets/ask-column.svg" alt="the database has to change?"></a>
  <a href="#user-content-million-rows"><img src="assets/ask-rows.svg" alt="the list hits a million rows?"></a>
  <a href="#user-content-slow-app"><img src="assets/ask-slow.svg" alt="the app gets slow?"></a>
  <a href="#user-content-hidden-bug"><img src="assets/ask-hunt.svg" alt="nobody can repeat the bug?"></a>
  <a href="#user-content-leaked-key"><img src="assets/ask-secret.svg" alt="a secret leaks?"></a>
  <a href="#user-content-deadline"><img src="assets/ask-scope.svg" alt="the deadline won't move?"></a>
</p>

<details name="cases" open>
<summary><b>Offline first</b> · the network drops</summary>

<a id="offline-mode"></a><picture><img src="assets/is-tempting.svg" align="absmiddle" alt="Tempting:"></picture> Show an error. It's honest, and the shop stops selling.

<picture><img src="assets/is-pick.svg" align="absmiddle" alt="My pick:"></picture> The invoice is saved on the device and joins a queue. When the connection returns, the queue replays with retries, and every operation carries a UUID so it is never applied twice. This is the Offline Mode I built at XPER.

<picture><img src="assets/is-price.svg" align="absmiddle" alt="The price:"></picture> Two phones that are offline can sell the same last item, so the business has to say who wins before the code can.

Try to break this one:

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/plug-1-dark.svg"><img src="assets/plug-1-light.svg" width="560" alt="Plugged in: invoices, returns and payments go straight to the server."></picture>

<details>
<summary><picture><img src="assets/do-pull.svg" align="middle" alt="Pull the plug"></picture></summary>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/plug-2-dark.svg"><img src="assets/plug-2-light.svg" width="560" alt="The app says it is offline, and the invoice that was on its way comes back to wait."></picture>

<details>
<summary><picture><img src="assets/do-sell.svg" align="middle" alt="Sell something anyway"></picture></summary>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/plug-3-dark.svg"><img src="assets/plug-3-light.svg" width="560" alt="A return and a payment join the invoice in a queue saved on the device."></picture>

<details>
<summary><picture><img src="assets/do-connect.svg" align="middle" alt="Plug it back in"></picture></summary>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/plug-4-dark.svg"><img src="assets/plug-4-light.svg" width="560" alt="The queue replays in order. A return that is sent twice is applied once."></picture>

Nothing lost, nothing counted twice. [My portfolio](https://menna3lwan.github.io/portfolio/) has a bigger one to play with.
</details>
</details>
</details>
</details>

<details name="cases">
<summary><b>Idempotency</b> · the reply never arrives</summary>

<a id="payments"></a><picture><img src="assets/is-tempting.svg" align="absmiddle" alt="Tempting:"></picture> Send it again. If only the reply got lost, the customer pays twice.

<picture><img src="assets/is-pick.svg" align="absmiddle" alt="My pick:"></picture> One key per payment, sent with every attempt. A server that has already seen the key returns the first result instead of charging again. [This test in Flower App](https://github.com/menna3lwan/Flower-App/blob/954e87ccc474391df95cd061baf9697e27486ace/test/features/cart/presentation/view_model/checkout_view_model_test.dart#L357) checks that a retried order keeps its key.

<picture><img src="assets/is-price.svg" align="absmiddle" alt="The price:"></picture> The server has to remember its keys, and someone has to decide for how long.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-reply-dark.svg"><img src="assets/case-reply-light.svg" width="560" alt="A payment reaches the server but the reply is lost. The app asks again with the same key and is charged once."></picture>
</details>

<details name="cases">
<summary><b>Optimistic locking</b> · two edits collide</summary>

<a id="same-record"></a><picture><img src="assets/is-tempting.svg" align="absmiddle" alt="Tempting:"></picture> Let the last save win. The first person's work disappears and nobody is told.

<picture><img src="assets/is-pick.svg" align="absmiddle" alt="My pick:"></picture> Every save says which version it started from. If that version is old, the server refuses and shows what changed in the meantime.

<picture><img src="assets/is-price.svg" align="absmiddle" alt="The price:"></picture> Now and then a person has to merge two edits. A lock would avoid that, until its owner goes to lunch.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-edit-dark.svg"><img src="assets/case-edit-light.svg" width="560" alt="Mona saves an invoice first. Omar is refused because his copy is old, so he looks at the new version and saves again. Both changes stay."></picture>
</details>

<details name="cases">
<summary><b>Race conditions</b> · the old answer wins</summary>

<a id="late-answer"></a><picture><img src="assets/is-tempting.svg" align="absmiddle" alt="Tempting:"></picture> Show whatever arrives. Search for a rose, then for a tulip, and a slow network can leave you looking at roses.

<picture><img src="assets/is-pick.svg" align="absmiddle" alt="My pick:"></picture> Every request takes a number, and only the newest one may touch the screen. Flower App's cart works this way, and [its tests](https://github.com/menna3lwan/Flower-App/blob/954e87ccc474391df95cd061baf9697e27486ace/test/features/cart/presentation/view_model/cart_view_model_test.dart#L515) deliver the old answers late on purpose.

<picture><img src="assets/is-price.svg" align="absmiddle" alt="The price:"></picture> The old request still spends battery and data, so cancel it as well wherever you can.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-late-dark.svg"><img src="assets/case-late-light.svg" width="560" alt="The answer about tulips arrives first and is shown. The older answer about roses arrives late and is turned away."></picture>
</details>

<details name="cases">
<summary><b>Graceful degradation</b> · a service dies</summary>

<a id="outage"></a><picture><img src="assets/is-tempting.svg" align="absmiddle" alt="Tempting:"></picture> Retry right away. When every phone does that at once, the service can't get back up.

<picture><img src="assets/is-pick.svg" align="absmiddle" alt="My pick:"></picture> Retry with patience. Each wait is longer than the last and slightly random, and after a few failures the app stops asking for a while. The screen keeps the data it has and says how old it is, like [the driver's location in Flower App](https://github.com/menna3lwan/Flower-App/blob/954e87ccc474391df95cd061baf9697e27486ace/lib/features/order/presentation/order_tracking/view/widgets/staleness_badge.dart#L54-L64).

<picture><img src="assets/is-price.svg" align="absmiddle" alt="The price:"></picture> Someone will act on an old number, so paying, and anything else that can't be undone, waits for a fresh one.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-outage-dark.svg"><img src="assets/case-outage-light.svg" width="560" alt="The app tries again after one, two and four seconds. Its screen keeps the last prices and says how old they are until a try succeeds."></picture>
</details>

<details name="cases">
<summary><b>Incident response</b> · a bad Friday</summary>

<a id="bad-release"></a>Errors jump right after a release, and it's Friday afternoon. What comes first?

<details name="friday">
<summary><picture><img src="assets/do-search.svg" align="middle" alt="Find the bug"></picture></summary>

It's the natural move, and everyone using the app waits while you look. Try the other one.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-friday-bug-dark.svg"><img src="assets/case-friday-bug-light.svg" width="560" alt="Errors stay high the whole time somebody looks for the bug."></picture>
</details>

<details name="friday">
<summary><picture><img src="assets/do-switch.svg" align="middle" alt="Switch it off"></picture></summary>

<picture><img src="assets/is-pick.svg" align="absmiddle" alt="My pick:"></picture> This one. An installed app can't be rolled back, but a feature can be switched off. Stop the damage, then look for the cause with a clear head. The fix ships with the test that would have caught it.

<picture><img src="assets/is-price.svg" align="absmiddle" alt="The price:"></picture> The switch has to be there before Friday. Risky features ship behind one and open to a few people first, and someone has to clean up the old switches.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-friday-switch-dark.svg"><img src="assets/case-friday-switch-light.svg" width="560" alt="The new feature is switched off, errors fall at once, and the search for the cause starts calmly."></picture>
</details>
</details>

<details name="cases">
<summary><b>Expand and contract</b> · a schema change</summary>

<a id="migration"></a><picture><img src="assets/is-tempting.svg" align="absmiddle" alt="Tempting:"></picture> Rename the column in one step. During a release the old and the new code run side by side, so one of them breaks.

<picture><img src="assets/is-pick.svg" align="absmiddle" alt="My pick:"></picture> Five small steps: add the new column, write to both, copy the old rows, read from the new one, drop the old one. Every step but the last can be undone.

<picture><img src="assets/is-price.svg" align="absmiddle" alt="The price:"></picture> Days instead of a minute, and for a while the same fact lives in two places.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-column-dark.svg"><img src="assets/case-column-light.svg" width="560" alt="A column called name becomes full_name in five steps, and the app never stops reading."></picture>
</details>

<details name="cases">
<summary><b>Keyset pagination</b> · a million rows</summary>

<a id="million-rows"></a><picture><img src="assets/is-tempting.svg" align="absmiddle" alt="Tempting:"></picture> Page numbers. To reach page 5,000 the database walks past every row before it, and rows repeat when new ones arrive.

<picture><img src="assets/is-pick.svg" align="absmiddle" alt="My pick:"></picture> The server sends the rows after the last one it gave, sorted by something the database has an index for, and the screen builds only the rows in view.

<picture><img src="assets/is-price.svg" align="absmiddle" alt="The price:"></picture> Nobody can jump straight to page 5,000. People who ask for that usually want a search box.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-rows-dark.svg"><img src="assets/case-rows-light.svg" width="560" alt="A list of a million rows is scrolled. Only the four rows on the screen are built, and the app asks for the rows after the last one it has."></picture>
</details>

<details name="cases">
<summary><b>Profiling</b> · the app gets slow</summary>

<a id="slow-app"></a><picture><img src="assets/is-tempting.svg" align="absmiddle" alt="Tempting:"></picture> Fix the part everybody suspects. It's rarely the one.

<picture><img src="assets/is-pick.svg" align="absmiddle" alt="My pick:"></picture> Measure first, in a profile build, on a cheap phone, with real data. At 60 frames a second a frame has 16 milliseconds. Find what spends them, fix that one thing and measure again.

<picture><img src="assets/is-price.svg" align="absmiddle" alt="The price:"></picture> Half a day passes before anything looks faster. And the new number needs a test, or it creeps back.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-slow-dark.svg"><img src="assets/case-slow-light.svg" width="560" alt="Everybody suspects the build step, but parsing JSON takes most of the frame. Once it moves to the background, the frame fits in 16 milliseconds."></picture>
</details>

<details name="cases">
<summary><b>Root cause analysis</b> · the bug hides</summary>

<a id="hidden-bug"></a><picture><img src="assets/is-tempting.svg" align="absmiddle" alt="Tempting:"></picture> Add a null check where it crashed and close the ticket. The wrong value still comes from somewhere.

<picture><img src="assets/is-pick.svg" align="absmiddle" alt="My pick:"></picture> Collect first: who has it, which version, what changed, what the log says just before. Then a test that fails every time, on a clock it controls ([like these](https://github.com/menna3lwan/Flower-App/blob/954e87ccc474391df95cd061baf9697e27486ace/test/features/order/presentation/order_tracking/view/widgets/staleness_badge_test.dart)), and only then the fix.

<picture><img src="assets/is-price.svg" align="absmiddle" alt="The price:"></picture> It's slower than a guess, and the logs have to be there before the bug is.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-hunt-dark.svg"><img src="assets/case-hunt-light.svg" width="560" alt="Three clues lead to a test with its own clock. It fails every time before the fix and passes after it."></picture>
</details>

<details name="cases">
<summary><b>Key rotation</b> · a secret leaks</summary>

<a id="leaked-key"></a><picture><img src="assets/is-tempting.svg" align="absmiddle" alt="Tempting:"></picture> Delete the commit. Bots read public commits within minutes, so someone may already have a copy.

<picture><img src="assets/is-pick.svg" align="absmiddle" alt="My pick:"></picture> Replace the key first. Then read the logs to see if the old one was used, and clean the history last. A key inside an app was never a secret, so the new one stays on the server.

<picture><img src="assets/is-price.svg" align="absmiddle" alt="The price:"></picture> Whatever still uses the old key stops at once, so practice the swap before you need it.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-secret-dark.svg"><img src="assets/case-secret-light.svg" width="560" alt="A bot copies a key from a commit. Deleting the commit changes nothing. Changing the lock makes the copy useless."></picture>
</details>

<details name="cases">
<summary><b>Cutting scope</b> · the deadline stays</summary>

<a id="deadline"></a><picture><img src="assets/is-tempting.svg" align="absmiddle" alt="Tempting:"></picture> Squeeze everything in and skip the tests. That work comes back the week after launch, and it costs more.

<picture><img src="assets/is-pick.svg" align="absmiddle" alt="My pick:"></picture> Slices that are each useful alone, the most valuable one finished first, and a written agreement on what waits.

<picture><img src="assets/is-price.svg" align="absmiddle" alt="The price:"></picture> Someone hears no before the launch instead of after it.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-scope-dark.svg"><img src="assets/case-scope-light.svg" width="560" alt="Five pieces of work do not fit before the launch. Three are finished in time and two wait for the next release."></picture>
</details>

## Open source <picture><source media="(prefers-color-scheme: dark)" srcset="assets/note-source-dark.svg"><img src="assets/note-source-light.svg" alt="Before and after"></picture>

Three fixes I sent upstream. All three pull requests are still open.

<details name="source" open>
<summary><b>flutter_secure_storage</b> · one locked file could erase every saved value</summary>

On Windows, a storage file that failed to read, because it was locked for example, was treated as empty, and the next write erased every other saved value. With the fix, only a missing file counts as empty. [Pull request #1316](https://github.com/juliansteenbakker/flutter_secure_storage/pull/1316)

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/fix-storage-dark.svg"><img src="assets/fix-storage-light.svg" width="560" alt="Before: a locked file looks empty, so one write erases it. After: the write stops and the saved values stay."></picture>
</details>

<details name="source">
<summary><b>pluto_grid</b> · the grid changed direction and its cells didn't</summary>

Changing the text direction or the configuration updated the grid but never told its cells, so they kept the old look until something else redrew them. The fix notifies them, and waits for the end of the frame when the change comes during a build. [Pull request #1165](https://github.com/bosskmk/pluto_grid/pull/1165)

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/fix-grid-dark.svg"><img src="assets/fix-grid-light.svg" width="560" alt="A grid switches from English to Arabic. Before: its cells keep their old look. After: they turn around with it."></picture>
</details>

<details name="source">
<summary><b>saber</b> · zooming in pushed the page away</summary>

The gap beside a page kept growing as you zoomed in, up to about ten times. The fix clamps horizontal panning to the page's own width, so the page stays centered. [Pull request #1912](https://github.com/saber-notes/saber/pull/1912)

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/fix-zoom-dark.svg"><img src="assets/fix-zoom-light.svg" width="560" alt="Before: zooming in pushes the page to the side. After: it stays centered."></picture>
</details>

## Toolbox

<table>
<tr><th align="left">Architecture</th><td>Clean Architecture, MVVM, MVI, repository pattern, dependency injection, OOP and SOLID</td></tr>
<tr><th align="left">Flutter</th><td>Dart, BLoC / Cubit, Riverpod, Provider, GetX, get_it, injectable, Melos</td></tr>
<tr><th align="left">Data</th><td>REST with Dio and Retrofit, WebSockets, Firebase, Supabase, SQL Server, PostgreSQL, Paymob, Stripe</td></tr>
<tr><th align="left">Quality</th><td>Unit and widget tests, bloc_test, mockito, Flutter DevTools, Sentry</td></tr>
<tr><th align="left">Delivery</th><td>Git, GitHub, Azure, Fastlane, Codemagic, Docker</td></tr>
<tr><th align="left">Beyond mobile</th><td>Python, FastAPI, LangChain / LangGraph, Java, Kotlin, C++</td></tr>
</table>

B.Sc. in Computer Science and Artificial Intelligence, Benha University, 2026. 7th place nationwide in the Mobile Development track of the Digital Egypt Pioneers Initiative, 2024. ECPC participant, 2023.

<h2 align="center">Have an app that has to work?</h2>

<p align="center">
  <a href="mailto:menna3lwan@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/letter-dark.svg"><img src="assets/letter-light.svg" width="300" alt="Write me a letter"></picture></a><br>
  <b><a href="mailto:menna3lwan@gmail.com">menna3lwan@gmail.com</a></b>
</p>
