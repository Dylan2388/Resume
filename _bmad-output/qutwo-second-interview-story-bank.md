# Qutwo Second Interview — Technical Story Bank

**Created:** 2026-05-13  
**Candidate:** Dylan Pham  
**Target:** Qutwo second technical interview  
**Story framework:** Case Study + Challenge-Overcome + Research Narrative  
**Source evidence:** `resume/sections/summary.tex`, `resume/sections/experience.tex`, `resume/sections/projects.tex`, `resume/sections/skills.tex`, Qutwo public pages, and user clarification on Ericsson productionization responsibilities.

## Interview positioning

Qutwo's public materials emphasize classical AI, hybrid/quantum systems, optimization, simulation, production-grade data pipelines, monitoring, resilient workload operation, interdisciplinary scientists/engineers, and client-first delivery. Your story bank should therefore position you as:

> An ML/MLOps engineer who can turn uncertain research or messy operational data into production-grade AI systems, communicate across disciplines, and learn into frontier domains such as quantum-inspired optimization without pretending to be a quantum specialist.

## Core narrative to repeat

**30-second version**

I sit at the intersection of applied ML, production systems, and cross-functional delivery. At Ericsson I productionized ML for software-defined networks: turning a data-science prototype into a continuously running prediction system, optimizing time-series data pipelines by 100x, and operating MLOps infrastructure with Kubernetes, Kubeflow, MLflow, DVC, Helm, and Jenkins. At Nokia Bell Labs I worked on RNN-based robot destination prediction and latency/reliability scheduling, which gave me research grounding in simulation-heavy systems. What attracts me to Qutwo is the same pattern at a deeper frontier: turning advanced AI, optimization, and future quantum capabilities into systems customers can actually run.

## Story 1 — Productionizing ML for network reliability

**Use when asked:** “Tell me about a technical ML project,” “Have you productionized a model?”, “How do you keep model predictions reliable after deployment?”, “How do you work with customer-owned data?”

- **Hook:** The model already existed; the real challenge was turning it from a static data-science artifact into a secure, continuously running production system that customers could trust.
- **Situation:** A data-science team had previously built a model using static customer data to detect bad weather conditions from network transmission signals. That was useful as a prototype, but it did not yet solve the production problem: continuous prediction, result storage, validation against new signals, and safe customer-specific operation.
- **Challenge:** Our team needed to build the production system around the model so it could continuously fetch live data across multiple network links, run predictions, store both signals and prediction results, check whether model outputs remained valid over time, and support model updates when customer conditions or requests changed. Each customer also had their own deployment and data boundary, so the test and production environments had to protect customer data.
- **Approach:**
  - Built a production microservice pipeline that continuously fetched network-link data and generated predictions across multiple links.
  - Established and maintained continuous database connections to store incoming signals and prediction results.
  - Built a test environment that mimicked the customer environment while preserving customer-specific deployment and data-security boundaries.
  - Handled customer communication for update requests, separated usable model-improvement requests from noise, and translated valid requests into model or pipeline changes.
  - Updated the system through feature engineering, parameter/layer adjustment, or additional data collection depending on what the evidence showed.
- **Tradeoffs to discuss:** production reliability vs. model experimentation; customer-specific deployments vs. reusable platform design; data security vs. debugging visibility; continuous prediction volume vs. storage/monitoring cost; model update speed vs. validation discipline.
- **Result:** Delivered a production ML pipeline for continuous network-link prediction, persistent signal/result storage, secure customer-like testing, and a feedback loop for validating and updating the model as real customer requests arrived.
- **Qutwo relevance:** This is a strong Qutwo story because it shows exactly the bridge from research/prototype to production AI system: continuous data ingestion, secure customer deployment, monitoring, feedback loops, and model iteration under real-world constraints.
- **Likely probes:**
  - What did the original static model do, and what was missing for production use?
  - How did the microservice continuously fetch and schedule predictions across multiple network links?
  - What schema or storage strategy did you use for raw signals vs. prediction results?
  - How did you decide whether a customer update request required feature engineering, parameter/layer changes, or more data collection?
  - How did the test environment mimic customer deployments without exposing customer data?
  - How did you detect whether prediction results were still true over time?
  - What monitoring or alerting would you add if you rebuilt it today?

