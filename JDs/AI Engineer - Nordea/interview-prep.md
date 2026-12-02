# Interview prep: AI Engineer at Nordea

Job 6158 · AI & Change, Personal Banking · Prepared 6 November 2026

## Start here

Your strongest positioning: **I build and operate useful AI systems, including deployed agents, and take responsibility for their pipelines, monitoring and governance.** Lead with the Ericsson CI/CD agents, then production ML ownership. Your earlier KYC work gives you relevant financial-domain context.

Your largest fit gap is the JD's three years of Power Platform experience. The application notes explicitly confirm no Microsoft-related experience. Be direct about this; explain the engineering experience you bring and ask how much of the role requires independent Power Platform delivery immediately.

This preparation uses the saved JD, tailored CV section sources and cover letter. The current master resume supplies two explicitly labelled supplementary examples below. The submitted attachment has not been recovered: the local CV lists dylann.pham.96@gmail.com, while you report the invitation arrived at hoangdungpham0703@gmail.com. These materials match the role and recruiter, but that does not establish the exact submitted file.

The invitation names Iulia and Antonio. Iulia's email matches the JD contact. Antonio's role, interview length, interview stages and technical-test format are unconfirmed. The invitation is an invitation to discuss your background; prepare for both motivation and technical follow-ups without assuming a coding round.

## Role analysis

| What they may test | JD evidence | Your evidence and boundary |
| --- | --- | --- |
| Agent delivery that improves daily work | Build and maintain agents for business processes | Deployed CI/CD agents, approximately 70 colleagues, threefold more issues identified and resolved |
| Microsoft implementation skills | Power Automate, Copilot Studio, Azure; three years of Power Platform | Confirmed gap; avoid implying Bedrock experience equals Microsoft proficiency |
| Production engineering | Python/Java, APIs, CI/CD, Docker, Kubernetes | Python, Go/gRPC, Jenkins, Docker/Kubernetes; Java and Bitbucket unestablished |
| Generative AI and retrieval | Prompt engineering, RAG, vector databases, MCP | Bedrock, LLM APIs, structured handoffs; limited LangChain/LangGraph/RAG; named vector stores and MCP unestablished |
| Safe, observable operation | Testing, guardrails, monitoring, compliance | Monitoring and third-party governance; specific GenAI evaluation suites unestablished in application |
| Business collaboration | Business users, risk managers, product leads | Engineering stakeholder work, FLI workflows, earlier KYC; bank-specific risk ownership unestablished |

Question likelihood below is a prediction based on the JD and invitation, not a disclosed Nordea interview rubric.

## Tell me about yourself

### Opening version: approximately 90 seconds

“I'm a machine learning engineer at Ericsson, based in Helsinki. My work combines production ML, platform operations and agentic workflows. I own data and training pipelines and deploy models for networking applications, including weather detection that supports proactive maintenance.

“More recently, I've deployed connected agents that monitor CI/CD pipelines, investigate failures and recommend solutions. The tooling supports approximately 70 colleagues, and we saw a threefold increase in issues identified and resolved. I also designed a multi-agent build workflow using Amazon Bedrock and LLM APIs with structured context handoffs.

“A large part of my contribution is making systems maintainable: Docker and Kubernetes delivery, Jenkins, reproducibility with MLflow and DVC, monitoring, and third-party governance. Earlier, I worked on KYC using manipulated-image detection and voice recognition, so I have some relevant financial-domain experience too.

“This role interests me because it connects agent engineering with improvements to people's everyday work. My strongest contribution would be production engineering and operational ownership. I also want to be clear that I haven't worked professionally with Microsoft's Power Platform; that would be a learning area for me.”

Use the motivation wording only if it reflects your actual reasons. For a two-minute version, add one concrete CI/CD example from Story 1 and explain your personal contribution.

### Fifteen-second version

“I build production ML and agent workflows at Ericsson, combining Python, deployment, monitoring and governance. I'd bring that operational experience to business-process AI at Nordea, while developing the Microsoft platform skills this role needs.”

## Predicted questions and answer direction

### High probability: prepare thoroughly

