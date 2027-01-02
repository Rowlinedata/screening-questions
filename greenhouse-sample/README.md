# Sample: Greenhouse jobs with their application questions

50 real job postings from 7 companies that hire through Greenhouse, with the 851 questions on their application forms.

Collected on 30 December 2026, 02:36 to 02:45 UTC, by the Rowline Greenhouse Actor on Apify. Jobs close and forms change, so treat it as a snapshot.

The jobs were hand-picked to show different kinds of forms, so do not use the counts as statistics.

Left out to keep the sample small: the job description, company-specific custom fields and the text around pay ranges. A normal run returns them. Two internal run fields were also removed. Everything else is what the run returned, apart from the correction below.

**Corrected on 2 January 2027:** five GitLab country lists stopped at 60 options. They now hold all 197 or 198, read from the live forms that day.

All of it comes from public job postings. There is no applicant data.

## Files

- `greenhouse-jobs-with-application-questions-sample.json`: one object per job, questions nested in `applicationQuestions`. Same field names as a real run.
- `greenhouse-jobs-with-application-questions-sample.xlsx`: the same data as two tables, one row per job and one row per question.

To test a form-filling tool against these questions, see [`greenhouse-answer-key`](../greenhouse-answer-key).

## Fields

| Part | Field | What it means |
|---|---|---|
| Job | company, title, department, location, offices | As published on Greenhouse. |
| Job | url, applyUrl | The public job page. |
| Job | postedAt, updatedAt, scrapedAt | First published, last edited by the company, and read by us (UTC). |
| Job | salaryMin, salaryMax, salaryCurrency, salaryInterval, payRanges | Published pay. Empty when Greenhouse has none, even if the company shows pay on its own site. |
| Job | greenhouseJobId, requisitionId | Greenhouse's own ids, useful for matching the same job later. |
| Form | label | The question exactly as the applicant sees it. |
| Form | helpText | Small print under the question, when there is any. |
| Form | required | true if the form cannot be sent without an answer. |
| Form | type | The form control: text, long-text, single-select, multi-select or file. |
| Form | answerKind | What kind of answer it needs: short-text, long-text, choice, link or file. |
| Form | options | Every answer choice, in order. |
| Form | isCustom | true if the company added it, false for standard fields such as name and resume. |
| Form | topic | Set for four topics: sponsorship, work_authorization, citizenship_or_export_control, ai_policy. Assigned by rules, so check it before you rely on it. |
| Summary | requiredWritingCount | How many required questions need a written answer. |
| Summary | asksSponsorship, asksWorkAuthorization, asksAiPolicy | Quick yes/no filters built from topic. |
| Summary | asksLocation | true if the form has the standard "Location (City)" box. That box is not in the question list. |
| Summary | educationRequirement | Whether the form has the school and degree section. Its boxes are not in the question list. |
| Summary | hasEeocQuestions, hasDemographicQuestions | true if there is a voluntary self-identification section. Its questions are not in the question list. |

Also not in the question list: the country code next to Phone on the newer Greenhouse forms.

Source: https://apify.com/recognizable_sieve/greenhouse-jobs-scraper
