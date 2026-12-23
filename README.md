<!-- Every image here is drawn by assets/src/build.py -->

<p align="center">
  <a href="https://menna3lwan.github.io/portfolio/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" width="520" alt="Menna Elwan, software engineer. I build Flutter apps that keep working when the network doesn't."></picture></a><a href="https://menna3lwan.github.io/portfolio/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/offline-dark.svg"><img src="assets/offline-light.svg" width="296" alt="An invoice app loses its connection, keeps taking invoices in a queue, then syncs them when the network returns."></picture></a>
</p>

<p align="center">
  <a href="https://menna3lwan.github.io/portfolio/"><img src="assets/tab-portfolio.svg" alt="My portfolio"></a>
  <a href="https://menna3lwan.github.io/portfolio/Menna-Elwan-CV.pdf"><img src="assets/tab-cv.svg" alt="Read my CV"></a>
  <a href="https://www.linkedin.com/in/menna-elwan/"><img src="assets/tab-linkedin.svg" alt="LinkedIn"></a>
  <a href="mailto:menna3lwan@gmail.com"><img src="assets/tab-email.svg" alt="Email me"></a>
</p>

I'm **Menna Elwan**, a software engineer with four years of Flutter and Dart: two in training and internships, two in professional work. At **XPER** I built the Offline Mode of an ERP and published two linked apps that share 1,500+ customers: [Xper Stock](https://play.google.com/store/apps/details?id=com.dataheros.jard) on Google Play and [Xper Data](https://apps.apple.com/app/id6754386308) on the App Store.

**Right now** I lead mobile development at **UXPERIA** on contract, build Flutter features for a medical product as an intern at **B&nbsp;Developer**, and keep working on the ERP at **XPER**.

## Selected work <picture><source media="(prefers-color-scheme: dark)" srcset="assets/note-work-dark.svg"><img src="assets/note-work-light.svg" alt=""></picture>

<p align="center">
  <a href="https://play.google.com/store/apps/details?id=com.dataheros.jard"><img src="assets/work-xper.webp" width="32%" alt="XPER ERP: an editable sales invoice with operations queued offline"></a>
  <a href="https://menna3lwan.github.io/portfolio/"><img src="assets/work-hen.webp" width="32%" alt="Hen Lehen: a patient's next appointment and a doctor's booking request"></a>
  <a href="https://github.com/menna3lwan/Flower-App"><img src="assets/work-flower.webp" width="32%" alt="Flower App: the shop's home screen and a bouquet"></a>
  <a href="https://github.com/menna3lwan/Tracking_app"><img src="assets/work-tracking.webp" width="32%" alt="Tracking App: an order out for delivery and the driver's route"></a>
  <a href="https://github.com/menna3lwan/mentor-x-app"><img src="assets/work-mentorx.webp" width="32%" alt="MentorX: a student's courses and attendance code"></a>
  <a href="https://github.com/menna3lwan/exam_app"><img src="assets/work-exams.webp" width="32%" alt="Online Exams: the subject list and a timed question"></a>
</p>

**XPER ERP** · professional, private code<br>
Gold ERP for gold and jewelry trading, an Offline Mode that syncs on reconnection, and CRM. I built the editable data grids and integrated Paymob payments end to end.

**Hen Lehen** · freelance<br>
Telemedicine for women: a patient app for booking and consultations, a doctor app for appointments and schedules. I built both, delivered them to the client, and the platform was later sold as a product on Kafeel.

**[Flower App](https://github.com/menna3lwan/Flower-App)** · training at Elevate · *start here if you want to read code*<br>
The customer's side of a flower delivery service: OTP sign-in, catalogue, cart, Stripe payments and order tracking on a .NET microservices backend. It began as a team project and I now maintain it on my own.

**[Tracking App](https://github.com/menna3lwan/Tracking_app)** · training at Elevate<br>
The driver's side of the same service: live location, distance and order status. Also a team project that I now maintain on my own.

**[MentorX](https://github.com/menna3lwan/mentor-x-app)** · team project<br>
Student and parent learning apps in one Melos workspace. My part was the shared localization layer, the notification-service boundary, and the parent app's authentication and financial repositories.

**[Online Exams](https://github.com/menna3lwan/exam_app)** · training at Elevate, solo<br>
Choose a subject, sit a timed exam, review the answers. Elevate supplied the API and the designs. The app is my work.

## What happens when… <picture><source media="(prefers-color-scheme: dark)" srcset="assets/note-cases-dark.svg"><img src="assets/note-cases-light.svg" alt=""></picture>

<details open>
<summary><b>…the network drops in the middle of an invoice?</b></summary>

The invoice is saved on the device and joins a queue. When the connection returns, the queue replays with retries, and every operation carries a UUID so it is never applied twice. This is the Offline Mode I built at XPER, and [my portfolio](https://menna3lwan.github.io/portfolio/) has a small one you can play with.
</details>

<details>
<summary><b>…the access token expires while several requests are in flight?</b></summary>

One refresh runs, the other requests wait for it, then they all replay with the new token. In Flower App that is [`TokenRefreshCoordinator`](https://github.com/menna3lwan/Flower-App/blob/main/lib/core/network/token_refresh_coordinator.dart), and its [tests](https://github.com/menna3lwan/Flower-App/blob/main/test/core/network/token_refresh_coordinator_test.dart) cover the concurrent case.
</details>

<details>
<summary><b>…a payment stops halfway?</b></summary>

At XPER I track the state of each Paymob transaction, so the app knows where it stopped and can recover from the error.
</details>

<details>
<summary><b>…a doctor signs in before their license is approved?</b></summary>

They stay on the pending screen. In Hen Lehen that rule lives in the router, so no route leads around it.
</details>

## Open source <picture><source media="(prefers-color-scheme: dark)" srcset="assets/note-source-dark.svg"><img src="assets/note-source-light.svg" alt=""></picture>

Three fixes I sent upstream. All three pull requests are still open.

**[flutter_secure_storage #1316](https://github.com/juliansteenbakker/flutter_secure_storage/pull/1316)**<br>
On Windows, a storage file that failed to read, because it was locked for example, was treated as empty, and the next write erased every other saved value. With the fix, only a missing file counts as empty.

**[pluto_grid #1165](https://github.com/bosskmk/pluto_grid/pull/1165)**<br>
Changing the text direction or the configuration updated the grid but never told its cells, so they kept the old look until something else redrew them. The fix notifies them, and waits for the end of the frame when the change comes during a build.

**[saber #1912](https://github.com/saber-notes/saber/pull/1912)**<br>
The gap beside a page kept growing as you zoomed in, up to about ten times. The fix clamps horizontal panning to the page's own width, so the page stays centered.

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

## Have an app that has to work? <picture><source media="(prefers-color-scheme: dark)" srcset="assets/note-hello-dark.svg"><img src="assets/note-hello-light.svg" alt=""></picture>

Tell me about it: **[menna3lwan@gmail.com](mailto:menna3lwan@gmail.com)**
