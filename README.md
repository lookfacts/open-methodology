# LookFacts Open Methodology

[![Tests](https://github.com/lookfacts/open-methodology/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/lookfacts/open-methodology/actions/workflows/tests.yml)

The rules behind every grade on [lookfacts.com](https://lookfacts.com). Read them, test them, propose something better.

LookFacts grades the research on aesthetic treatments from A to D. Fixed rules turn the evidence into a letter, so the same data always gives the same grade. A grade says **how sure we can be of the answer**. It does not say how well a treatment works, and it is not medical advice.

**[Read all the rules](METHODOLOGY.md)** · **[See the formula as code](lookfacts_formula.py)** · **[Propose a change](../../issues/new/choose)** · **[How proposals are decided](CONTRIBUTING.md)**

## The formula

Randomized trials start with 4 points. Five checks can take points off. The result never goes below 1.

```math
\text{score} = \max\bigl(1,\; 4 - \text{points off}\bigr)
```

| Check | Question | Takes 1 point off when… | Takes 2 points off when… |
|---|---|---|---|
| **Risk of bias** | Could the trials be misleading? | over half of the patients are in trials at high or unclear risk, unless the sounder trials find the same and would be enough alone | most patients are in high-risk trials **and** the main outcome was judged without blinding, with the same exception |
| **Inconsistency** | Do the trials contradict each other? | trials with at least a quarter of the patients contradict the overall result | never |
| **Indirectness** | Do they answer this very question? | one of these is true: the main outcome is missing, the benefit was measured but nobody saw it, most patients were followed for too short a time, most patients are in trials that mixed causes | two or more of these are true |
| **Imprecision** | Were there enough people? | fewer than 800 patients, or the interval includes "no effect" | fewer than 240 patients, or the interval includes both an important benefit and an important harm |
| **Reporting bias** | Could results be missing? | all trials are small and most patients are in trials paid for by the maker, or registered trials were never published, or small trials report bigger effects | never |

This table is a summary. The exact wording, the limits for yes/no outcomes and the source of every threshold are in [section 8](METHODOLOGY.md#8-from-evidence-to-grade-the-rules).

| Score | Grade | What it means |
|---|---|---|
| 4 | **A · Strong** | We are very confident in the result. |
| 3 | **B · Moderate** | The result is probably right. The size of the effect may still change. |
| 2 | **C · Limited** | The result may be right. New research could well change it. |
| 1 | **D · Uncertain** | We have very little confidence in the result. |
| none | **No fair test** | No randomized trial has compared it with placebo, a sham procedure or no treatment, or added it to another treatment. |

A person may override a grade only with a written reason, published next to the grade with their name.

### The same as a picture

```mermaid
flowchart TD
    Q["One question:<br/>one treatment, one cause, one comparison"] --> T{"Any randomized<br/>trials?"}
    T -- no --> N["No fair test"]
    T -- yes --> S["Start with 4 points"]
    S --> B["Risk of bias: 0, −1 or −2"]
    B --> C["Inconsistency: 0 or −1"]
    C --> D["Indirectness: 0, −1 or −2"]
    D --> P["Imprecision: 0, −1 or −2"]
    P --> R["Reporting bias: 0 or −1"]
    R --> X{"Points left"}
    X -- 4 --> GA["A · Strong"]
    X -- 3 --> GB["B · Moderate"]
    X -- 2 --> GC["C · Limited"]
    X -- "1 or less" --> GD["D · Uncertain"]
    classDef a fill:#0B4F4A,color:#fff,stroke:#0B4F4A
    classDef b fill:#0F766E,color:#fff,stroke:#0F766E
    classDef c fill:#A16207,color:#fff,stroke:#A16207
    classDef d fill:#F2C94C,color:#14213D,stroke:#F2C94C
    classDef n fill:#4B5563,color:#fff,stroke:#4B5563
    class GA a
    class GB b
    class GC c
    class GD d
    class N n
```

### An invented example

Five trials with 600 patients compare a treatment with placebo.

| Check | What we find | Points |
|---|---|---|
| Start | Randomized trials | 4 |
| Risk of bias | Three trials with 60% of the patients are at high or unclear risk | −1 |
| Inconsistency | All five trials point the same way | 0 |
| Indirectness | Right outcome, long enough, one cause | 0 |
| Imprecision | 600 patients, fewer than 800 | −1 |
| Reporting bias | No sign of missing results | 0 |
| **Result** | **C · Limited** | **2** |

### The direction stands apart

A grade always comes with a direction: benefit, may help, no clear benefit, harm, or mixed. The grade says how sure we can be, the direction says of what. See [section 2](METHODOLOGY.md#2-direction-of-effect-is-separate-from-the-grade).

### Linked factors

Nobody can be assigned by lot to smoke or to have low iron. For questions such as "is this linked to the problem?" we use observational studies. They start with 2 points and can also gain some:

```math
\text{score} = \min\bigl(4,\; \max(1,\; 2 - \text{points off} + \text{points added})\bigr)
```

Points are added only if none of the five checks took one off. A link is not proof of cause. See [section 8b](METHODOLOGY.md#8b-linked-factors-the-rules).

### Two treatments against each other

"Laser or needles?" gets a grade of its own, from randomized trials that compare the two directly, three or more. The five checks stay the same. What differs: an interval that leaves room for either of the two to be better costs two points, and "no clear difference" never means that they are equally good. See [section 8c](METHODOLOGY.md#8c-two-treatments-against-each-other-the-rules).

## The formula as code

[lookfacts_formula.py](lookfacts_formula.py) holds the formulas and the limits that turn the numbers in single studies into a letter. Every grade on lookfacts.com is calculated with this file. It needs Python 3.12 or newer and nothing else. The example above looks like this:

```python
import lookfacts_formula as formula

# Five trials of 60 + 60 people count hairs. People differ by 20 hairs.
error = formula.error_of_difference(20, 60, 20, 60)
trials = [formula.standardized(gain, error, spread=20) for gain in (9, 12, 8, 11, 10)]
result = formula.pool(trials)

points_off = (
    formula.risk_of_bias(doubtful=0.6)
    + formula.inconsistency(contradicting=0)
    + formula.indirectness(problems=0)
    + formula.imprecision(people=600, pooled=result)
    + formula.reporting_bias(False)
)
print(formula.grade(points_off), formula.direction([result]))  # C benefit
```

This code does not choose the numbers from a paper, and it does not count the patients for each check. The rules for both are in [METHODOLOGY.md](METHODOLOGY.md).

### Run it yourself

With [uv](https://docs.astral.sh/uv/) installed, this downloads the code and runs the [tests](test_formula.py):

```bash
git clone https://github.com/lookfacts/open-methodology
cd open-methodology
uv run pytest
```

The tests cover every line of the formula. One of them pools 13 trials of the tuberculosis vaccine, a textbook example, and has to get the same numbers as other statistics software.

## Where the rules come from

We did not invent a new system. The rules follow Core GRADE, the Cochrane Handbook, RoB 2, AMSTAR 2 and CINeMA. What is ours are fixed thresholds in the places where those tools leave the decision to experts. [METHODOLOGY.md](METHODOLOGY.md) lists every place where we differ and why. None of these organisations has endorsed LookFacts.

## Propose a change

You do not need to know how to code.

| How | Good for |
|---|---|
| **[Fill in a form](../../issues/new/choose)** | An idea, a question or an error in the rules. You need a free GitHub account. |
| **Edit the text yourself** | A ready new wording. Open [METHODOLOGY.md](METHODOLOGY.md), click the pencil, change the text and click "Propose changes". GitHub calls this a pull request. Nothing changes until we accept it. |
| **Write to [contact@lookfacts.com](mailto:contact@lookfacts.com)** | If you do not want a GitHub account. |

Not sure where to start? We list what we have not solved yet under [Open questions](METHODOLOGY.md#open-questions).

## Licence

The text in this repository is under [CC BY 4.0](LICENSE). You may copy, change and use it, also commercially, if you credit "LookFacts, lookfacts.com", link to the licence and say what you changed. The code (the `.py` files) is under the [MIT licence](LICENSE-CODE).

The licences do not cover the LookFacts name and logo, or the grades, summaries and database on lookfacts.com. If you use changed rules, please do not call the result a LookFacts grade.

LookFacts is run by U2Camp Sp. z o.o. ([details](https://lookfacts.com/terms/)).
