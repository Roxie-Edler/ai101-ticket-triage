
# Router Error Analysis

## 1. Training Misses

These eight training misses were examined during router development. They are kept separate from the held-out audit.

| Ticket ID | Primary cause | Evidence and reason |
|---|---|---|
| T001 | Missing keyword | "devices" and "signed in" indicate an account-security question, but the original router did not recognize this combination. |
| T005 | Missing keyword | "discount" and "checkout" indicate a billing issue, but the billing rule required payment and failure keywords. |
| T006 | Abbreviation / unexpected wording | "u take $10 not $8" describes an unexpected charge without the required payment keywords. |
| T017 | Missing keyword | "checkboxes keep unchecking" describes a technical problem, but these terms were not covered by the technical keywords. |
| T020 | Unexpected wording | "one-time sign-in code" describes an account verification problem, but the existing rules did not recognize this wording. |
| T028 | Missing keyword | "refund" indicates a billing issue, but the original billing rule required additional payment and failure evidence. |
| T039 | Unexpected wording | "lost my edits" and "old version" describe lost changes, but these phrases were not covered by the technical keywords. |
| T230 | Rule conflict | The ticket mentions a billing page and payment method, but a technical error keyword takes priority. |

### Training Cause Totals

| Primary cause | Count |
|---|---:|
| Missing keyword | 4 |
| Unexpected wording | 2 |
| Abbreviation / unexpected wording | 1 |
| Rule conflict | 1 |
| **Total** | **8** |

---

## 2. Held-Out Ticket Audit

The frozen router was evaluated on 60 held-out tickets.

- Correct predictions: 12
- Incorrect predictions: 48
- Held-out accuracy: 20.00%

Each of the 48 misses below receives exactly one primary cause.

### A. Missing Keyword / Missing Concept

| Ticket ID | Expected | Predicted | Evidence and reason | Additional rule? |
|---|---|---|---|---|
| T002 | billing | other | "bank transfer" describes a payment method not recognized by the billing rules. | Yes |
| T003 | technical | other | "100% of my CPU" describes excessive resource usage, which is not covered by the technical keywords. | Yes |
| T021 | technical | other | "drag and drop" describes an application feature failure not recognized by the existing rules. | Yes |
| T034 | account | other | "reset two-factor authentication" describes account security, but the relevant wording is not recognized. | Yes |
| T040 | billing | other | "switched plans and got hit twice" describes duplicate billing without the required payment and failure combination. | Yes |
| T046 | technical | other | "getting logged out every few minutes" describes an application session problem not covered by the existing technical rules. | Yes |
| T051 | technical | other | "app crashes" and "notebook" describe a technical failure, but the existing keywords do not recognize this combination. | Yes |
| T054 | account | other | "closed my account" and "still get emails" describe an account-management issue not recognized by the rules. | Yes |
| T055 | billing | other | "charged twice" clearly describes duplicate billing, but "twice" is not recognized as payment failure evidence. | Yes |
| T057 | account | other | "sign out of all devices" describes account access management not covered by the existing rules. | Yes |
| T065 | billing | other | "new card" describes changing a payment method, but the wording does not satisfy the billing rule. | Yes |
| T092 | technical | other | "PDF attachments" and "gray box" describe a preview malfunction not covered by existing technical keywords. | Yes |
| T099 | technical | other | "saved searches were deleted" describes lost application data, but these terms are not recognized. | Yes |
| T112 | account | other | "someone else's name" describes an account identity problem not covered by the existing rules. | Yes |
| T116 | billing | other | "NTS*SUBSCRIPTION" describes an unfamiliar billing statement descriptor not recognized by the billing rules. | Yes |
| T126 | account | other | "recovery email" and "code" describe account recovery, but the relevant combination is missing from the rules. | Yes |
| T145 | technical | other | "wrong note count" describes incorrect application behavior not covered by the technical keywords. | Yes |
| T153 | account | other | "profile private" describes an account privacy setting not recognized by the existing rules. | Yes |
| T156 | technical | other | "camera roll rotates it sideways" describes an image-upload problem not covered by the technical keywords. | Yes |
| T162 | account | other | "change my name" describes a profile-management request not recognized by the existing rules. | Yes |
| T163 | technical | other | "highlight colors disappear" describes inconsistent application behavior not covered by the technical rules. | Yes |
| T166 | billing | other | "extra for more attachment storage" describes a pricing question without the obvious payment keywords. | Yes |
| T168 | billing | other | "billing address" describes invoice administration, but the existing rules do not recognize this billing concept. | Yes |
| T190 | billing | other | "next payment" describes a future payment question not recognized by the existing billing keywords. | Yes |
| T201 | technical | other | "audio recordings won't play back" describes a playback failure not covered by the technical keywords. | Yes |
| T208 | technical | other | "web clipper" and "article" describe a feature malfunction not recognized by the existing rules. | Yes |
| T210 | account | other | "phone #" uses shorthand for phone number in an account-management request. | Yes |
| T216 | billing | other | "being billed for the Team plan" describes a subscription billing problem not recognized by the current rules. | Yes |
| T219 | billing | other | "price went up" describes a subscription price change, but the existing billing rules do not cover it. | Yes |
| T224 | billing | other | "money back for months I didn't use" describes a refund request not recognized by the billing rules. | Yes |
| T236 | billing | other | "split our Team invoice" describes invoice administration not covered by the existing billing keywords. | Yes |
| T240 | billing | other | "$1 thing on my statement" describes an unfamiliar charge without the required billing evidence. | Yes |
| T244 | account | other | "locked out" and "authenticator app" describe an account access problem not recognized by the existing rules. | Yes |
| T253 | technical | other | "tags do not show up on the web" describes a synchronization problem not covered by the technical keywords. | Yes |
| T256 | billing | other | "paid for Pro, still shows free" describes a subscription entitlement problem not recognized by the billing rules. | Yes |
| T257 | account | other | "change my username" describes profile management not covered by the existing account rules. | Yes |
| T266 | account | other | "merge them into one" describes account consolidation not recognized by the existing rules. | Yes |
| T277 | billing | other | "cancel pro" describes subscription cancellation, but the existing billing keywords do not recognize this phrasing. | Yes |
| T284 | billing | other | "charged me in euros instead of US dollars" describes a currency billing problem not covered by the existing rules. | Yes |
| T285 | technical | other | "2 of every note now" describes duplicated application data using informal wording not recognized by the existing rules. | Yes |
| T288 | technical | other | "pinned notes don't stay pinned" describes a persistence problem not covered by the technical keywords. | Yes |

