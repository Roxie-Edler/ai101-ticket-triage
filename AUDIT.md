Error Rates by Channel

I tested both routers on 60 held-out tickets. The rule-based router had 7 errors out of 39 web tickets (17.95%) and 5 errors out of 21 mobile tickets (23.81%). Naive Bayes had 9 errors out of 39 web tickets (23.08%) and 12 errors out of 21 mobile tickets (57.14%).

Overall, the rule-based router performed better, with 12 errors (20%) compared with 21 errors (35%) for Naive Bayes.

Initial Cause Analysis

One possible explanation is that mobile tickets are shorter and contain less context than web tickets. Naive Bayes may have more difficulty classifying these shorter messages because there are fewer words available to match learned patterns.

Responsible AI Audit: Transparency, Accountability, and Worker Impact
1. Transparency and Inspectability

The rule-based ticket router is more directly inspectable because a reviewer can see which keyword rules matched and why a ticket was assigned to a category.

The Naive Bayes classifier provides category scores that show how strongly the ticket's words support each category. However, these scores do not provide a complete explanation of the decision.

Neither method proves that a prediction is correct or fair.

2. Accountability and Contestability

If a ticket is routed incorrectly, the organization deploying the automated system remains accountable.

Customers should be able to:

See the category assigned to their ticket.
Understand what information was used.
Request a correction.
Ask for human review or escalation.

Customers should not have to bear the responsibility for correcting automated mistakes.

3. Worker Impact

Automation may replace some routine tasks while changing others.

Replaced: Manually sorting routine support tickets into categories.
Changed: Reviewing incorrectly routed tickets, correcting errors, and handling complicated customer issues that require human judgment.
4. Worker-Side Mitigation

Provide paid training to help support workers transition from manually sorting tickets to reviewing complex cases, correcting routing errors, and handling escalations.

Measurement:

Baseline: Record worker review accuracy before training.
Target: At least 90% correct ticket reviews after training.
Additional check: Compare post-training review accuracy against the pre-training baseline to determine whether training improved performance.
5. Conclusion

Automated ticket routing can save time, but responsible use requires transparency, accountability, human oversight, and support for workers whose responsibilities change.

The organization should regularly evaluate routing decisions and make sure both customers and employees have ways to address problems.

6. Hybrid Router Results

I tested the hybrid router using a confidence cutoff of 0.70 on the 60 held-out test tickets.

Confidence cutoff: 0.70
Automatic predictions: 50
Human reviews: 10
Correct automatic predictions: 36
Incorrect automatic predictions: 14
Automatic error rate: 28.00%
Human review rate: 16.67%

Tickets with confidence below 0.70 were sent for human review instead of being automatically routed. The 28% error rate applies only to automatically routed tickets. Human review accuracy was not measured, so I cannot claim that those tickets were resolved correctly.