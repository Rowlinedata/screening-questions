# Screening questions

Real questions from job application forms, labelled by what they ask about, with a small rule-based classifier and a script that scores it.

Two forms can ask for the same thing in very different words:

- "Do you require visa sponsorship?"
- "Will you now or in the future require N26 to commence an immigration case in order to employ you?"
- "Please select one of the following:", where only the answer options show that it is about your status in Singapore

If your tool fills in, sorts or analyses application forms, you can use this list to see which wordings it gets wrong.

## What is inside

| File | What it is |
|---|---|
| [`data/questions.csv`](data/questions.csv) | 1,027 distinct questions from 46 companies, 151 of them on one of the four topics below |
| [`rules.py`](rules.py) | The baseline: four regular expressions, checked in order |
| [`score.py`](score.py) | Scores the baseline, or the output of any other tool |
| [`data/known_misses.txt`](data/known_misses.txt) | The questions the baseline still gets wrong |

Topics:

| Topic | The question asks | On topic |
|---|---|---|
| `sponsorship` | whether the employer would have to support a visa or permit | 62 |
| `work_authorization` | whether, where or on what basis the person may work | 55 |
| `citizenship_or_export_control` | about citizenship, residency status or sanctioned countries | 25 |
| `ai_policy` | for a statement or consent about AI use in hiring, by either side | 9 |

Everything else is `none`.

## Try it

Python 3.10 or newer, nothing to install.

```bash
python score.py
```

To score your own classifier, a language model or an extension, write a CSV with the columns `text,topic` and run:

```bash
python score.py --predictions mine.csv
```

## Where the baseline stands

| | Companies | Questions | On topic | Caught |
|---|---|---|---|---|
| Batch 1, used while writing the rules | 19 | 626 | 76 | 74 |
| Batch 2, collected afterwards | 27 | 401 | 75 | 73 |

It raised no false alarms on either batch. Read that with care: the rules proposed the labels, which were then corrected in one AI-assisted read-through, so a mistake that both made would not show up. If a label looks wrong to you, it may well be.

## Help wanted

The most useful thing you can send is a wording that is not in the list. You don't need to write code: [open an issue](../../issues/new/choose) and paste the question. See [CONTRIBUTING.md](CONTRIBUTING.md) for everything else.

## Limits

- Every question comes from the public Greenhouse job board API. Other platforms are missing.
- The 46 companies were picked by hand, and most are tech companies. This is not a sample of the job market.
- 990 of the 1,027 questions are in English.
- Collected on 22 and 23 December 2026. Forms change and links stop working when a job closes.
- `options` was read separately and is empty for 11 questions with a choice list, mostly because the job had closed. Lists longer than 40 are cut, with the number left out at the end.
- The same wording can come with different options at another company. Only one version is kept.
- These are blank forms. There is no applicant data here, and none should be added.
- A topic is not an answer. Two sponsorship questions can need opposite answers from the same person, so keep the exact wording next to any answer you save.

## Who runs this

Rowline Data. We sell a [Greenhouse jobs scraper](https://apify.com/recognizable_sieve/greenhouse-jobs-scraper) on Apify, and improvements to `rules.py` will be used in it. The rules and the data here stay free for everyone, including competitors.

The project grew out of conversations with people who build application tools, among them [this one on dev.to](https://dev.to/rowline_data/greenhouse-job-boards-expose-the-application-form-of-every-job-here-is-how-to-read-it-26e4) about why the wording has to travel with the answer.

## Licence

Code: [MIT](LICENSE). Data in `data/`: [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