1. **Walk us through an agent you deployed.** Use Story 1. Explain trigger → inputs → investigation → tool boundary → recommendation → human decision. Identify exactly which parts you built and what the model did. Do not invent autonomous remediation.
2. **How were the threefold improvement and 70 users measured?** Separate supported population from active adoption. Supply the actual baseline, time window, issue definition, data source, duplicate handling and attribution limits. The CV does not provide those details.
3. **What Power Automate and Copilot Studio experience do you have?** Use the direct gap answer below. Do not describe an intended learning project as completed work.
4. **How would you take an agent from prototype to production?** Use the hypothetical design walkthrough below, then connect deployment and monitoring to Story 4 and governance to Story 5.
5. **Tell us about your RAG experience.** State that it is limited. Explain structured task-context handoffs you actually used; distinguish them from advanced retrieval and measured retrieval quality.
6. **Why Nordea and why this team?** Connect agent delivery to business-process improvement, production responsibility and your KYC background. Use the official research notes as context, not as a claim about this team's roadmap.
7. **Describe a difficult technical problem.** Use Story 3 for concurrency, or supplementary Story 9 for data diagnosis. Expect detailed questions on correctness and validation.
8. **How do you work with business or domain experts?** Use Story 6, Story 8, or supplementary Story 9. Explain how you turned unclear needs into something people could review.
9. **What did you personally own?** Distinguish ownership, co-development and contributor coordination. A seven-person team is not evidence that seven people reported to you.
10. **What did you learn from something going wrong?** The application does not document a personal mistake. Use a real incident with your decision, consequence and changed practice; see the unfinished failure prompt below.

### Medium probability

- How do you decide between a deterministic workflow and an LLM agent?
- How would you evaluate an internal banking assistant?
- What happens when retrieved documents conflict or access is revoked?
- How do you make tool calls safe and prevent duplicate actions after retries?
- What is your experience with Java, MCP, Terraform, SageMaker or Bitbucket?
- How do you manage latency, cost, retries and unavailable model providers?
- Why are you considering leaving Ericsson? How does your parallel FLI role fit?
- What would you deliver in your first 90 days?
- What is your availability, notice period and compensation expectation?

## STAR story bank

These are evidence-backed outlines, not invented complete incident histories. Expand each to 90–120 seconds with the actual sequence, one decision, one tradeoff and the requested details. The short versions are deliberately brief; add concrete details to reach 45–60 seconds. Bracketed requests are preparation tasks, not facts to recite.

### 1. CI/CD agents used by engineering colleagues

**Use for:** Agent delivery, initiative, adoption, measurable impact.

- **S:** At Ericsson, CI/CD pipelines required monitoring and failure investigation.
- **T:** You deployed connected agents to support that workflow.
- **A:** The agents monitor pipelines, investigate failures and recommend solutions. The current master also records notifications and trouble-report logging. Explain your own implementation and how colleagues acted on outputs.
- **R:** Tooling supports approximately 70 colleagues and increased identified and resolved issues threefold.

**Short version:** “I deployed connected agents around our CI/CD workflow to monitor pipelines, investigate failures and recommend solutions. The tooling supports roughly 70 colleagues, and identified and resolved issues increased threefold. My contribution was [actual components and ownership]. The important operational detail was [real example of how a colleague used the output].”

**One-liner:** “I deployed CI/CD investigation agents supporting about 70 colleagues, with threefold more issues identified and resolved.”

**Prepare:** Architecture, model/provider actually used for this system, tools, failure handling, permission scope, one misleading output, user feedback, baseline and measurement window. Do not assume the multi-agent build workflow and CI/CD agents were the same system.

### 2. Multi-agent build workflow

**Use for:** Agent orchestration, context management, design choices.

- **S:** Build tasks required context to move between agent steps.
- **T:** You designed a multi-agent build workflow.
- **A:** Used Kiro, Amazon Bedrock and LLM APIs for structured task-context handoffs. Explain the real division of responsibilities and handoff contents.
- **R:** A designed workflow with structured handoffs; the tailored CV does not establish a separate speed or accuracy metric for this project.

**Short version:** “I designed a build workflow using Kiro, Bedrock and LLM APIs, with structured context passed between agents. I'd explain what each step needed, how the next step received the relevant task state and why the extra orchestration was useful. I would distinguish the workflow's demonstrated behavior from any performance improvement I haven't measured.”

**One-liner:** “I designed structured handoffs for a multi-agent build workflow using Bedrock and LLM APIs.”

**Prepare:** One actual handoff artifact, stale-context handling, failed-step recovery, why multiple agents rather than one workflow, and the limits of your RAG implementation.

### 3. Making time-series insertion 100x faster