## Story 2 — Scaling PM time-series database insertion by 100x

**Use when asked:** “Describe a scalability problem,” “How do you optimize a data pipeline?”, “What is your strongest engineering result?”, “How do you design for increasing customer scale?”

- **Hook:** My strongest pure engineering optimization was reducing time-series database insertion from roughly 200–300 seconds to 2–3 seconds in a 10,000-node network test.
- **Situation:** Our system collected PM/performance-management data from multiple network links every 10 seconds. The amount of data scaled linearly with the number of deployed network nodes, so when a customer expanded the deployment or opened the product to a wider network area, insertion volume increased directly with network size.
- **Challenge:** The database insertion path became the bottleneck. If insertion took longer than the data-collection interval, the system could not reliably keep up with continuous PM telemetry from large customer deployments. This also threatened downstream prediction, monitoring, and model-validation workflows that depended on fresh time-series data.
- **Approach:**
  - Identified database insertion as the scaling bottleneck for PM time-series data.
  - Built a multi-thread manager in Go using async workers. Don't know much about Go, so have to learn from begin about syntax, structure, why its strength is multi-thread management and how can it utilize multi-cpu infrastructure
  - Used the worker pool to perform bulk inserts into the database instead of relying on slow serial insertion.
  - Designed the worker scaling so it could grow according to the compute resources assigned to the cluster.
  - Focused the design around sustained ingestion from many network links rather than a one-time batch job.
  - Solution can scale faster based on providing resources (CPU).
- **Risk management:** The main risk was that concurrent ingestion failures can become invisible or hard to reproduce. I had to account for memory leaks, missing data, partial batch failures, and workers failing silently. Debugging required special care: identifying which worker failed, why it failed, and whether the failure affected records, batches, or database state.
- **Result:** In a test with 10,000 network nodes, reduced insertion time from about 200–300 seconds to 2–3 seconds, measured by records inserted per second.
- **Qutwo relevance:** This is a strong Qutwo story because it shows scalable data-platform engineering under real operational constraints: high-frequency telemetry, customer-driven growth, resource-aware worker scaling, bulk ingestion, and failure analysis in a production-style pipeline.
- **Likely probes:**
  - What made database insertion the bottleneck rather than data collection or prediction?
  - How did the async worker manager distribute work across links, batches, or nodes?
  - How did you choose batch size and worker count?
  - How did you prevent duplicate writes, missing records, or partial batch corruption?
  - How did you detect which worker failed and why?
  - What database constraints, indexes, or connection limits affected the design?
  - How did cluster resources determine the safe scaling limit?
  - If you rebuilt it today, what observability would you add for worker health, batch latency, and insert throughput?

## Story 3 — MLOps model-update pipeline with data/version control

**Use when asked:** “Can you operate models in production?”, “How do you update a model after customer feedback?”, “What is your MLOps experience?”, “How do you make model training reproducible?”

- **Hook:** My MLOps work was not just deploying containers; it was building the loop that turns customer or production evidence into corrected data, retrained models, tracked performance, and redeployed applications.
- **Situation:** When customers requested an updated model version or production behavior showed model errors, we needed a disciplined way to identify what should change: labels, features, data collection, model parameters, or the training setup.
- **Challenge:** Model improvement could not be treated as a one-off notebook change. We needed versioned data, reproducible training, controlled GPU/resource usage, performance tracking, resource monitoring, and deployment pipelines for both training components and application services.
- **Approach:**
  - Owned the model-training pipeline used to update model versions.
  - Investigated update requests by validating datasets, correcting or relabeling data, adding feature engineering, and introducing new data-collection methods when the old signals were insufficient.
  - Versioned datasets and training inputs with DVC so model versions could be traced back to the data used to train them.
  - Trained models on our own cluster, using Kubeflow to manage training workflows, GPU allocation, and compute resources.
  - Used MLflow for performance tracking and model-performance management across training runs.
  - Used Grafana to monitor cluster/resource behavior during training.
  - Used Docker, Kubernetes, and Helm charts for training-model deployment components.
  - Used Jenkins CI/CD, Docker, and Helm charts for application-pipeline deployment.
