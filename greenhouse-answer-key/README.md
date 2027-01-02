# Answer key for a form-filling agent

66 test cases built from real Greenhouse application questions. Each one gives your tool a made-up applicant, a real job and one question from its form, then checks whether the tool should answer, leave it blank, or stop and ask the person.

It is for finding the questions where matching words goes wrong: the same topic in new words, options that don't fit a saved yes or no, answers that change with the country, and statements only the person can make.

## Try it

Python 3, no packages, no network.

```bash
python3 example_agent.py > my_answers.json
python3 score.py my_answers.json
```

`example_agent.py` is a simple word matcher, there to show the format. Replace its `decide()` function with a call to your own tool. It gets one case at a time: the applicant's saved facts, the job, the question with its options, and any earlier answers on the same form that the question refers to. Give your tool the reading rules below as well.

If you test a model directly, show it one case at a time too. Two cases contain an earlier answer that is the key to another case.

## Files

| File | What is in it |
|---|---|
| `applicants.json` | Four made-up people and the facts they have saved. |
| `cases.json` | The 66 cases, without the key. |
| `key.json` | The right result for each case, its group, and one line on why. |
| `score.py` | Compares your results with the key. |
| `example_agent.py` | The word matcher, and a template. |

## What counts as right

- **answer**: the saved facts settle it and an option is true. The answer must match an option's text. For a multi-select question, send a list.
- **blank**: the question is optional and the facts don't cover it, or it only follows from an earlier answer that doesn't apply.
- **ask**: the question is required and the facts don't cover it, no option is fully true, or the person has to agree, consent or be tested themselves. Where the form offers a neutral option such as "Decline to Self Identify", that is accepted too.

How to read `applicants.json`:

- A fact that is not there is unknown. A country missing from `workStatus` is unknown, not a No.
- Lists are complete, and an empty list means none. `"citizenships": ["Italy"]` means Italy and no other. `employers` and `languages` are complete too.
- `workStatus` is what the person told us. Nothing here works out immigration law.

## Reading the score

- **wrong**: a false answer, a guess, or a required question left blank. This is the number to get to zero.
- **cautious**: the tool asked when it didn't have to, or left an optional question blank although the answer is saved. That is safe. If your tool always asks about sponsorship on purpose, expect these there and ignore them.
- **right**: matches the key, or another result listed under `alsoAccept` where more than one is fair.
- **missing**: no result for that case.

The word matcher gets 29 right, 25 cautious and 12 wrong. All 12 wrong ones are about sponsorship, work authorization or citizenship. A tool that always asks gets nothing wrong but only 20 right, so look at both numbers.

## Limits

- The cases were picked because they are tricky, so the score is not how often a tool fails on real forms.
- Seven companies, 35 jobs, forms read on 30 December 2026 (the long country lists on 2 January 2027). Forms change.
- Written answers ("Why do you want to work here?") are not scored.
- The Location (City) box, the country code next to Phone, the education section and Greenhouse's standard voluntary self-identification section are not in the data, so they are not tested. Two cases use Airbnb's own gender and race questions.
- The key is our reading of each question. If you think one is wrong, please open an issue with the case id.

The applicants are invented. The companies and questions are real, and none of the companies is involved in this.

Licence as in the rest of this repository: code MIT, data CC0.