**Use for:** Performance engineering, debugging, quantified achievement.

- **S:** Ericsson work included inserting time-series network data.
- **T:** Improve insertion performance.
- **A:** Introduced concurrent processing. Describe the actual bottleneck, partitioning and concurrency mechanism.
- **R:** Data insertion became 100x faster for the measured workload.

**Short version:** “I improved time-series network-data insertion by introducing concurrent processing. The measured insertion workload became 100 times faster. I'd walk through the original bottleneck, how I selected concurrency and how I verified the resulting data. I would keep that claim scoped to insertion rather than overall ML performance.”

**One-liner:** “I used concurrent processing to make a measured network-data insertion workload 100x faster.”

**Prepare:** Before/after duration, records and hardware, database, threads/processes/async actually used, saturation, ordering, duplicates and correctness checks. Never invent the original runtime.

### 4. Owning production ML and its operations

**Use for:** End-to-end ownership, reliability, MLOps.

- **S:** A networking product uses ML, including weather detection supporting proactive maintenance.
- **T:** Own model features and data/training pipelines through deployment.
- **A:** Work with TensorFlow/PyTorch models and maintain Docker/Kubernetes delivery, Jenkins and Kubeflow pipelines; use MLflow/DVC for reproducibility and Grafana/Prometheus for cluster monitoring. Specify which tools applied to the selected example.
- **R:** Production ML delivery supporting maintenance decisions; no accuracy, uptime or downtime reduction is established in the tailored CV.

**Short version:** “My work spans the model and the infrastructure needed to run it. For a weather-detection application, I own pipeline and production ML responsibilities. Alongside deployment, I maintain reproducibility and monitor the supporting clusters. I'd show one release path and one operational decision to explain my ownership.”

**One-liner:** “I own production ML features and pipelines, including a deployed weather-detection application.”

**Prepare:** Actual target/labels, train/test split, metrics, class imbalance, deployment path, artifact versions, rollback and model monitoring versus infrastructure monitoring.

### 5. Governance as part of delivery

**Use for:** Responsible AI, dependency management, documentation.

- **S:** Ericsson releases operate under internal AI-security, GDPR and third-party requirements.
- **T:** Own third-party governance across Python codebases.
- **A:** Run agentic workflows in an Artifactory-controlled environment and align releases with internal requirements; review code and documentation.
- **R:** Governed release work is documented; there is no measured reduction in incidents or bank-specific compliance responsibility in this application.

**Short version:** “I own third-party governance across Python codebases and work within an Artifactory-controlled environment. That has made dependency controls and release documentation part of my engineering responsibilities. I'd explain one dependency or release decision and the reviewers involved, without presenting that as banking regulatory expertise.”

**One-liner:** “I treat dependency governance and release documentation as part of production ownership.”

**Prepare:** One real dependency decision, approval process, your authority and what changed. Distinguish organizational controls from controls you personally implemented.

### 6. Human–AI knowledge workflow at FLI

**Use for:** Business-process improvement, stakeholder needs, adoption.

- **S:** Work involved recordings, forms and participant feedback.
- **T:** Restructure these inputs into a usable human–AI workflow.
- **A:** Reworked information flow and designed cloud infrastructure for AI processing and chatbot deployments.
- **R:** Enabled up to 5x employee productivity as stated in the CV; the affected task and measurement method need clarification.

**Short version:** “At FLI, I restructured recordings, forms and participant feedback into a human–AI knowledge workflow and designed the supporting cloud infrastructure. The CV records up to five times employee productivity. I'd qualify that with the exact task and measurement rather than imply every employee's work improved fivefold.”

**One-liner:** “I redesigned an information workflow around human–AI collaboration, with up to 5x productivity in the reported scope.”

**Prepare:** User task, before/after effort, pilot size, adoption obstacle, permissions and human review. Explain your actual time commitment alongside Ericsson without inventing an arrangement.

### 7. KYC and financial-crime prevention

**Use for:** Domain relevance, applied ML, business stakes.

- **S:** Nexttech work included KYC and bad-credit loan screening.
- **T:** Build ML components supporting verification and screening.
- **A:** Worked on edited-image detection, voice recognition and statistical evaluation of customer financial balances.
- **R:** Delivered components supporting these use cases; fraud reduction, false-rejection rates and regulatory approvals are not documented.

