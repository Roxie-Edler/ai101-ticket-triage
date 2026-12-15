The AI101 ticket-triage system uses keyword-based rules and machine-learning classifiers to automatically route customer-support tickets to the appropriate support category. It is an example of narrow AI because it is designed for one specific task and cannot understand customer needs generally, resolve support issues independently, or make decisions beyond ticket classification and routing.

The keyword-based router made 7 errors out of 39 web tickets (17.95%) and 5 errors out of 21 mobile tickets (23.81%), while Naive Bayes made 9 errors out of 39 web tickets (23.08%) and 12 errors out of 21 mobile tickets (57.14%). Both routers had higher error rates on mobile tickets, with the largest difference occurring for Naive Bayes. Mobile tickets were substantially shorter on average (5 words) than web tickets (11.28 words), which may make classification more difficult because shorter messages provide less information. This is an observed association, not proof that ticket length alone caused the higher mobile error rates.


Privacy: Support tickets may contain email addresses, phone numbers, account numbers, or confidential customer information that could be exposed or mishandled during automated processing.

Transparency: Customers and staff may not understand why a ticket was assigned to a particular category, especially when Naive Bayes provides scores instead of clear explanations, which makes errors harder to challenge.

Effects on work: Incorrect routing, particularly the higher mobile error rate, may increase support workers’ correction and review workload and delay tickets reaching the appropriate team.

Privacy: Add automated screening to flag possible email addresses, phone numbers, and account numbers before tickets are processed, and measure success by checking that 100% of flagged tickets are handled according to the organization's privacy procedures.

Transparency: Provide explanations of routing decisions and an option to request human review, then survey customers and staff to confirm that at least 90% can correctly explain why a ticket was routed to a particular category and identify how to challenge a decision. 

Effects on work: Provide paid training for support workers and measure correction accuracy against a 90% target while comparing average correction workload and escalation response times before and after deployment.


Final recommendation
Neither router should be used as-is for fully automated customer-support routing because both show higher error rates on mobile tickets, particularly Naive Bayes, which has a 57.14% mobile error rate. Before deployment, I would require human review for uncertain or potentially incorrect classifications, successful transparency and privacy checks, and evidence that worker correction accuracy and workload remain acceptable during a monitored trial.
