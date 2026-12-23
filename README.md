<!-- Every image here is drawn by assets/src/build.py -->

<p align="center">
  <a href="https://menna3lwan.github.io/portfolio/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" width="520" alt="Menna Elwan, software engineer. Limited edition. Unlimited updates."></picture></a><a href="https://menna3lwan.github.io/portfolio/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/offline-dark.svg"><img src="assets/offline-light.svg" width="296" alt="An invoice app loses its connection, keeps taking invoices in a queue, then syncs them when the network returns."></picture></a>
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

<a id="xper"></a>XPER ERP covers Gold ERP for gold and jewelry trading, an [Offline Mode](#user-content-offline-mode) that syncs on reconnection, and CRM. I built the editable data grids and integrated [Paymob payments](#user-content-payments) end to end.
</details>

<details name="work">
<summary><b>Hen Lehen</b> · freelance</summary>

<a id="hen-lehen"></a>Hen Lehen is telemedicine for women: a patient app for booking and consultations, a doctor app for appointments and schedules. I built both, delivered them to the client, and the platform was later sold as a product on Kafeel. [See it in my portfolio](https://menna3lwan.github.io/portfolio/)
</details>

<details name="work">
<summary><b>Flower App</b> · training at Elevate · <i>start here if you want to read code</i></summary>

<a id="flower"></a>Flower App is the customer's side of a flower delivery service: OTP sign-in, catalogue, cart, Stripe payments and order tracking on a .NET microservices backend. It began as a team project and I now maintain it on my own. [Read the code](https://github.com/menna3lwan/Flower-App)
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

## What happens when… <picture><source media="(prefers-color-scheme: dark)" srcset="assets/note-cases-dark.svg"><img src="assets/note-cases-light.svg" alt="Tap a question"></picture>

<details name="cases" open>
<summary><picture><img src="assets/ask-network.svg" align="middle" alt="the network drops?"></picture></summary>

<a id="offline-mode"></a>The invoice is saved on the device and joins a queue. When the connection returns, the queue replays with retries, and every operation carries a UUID so it is never applied twice. This is the Offline Mode I built at XPER. Try to break this one:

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
<summary><picture><img src="assets/ask-token.svg" align="middle" alt="the login token expires?"></picture></summary>

<a id="token-refresh"></a>One refresh runs, the other requests wait for it, then they all replay with the new token. In Flower App that is [`TokenRefreshCoordinator`](https://github.com/menna3lwan/Flower-App/blob/main/lib/core/network/token_refresh_coordinator.dart), and its [tests](https://github.com/menna3lwan/Flower-App/blob/main/test/core/network/token_refresh_coordinator_test.dart) cover the concurrent case.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-token-dark.svg"><img src="assets/case-token-light.svg" width="560" alt="Three requests are refused, one refreshes the token while the others wait, then all three are sent again and succeed."></picture>
</details>

<details name="cases">
<summary><picture><img src="assets/ask-payment.svg" align="middle" alt="a payment stops halfway?"></picture></summary>

<a id="payments"></a>At XPER I track the state of each Paymob transaction, so the app knows where it stopped and can recover from the error.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-payment-dark.svg"><img src="assets/case-payment-light.svg" width="560" alt="A payment is cut off after pending. The app reads that state, resumes from it and reaches paid."></picture>
</details>

<details name="cases">
<summary><picture><img src="assets/ask-license.svg" align="middle" alt="a doctor isn't approved?"></picture></summary>

<a id="license"></a>They stay on the pending screen until their license is approved. In Hen Lehen that rule lives in the router, so no route leads around it.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/case-license-dark.svg"><img src="assets/case-license-light.svg" width="560" alt="The router sends a doctor to the pending screen twice. Once her license is approved, the same route lets her in."></picture>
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