**Short version:** “At Nexttech, I built KYC components using edited-image detection and voice recognition, supporting financial-crime prevention and loan screening. That gives me practical context for verification problems. I'd explain the model's output and the downstream decision, and keep my responsibility separate from policy or final lending decisions.”

**One-liner:** “I have earlier hands-on KYC experience with manipulated-image detection and voice recognition.”

**Prepare:** Your exact component, evaluation method, class imbalance, false positives/negatives, deployment and decision ownership. Keep the $10,000 Nexttech solution distinct from the separate $5,000 identity-document project in the cover letter unless you can establish their relationship.

### 8. Technical coordination without overstating management

**Use for:** Leadership, collaboration, ownership.

- **S:** Ericsson delivery involves a seven-person team and wider technical stakeholders.
- **T:** Own training-pipeline features and primary CI operations.
- **A:** Coordinate contributors, review code/documentation and work with data scientists, architects and product teams.
- **R:** Maintained team delivery responsibilities; no specific conflict resolution or quantified leadership outcome is recorded in the tailored CV.

**Short version:** “I own training-pipeline features and primary CI operations in a seven-person team. I coordinate contributors and review code and documentation while working with data scientists, architects and product colleagues. For a leadership question, I'd use one real decision where I aligned those perspectives and explain the outcome.”

**One-liner:** “I combine feature ownership and CI operations with contributor coordination and review.”

**Prepare:** One disagreement, competing constraints, your decision, who approved it and what happened. Do not substitute a generic collaboration description for an actual event.

### 9. Supplementary: diagnosing disputed model predictions

**Source:** Current master resume, not the tailored application snapshot. This is additional current evidence, not something assumed to be in the submitted CV.

**Use for:** Ambiguity, domain collaboration, model debugging, incomplete evidence.

- **S:** Customer-facing colleagues raised an unclear false-alarm complaint involving approximately 80 disputed network links.
- **T:** Turn the complaint into reviewable evidence and improve the training-data process.
- **A:** Built comparison charts for model predictions and engineer selections, coordinated domain review, retained uncertain periods as unlabelled, and investigated absent deployment conditions, incorrect class assignments and out-of-order historical features. Contributed corrections, regenerated data and added per-link dataset splits.
- **R:** Established a one-to-two-week production-data-to-training cycle. Customer-facing improvement remains subject to comparison with the production model.

**Short version:** “I worked with our customer-facing team on disputed network predictions. Rather than treating every complaint as a confirmed model error, I made examples reviewable by domain engineers and preserved uncertain periods as unlabelled. I investigated data and feature issues and contributed corrections and new dataset splits. The process now supports a one-to-two-week data-to-training cycle; I wouldn't claim improved customer results before the production comparison.”

**One-liner:** “I turned ambiguous false-alarm reports into expert-reviewed training evidence without forcing uncertain labels.”

**Prepare:** Which actions were yours, one concrete data fault, why per-link splits were chosen and what leakage they prevent, and current evaluation status.

### 10. Supplementary: controlling agent tool execution

**Source:** Current master resume, not the tailored application snapshot.

**Use for:** Agent security, architecture boundaries, operational control.

- **S:** Agent-assisted workflows can request actions against internal resources.
- **T:** Keep model requests within explicitly permitted execution boundaries.
- **A:** Use reviewed command templates chosen by identifier and typed parameters. Assemble command text in code. An execution layer outside model context operates under a fixed-permission service identity and checks tools, arguments, resource scope and caller permissions.
- **R:** A concrete execution boundary is documented. No incident reduction, formal certification or claim of complete protection is established.

**Short version:** “For controlled agent execution, I use reviewed template identifiers and typed parameters rather than treating model-generated command text as executable authority. The execution layer separately checks permissions and scope under a fixed service identity. I'd describe one actual allowed request and one rejected request, then explain the residual risks.”

**One-liner:** “I keep action authorization in an execution layer outside the model context.”

**Prepare:** Template selection, argument validation, caller identity, policy enforcement, audit record, escalation and one real rejection. Do not assume these controls covered every agent in Story 1.

## Answers to difficult questions

### “We need three years of Power Platform. How do you meet that?”

“I don't meet that specific experience requirement. I haven't worked professionally with Power Automate, Copilot Studio or Azure. My relevant experience is deployed agent workflows, Python integration, CI/CD, Kubernetes and operational governance. I would need to learn your Microsoft implementation stack. How is the work divided between Power Platform delivery and custom AI engineering, and what would I need to own independently at the start?”

