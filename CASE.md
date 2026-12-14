# Customer brief

AlgoBound is taking over an internal prototype for a customer whose AI agents propose changes to business records. Human reviewers are a limited resource. Incorrect automatic changes cause operational harm, while unnecessary review prevents useful automation. The customer has Team and Scale subscriptions, and a good overall result must not hide a problem in either population.

The prototype consumes decision snapshots and later reviewed outcomes. Its inherited performance looks unusually strong. The customer wants a technical recommendation supported by evidence, followed by a practical path from the local experiment to a service that another engineer can implement and maintain.

The service will support separate client workspaces and evolving model versions. Managed authentication with a verified workspace identity, object storage and a job queue already exist. Their internal construction is outside this exercise; how your service uses them is your responsibility. Reviews may be delayed, dependencies may fail, and a successful request does not necessarily establish the intended downstream outcome. The customer needs a recoverable operating process before relying on automatic actions.

You are the engineer accountable for the proposal, technical decisions and verification. Resolve reasonable local choices yourself. Identify consequential uncertainty and explain which work can proceed while it remains unresolved. The production implementation is future work; only the main and advanced local interfaces are built during this assessment.

The executable contracts define measurable behavior for today's coding tasks. They do not prescribe the structure of your planning documents or the architecture of the future service. Do not invent customer measurements, service capacity, deployment results or security approvals that the case does not provide.