- **Debugging example:** We once saw classification errors around restart versus maintenance cases. The model saw data filled with `-99`, which was a default value. I traced the issue back through the data pipeline and found two distinct cases being blurred together: when a node was shut down for a long time, the data-cleaning process marked values as `-99`; when a node restarted, data was missing temporarily and linear interpolation connected the points, which was usually more reliable. The fix was to go back to the beginning of data collection, introduce a new flag indicating whether the node was running or not, import that flag into the database, and use it later as a classification signal.
- **Tradeoffs to discuss:** reproducibility vs. iteration speed; feature engineering vs. model architecture changes; data correction vs. collecting new signals; GPU utilization vs. training reliability; deployment automation vs. controlled release; simple interpolation vs. explicitly modeling operational state.
- **Result:** Established a model-update workflow where production/customer evidence could lead to dataset corrections, new features or collection methods, versioned data, retraining on managed cluster resources, MLflow performance comparison, and redeployment through controlled CI/CD pipelines.
- **Qutwo relevance:** This maps strongly to Qutwo because hybrid AI/optimization systems need disciplined experiment management: versioned inputs, reproducible training, resource-aware compute orchestration, performance tracking, and the ability to improve models by tracing errors back to the data-generation process.
- **Likely probes:**
  - How did you decide whether to relabel data, add features, collect new data, or adjust model parameters/layers?
  - What exactly did DVC version, and how did it connect to model versions?
  - What did Kubeflow manage versus MLflow?
  - How did you monitor GPU/resource usage and training stability?
  - How did the `-99` value create classification errors?
  - Why was linear interpolation appropriate for restart cases but not long shutdown/maintenance cases?
  - How did adding a running/not-running flag improve later classification?
  - How did your training pipeline connect to the Jenkins/Docker/Helm application deployment pipeline?

## Story 4 — Thesis/Bell Labs: intent-based inference for teleoperation networks

**Use when asked:** “Do you have research experience?”, “How do you approach optimization problems?”, “Tell me about algorithms/simulation,” “Have you combined ML with network/resource allocation?”

- **Hook:** My thesis asked a practical research question: can a network perform better if it understands a robot’s likely intent before the robot actually asks for service?
- **Problem:** Teleoperation systems need very low latency and high reliability. Remote-controlled robots continuously require control data, and machines in the environment may need processing data from an edge/cloud server. If the network waits until every request arrives, robots can spend extra time idle while data is transmitted.
- **Core idea:** Treat a moving robot’s “intent” as its next target machine/destination. If we can predict that destination from partial trajectory data before the robot arrives, the network can proactively register the expected machine-data request and allocate resources earlier.
- **Prediction model:** I used an RNN-style model, specifically GRU layers, to predict the robot’s destination from spatial-temporal trajectory data. The thesis reports up to **99.8% destination-prediction accuracy** under the simulated setup, while also studying how accuracy drops when the prediction is made earlier.
- **Network optimization:** The prediction was not the end goal. I integrated it into a scheduling and matching scheme where robot/machine requests are matched with base stations. The algorithm balances two competing needs: reducing robot waiting time while maintaining reliability constraints for robot control packets.
- **Simulation setup:** Because industrial teleoperation datasets are hard to obtain and often confidential, I built a simulated smart-factory-like environment: multiple robots, fixed machines, base stations, an edge cloud, moving obstacles, robot trajectories generated with MPC, and multiple data streams. The main simulated configuration included 20 robots, 8 machines, 4 base stations, and changing machine packet sizes/workloads.
- **Key result:** Adding ML-based prediction could reduce robot waiting time significantly when the network had enough spare capacity, with nearly 100% waiting-time reduction in the best scenario. For overloaded networks, the benefit dropped sharply and could even become counterproductive because wrong predictions create redundant requests.
- **What I learned:** The important result was not simply “ML improves networks.” The more mature conclusion was: ML helps when prediction accuracy, prediction horizon, and network capacity align. If the system is overloaded, wrong predictions add extra traffic and hurt performance. So the design needs workload-aware decision logic, not blind ML integration.
- **Qutwo relevance:** This is a strong Qutwo story because it combines AI prediction, optimization, simulation, scheduling, resource allocation, and honest analysis of when an advanced algorithm helps or hurts. That maps well to hybrid AI/optimization work where the hard part is not just building a model, but knowing when the model should influence system decisions.
- **Likely probes:**
  - What did “intent” mean in your thesis?
  - Why did you use GRU/RNN for destination prediction?
  - How did prediction horizon affect accuracy and system performance?
  - What exactly did the scheduling/matching algorithm optimize?
  - How did you maintain reliability while reducing waiting time?
  - Why can ML make the system worse under high workload?
  - What would you change if you rebuilt the simulator today?

