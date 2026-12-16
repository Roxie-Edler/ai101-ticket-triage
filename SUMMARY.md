AI101 Project Summary
1. My AI Learning Journey

At the beginning of AI101, I relied on AI to help me understand and solve problems. Throughout the course, I developed the ability to build AI systems, test their performance, compare results, and evaluate their limitations.

My role changed from someone using AI to someone who can build, evaluate, question, and improve AI systems independently.

One important moment was comparing my rule-based router with my Naive Bayes classifier. The rule-based router achieved 80% test accuracy (48 out of 60 correct), compared with 65% (39 out of 60 correct) for Naive Bayes. This demonstrated the importance of measuring actual performance rather than assuming a more advanced technique will always perform better.

2. AI Historical Timeline
Rule-Based Systems - Symbolic AI Era

My keyword router represents symbolic AI because its behavior comes from rules and keywords written by a human. Its decisions are predictable and can be inspected through routing traces.

Naive Bayes - Statistical Machine Learning Era

My Naive Bayes classifier represents statistical machine learning because it learns patterns and probabilities from labeled training examples rather than relying entirely on manually written rules.

Large Language Models — Deep Learning Era

Modern large language models belong to the deep learning era. They can process and generate fluent language across many topics, but fluent output does not prove genuine understanding. They can also produce convincing but incorrect information, so their outputs need evaluation.

3. Narrow AI Versus General AI

All three systems in this project are examples of narrow AI.

Rule-based router: Narrow AI because it follows predefined rules for the specific task of sorting support tickets.
Naive Bayes classifier: Narrow AI because it learns to classify tickets into a limited set of categories.
Large language models: Although they can handle many different language tasks, current LLMs are still considered narrow AI rather than artificial general intelligence. They do not demonstrate reliable, human-level general intelligence across all domains.

The project demonstrates that a system can perform a useful task without possessing general intelligence.

4. Evidence-Based Evaluation

I learned that AI systems should be evaluated using evidence rather than assumptions.

My project included:

Comparing rule-based and Naive Bayes classification on 60 held-out test tickets. The rule-based router correctly classified 48/60 tickets (80%), while Naive Bayes correctly classified 39/60 (65%).
Comparing the hybrid router's tuning results across four confidence cutoffs. The 0.50 cutoff produced 9 incorrect predictions and 1 human review out of 60 tuning tickets, giving a total cost of 10.
Evaluating the hybrid router on 60 held-out test tickets. It made 16 incorrect automatic predictions out of 55 automatic predictions (29.09%) and sent 5/60 tickets (8.33%) for human review.
Comparing BFS and DFS for maze search. Both found a 22-move path. BFS explored 53 states, while DFS explored 22 states. BFS provides a shortest-path guarantee for this unweighted problem.
Examining classification errors and considering fairness and the impact of AI decisions.

These activities helped me understand that accuracy is important, but transparency, reliability, fairness, and human oversight also matter.

5. What I Want to Learn Next
AI102

I want to study more advanced machine-learning techniques. This will build on my AI101 experience training classifiers, working with labeled data, and evaluating model performance.

AI103

I want to study transformers, embeddings, prompt engineering, and language-model APIs. This will build on my AI101 experience designing, testing, comparing, and evaluating AI systems, including my work with classifiers and model performance.

6. Final Reflection

AI101 taught me that building an AI system is only part of the process. It is equally important to understand how it makes decisions, measure how well it performs, identify its limitations, and consider who may be affected by its results.

I am finishing the course with a stronger understanding of AI and the confidence to evaluate AI systems critically rather than simply trusting their outputs.