### B. Unexpected Wording

| Ticket ID | Expected | Predicted | Evidence and reason | Additional rule? |
|---|---|---|---|---|
| T025 | technical | other | "keeps closing on iphone" informally describes an application crash without using the usual technical terminology. | Yes |
| T124 | account | other | "want my work email instead" is context-dependent wording for changing an account email address. | Yes |
| T140 | technical | other | "wont open at all" is a vague description of an application failure without naming the problem. | Yes |
| T152 | technical | other | "my friend sees old text" describes outdated synchronized content in informal wording. | Yes |
| T170 | account | other | "sign out everywhere how" expresses an account-management request in an unusual word order. | Yes |
| T185 | account | other | "google button doesnt work" describes a sign-in provider problem without explicitly mentioning account access. | Yes |

### C. Rule Conflict

| Ticket ID | Expected | Predicted | Evidence and reason | Additional rule? |
|---|---|---|---|---|
| T258 | billing | account | "card was billed $96" and "annual plan" provide strong billing evidence, but an account rule appears to have overridden the billing decision. | Yes |

---

## 3. Held-Out Cause Totals

| Primary cause | Count |
|---|---:|
| Missing keyword / missing concept | 41 |
| Unexpected wording | 6 |
| Rule conflict | 1 |
| **Total held-out misses** | **48** |

Abbreviation and shorthand are included in the missing-keyword category here when the main failure is an unrecognized expression, as in T210.

## 4. Additional Rule Feasibility

The additional-rule column records whether a reasonable rule could potentially address the identified problem.

- Missing keyword / missing concept: Generally yes, if the additional rule recognizes the intended concept without creating false positives.
- Unexpected wording: Potentially yes, although vague or context-dependent phrases may require more than simple keyword matching.
- Rule conflict: Yes, a more appropriate rule priority could address the competing account and billing evidence.

These are hypothetical assessments only. No held-out ticket was used to modify or tune the frozen router.

## 5. Audit Conclusion

The frozen router achieved 20.00% accuracy on the held-out dataset, correctly classifying 12 of 60 tickets and missing 48.

The majority-category baseline achieved 33.33% accuracy, outperforming the router.

The dominant failure was insufficient keyword and concept coverage. Unexpected wording and one rule conflict also contributed to the errors.

The held-out tickets were used exclusively for evaluation and diagnosis. The router rules remain frozen at the `router-baseline` Git tag.

The training analysis and held-out analysis are recorded separately to avoid confusing development errors with independent evaluation errors.