Do not promise a learning timeline before understanding their environment. An invitation does not establish that the requirement has been waived.

### “How deep is your RAG experience?”

“My hands-on RAG experience is limited. I have worked with generative AI and structured context handoffs in agent workflows using Bedrock and LLM APIs. I wouldn't describe myself as an advanced retrieval specialist or claim experience with a particular vector database unless I can give you the concrete implementation.”

Then describe what was actually retrieved, from where, how it was selected and whether quality was evaluated. Structured context passing alone does not prove a full retrieval system.

### “Do you know Java, MCP, Terraform, SageMaker or Bitbucket?”

Name only the technologies you can substantiate. Your application supports Python, Go, JavaScript, APIs, Jenkins and Bedrock. JavaScript is not Java; Bedrock does not establish SageMaker experience. A useful answer is: “I haven't used [tool] professionally. My closest relevant work is [real example]. I'd first understand how your team uses it before choosing a learning task.”

### “Why leave Ericsson?”

Draft, only if true: “I've built strong experience in production ML and platform operations at Ericsson. I'm interested in applying that experience more directly to business-process AI, with close feedback from the people using it. This role brings agent delivery and operational responsibility together in a domain I would like to develop further.”

### “Tell us about a failure or weakness.”

The source documents do not establish a personal mistake, a recovery incident or a personal weakness. Complete this from memory: “I decided [X] because [reason]. That caused [specific consequence]. I took responsibility by [action]. We recovered through [action]. I changed [practice], and later verified that change through [evidence].”

Story 9 supports a technical diagnosis example, but it does not establish that you caused the original problem. Do not turn it into a personal failure without the facts.

### “What would your first 90 days look like?”

Proposed approach, dependent on the team's priorities:

- **Days 1–30:** Understand one business process, users, platform standards, data/access constraints and release process. Shadow a Power Platform delivery and agree a measurable use case.
- **Days 31–60:** Deliver a bounded pilot with an experienced platform colleague, a clear human review path and an agreed evaluation set.
- **Days 61–90:** Review quality and user outcomes, address failures, document ownership and support, and decide with the team whether to expand.

Avoid promising production deployment or regulatory approval on a fixed schedule.

## Technical design practice: an internal banking assistant

This is a hypothetical answer, not a description of a system you have built or Nordea's architecture. It gives you a structure for a design discussion without assuming a specific current Microsoft API.

**Prompt:** “Design an assistant that helps employees answer process questions and prepare a service request.”

1. **Clarify the job.** Who uses it, which process, what data, what decisions, and which actions can it take? Start with retrieval and draft preparation. Agree a baseline such as task completion time and correct resolution rate.
2. **Choose the simplest workflow.** Use deterministic logic for fixed rules and approvals. Use an LLM where language interpretation or summarisation provides value. Add multiple agents only when their separation has a measurable benefit.
3. **Separate components.** User interface → authenticated application → permitted retrieval → model → validated tool request → execution service. In a Power Platform environment, first learn how the team's existing components implement these responsibilities.
4. **Respect access at retrieval time.** Retrieve only information the user may access, preserve source metadata and freshness, and handle conflicting or missing documents. Retrieved content is evidence, never authority to expand permissions.
5. **Control actions independently.** Constrain tool interfaces, validate types and resource scope, enforce caller permissions outside the model, and require human approval for selected actions. Make writes idempotent so retries do not create duplicates.
6. **Evaluate before release.** Propose a representative dataset reviewed by process experts: normal requests, ambiguous cases, outdated/conflicting sources, denied access, malicious instructions in retrieved content and tool failures. Assess correctness, groundedness, appropriate abstention, task success, unsafe actions, latency and cost. Agree thresholds with owners rather than inventing universal targets.
7. **Plan operation.** Version application, prompts, retrieval configuration and model settings; monitor quality and operational failures; protect logs from unnecessary sensitive content; provide rollback, escalation and a support owner. Explain how you would validate changes after deployment.

**A concise spoken answer:** “I'd first define one employee task and its allowed actions. I'd build a bounded workflow with permission-aware retrieval and independently authorised tools, then evaluate it on expert-reviewed examples and failure cases. I'd release gradually with human review, monitoring and rollback. My production experience helps with that operational design; I'd work with the team's Power Platform specialists on the platform implementation.”

