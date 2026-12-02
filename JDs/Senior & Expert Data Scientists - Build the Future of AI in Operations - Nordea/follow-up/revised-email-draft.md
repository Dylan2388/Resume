# Revised email draft — 7 October 2026

Not sent. Based on the candidate's pasted answers, not a direct Gmail read. Q1 describes the new operational feedback/retraining capability, not authorship of the original classifier. The model comparison and customer-facing improvement remain pending, as stated in Q6. Confirm that this is the intended example for the question's “idea to production” requirement; otherwise use a different, completed application.

---

Dear Kinga,

Thank you for the questions. My answers are below.

## 1. An AI application I took from idea to production

The application I proposed and built was a human-in-the-loop feedback and retraining workflow for an existing production classifier in a transport network management product. The classifier uses microwave-link measurements to distinguish rain fade, multipath interference, physical obstructions, and normal operation.

A customer reported frequent alarms that field engineers could not substantiate. Nothing had crashed, but repeated false alarms risked undermining trust in the feature. The training data came from an older operating context, and there was no completed path for bringing production data back into training.

I designed and implemented the ingestion and processing pipeline, web-based labelling tool, training-format converter, and dataset preparation. I also manage training and validation runs in our AI cluster. The data was too large to hold in memory, so I used streaming and decompression rather than loading everything at once.

Domain engineers provide the expert labels. The tool plots link measurements alongside model predictions and engineer selections, making disagreements visible. We leave uncertain periods unlabelled rather than forcing a diagnosis.

The completed outcome is a working feedback pipeline: production data can now enter the training workflow within one to two weeks. That is the operational improvement I can substantiate today. Comparison of the retrained model against the production model is still pending, so I would not yet claim a measured reduction in customer false alarms.

## 2. Delivering a proof of concept in two weeks

AI assistance can accelerate implementation, but it cannot decide what success means. I would establish that with the stakeholder first.

**Days 1–2:** Agree on one use case, a stakeholder who will judge the results, and representative examples. Measure the current process or a simple rule-based baseline, then agree on the minimum useful improvement, acceptable failure rates, and cost ceiling. Escalate data-access or approval blockers immediately.

**Days 3–4:** Build one complete, narrow workflow in an approved environment, reusing existing authentication and access controls. If real data cannot be approved in time, use approved synthetic examples and state which conclusions they cannot support.

**Days 5–6:** Evaluate with the stakeholder. For question answering, I would measure correctness, coverage, and inappropriate answers where the system should have declined. For classification or forecasting, I would use per-class precision and recall or error against a naive baseline. I would inspect failure cases to understand what to change.

**Days 7–10:** Address the most important failures and present the results, limitations, latency, and estimated cost per completed task, including review effort. Proceed to a controlled pilot only if the agreed thresholds are met and no critical data or security blocker remains; otherwise narrow the scope or stop.

I would leave out a polished interface, broad integrations, autonomous actions, and large-scale optimization—not safe data handling or evaluation.

## 3. Differences between a successful prototype and a successful production system

**First, dependable and bounded behavior rather than best-case performance.** A prototype demonstrates feasibility; production must handle real inputs and fail safely. In our agent service, the model selects a reviewed command template by identifier and typed parameters, and code assembles the command. The question is not only whether it selects the right action, but also how tightly the possible actions are bounded.

**Second, ongoing operation rather than a successful demonstration.** Production needs monitoring, rollback, and a named owner. Many failures I have investigated originated in data and surrounding software rather than the model. I would also agree on latency, availability, and cost expectations, including inference, human review, maintenance, and support.

**Third, governed use within a real workflow.** Our service uses a fixed-permission identity and checks authorization before actions run. A service account must not become a route around the caller's permissions: actions need to satisfy caller, service, and resource restrictions. Users also need to understand the system's limitations, retain a safe manual route, and have a way to report problems after launch.

## 4. Key risks before deploying a GenAI solution built on customer information

I would start with the data, not the model, and involve privacy, security, and compliance colleagues early. Is identifiable customer information necessary? Does the processing have a lawful basis and defined purpose? Which fields can be removed or masked?

