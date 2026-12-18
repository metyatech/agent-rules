# Educational question authoring rationale

This supporting document follows the requirements rationale guidance in
[NASA SWE-050](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695421/SWE-050+-+Software+Requirements).
The requirements remain in the rule modules; this document explains their
rationale without introducing additional obligations.

## Explanatory feedback

Requirements: the two explanation requirements beginning "Explanations MUST
state the reasoning" and "Explanations for novice learners MUST be
instructional" in
[question-authoring.md](../../../rules/domains/education/question-authoring.md).

### Reason for the requirement

Explanatory feedback helps learners understand and correct errors rather than
merely identify whether an answer is correct. Van der Kleij, Feskens, and Eggen
(2015) synthesized item-based feedback in computer-based learning environments
across 40 studies and 70 effect sizes. The reported mean effect sizes were:

| Feedback form | Effect size |
| --- | ---: |
| Elaborated feedback | 0.49 |
| Correct answer | 0.32 |
| Correctness only | 0.05 |

[Van der Kleij et al. (2015), Effects of Feedback in a Computer-Based Learning Environment on Students' Learning Outcomes: A Meta-Analysis](https://doi.org/10.3102/0034654314564881).

### Assumptions

Learners can access and use the explanation after attempting the question.
The evidence concerns learning outcomes in computer-based learning settings;
its applicability depends on the learner, task, and feedback design. These
findings do not directly establish AI instruction adherence or the optimal
wording of these particular rules.

### Relationships

The requirements support the independence in thinking and learning defined in
[course-purpose.md](../../../rules/domains/education/course-purpose.md).
They also complement the existing scientific-foundations guidance in the
question-authoring rule module.

### Design constraints

The adopted approach prioritizes task-relevant reasoning and appropriate
explanation for the learner's level, not length for its own sake. The
findings support elaboration where useful, not an obligation to add unrelated
feedback or maximize explanation length. See also
[Shute (2008), Focus on Formative Feedback](https://doi.org/10.3102/0034654307313795).

## Independent criteria and open-ended creation

User-approved policy: avoid overlapping or subsumed criteria without
excluding a single implementation that meets independent criteria. In
free creation, requiring a particular technique can force features that
do not fit the learner's intended work. Retain method requirements when
the method itself is assessed. This is a user-specific assessment policy.
