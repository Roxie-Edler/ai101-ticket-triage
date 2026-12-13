Classifier Tuning Results
Dataset Split
Fit tickets: 180
Tuning tickets: 60
Random seed: 42
Held-out test tickets: 60 (reserved for final evaluation)
k-Nearest Neighbors
k	Incorrect	Accuracy
1	24	60.00%
3	23	61.67%
5	26	56.67%
7	27	55.00%
9	29	51.67%

Best setting: k=3.

Naive Bayes
Alpha	Incorrect	Accuracy
0.1	14	76.67%
0.5	16	73.33%
1.0	25	58.33%
2.0	33	45.00%

Best setting: alpha=0.1.

Conclusion

Naive Bayes achieved the highest tuning accuracy at 76.67%, using alpha=0.1.

The best k-NN configuration achieved 61.67% accuracy using k=3.

Naive Bayes was therefore selected as the leading candidate for held-out evaluation. The held-out test dataset was not used during tuning.