I would map every recipient and data flow, including generation, embeddings, logging, and monitoring. Each needs its own assessment of access, retention, deletion, and provider training use. A control on the generation path does not automatically protect the embedding path.

I would assess harm from wrong answers as well as data exposure: misleading advice, unfair outcomes, and excessive user trust. The solution needs grounding, refusal behavior, and appropriate human review for consequential decisions.

Authorization must sit outside the model. In our service, the execution layer checks the permitted tool, argument types and values, target resource, and caller permission before acting. The model proposes; the execution layer decides. Those controls limit what prompt injection can achieve, but do not by themselves prevent misleading answers.

Finally, I would bound request volume, token use, retries, and agent steps to control cost and resource consumption. A serious incident should trigger containment, evidence preservation, and escalation through the bank's incident process, with the responsible teams assessing notification and communication requirements.

## 5. A situation where stakeholders could not define their requirements

The customer complaint behind the classifier work was real but not measurable: too many alarms, results that did not match field observations, and an expectation of fewer false positives. We did not yet have shared criteria for which cases should count as errors.

Instead of asking stakeholders to write a classification rule, I helped them express their judgment through examples. In a session with the customer-facing team, we selected about eighty disputed network links. Domain engineers then annotated the charts in the labelling tool, and the customer-facing team reviewed the results before training.

Those reviewed examples turned a broad complaint into something the engineering team could act on. They became an important part of the specification, but did not replace the need to agree on an acceptable trade-off between missed detections and false alarms, or who would approve it.

What I would do differently is establish an initial acceptance target earlier, using the current false-alarm rate and the operational consequences of each error type, then revise it as evidence arrives. The immediate result was a reviewed set of cases and a path forward—not a claim that every acceptance question had already been settled.

## 6. An AI solution that did not perform as expected

The classifier passed its existing evaluation but made incorrect predictions in a customer's live network. I started with the affected data rather than changing the model architecture. Because the issue reproduced only in that environment, we extracted the disputed links and investigated the differences directly.

We found three contributors: the training data predated the deployed operating mode, some examples had incorrect class assignments, and a historical feature used by several classes was being read out of order.

We corrected the label assignment and feature ordering, regenerated the training data, and added per-link dataset splitting. I also built the ingestion and labelling path described earlier, so reviewed customer cases could become usable training data.

The corrections are implemented and the pipeline is in use. The comparison between the retrained model and the current production model remains pending; that comparison needs to establish whether the affected cases improve without unacceptable regressions elsewhere. I would not claim the customer issue is resolved before that evidence is available.

I would add drift monitoring to flag changes in operating conditions, while recognizing that it would not replace validation of labels and feature preparation. Those defects need targeted checks and regression tests of their own.

## 7. A RAG-based assistant for a regulated bank

I would start with an internal, read-only assistant answering staff questions about policy from approved documents. It would not act on accounts or make customer decisions. Those additional capabilities would require a separate risk assessment.

**Ingestion:** Use approved sources with named owners, classifications, access labels, and document revisions. Preserve that metadata on each chunk, and propagate updates, permission changes, and deletions so withdrawn material stops being retrievable.

**Answering:** Authenticate the user and enforce permissions during retrieval, before content reaches the model. Test for both content and metadata leakage. Assess the relevance and currency of the authorized passages, and generate answers with document and revision references. Retrieved text is evidence, not trusted instruction.

**Fallback:** If the evidence is missing, conflicting, or outdated, explain what cannot be verified rather than guess. Offer the permitted source material where useful and route unresolved questions to the named policy owner or approved support channel, sharing only necessary information.

**Operation:** Gate releases on answer-quality and access-control evaluation, including injection, leakage, and refusal tests—not retrieval metrics alone. Record model, prompt-template, policy, and index versions, plus relevant retrieval decisions, with protected, purpose-limited audit records. Avoid indiscriminate retention of raw customer prompts. Include monitoring, an incident owner, and rollback.

The first thing I would check is whether the documents needed to answer representative questions are actually in the index and accessible to the intended users. No retrieval tuning can compensate for missing source material.

---

I am happy to discuss any of these examples in more detail.

Best regards,

Hoang Dung Pham Nguyen