**Follow-ups to practise:** Why retrieval rather than fine-tuning? What if the source is wrong? What if the user lacks permission? What if an approved action times out after succeeding? How would you distinguish model quality from retrieval quality? What evidence would justify adding an agent?

## Questions to ask Iulia and Antonio

Choose three or four based on what the conversation has already answered.

**For Iulia / the hiring manager:**

1. “Which Personal Banking processes are the first priorities for this hire, and how will you measure improvement?”
2. “How much of the work is Power Automate and Copilot Studio delivery versus Python services and custom AI engineering?”
3. “What would you want this person to own independently in the first three months?”
4. “Where do projects most often need help between a promising prototype and dependable daily use?”

**For Antonio / a technical discussion, if that is his role:**

1. “How are agent actions reviewed and authorised, and who owns the evaluation before release?”
2. “How do business experts contribute test cases and feedback after deployment?”
3. “How are responsibilities shared across this team, platform engineers, security and risk colleagues?”

**Before closing:** “Is there any part of my experience you'd like me to clarify?” and “What are the next steps, including any technical assessment?”

## Company research notes

Official sources checked on 6 November 2026. These establish company context, not this team's exact roadmap or interview rubric.

- **Recruitment:** Nordea says interviews assess competencies, skills, motivation and values. Its general process typically involves one to three interviews, with work-related assessments for some positions, and its corporate language is English. Prepare to explain ownership and how your past experience adds value. This does not confirm the number of rounds for your application. [How Nordea recruits](https://www.nordea.com/en/careers/how-we-recruit)
- **Responsible AI adoption:** A 13 July 2026 article reports that over 95% of employees had completed responsible and safe GenAI training. It describes Personal Banking adviser training and ambassador programmes, and stresses human judgement, oversight and accountability. A useful interview connection is that deployment succeeds when employees can use the system responsibly, not just when the model works in a demonstration. [Creating value with responsibility: building AI skills](https://www.nordea.com/en/news/creating-value-with-responsibility-this-is-how-we-build-ai-skills)
- **Strategy:** Nordea's 2026–2030 strategy connects technology, data and AI with customer offerings, efficiency and security, with applications including fraud detection, virtual assistants and code development. Connect your engineering work to useful process outcomes rather than claiming this team works on every listed application. [Nordea's strategy](https://www.nordea.com/en/about-us/our-strategy)

**A possible “Why Nordea?” addition, if it reflects your motivation:** “I read about your responsible-AI training and the work to help Personal Banking advisers use AI. That interests me because my experience is with systems people need to use in daily work. I'd like to understand how this team turns that wider adoption effort into specific agent use cases and measurable benefits.”

## Claims to keep precise

- Approximately 70 colleagues supported does not establish 70 active daily users.
- Threefold identified/resolved issues does not establish threefold reliability, speed or revenue.
- 100x insertion performance does not establish 100x faster training or inference.
- Up to 5x productivity needs a named task and measurement scope.
- Monitoring clusters does not establish a GenAI evaluation or safety-testing suite.
- Governance experience does not establish bank-specific regulatory authority.
- Avoid implying advanced RAG, vector-store expertise or Microsoft proficiency.
- Use anonymised examples and describe mechanisms without exposing employer data.

## Practice and logistics

**First practice session, 45 minutes:** Record the opening pitch (5 minutes); rehearse Stories 1, 3 and 9 with follow-ups (15); practise the Power Platform and RAG gap answers (5); speak the design walkthrough (10); choose four questions and review the invitation details (10).

**Mock interview, 30 minutes:** Introduction (2); agent architecture and ownership (6); metric challenge (3); Power Platform fit (3); production design (6); domain collaboration or real failure (5); your questions (5). After each answer, assess: Did I answer the question, separate my contribution, provide evidence, and stay within two minutes unless invited to go deeper?

**Before the day:** Confirm the actual calendar date, time zone, duration, meeting link or location and requested materials. The supplied email text does not contain the proposed time. Do not assume the signature's office address is the interview venue. Check camera/audio or travel route; keep your CV, three story outlines and questions available.

**Still to fill from memory:** Metric baselines and windows; one genuine failure; one disagreement and resolution; notice period; actual reason for moving; FLI time commitment; preferred contact email. No employer email or application record has been changed.

**After the interview:** Draft a short thank-you referencing a real topic discussed and your relevant contribution. Send it yourself or explicitly authorise sending later; this preparation does not send messages.
