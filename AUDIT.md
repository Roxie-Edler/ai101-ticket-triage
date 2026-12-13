Error Rates by Channel

I tested both routers on 60 held-out tickets. The rule-based router had 7 errors out of 39 web tickets (17.95%) and 5 errors out of 21 mobile tickets (23.81%). Naive Bayes had 9 errors out of 39 web tickets (23.08%) and 12 errors out of 21 mobile tickets (57.14%).

Overall, the rule-based router performed better, with 12 errors (20%) compared with 21 errors (35%) for Naive Bayes.

Initial Cause Analysis

One possible explanation is that mobile tickets are shorter and contain less context than web tickets. Naive Bayes may have more difficulty classifying these shorter messages because there are fewer words available to match learned patterns.
