# Contributing

Small contributions are welcome. One new wording is enough.

## Without writing code

**Add a wording.** Open a [New wording](../../issues/new?template=new-wording.yml) issue and paste the question, its answer options and a public link to the job. Questions in other languages, or from Lever, Ashby, Workday and other platforms, help most.

**Question a label.** Open a [Wrong label](../../issues/new?template=wrong-label.yml) issue. Some questions sit between two topics, and the current labels are a first pass.

Please never paste your own answers, or anything from a filled-in application.

## With code

Python 3.10 or newer. There is nothing to install.

1. Pick a line from `data/known_misses.txt`, or an issue labelled `good first issue`.
2. Change `rules.py`. You may use the answer options, which the current rules ignore.
3. Run both scripts:

   ```bash
   python check_data.py
   python score.py
   ```

4. Delete the lines you fixed from `data/known_misses.txt`. `score.py` tells you which ones.
5. Open a pull request.

The same two scripts run on every pull request.

### What gets merged

- It fixes at least one real wording and adds no new mistake. If it fixes some and breaks others, say so in the pull request and we can talk it through.
- It is general. A rule that contains a company name or a whole question only fixes that one line.
- It is one change. New data and new rules go in separate pull requests.

### Adding rows to `data/questions.csv`

| Column | What goes in |
|---|---|
| `text` | The exact wording, with line breaks and double spaces turned into single spaces |
| `topic` | `sponsorship`, `work_authorization`, `citizenship_or_export_control`, `ai_policy` or `none` |
| `options` | Answer options joined with a vertical bar that has a space on each side. Empty for a text field |
| `field_type` | As the platform calls it, for example `input_text` |
| `language` | Two letters, for example `en` |
| `company` | Short name |
| `source_url` | Public link to the job |
| `batch` | `3` for now. New rows go in their own batch, so the score on questions the rules have not seen stays visible |

Quote any field that contains a comma. If the rules get your new row wrong, add its text to `data/known_misses.txt`. That is a useful contribution, not a failure.

When a question fits two topics, use the one that decides the answer. "Will you require sponsorship for work authorization?" is `sponsorship`.

## Using AI tools

Fine, as long as you ran both scripts and checked that every wording you add is real. Invented questions make the list useless.

## What happens to your contribution

Code is accepted under the MIT licence and data under CC0. Rowline Data also uses the rules in a paid scraper. If you would rather not have your work used that way, please don't send it.

Your commit keeps your name on it. If you report a wording in an issue, the commit that adds it links to your issue.
