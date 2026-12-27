# How to propose a change

Anyone may propose a change to the rules: researchers, doctors, patients, manufacturers, critics.

## What makes a good proposal

1. **The rule.** Which section, and what it says today.
2. **The problem.** What goes wrong with it. An example with numbers helps most.
3. **Your version.** The new wording, as exact as you can make it. Code has to be able to apply it.
4. **The source.** What Cochrane, GRADE, IQWiG, NICE or a published study says, with a link and a date.
5. **Your interests.** Do you work for, own or get money from a company or clinic that the change could affect? You may still propose it. We only ask you to say so.

Small things, such as a typo or a dead link, need none of this.

## How we decide

- **By source and test, not by votes.** We compare what the main institutions say today and try the change on our own data.
- **One rule for everything.** A rule holds for every treatment and every concern. We do not accept a rule made to raise or lower one grade.
- **Words and code together.** A new rule or limit has to stand in both [METHODOLOGY.md](METHODOLOGY.md) and [lookfacts_formula.py](lookfacts_formula.py). You may send only one of them, we add the other.
- **We say what it changes.** If a proposal would change grades, we write which ones before we accept it.
- **In public.** An accepted change gets an entry in ["How these rules developed"](METHODOLOGY.md#how-these-rules-developed) with the sources we compared and what we turned down. If we say no, we give the reason in the discussion, and the discussion stays open to read.
- **The same goes for us:** every change we make to the calculation is opened here as a pull request.
- **The final decision is ours.** LookFacts answers for its grades, so LookFacts decides.

## Working on the code

The formulas and the limits stand in one file, [lookfacts_formula.py](lookfacts_formula.py), so that anybody can read the calculation from top to bottom. It uses nothing but Python itself. Names are plain words; the top of the file says what they are called in statistics. A new formula comes with its source and a test.

You need [uv](https://docs.astral.sh/uv/). These four checks have to pass:

```bash
uv run ruff check
uv run ruff format --check
uv run mypy
uv run pytest
```

GitHub runs the same checks on every pull request.

## What is not up for change

- Nobody can pay for a change.
- A language model never sets a grade.
- Every grade has its sources.

## Please do not post here

- **Your own health information.** Everything here is public.
- **Questions about your own treatment.** We cannot answer them. Please ask a doctor.
- **Reviews of doctors, clinics or products.**
- **Text, tables or figures copied from papers.** Link to the paper and describe it in your own words.

Please be polite and argue about the rule, not the person. We may hide or remove posts that break these points.

## An error on the website?

If a number or a grade on lookfacts.com is wrong, and not the rule behind it, see [Corrections](https://lookfacts.com/corrections/).

## Licence of your contribution

By proposing a change you agree that your text is published under [CC BY 4.0](LICENSE) and your code under the [MIT licence](LICENSE-CODE), like the rest of this repository, and you confirm that you have the right to share it.