## Story 5 — Human-AI workflow and agentic coding harness

**Use when asked:** “How are you using AI tools?”, “How do you improve team productivity?”, “Can you build AI-native workflows?”

- **Hook:** I do not treat AI as a chatbot add-on; I design workflows where humans and AI share context, constraints, and verification loops.
- **Situation:** Teams needed faster code and knowledge production without sacrificing quality, security, or performance.
- **Challenge:** The risk was generating more output but losing trust, maintainability, or compliance.
- **Approach:** I designed systematic workflows for teammates and agentic AI on Ericsson Web Services, plus human-AI data workflows at Frontier Leader Institute that integrated recordings, forms, feedback, and operational inputs.
- **Tradeoffs to discuss:** autonomy vs. review; speed vs. security; context richness vs. information overload.
- **Result:** Reported 2x speed in producing same-quality code at Ericsson and up to 5x employee productivity at FLI.
- **Qutwo relevance:** Qutwo appears to value applied AI that delivers immediate enterprise value while building toward deeper technical capability.
- **Likely probes:**
  - How did you verify AI-generated code quality?
  - What safeguards prevented security or performance regressions?
  - What context did agents need to be useful?
  - How would you adapt this to research teams working on AI/optimization?

## Story 6 — Commercially useful computer vision/OCR under tight delivery

**Use when asked:** “Have you delivered fast?”, “Tell me about business impact,” “How do you work with customers?”

- **Hook:** Early in my career, I learned that a technically good model only matters if it solves a customer problem quickly enough to be useful.
- **Situation:** Nexttech needed ML enhancements for OCR and visual detection.
- **Challenge:** Deliver useful accuracy and business value under time pressure.
- **Approach:** Implemented ML to enhance OCR to 90% accuracy, delivered object/face detection to 95% accuracy, and led another teammate.
- **Result:** OCR-related solution sold for $10,000 in under one month of work.
- **Qutwo relevance:** Customer-value mindset; ability to convert applied ML into a concrete business outcome.
- **Likely probes:**
  - What data was available and how did you label/validate it?
  - Why was 90%/95% sufficient or insufficient?
  - What would you improve now with current ML tools?

## Story 7 — Cross-functional leadership under ambiguity

**Use when asked:** “How do you lead?”, “How do you work across disciplines?”, “How do you handle ambiguity?”

- **Hook:** My pattern is to clarify the problem, build the minimum reliable system, and align people around the operating workflow.
- **Situation:** Across Ericsson, FLI Vietnam, and earlier backend projects, I worked with engineers, product stakeholders, operations teams, international partners, and customers.
- **Challenge:** Stakeholders often needed outcomes, not just technical components.
- **Approach:** Translate between business goals, data realities, and engineering constraints; define workflows; build systems that reduce coordination cost.
- **Result:** Examples include AI-native operating environment at FLI, cross-functional AI solution delivery at Ericsson, and leading a 3-person backend team at RikkeiSoft.
- **Qutwo relevance:** Qutwo explicitly describes interdisciplinary collaboration and forward-deployed scientists working on client problems.
- **Likely probes:**
  - How do you handle disagreement between researchers and product/customer needs?
  - How do you decide what not to build?
  - How do you communicate uncertainty?

## Honest gap story — Quantum computing

**Use when asked:** “Do you know quantum computing?”, “Why Qutwo if you are not a quantum specialist?”

