<picture>
  <source media="(max-width: 600px)" srcset="assets/attitude-mobile.svg">
  <img src="assets/attitude.svg" width="100%" alt="Gagan Umesh Biradar · Application Engineer · Business &amp; Executive Operations · Bengaluru and Singapore">
</picture>

<p align="center">
  <a href="https://www.linkedin.com/in/gaganbiradar/"><img src="assets/linkedin.svg" width="106" alt="LinkedIn" title="LinkedIn"></a>
  <a href="https://github.com/Gaganub?tab=repositories"><img src="assets/github.svg" width="106" alt="GitHub" title="GitHub"></a>
  <a href="https://mytablon.com/profile/gagan-biradar-2we"><img src="assets/tablon.svg" width="106" alt="Tablon" title="Tablon"></a>
  <a href="https://x.com/GaganUBiradar"><img src="assets/x.svg" width="106" alt="X" title="X"></a>
  <a href="mailto:gaganubofficial.21@outlook.com"><img src="assets/outlook.svg" width="106" alt="Outlook" title="Outlook"></a>
  <a href="mailto:gubwork.21@gmail.com"><img src="assets/gmail.svg" width="106" alt="Gmail" title="Gmail"></a>
</p>

I'm **Gagan Umesh Biradar**, an **Application Engineer** at **Space Energy Systems Private Limited** in Bengaluru. I'm currently on deputation to the **U R Rao Satellite Centre (URSC), ISRO**, where I work on the **[Gaganyaan G1](#aerospace-avionics-and-radar)** mission.

I write **avionics test software** and build monitoring applications for **battery management systems (BMS)**. I also handle **business and executive operations** in the Founder’s Office.

I evaluate and develop workflow-based training data for Frointer AI model development under the project names Odin and Dawn at **[Mercor](#mercor)** and scout early-stage and early-revenue startups in **[Bengaluru (across the Indian startup ecosystem) and Singapore](#independent-startup-scouting)** for family offices and other investors.

I'm pursuing an **M.Sc. in Financial Engineering** by distance learning at **WorldQuant University** and studying corporate finance through the **Corporate Finance Institute (CFI)**.

[Experience](#experience) · [Projects](#projects) · [AI systems](#ai-systems) · [Forecasting](#forecasting) · [Education](#education) · [Technical stack](#technical-stack) · [Contact](#contact)

## <img src="assets/sec-01.svg" width="46" height="22" alt="01">Engineering overview

<picture>
  <source media="(max-width: 600px)" srcset="assets/clocks-mobile.svg">
  <img src="assets/clocks.svg" width="100%" alt="Timing comparison over 800 ms. LEOS has a 32 ms communication target, axp.one has a 200 ms bidding target and Slot AMM uses Solana slots of about 400 ms.">
</picture>

| Project | Timing | Application |
| --- | ---: | --- |
| LEOS - Fibre Optic Gyroscope (FOG) | **32 ms** | Communication target between the bus controller and remote terminal |
| [axp.one](https://github.com/Gaganub/axp-one) | **200 ms** | Design target for ad classification and bidding |
| [Slot AMM](https://github.com/Gaganub/Slot-Solana-Automated-Market-Maker-AMM-) | **≈400 ms** | Approximate duration of one Solana slot used to group orders |

The animation shows 800 ms of activity at one-tenth speed. [Profile and timing calculation in Python](notes/profile.py)

## <img src="assets/sec-02.svg" width="46" height="22" alt="02">Experience

### Space Energy Systems Private Limited

**Application Engineer** · June 2025 – present · Bengaluru, India  
**Deputation** · U R Rao Satellite Centre, ISRO  
**Internships** · July–September 2024 and February–May 2025

#### Business & Executive Operations
At the Founder’s Office, alongside day-to-day technical work, I am involved in core business operations, handling official functions such as procurement, financial follow-ups, documentation, contracts, and tender-related tasks. I also prepare investor presentations covering our projects, delivery milestones, and funding requirements. Additionally, I have assisted in reaching out to venture capital firms, institutional investment firms, and family offices across India and Singapore to support the company’s planned **US$5 million Series A**.

#### Aerospace, avionics and radar

<picture>
  <source media="(max-width: 600px)" srcset="assets/bench-mobile.svg">
  <img src="assets/bench.svg" width="100%" alt="Illustrative avionics test bench with a simulated analog ramp and a pulse-width modulation signal whose duty cycle varies with the dial.">
</picture>

| Project | Work |
| --- | --- |
| **Gaganyaan G1 test software** | Built a React interface and connected the Rust backend to the hardware vendor’s C++ libraries through a foreign function interface (FFI). Managed memory ownership and used mutexes to synchronize access across languages. Wrote code to initialize the PCI board, generate analog ramps and adjust pulse-width modulation (PWM). |
| **LEOS ground test console** | Developed a C++ and Qt 6.10 console with RS-232 probing, USB polling with automatic fallback and multithreaded MIL-STD-1553B communication. Targeted 32 ms between the bus controller (BC) and remote terminal (RT). |
| **Weather radar** | Reviewed the LROSE TITAN code and studied how HAWKEYE processes radar data. |

#### Battery monitoring and analytics

I built a prototype that streams battery pack data over MQTT to AWS IoT Core. AWS Lambda processes the readings and stores them in Amazon S3. The frontend polls for updates every **five seconds**.

<picture>
  <source media="(max-width: 600px)" srcset="assets/battery-mobile.svg">
  <img src="assets/battery.svg" width="100%" alt="Battery pack telemetry over MQTT to AWS IoT Core, AWS Lambda and Amazon S3">
</picture>

- Designed a relational database for users, plants and devices. Used AWS Cognito to control access to each plant and device.
- Redesigned the React and Material UI frontend, improved state management and memoization, and built a React Native mobile app.
- Compared state-of-charge models using public data from LG and Panasonic cells and chose XGBoost for the application.
- Conducted prior art searches for battery monitoring patents using USPTO, Espacenet, CNIPA and IPO records.

| Model | Evaluation metric | Result |
| --- | --- | ---: |
| XGBoost | Coefficient of determination (R²) | **0.93** |
| LSTM | Test RMSE | **≈ 0.0899** |

#### Enterprise applications

**C2C** · Built galleries, search and filters in React and Material UI to help users find architects. Integrated AWS Cognito authentication with the application’s MySQL backend.

**Vishwachetana Vidyaniketana** · Led the frontend team for the school’s React Native app for enrollment, attendance and fees. Demonstrated the app on site, gathered feedback and mentored junior developers.

| Area | Implementation |
| --- | --- |
| Identity | On-premises Keycloak, role-based access, JWT refresh and Twilio OTP recovery |
| Onboarding | Idempotent bulk Excel imports with Keycloak, Twilio and MongoDB Agenda |
| Operations | Atomic database transactions, Winston logging and cost estimates for SSL, backups and on-premises hosting |

> **Confidentiality and verification**  
> An NDA covers my engineering work at Space Energy Systems and URSC. The company’s director or HR team can verify my work. I publish only independent and hackathon projects here. I keep company code, screenshots and internal materials private.

### Mercor

**AI Engineering Contributor** · Part-time independent contractor  
November 2026 – present · Remote · 10–15 hours per week

I write and review software engineering and reasoning tasks, prepare datasets for testing and evaluate model responses.

### Independent startup scouting

**Deep tech and enterprise AI** · Bengaluru and Singapore · 2025 – present

I find and evaluate pre-seed and seed-stage startups for venture capital firms and family offices. I meet founders at hackathons and through research groups and founder networks.

<picture>
  <source media="(max-width: 600px)" srcset="assets/scout-mobile.svg">
  <img src="assets/scout.svg" width="100%" alt="Bengaluru and Singapore. I scout startups in aerospace, robotics, energy and enterprise AI.">
</picture>

| Investment area | Focus |
| :--- | :--- |
| Aerospace | Avionics, testing systems and aerospace infrastructure |
| Robotics | Automation and hardware-intensive products |
| Energy | Battery monitoring, analytics and energy systems |
| Enterprise AI | AI infrastructure and workflow automation |

[Tablon scouting profile](https://mytablon.com/profile/gagan-biradar-2we)

## <img src="assets/sec-03.svg" width="46" height="22" alt="03">Projects

*[axp.one](https://github.com/Gaganub/axp-one) and [Slot AMM](https://github.com/Gaganub/Slot-Solana-Automated-Market-Maker-AMM-) interfaces with sample data.*

### [axp.one](https://github.com/Gaganub/axp-one)

**Advertising exchange for AI applications** · TOKEN2049 ORIGINS · Singapore · October 2026

<p align="center">
  <a href="https://github.com/Gaganub/axp-one"><img src="assets/axp-demo.png" width="500" alt="axp.one advertising exchange landing page. Open the repository."></a>
  <img src="assets/campaigns.svg" width="500" alt=" Of 128 planned campaigns, 39 delivered ads, 65 competed without deliveries, 21 were idle and three channel openings expired.">
</p>

**axp.one** is a startup co-founded by [Manik Biradar](https://www.linkedin.com/in/manikbiradar2003/) and [Akshat Gada](https://www.linkedin.com/in/akshat-gada-719076228/). They joined them at the **TOKEN2049 ORIGINS Hackathon** to work on technical improvements to the existing exchange. The three of us presented the updated product in Singapore.

[axp.one](https://colosseum.com/arena/projects/axp-1) later won **US$10,000** as one of [10 Tempo Track winners](https://blog.colosseum.com/announcing-the-winners-of-crypto-worlds-fair/) at Colosseum’s **2026 Crypto World’s Fair**.

The app generates its answer independently of the ad auction. ContextHint retrieves campaign details and Jev checks which ads fit the question. A first-price auction selects the highest eligible bid within budget. The winning ad appears on a sponsored card next to the answer.

The exchange reserves the winning bid amount. A signed receipt confirms that the publisher displayed the card. Each accepted receipt updates a cumulative off-chain voucher. The Solana payment channel pays the publisher and returns the unused balance to the sponsor.

| Test | Result |
| --- | --- |
| Solana devnet · 7 October 2026 | Of 1,024 planned requests, 825 started and 824 resulted in accepted deliveries. The test used fictional advertisers. |
| Campaigns | 125 of 128 planned channels opened and settled. Of those, 39 delivered ads and 86 received full refunds. |
| Settlement | 250 verified transactions. Of 6.250 test USDC deposited, 1.236 went to the publisher and 5.014 returned to the sponsor. |
| Local simulation | 1,052,672 synthetic voucher updates with a p95 authorization latency of 21.923 ms. |

[Product video](https://github.com/Gaganub/axp-one/blob/b27f8865bf9b6641113c0819a3f12899a151234d/apps/marketing/public/video/product-walkthrough.mp4) · [Architecture](https://github.com/Gaganub/axp-one/blob/b27f8865bf9b6641113c0819a3f12899a151234d/docs/ARCHITECTURE.md) · [Benchmark](https://github.com/Gaganub/axp-one/blob/b27f8865bf9b6641113c0819a3f12899a151234d/BENCHMARK.md) · [Campaign analysis](notes/axp.md) · [My post on X](https://x.com/GaganUBiradar/status/2133992517666509178?Ow=_9pPBGwrxCFbI3eVkaA)

### [Slot AMM](https://github.com/Gaganub/Slot-Solana-Automated-Market-Maker-AMM-)

**Uniform-price batch auction on Solana** · Colosseum Arena and Solana Hacker House · October 2026

<p align="center">
  <img src="assets/slot.svg" width="374" alt="The local validator test groups three buy orders of 1,000 A and two sell orders of 5 B. The rounded clearing price is 151.63 A per B.">
  <a href="https://github.com/Gaganub/Slot-Solana-Automated-Market-Maker-AMM-"><img src="assets/slot-demo.png" width="374" alt="Slot AMM trading interface with simulated data. Open the repository."></a>
</p>

I built an automated market maker using Rust and Anchor. The program groups orders by pool and Solana slot. Once the slot ends, a keeper triggers settlement at a single clearing price. Only the net imbalance reaches the pool.

**Five-order test** · Starting with reserves of 2,000,000 A and 13,200 B, the batch cleared at `2,003,000 / 13,210`, or **151.63 A per B**. I replayed all 120 possible order sequences locally in Python. The clearing price and each order’s payout stayed the same.

| Component | Implementation |
| --- | --- |
| Program | Approximately 1,200 lines of Rust with Anchor. The program uses 128-bit integers, rounds payouts down to whole token units and refunds the input if the payout falls below the specified minimum. |
| Devnet demo | Next.js 16, React 19, TypeScript and a Bun service for clearing batches |
| Local validator | The [repository](https://github.com/Gaganub/Slot-Solana-Automated-Market-Maker-AMM-/blob/4ff1047871eddd6d343737e539c2af0de65bb0ae/README.md#L156-L159) reports 11/11 tests passing and approximately 8,196 compute units for `clear_slot_batch`. |

[Five-order test](https://github.com/Gaganub/Slot-Solana-Automated-Market-Maker-AMM-/blob/4ff1047871eddd6d343737e539c2af0de65bb0ae/slot-amm/tests/judge.test.ts#L366-L504) · [Clearing calculation](https://github.com/Gaganub/Slot-Solana-Automated-Market-Maker-AMM-/blob/4ff1047871eddd6d343737e539c2af0de65bb0ae/slot-amm/programs/slot/src/math.rs) · [Claim logic](https://github.com/Gaganub/Slot-Solana-Automated-Market-Maker-AMM-/blob/4ff1047871eddd6d343737e539c2af0de65bb0ae/slot-amm/programs/slot/src/instructions/claim.rs) · [Python replay](notes/slot_replay.py)

### [Payment platform](https://github.com/Gaganub/System-Design-and-Protocols-For-Agentic-Payment-Architecture)

I designed a distributed payment system with a target of **50,000+ transactions per second**. Redis Sorted Sets prioritize payments. The system uses PostgreSQL for storage and the Saga and Outbox patterns for consistency. Terraform provisions the infrastructure. Envoy and Istio manage traffic.

<picture>
  <source media="(max-width: 600px)" srcset="assets/payment-mobile.svg">
  <img src="assets/payment.svg" width="100%" alt="If the outbox write fails, the payment coordinator attempts to reverse the credit before reversing the debit.">
</picture>

The Python coordinator records each step. If a step fails, it undoes the completed steps in reverse order. It skips transactions already marked as completed or failed. The repository reports **17/17 CI tests passing**.

[Coordinator](https://github.com/Gaganub/System-Design-and-Protocols-For-Agentic-Payment-Architecture/blob/b4484cef4df4f84530818272260729da19254c41/payment-platform-impl/saga/orchestrator.py) · [Transaction steps](https://github.com/Gaganub/System-Design-and-Protocols-For-Agentic-Payment-Architecture/blob/b4484cef4df4f84530818272260729da19254c41/payment-platform-impl/saga/steps/__init__.py) · [Priority scheduling](https://github.com/Gaganub/System-Design-and-Protocols-For-Agentic-Payment-Architecture/blob/b4484cef4df4f84530818272260729da19254c41/payment-platform-arch/docs/scheduling.md)

### Other projects

<picture>
  <source media="(max-width: 600px)" srcset="assets/vision-mobile.svg">
  <img src="assets/vision.svg" width="100%" alt="Edge Vision. A simulated eye illustrates pupil tracking with OpenCV and PyQt at a 640 × 480 input resolution.">
</picture>

| Project | Work |
| --- | --- |
| **Warpspeed ’25** | Built a TypeScript dashboard to manage multi-step enterprise workflows at Lightspeed India’s Warpspeed GenAI Hackathon. |
| [**VoiceVault**](https://github.com/Gaganub/VoiceVault) | Built a voice analysis and memory assistant at Bolt’s hackathon using Groq, Hugging Face, Cohere and OpenAI. |
| [**Edge Vision**](https://github.com/Gaganub/Computer-Vision-for-Vision-Tracking) | Benchmarked real-time tracking on a 640 × 480 edge camera. Tested YOLO and DeepSORT. The public version documents blob detection with Python, OpenCV and PyQt. |
| [**LinkSphere**](https://github.com/Gaganub/Linksphere) | Designed authentication, messaging, profiles and connection requests for a React Native app using GraphQL, Apollo, Node.js and PostgreSQL. |
| [**STRKVeil**](https://github.com/Gaganub/STRKVeil) | Prototyped a Starknet swap interface with a simulated wallet. I explored Cairo and ZK-STARKs for transaction privacy. |
| [**WhisperWeave**](https://github.com/Gaganub/Whisper-Weave) | Used Compact on Cardano’s Midnight sidechain to explore how people could write stories together privately. |
| [**ArBi Freelance**](https://github.com/Gaganub/ArBi-Freelance) | Built a freelance marketplace with Layer 2 escrow for Arbitrum Open House. [Arbitrum Sepolia version](https://github.com/Gaganub/ArBi-Freelance-Arbitrium-Sepolia) |
| [**Stock market assistant**](https://github.com/Gaganub/Stock-Market-Prediction-using-Python) | Combined fundamental company data with investor risk profiles. |
| [**Formula 1 predictions**](https://github.com/Gaganub/Data-Analysis-For-F1-Predictions) | Used FastF1 data, historical results and qualifying times to estimate race outcomes with gradient boosting. |

[All public repositories](https://github.com/Gaganub?tab=repositories)

## <img src="assets/sec-04.svg" width="46" height="22" alt="04">AI systems

I built and run a private multi-agent system on AWS. It uses Python, n8n and LLM APIs to sort my email, prepare a daily summary, track calendar events and manage GitHub tasks.

<picture>
  <source media="(max-width: 600px)" srcset="assets/agents-mobile.svg">
  <img src="assets/agents.svg" width="100%" alt="Zoho, iCloud, Outlook, Luma and GitHub connect to AWS, n8n and Python for inbox triage, daily digests, events and repository workflows.">
</picture>

| Area | Tools and applications |
| --- | --- |
| Agent messaging | Solace PubSub+ and Solace Agent Mesh for asynchronous agent-to-agent (A2A) communication |
| Automation | n8n and Zapier for multi-step workflows |
| Model adaptation | Adaption Labs for domain-specific agents |
| Development | NVIDIA model platforms, OpenAI, Gemini, Cursor and Google Antigravity |

## <img src="assets/sec-05.svg" width="46" height="22" alt="05">Forecasting

**Bridgewater Associates × Global Citizen · Forecasting the Future · 2026**

My **18 forecasts** on macroeconomics and AI infrastructure earned a **Top Tier** rating. The organizers reviewed [more than 1,300 submissions](https://www.globalcitizen.org/en/content/bridgewater-and-global-citizen-name-five-winners-o/).

<picture>
  <source media="(max-width: 600px)" srcset="assets/forecast-mobile.svg">
  <img src="assets/forecast.svg" width="100%" alt="Original July 2026 probabilities for forecasts F1 through F18. The accompanying forecast table lists each event and deadline.">
</picture>

[Final submission (PDF)](https://drive.google.com/file/d/1OIWADU6q2R5iedp_ItnSGR74cr35aws4/view?usp=sharing) · [All 18 forecasts and scoring criteria](notes/forecasts.md)

## <img src="assets/sec-06.svg" width="46" height="22" alt="06">Research and publications

**[Soul Sync: Connect Through Emotions](https://ijsrem.com/download/soul-sync-connect-through-emotions)**  
*International Journal of Scientific Research in Engineering and Management*, volume 9, issue 5 · 16 May 2025 · [DOI 10.55041/IJSREM48110](https://doi.org/10.55041/IJSREM48110)

I coauthored this paper on how an offline-first social platform can use emotion analysis and sentiment models to personalize recommendations. Users control their privacy settings.

**Independent study** · MIT OpenCourseWare and MITx · 2022–2025  
Predictive modeling, anomaly detection, stochastic risk forecasting, machine learning, computational biology and biomedical science.

**Related reading in computer vision** · [Wireless Device for Physical Activity Monitoring Tracking and Suggestion Using Image and Video Processing](https://ijsrem.com/download/wireless-device-for-physical-activity-monitoring-tracking-and-suggestion-using-image-and-video-processing), IJSREM, May 2025. [DOI 10.55041/IJSREM48105](https://doi.org/10.55041/IJSREM48105)

## <img src="assets/sec-07.svg" width="46" height="22" alt="07">Competitions and grants

I've taken part in **15+ hackathons**.

| Program | Project or result |
| --- | --- |
| Colosseum Crypto World’s Fair · 2026 | [axp.one](https://colosseum.com/arena/projects/axp-1) · [**Tempo Track winner**](https://blog.colosseum.com/announcing-the-winners-of-crypto-worlds-fair/) · US$10,000 prize |
| Pine Labs Online & AWS Playground · 2026 | Shortlisted for an AI commerce workflow |
| Vibeathon · Replit × Polaris · 2025 | **Top 20 finalist** among 1,200+ participants |
| IISc ART Park and KSCST · 2024–25 | **ProMailAI** received R&D funding through the 48th Student Project Programme. [Project 48S_BE_2802, entry 1327](https://www.kscst.org.in/spp/48_series/08_48S_SPP_sanctioned_projects_22April2025.pdf#page=321) |
| ETHGlobal Singapore · 2024 | **Finalist** for a decentralized supply chain protocol |

### Hackathon projects

| Event | Entry |
| --- | --- |
| TOKEN2049 ORIGINS · 2026 | [axp.one](https://github.com/Gaganub/axp-one) · Worked on the existing ad exchange and presented it with both founders |
| Colosseum Arena and Solana Hacker House · 2026 | [Slot AMM](https://github.com/Gaganub/Slot-Solana-Automated-Market-Maker-AMM-) · Uniform-price batch auction |
| Lightspeed India Warpspeed · 2025 | Dashboard for managing enterprise AI workflows |
| Bolt World’s Largest Hackathon · 2025 | VoiceVault · 128,574 participants |
| Atlassian Codegeist Unleashed · 2025 | Forge AI development lifecycle tool · 1,689 participants |
| Arbitrum Open House · 2025 | ArBi Freelance · 500+ participants |
| Toyota GR Hack the Track · 2025 | ECU telemetry analytics dashboard · 300+ participants |
| Coinbase Agents in Action · 2025 | Autonomous DeFi agent |

**Other events** · ETHGlobal Cannes, ETHIndia Villa (2025), ETH San Francisco (2024), Cardano IBW Edition, Google Generative AI Hackathon, TiDB Future App Hackathon and MumbaiHacks (CRM tooling).

## <img src="assets/sec-08.svg" width="46" height="22" alt="08">Education

| Institution | Program and coursework |
| --- | --- |
| **WorldQuant University** | **M.Sc. in Financial Engineering** · January 2026 – December 2027 (expected). I study remotely while working full time. Stochastic modeling, financial econometrics, derivative pricing, machine learning, deep learning and quantitative risk. |
| **Corporate Finance Institute (CFI)** | Corporate finance and financial modeling · Ongoing, self-paced. Financial statement analysis, corporate valuation, capital structure and accounting fundamentals. |
| **SDM College of Engineering & Technology**, Dharwad | **B.E. in Information Science and Engineering** · 2021–2025 · First Class with Distinction. CGPA 7.13/10.0 and eighth-semester SGPA 9.08/10.0. |
| **Smt. Vidya P. Hanchinmani PU College**, Dharwad | Physics, chemistry, mathematics and biology (PCMB) · 2019–2021 · 84%. |

## <img src="assets/sec-09.svg" width="46" height="22" alt="09">Certifications

| Issuer | Credential |
| --- | --- |
| WorldQuant University | Foundations of Financial Engineering · May 2026 |
| Taro (YC S22) | The Top Ways People Fail System Design Interviews · October 2025 · `mhQp4Tvzic1djdkG5dKu` |
| Google Cloud | Networking Fundamentals on Google Cloud · `14629247` |
| Google | Application Development and Security with GCP · April 2025 · `14573497` |
| Google Cloud Skills Boost | Innovating with Google Cloud Artificial Intelligence · April 2024 · `5021427` |
| Saylor Academy | CS406 Information Security · `7245688529GU` |
| Saylor Academy | CS250 Python for Data Science · `6603762689GU` |

## <img src="assets/sec-10.svg" width="46" height="22" alt="10">Technical stack

<picture>
  <source media="(max-width: 600px)" srcset="assets/stack-mobile.svg">
  <img src="assets/stack.svg" width="100%" alt="Rust, C++, Qt, Linux, Python, PyTorch, TensorFlow, OpenCV, AWS, Google Cloud, Docker, Terraform, PostgreSQL, MySQL, MongoDB, Redis, TypeScript, JavaScript, React, Node.js, GraphQL, .NET, Bun, Git, n8n, OpenAI, Gemini, NVIDIA, Keycloak, Cursor, Cairo and Solana.">
</picture>

| Domain | Languages, platforms and methods |
| --- | --- |
| Avionics and systems | Rust, C++, Qt 6.10, Linux, MIL-STD-1553B, PCI, PWM, RS-232, USB, Rust ↔ C++ FFI, memory management, multithreading and mutex synchronization |
| Machine learning and vision | Python, PyTorch, TensorFlow, OpenCV, YOLO, DeepSORT, PyQt and edge inference |
| Battery monitoring | State-of-charge estimation, XGBoost, LSTM, time-series analysis and anomaly detection |
| Cloud, IoT and databases | AWS IoT Core, MQTT, Lambda, S3, Google Cloud, Docker, Terraform, PostgreSQL, MySQL, MongoDB and Redis |
| Full-stack engineering | TypeScript, JavaScript, React, React Native, Node.js, GraphQL, .NET, Bun and Git |
| Agent infrastructure | Solace Agent Mesh, PubSub+, A2A, n8n, Zapier and LLM APIs |
| AI development | Adaption Labs, OpenAI, Gemini, NVIDIA, Cursor and Google Antigravity |
| Distributed systems | Saga, Outbox, Redis Sorted Sets, QoS scheduling, Envoy and Istio |
| Identity | Keycloak IAM, RBAC, JWT, AWS Cognito and Twilio |
| Protocols | Solana, Anchor, Cairo, ZK-STARKs, Starknet, Midnight and Compact |
| Financial engineering | Stochastic modeling, financial econometrics, derivative pricing and quantitative risk |
| Corporate finance | Financial statement analysis, valuation and capital structure |

## <img src="assets/sec-11.svg" width="46" height="22" alt="11">GitHub activity

<picture>
  <source media="(max-width: 600px)" srcset="assets/activity-mobile.svg">
  <img src="assets/activity.svg" width="100%" alt="Monthly commits across LinkSphere, VoiceVault, Edge Vision, ArBi Freelance, WhisperWeave, STRKVeil, Payments, axp.one and Slot AMM, July 2024 to December 2026.">
</picture>

Monthly commits across nine public repositories from July 2024 through 29 December 2026.

[Live contribution calendar](https://github.com/Gaganub?tab=overview) · [Repositories](https://github.com/Gaganub?tab=repositories) · [Stars](https://github.com/Gaganub?tab=stars) · [Followers](https://github.com/Gaganub?tab=followers)

## <img src="assets/sec-12.svg" width="46" height="22" alt="12">Contact

**Bengaluru, India** · Active in Bengaluru and Singapore  
**Languages** · Kannada and Hindi (native or bilingual), English (full professional), Marathi (elementary)

[LinkedIn](https://www.linkedin.com/in/gaganbiradar/) · [Tablon](https://mytablon.com/profile/gagan-biradar-2we) · [X · @GaganUBiradar](https://x.com/GaganUBiradar) · [Engineering and research](mailto:gaganubofficial.21@outlook.com) · [Startup scouting](mailto:gubwork.21@gmail.com)

<img src="assets/horizon.svg" width="100%" alt="Gagan Umesh Biradar · Application Engineer · Bengaluru and Singapore">