- **Positioning answer:** I should be honest: my strongest experience is not direct quantum algorithm research. My strongest experience is applied ML, MLOps, optimization-adjacent scheduling/simulation, and production systems. That is still relevant because Qutwo's near-term value appears to involve classical AI, optimization, data pipelines, and hybrid roadmaps while quantum capability matures. I would contribute immediately on ML/platform/customer implementation work while deliberately ramping on quantum concepts such as QAOA, VQE, noise models, error mitigation, and hybrid workflow orchestration.
- **Do not overclaim:** Do not say you have built quantum systems unless true.
- **Turn the gap into strength:** Emphasize learning speed, humility, and ability to bridge research into deployable systems.

## Top Qutwo-aligned themes to emphasize

1. **Production over prototype:** You can move ML beyond experiments into monitored, reproducible systems.
2. **Optimization mindset:** Scheduling, latency/reliability tradeoffs, pipeline bottlenecks, and scalable insertion.
3. **Research-to-implementation bridge:** Bell Labs + Ericsson show both exploratory and practical delivery.
4. **Client-first technical communication:** You can translate complex systems into operational value.
5. **Interdisciplinary collaboration:** Data scientists, network architects, product teams, operations, business partners.
6. **Humility in frontier domains:** Strong learning posture for quantum while contributing immediately in AI/MLOps.

## Questions to ask Kaj-Mikael / interviewer

- “How does Qutwo currently decide whether a customer problem should be solved with classical AI, quantum-inspired optimization, or a longer-term quantum roadmap?”
- “For Qutwo OS, what are the hardest production challenges today: workload orchestration, data pipelines, monitoring, customer integration, or algorithm selection?”
- “How do research teams and forward-deployed engineers collaborate when customer value is needed quickly but the research path is uncertain?”
- “For this role, what would a strong first 90 days look like?”
- “Where would my MLOps and applied ML background create the most immediate leverage?”

## Weak spots to prepare before the interview

- Refresh optimization framing: objective functions, constraints, scheduling, tradeoff curves.
- Prepare a clean technical diagram verbally for the Ericsson MLOps stack.
- Prepare a clear explanation of the 100x pipeline result with measurement method.
- Learn enough quantum vocabulary to ask intelligent questions without overclaiming: QAOA, VQE, quantum-inspired optimization, QPU modalities, noise models, hybrid orchestration.
- Prepare one concise answer for “Why Qutwo?” grounded in production AI + frontier computing.

## Best 3 stories if time is short

1. **100x time-series pipeline** — strongest measurable engineering proof.
2. **Ericsson production ML/MLOps** — strongest role-fit proof for applied AI systems.
3. **Bell Labs RNN + scheduling research** — strongest bridge to research, simulation, and optimization.


## Best questions to ask

1. “How does Qutwo decide whether a customer problem should be solved with classical AI,
    quantum-inspired methods, or a longer-term quantum approach?”
    Shows you understand their classical → hybrid → quantum positioning.
2. “For Qutwo OS, what are the hardest production challenges right now: orchestration,
    data pipelines, monitoring, customer integration, algorithm selection, or
    reliability?”
    Good fit with your MLOps/platform stories.
3. “What does ‘moving beyond PoCs’ mean in practice for Qutwo customers? What usually
    blocks production adoption?”
    Qutwo says Qutwo OS aims to move beyond PoCs into production-grade systems.
4. “How do research teams and customer-facing engineers work together when a solution
    needs both exploratory research and practical implementation?”
    Strong because their AI Researcher/Engineer role mentions both research and customer
    value.
5. “For this role, what would success look like in the first 90 days?”
    Simple, direct, always useful.
6. “Where would my background in production ML pipelines, MLOps, and network/resource
    optimization create the most immediate value for the team?”
    Lets them map you into the role.
7. “How do you measure whether a quantum-inspired or hybrid approach is actually better
    than a strong classical baseline?”
    Very good technical maturity question. It mirrors your thesis insight: ML/advanced
    methods help only under the right workload conditions.

## If speaking with Kaj-Mikael / technical interviewer

Ask:

> “When evaluating candidates, do you value deeper specialization in quantum methods, or
> the ability to bridge AI research, optimization, and production systems?”