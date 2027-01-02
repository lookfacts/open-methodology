# Open Methodology: how we grade evidence

**Version 0.35, 27 December 2026.**

We did not invent a new system. Every step uses an established, published tool:

| Step | Tool |
|---|---|
| Whole body of evidence | **Core GRADE** ([BMJ 2025, seven papers](https://doi.org/10.1136/bmj-2024-081903)), the short version of **GRADE**, the most widely used system for rating medical evidence |
| Pooling trials, reading old papers | **[Cochrane Handbook](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current)** |
| Single trial | **RoB 2** (Cochrane) |
| Systematic review | **AMSTAR 2** |
| Network meta-analysis | **CINeMA** |

Core GRADE was written by leading GRADE authors. The GRADE working group has not formally endorsed it.

What is ours: fixed thresholds that turn these judgements into a letter the same way every time. Section 8 lists every place where we are stricter or simpler than Core GRADE.

## One method for every concern

Wrinkles, scars, pigmentation, loose skin, cellulite and hair loss are all graded by the same rules.

| The same everywhere | Written on the concern's card before we read any study (section 3) |
|---|---|
| What a grade means, and its direction | Causes, and which of them get a ranking |
| How studies are found, screened and read | The main outcome and why we chose it |
| How a single trial is judged | The shortest follow-up that answers the question |
| How results are pooled | The smallest difference people notice, if a study has measured it |
| When a body of evidence loses points | Up to three expected reasons why trials may differ |

## 1. What a grade means

We grade four kinds of question:

| Question | Example | Evidence used |
|---|---|---|
| **Does the treatment help?** | Does minoxidil regrow hair in male pattern hair loss? | Randomized trials |
| **Does correcting a factor help, and for whom?** | Do iron tablets help hair in women with low ferritin? | Randomized trials in that group |
| **Is a factor linked to the concern?** | Is low ferritin more common in women with hair loss? | Observational studies (section 8b) |
| **Which of two treatments does more?** | Does a laser do more for acne scars than microneedling? | Randomized trials that compare the two directly (section 8c) |

A grade says **how sure we can be of the answer**.

- It measures how much we trust the research, not how well the treatment works. The size of the effect is shown separately.
- It is not a recommendation, a safety rating or personal medical advice.
- **A link is not proof of cause.** Pages say "linked to", never "causes", unless randomized trials show that correcting the factor helps.

| Grade | GRADE certainty | What it means | A benefit in plain words |
|---|---|---|---|
| **A · Strong** | High | We are very confident in the result. | "It helps." |
| **B · Moderate** | Moderate | The result is probably right. The size of the effect may still change. | "It probably helps." |
| **C · Limited** | Low | The result may be right. New research could well change it. | "It may help." |
| **D · Uncertain** | Very low | We have very little confidence in the result. | "We cannot tell yet." |
| **No fair test** | Not rated | No randomized controlled trial in people with this concern has compared it with placebo, a sham procedure or no treatment, or added it to another treatment. | "Nobody has tested it properly." |

A grade answers the question "is there an effect?", not "is the effect large enough to matter?". Core GRADE calls this rating against the null. We chose it because we know of no study that measured the smallest change in hair count people notice, and we expect the same for many other concerns. A grade therefore never says that the effect is large.

GRADE stands for Grading of Recommendations, Assessment, Development and Evaluation. We turned it into fixed rules so that anyone can recompute our grades from our data.

## 2. Direction of effect is separate from the grade

Each grade comes with a direction:

- **Benefit**: the treatment did better than the control on the main outcome, and the 95% confidence interval excludes "no effect".
- **May help, not certain**: the trials together favour the treatment by at least 0.2 standard deviations (for a yes/no outcome, a risk ratio of at least 1.11), but the interval includes "no effect", or it no longer excludes it when we try other values for what we had to assume, or when we go by the trials' own tests (section 8).
- **No clear benefit**: the interval includes "no effect", and the trials together do not favour the treatment by even that much.
- **Harm**: the treatment did worse than the control.
- With grade D, the words for a benefit or a harm also say "but not certain".
- **Mixed**, on the page "Trials contradict each other": trials with at least a quarter of the patients found something else than the overall result. This is the same test that costs a point for inconsistency (section 8), so the word and the point always go together. Trials that all favour the treatment never contradict each other, however unsure the size is.

A treatment with grade A and "no clear benefit" is one we are fairly sure **does not work**. The ranking never puts it above a treatment with evidence of benefit.

**How the ranking is ordered:**
1. **Evidence of benefit**: sorted by grade, then by size of effect.
2. **May help, no clear benefit or harm**: sorted by grade.
3. **Not properly tested**: grade D or No fair test.

## 2b. When the evidence cannot tell: grey labels

Some research does not answer the question. We show it in grey, with a reason, so readers can see what exists without mistaking it for evidence.

| Level | Grey label | When | What happens |
|---|---|---|---|
| Treatment or factor on a page | **Not properly tested** | Grade D or No fair test. | Listed at the bottom of the ranking, in grey, apart from tested treatments. |
| Single study | **Inconclusive** | The study cannot answer the question for any of these reasons: (1) it reports no result comparing the groups (or, for an observational study, no measure of the link); (2) its overall risk of bias is high; (3) a randomized trial had fewer than 20 patients in total. | Shown in grey in the list of studies, with the reason. It stays in the evidence: the downgrade rules in section 8 already weigh it. A study without usable numbers adds nothing to the effect size or the patient count. |
| Study we could not classify | **Unclear fit** | After reading everything we can legally access, we still cannot tell whether the study meets our rules. A common case: only the abstract is available and it leaves out the design or the population. | Listed in grey under "Studies we could not classify", with the reason. Never used in a grade. Checked again at every search update. |

The code applies these labels from the recorded data, so the same data always gives the same label.

## 3. Questions are fixed before we search: the concern card

For each concern we fill in one card before reading any study. The code reads the card, so a rule cannot be bent for one treatment.

| On the card | Rule |
|---|---|
| **Causes** | Each cause gets its own ranking. Causes that need a doctor get advice instead of a ranking. |
| **Comparisons** | The same for all: alone against placebo, sham or nothing, and added to another treatment. Trials of two treatments against each other never feed these grades. They get one of their own (section 8c). |
| **Main outcome** | One, chosen in the order below. |
| **Backup outcomes** | Used only when a trial does not report the main one. |
| **Stand-in or visible** | Is the main outcome something people see, or a measured number that stands in for it, such as a hair count, skin thickness or moisture? |
| **Shortest follow-up** | Long enough for the treatment to work and for temporary effects, such as swelling, to settle. Counted from the last session for treatments given in sessions. If a concern has both, creams or tablets used every day for months and treatments given in a few sessions, the card may name one time for each. Lamps used several times a week for weeks count like creams. |
| **Smallest difference people notice** | Only from a published study. Otherwise the card says "not known". |
| **Expected differences** | Up to three reasons why trials may differ, each with its direction, for example "larger effect with the higher dose". Explanations found later do not count. |
| **Guidelines** | Those we compare our grades with (section 5). |
| **Linked factors** | Things that may cause or worsen the concern, and for each one the ways of measuring it that count, the most direct first. Also marked: which ones show the factor only indirectly, and which are compared on a log scale (section 8b). |
| **Known differences** | What else goes with both the concern and a factor, such as age. A study that ignores it can find a link that is not there. Each one has a source, and the most important ones are marked (section 8b). |

**How we choose the main outcome.** The first that exists:
1. An agreed core outcome set: a list that patients, doctors and researchers settled on together.
2. The outcome a regulator accepted when it approved a treatment for this concern.
3. The main outcome of a Cochrane review.
4. A validated scale that most trials use.

If several fit, we take the one judged by patients, or by patients and doctors together.

**What this gives for other concerns.** These are starting points. Each card is settled when work on the concern begins.

| Concern | Main outcome to start from | Where it comes from |
|---|---|---|
| Frown lines | Share of people with success in their own rating, about 4 weeks after treatment | [Cochrane review, 2021](https://doi.org/10.1002/14651858.CD011301.pub2); the US approval trials used the patients' and the doctors' rating at day 30 |
| Double chin | Share of people who improved in both the doctor's and their own rating, 12 weeks after the last session | Approval trials in the [US label of deoxycholic acid](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=fe431ed4-ea6f-4e99-b4bc-ec25ae7b8553) |
| Cellulite | Share of people who improved in both the doctor's and their own rating | [Two phase 3 trials, 2021](https://pubmed.ncbi.nlm.nih.gov/33840781/) |
| Acne scars | Scar improvement in the patients' own rating | [Cochrane review, 2016](https://doi.org/10.1002/14651858.CD011946.pub2); a [core outcome set](https://pubmed.ncbi.nlm.nih.gov/40306913/) is being developed |
| Pigmentation (melasma) | Severity of the dark patches, next to patient satisfaction | [Core outcome set, 2026](https://pubmed.ncbi.nlm.nih.gov/42067033/) |
| Hair loss | Hair count in a marked area | The card below |

### The first card: hair loss

**Causes graded with a ranking:**
- Male pattern hair loss (androgenetic alopecia in men)
- Female pattern hair loss

**Causes shown without a ranking, with advice to see a dermatologist:**
- Sudden shedding (telogen effluvium): usually temporary; the trigger is treated, not the hair.
- Patchy hair loss (alopecia areata): an autoimmune disease treated by doctors.

**Comparisons:**
- Treatment vs placebo, sham or no treatment.
- Add-on vs the same base treatment alone, for example microneedling plus minoxidil vs minoxidil alone.
- Head-to-head comparisons are shown as additional information, not graded in the main ranking.

**Main outcome:** change in terminal hair count per cm² in a target area, measured on photographs, at 24 weeks or later. If a trial does not give it, the total hair count.
- **Why:** hair counts were a main outcome of the trials behind the US approval of finasteride 1 mg. On 15 December 2026 we found no core outcome set for pattern hair loss in PubMed.
- **Stand-in:** a hair count is a measured number. At least one trial must also show a difference that patients or raters of photographs saw (section 8). We added this check after the first four treatments were graded. It changed none of their grades.
- **Smallest difference people notice:** not known.
- **Expected differences:** none were written down before we read the first trials, so we use none.

**Other outcomes, reported but not graded:**
- Expert panel or investigator rating of standardized photographs
- Patients' own rating
- Share of patients who improved
- What happens after stopping

**Safety:** adverse events, people who stopped because of them, serious adverse events, and safety communications from regulators (FDA, MHRA, EMA). Safety information is shown whatever the grade.

**Linked factors:** things that may cause or worsen hair loss.
- **Nutrition:**
  - low iron stores (ferritin)
  - low vitamin D
  - low zinc
  - low vitamin B12 or folate
  - rapid weight loss, including crash diets, weight-loss surgery and weight-loss medicines
- **Health conditions:**
  - thyroid disease
  - excess male hormones in women, including polycystic ovary syndrome
- **Life events and habits:**
  - childbirth
  - psychological stress
  - smoking

For each factor we answer two questions:
1. **Is it linked?** Graded from observational studies (section 8b).
2. **Does correcting it help hair?** Graded like a treatment, from randomized trials, and only for the group studied. For example, "iron tablets in women with low ferritin" is graded separately from "iron tablets in everyone".

**Known differences** that a study of a factor must take into account, written down before we read the results of the first one:

| Known difference | Counts for | Why |
|---|---|---|
| **Age** (most important) | every study | [A survey in China](https://pubmed.ncbi.nlm.nih.gov/20105167/) found pattern hair loss in 2.8% of men aged 18 to 29 and in 41.4% of men of 70 and over. Iron stores, vitamins, thyroid problems and smoking change with age too. |
| **Sex** (most important) | every study | In the same survey it was 21.3% of men and 6.0% of women. |
| Body weight | pattern hair loss | [Heavier men had more severe hair loss](https://pubmed.ncbi.nlm.nih.gov/24184140/). Weight also goes with ferritin, vitamin D and hormones. |
| A birth, an illness, an operation or fast weight loss in the months before | sudden shedding | [They set off shedding by themselves](https://pubmed.ncbi.nlm.nih.gov/33541773/) and also change blood levels. |
| Inflammation or infection | iron | [Ferritin rises during inflammation](https://pubmed.ncbi.nlm.nih.gov/28615259/) and can hide a shortage. |
| Periods and menopause | iron | [Blood loss lowers ferritin](https://pubmed.ncbi.nlm.nih.gov/38856303/). |
| Time of year | vitamin D | [Levels are lower in winter and spring](https://pubmed.ncbi.nlm.nih.gov/17344510/). |
| Time of the blood sample | zinc | [Zinc in the blood changes over the day](https://pubmed.ncbi.nlm.nih.gov/29947812/). |
| Birth control pills and other hormones | excess male hormones in women | [Combined pills lower testosterone](https://pubmed.ncbi.nlm.nih.gov/24082040/). |
| Taking iron, vitamin D or B vitamins | the matching factor | Tablets raise the level, and people may take them because their hair falls out. |

**Tests:** we list the blood tests that clinical guidelines suggest for each factor, with the guideline named. We do not set our own normal ranges or treatment thresholds.

**Supplements and natural products:** we include everything marketed or claimed to help hair, whether or not it works. This covers vitamins, minerals, amino acids, collagen, fatty acids, plant extracts, essential oils and multi-ingredient products. The grade then shows what the evidence supports.
- **Search terms:** frozen before screening, like every other search.
- **Products:** emerge from screening. Each substance found in an eligible study becomes a candidate.
- **Popular products without a single trial:** listed as "No fair test", so readers can see that nobody has tested them.

## 4. Finding studies

- **Sources:** PubMed (E-utilities), PubMed Central Open Access, Unpaywall (legal free copies), ClinicalTrials.gov (registered trials, including unpublished results).
- **Reviews by medicines agencies:** when an agency has published its review of a product, we list every trial in it, also those without a paper and those that do not fit, with the reason. Such a review often prints numbers that the paper leaves out. Its trials are read and graded like any other.
  - **Which agencies:** not only the FDA. For every treatment we also look for files from Europe and Japan, in any language. So far we use files from the United States, Germany and Japan.
  - **Who wrote it:** some files contain a summary written by the maker for the agency. We use its numbers, say who wrote it, and note where the agency disagreed.
- **Results in the trial register:** when a trial has posted its results on ClinicalTrials.gov, they are read together with the paper or the agency file. They show the planned main outcome and often the numbers that the paper leaves out.
- **Papers that PubMed does not have:** we look for them in the reference lists of guidelines and reviews. They are screened and read like any other, with an abstract from the publisher (Crossref) if no free copy exists.
- **Trials published as letters:** PubMed has no abstract for them, so a search for words like "randomized" misses them. We therefore also look at every paper without an abstract that names one of our treatments, judge it from the title, and read it if a free copy exists.
- **Queries:** saved with the date they were frozen, so that every search can be repeated.
- **Studies included:**
  - Randomized controlled trials, including split-body (one side of the face, body or scalp against the other) and crossover designs, with an English abstract or a text that we can read.
  - Systematic reviews and meta-analyses.
  - For linked factors only: case-control, cohort, cross-sectional and Mendelian randomization studies. The factor may be a side topic, as long as the study compares it between people with and without the concern or includes it in an analysis of the concern.
- **Population for linked factors:** broader than for treatments, and named on the card. For hair loss it covers all non-scarring hair loss, including sudden shedding. It excludes alopecia areata, scarring alopecias and hair loss from chemotherapy.
- **Not graded:**
  - Non-randomized studies of treatments: recorded only to describe what exists.
  - Animal and laboratory studies.
- **Re-runs:** searches are repeated at least every 12 months, and sooner when we learn of an important new trial.

## 4b. Screening titles and abstracts

- **Two passes:** a language model reads each title and abstract twice, with different instructions. One pass checks the inclusion rules first and the other checks the exclusion rules first. Both use the rules in sections 3 and 4.
- **Agreement decides:** when both passes include, the record goes to full-text review. When both exclude, it is excluded with a coded reason.
- **Unresolved records are read in full:** every disagreement and every "unsure" goes on to the full text.
  - Two new passes read the full text where a free legal copy exists, and otherwise the abstract again.
  - Each pass answers include, exclude or "unclear fit" (section 2b).
  - If the two passes differ, a third pass reads the same text and both answers, then decides.
- **Checks on exclusions:** the same full-text reading covers a random 10% of agreed exclusions. If that sample turns up a wrongly excluded eligible study, every exclusion with the same reason is read again.
- **Human check:** no person screens records one by one.
- **Limits:** the passes can share mistakes. Reading the full text and checking a sample of exclusions make up for part of that.
- **Records kept:** every AI answer is stored with its date. A person's decision is never overwritten by a later AI run.
- **Generous by design:** when the abstract does not allow a decision, the record goes on to full text. Missing an eligible study costs more than reading an extra one.
- **Full texts:** we read only copies we may legally access, through official services. Full texts stay out of our repository; we record facts in our own words.

## 5. Using existing systematic reviews

Some treatments have been studied in hundreds of trials and summarized in good systematic reviews. For these we do not re-extract every trial.

1. We rate each relevant review with AMSTAR 2 (A MeaSurement Tool to Assess systematic Reviews).
2. If the review is rated high or moderate, we take its data and, where reported, its GRADE certainty as the starting point.
3. **Network meta-analyses** compare many treatments at once, including pairs never tested head to head. We take their certainty from CINeMA (Confidence in Network Meta-Analysis) where the authors report it. Otherwise we apply our own rules to the direct comparisons inside them.
4. We then add every eligible trial published after the review's search date and re-grade.
5. If no review qualifies, we extract the trials ourselves.

**Cross-check against clinical guidelines.** After grading, we compare our grades with published guidelines, named on the card. For hair loss:
- European Dermatology Forum S3 guideline, 2017 update. Its stated validity ended in June 2020, so its ratings are a cross-check only. Its tables also print numbers of single trials. Some of them may count (section 6).
- Japanese Dermatological Association guideline, 2017.

Where we disagree, the page says so and explains why, usually because newer trials exist.

## 6. Extracting data

1. Language models make two independent extraction passes per study.
2. Every number must point to where it appears in the source (page, table or sentence).
   Old agency reviews are scans. A computer turns them into text, and the reader checks every number on the picture of the page.
   If an interval is printed for another level than 95%, for example 98.33% because several doses were tested, we record the level and convert it.
3. Code compares the passes fact by fact and searches the source text for every number and quoted passage. Where the passes differ, a third pass reads the source and proposes the answer. The points of disagreement, and any number the code could not find in the source, are stored with the study. In studies of linked factors, the readers also mark results whose printed numbers cannot all be right, for example a total outside its own subgroups. Such a result does not count before a person has looked at it.
4. The language models only read. Differences between groups, pooled results, AMSTAR 2 ratings, overall risk of bias and grades are calculated by code.
5. We record:
   - Study design and number randomized
   - Population
   - Treatment and comparator
   - Duration
   - Outcomes with effect sizes and confidence intervals
   - Adverse events
   - Funding source
   - Trial registration
   - Whether we read the full text or only the abstract
   - For studies of linked factors, instead of groups and treatments: how people were chosen, who the people without the concern were, every result that compares them, and how each known difference was handled (section 8b). Each study is read once for all factors on the card, not only for the one in its title. Results that show no link are recorded in the same way.
   - A short summary in our own words: two or three sentences on who was studied, what was compared and what came out. It never repeats the authors' wording, and every result in it must also be in the extracted data. If we read only the abstract, the page says so next to the summary.
7. We publish facts in our own words with a link to each study. We do not republish abstracts, tables or figures.

### Numbers from a guideline

Sometimes we can read only the abstract of a trial, and it prints no usable numbers. Then we may take them from the table of a guideline or systematic review whose authors had the paper. We take only results of single trials, never pooled results or ratings.

- **The table:** two people read every paper independently, and the table gives the groups, the time, the measure and the unit for each trial. We first check it against at least 10 trials whose numbers we have from elsewhere, and publish how many were right. If more than a third are wrong, we do not use the table.
- **Each row:** it must be the right paper, with the same year, people and treatment. It must not contradict the abstract or repeat the numbers of another row, and it must state the area counted. If one of these fails, the row is not used. Every row is copied twice, independently, from the picture of the page.
- **What goes first:** anything that the paper, its abstract, the trial register or a medicines agency prints. This holds for p values too, and for the number of people.
- **All or none:** we take every row that fits the question, not only those that show a benefit.
- **The check:** the letter and the words must stay the same without any one of these trials, with all their differences cut in half, and with our common spread instead of the p values from the table. Otherwise we show the result without them.
- **The limit:** these numbers can never lift a grade above C. Risk of bias stays "unclear".
- **On the page:** the trial says which guideline its numbers come from. As soon as we can read the paper, its own numbers replace them.

**The one table we use so far** is in the European guideline on pattern hair loss from 2017. We could check 26 of its trials: 20 were right and 6 were wrong.

## 7. Judging a single study

### No single quality score
We do not add up points into a "quality score" per study.

- **Why not:** the Cochrane Handbook advises against such scales. Different scales rank the same trials in opposite order, and a high total can hide one fatal flaw.
- **What we do instead:** judge each kind of bias separately, then let those judgements feed the grade.

### What we record for every trial

| Parameter | Why it matters |
|---|---|
| Randomization and how it was concealed | Without it, the groups may differ from the start. |
| Control: placebo, sham, no treatment, or another treatment | Many trials on skin and hair have a large placebo response. |
| Blinding of patients and of whoever assessed the photos | Unblinded assessors tend to see more improvement. |
| Number randomized per arm | Feeds the imprecision rule (section 8). If the paper does not say it, the number analysed stands in. |
| Share of patients lost before the end | Over 20%, or unequal between arms, makes results less reliable. |
| Duration | Compared with the shortest follow-up on the card. |
| How the outcome was measured | Counts and measurements are more objective than impressions, but people may not notice what they show. |
| Effect size with its 95% confidence interval | Says how much it helped and how sure we are. |
| Trial registration (before or after it started) and outcome switching | Registration after the start, or a changed main outcome, suggests selective reporting. |
| Funding and authors' conflicts of interest | Shown on the page. Feeds the sponsor-bias rule. If a paper does not say who paid, we look in the trial register: a company named there as lead sponsor counts as the payer. A hospital named there proves nothing, so the payer stays unknown. |
| Retraction or expression of concern | Retracted trials are excluded. |
| Journal indexed in MEDLINE | Recorded and shown; never a reason by itself to include or exclude. |
| Full text or abstract only | If abstract only, risk of bias is "unclear". |

### Risk of bias
- **Tool:** each trial is assessed with RoB 2 (Cochrane risk-of-bias tool, version 2) across five domains:
  - Randomization
  - Deviations from intended treatment
  - Missing data
  - Outcome measurement
  - Selective reporting
- **Overall rating:** low, some concerns, or high. RoB 2 rates a trial high if any domain is high, or if several domains raise some concerns. We set "several" at four of the five, so that the same answers always give the same rating.
- **Abstract only:** risk of bias is rated "unclear". In practice this rules out grade A.
- **Where you see it:** every trial we have read carries its rating as a label. Its card gives the reason for each of the five domains.

## 8. From evidence to grade: the rules

**Start:**
- A body of randomized trials starts at **4 (A)**.
- No randomized trials gives **No fair test**.

**Downgrades:** subtract points for each problem below. The result never goes below 1 (D).

| Problem | Subtract 1 when… | Subtract 2 when… |
|---|---|---|
| **Risk of bias** | over half of randomized patients are in trials at high or unclear risk | most patients are in high-risk trials **and** the main outcome was assessed unblinded |
| **Inconsistency** | trials with at least a quarter of the patients are on the other side of "no effect" than the overall result, by more than chance (I² above 50%), or report without numbers that they did not find it | — |
| **Indirectness** | one of these: the main outcome is missing; the benefit was only measured and no trial shows that patients or raters saw it; most patients were followed for less than the card asks; most patients are in trials that mixed causes | two or more of these |
| **Imprecision** | fewer than 800 randomized patients (for a yes/no outcome, fewer than 300 events), or the confidence interval includes no effect | fewer than 240 patients (90 events), or the interval includes both an important benefit and an important harm |
| **Reporting and sponsor bias** | all trials are small (under 200 patients) and most patients are in trials funded by the maker; or registered trials of the same question have no published results; or, with 10 or more trials, small trials report bigger effects | — |

**Trials that agree on the direction but not on the size** lose no point. If one trial finds a small benefit and another a large one, both say that the treatment helps, and that is what the grade is about. The page shows the spread, because it makes the size less certain.

**Weaker trials next to sounder ones** cost no point for risk of bias if the sounder trials are enough alone. Sounder means a low risk of bias or some concerns. All of this must be true:
- The sounder trials alone find a benefit, or a harm, for sure: the interval excludes no effect, also with the other values that we try for our assumptions. All trials together find the same.
- The sounder trials alone have enough people. They lose no point for imprecision.
- They do not differ from the weaker trials by more than chance (I² of the two groups of trials not above 50%), and the check for inconsistency takes no point.
- Alone they would get at least the letter that the treatment gets this way.

The other four checks still look at all trials. If no point is taken for this reason, the page says so.

**Two questions, two grades:** a treatment used alone against placebo, sham or nothing, and a treatment added to another one that both groups receive. Trials that compare two different treatments, or two ways of giving the same one, are shown but do not feed these grades. Two treatments against each other are a question of their own (section 8c).

**How much each trial weighs:** trials are not counted like votes. Each one weighs as much as its precision allows: many patients and little scatter give a narrow interval and more weight. One small trial with a spectacular result moves the pooled result little, and on its own it can never get more than a C.

**How trial results are combined:**
- **Outcome used:** the main outcome on the card, otherwise a backup outcome, at the last measurement during treatment. One pair of groups per trial, so that nobody is counted twice.
- **Several papers on one trial** count once. The paper that counts covers everyone who was randomized, while they were still in their original groups. If several do, we take the one with usable numbers for the main outcome, then the one with the most patients, then the longest. Sub-studies, later extensions and pooled reports are shown with the reason why they do not count. A pooled report counts only if the trials in it have no report of their own with usable numbers. A medicines agency's review is one of these reports: if it describes the trials one by one with usable numbers, it counts and the papers are only shown.
- **Several trials in one paper** count one by one, if the paper or the trial register gives usable numbers for each. Every trial then has its own entry under its register number, and the paper is only shown.
- **Difference per trial:** we compare how much each group changed since the start, because even in a fair trial groups can start apart by chance. We take the first of these that the paper allows:
  1. changes with their printed spread
  2. a printed difference with its confidence interval or standard error
  3. changes whose spread we estimate (next point)
  4. final values, only if the paper gives neither changes nor starting values
  5. a difference with an exact p value. It comes last because papers often print p for the final values, not for the changes.

  This order is the same for every trial. It never depends on how far apart the groups started, because choosing after seeing the numbers would be picking the result.
- **Left and right printed apart:** if a trial measures both eyes or both sides of the face with the same treatment and prints a result for each, but none for both together, the right side counts. The left one is named next to it. The choice is fixed beforehand, so nobody can pick the better side.
- **Changes without a printed spread:** we estimate the spread from the spreads at the start and at the end, and assume that the two are correlated by 0.5 (0 means that the starting value says nothing about the final one, 1 that it decides it). If only one of the two spreads is printed, it stands for both. For counts and device measurements the real correlation is usually higher, so our interval is then too wide rather than too narrow. For symptom scores 0.5 is about right. Every result is repeated with 0.4 and 0.8 (see "The check" below).
- **Trials that print less:** if a difference is printed without the number of people per group, we use the numbers randomized to each group. If only the total is printed and the trial has two groups, we assume equal groups: of all possible splits, that gives the smallest standardized difference. With more groups we do not guess. The same holds for a trial that divides its people into groups and compares the two sides of the face within each group: only the people of one group count for one comparison. Where two sides of the same people are compared, only the people who had both of these sides count, not everybody in the trial.
- **Trials that do not say how many people they analysed:** some papers print averages with their spread and only the number randomized. If nothing above gives a result, we use the number randomized, less the people lost if the paper says how many. This makes the interval a little too narrow, so every such result is repeated as if only 70% of the people had been analysed.
- **Trials that do not say how many people were randomized:** the people analysed stand in, and the trial counts with them wherever this section asks for the number of patients. If its results cover different numbers of people, the largest counts. This makes a trial look too small rather than too large, because people who left are missing. If neither number is printed, the trial counts as 0 people, and the page says that the number is not stated.
- **Trials that give no usable numbers:** trials that print none of these add no numbers, but what they report in words (better, no clear difference, worse) still counts: if trials with at least a quarter of the patients differ from the pooled result in this way, that is inconsistency, and the direction becomes "mixed". If the pooled interval includes no effect, "better" in words does not contradict it, only "worse" does.
- **Impossible numbers:** if the numbers of the result we would use cannot exist, the trial waits until a person has checked it. Examples are a value higher than the method or the group size allows, or two counts of the same people that exclude each other. It then does not count, with its numbers or its words, and no other report on the same people replaces it. The page names it with the reason and says what the result would be with it. A surprising result, a small spread or a p value that does not fit the averages is not enough. We only write that down, because another test or an adjusted analysis can explain it.
- **Pooling:** random effects. Trials use different scales and count on different areas, so the grade uses the standardized difference.
- **One common spread per scale:** to standardize, a difference is divided by how much people differ. If every trial used its own spread, a trial whose people happened to be alike would look better than the others with the same gain. So the concern card can fix one spread for a scale, and every trial on that scale is divided by it. For hair counts it is 20 hairs per cm².
  - **Trials on other scales**, such as percent or an area that the paper does not state, are divided by their own spread, with Hedges' correction for small samples.
  - **The check:** every grade is repeated with a spread a quarter smaller and a quarter larger. A letter must not change; a test makes sure of that.
  - **The same for our other assumptions:** we repeat every grade with a correlation of 0.4 and 0.8 instead of 0.5, and with 70% of the people where the number randomized stands in. We call a result a benefit or harm only if its interval excludes no effect every time. "May help, not certain" needs at least 0.2 standard deviations every time.
  - **The papers' own tests:** a paper may say that it found no significant difference, while the interval that we worked out from its averages excludes no effect. Then we repeat the result with an interval for this trial that just includes no effect. If the trials together no longer exclude it either, we say "may help, not certain" instead of a benefit. The letter stays the same. An interval or an exact p value that the paper prints is its own word already, so it is never widened.
- **Difference in the unit itself:** for hair loss, hairs per cm² are pooled separately, only when at least three trials report them. With two, we show both results.
- **The interval around the pooled result:** from three trials on we use the Hartung-Knapp interval, never narrower than the ordinary one. With exactly three it can still be too wide, and the Cochrane Handbook would allow the ordinary one if all three point the same way. We stay with the wider one, because that is the more cautious choice.
- **Exactly two trials:** we use the ordinary interval. Hartung-Knapp multiplies the error by 12.7 here instead of 2, so two good trials that each find a benefit can end as "no clear benefit".
  - **In a [published simulation](https://pmc.ncbi.nlm.nih.gov/articles/PMC4471592/)** of two trials that do not really differ, the ordinary interval found a real effect in 61% of cases and Hartung-Knapp in 15%.
  - **The price:** if the two trials really differ (I² 50%), the ordinary interval found an effect that was not there in 22% of cases, Hartung-Knapp in 5%. So if a result from two trials loses a point for imprecision, the page says next to it that the real uncertainty may be larger.
  - **Where the two intervals disagree today:** finasteride on the scalp for men, and spironolactone added to minoxidil for women. The ordinary interval gives "benefit", Hartung-Knapp would give "no clear benefit". The letters are the same either way.
- **Yes/no outcomes**, such as the share of people who improved: pooled as a risk ratio, with the same random effects and intervals. A risk ratio of 2 means that twice as many people improved.
  - **The numbers:** how many people improved in each group and out of how many. If a paper prints only percentages, we turn them back into people. If it does not say how many people it analysed, the rule for averages above applies.
  - **The good result counts:** if a paper counts the people who did not improve, we count the others. Otherwise the same trial would give another ratio.
  - **Nobody improved in one group:** no ratio can be calculated from zero, so half a person is added to every number. A trial where nobody improved in either group adds no numbers.
  - **Results for groups of different people** in one trial, such as mild and severe cases, are added up.
  - **Limits:** an important benefit is a risk ratio of 1.25 or more, an important harm one of 0.8 or less. "May help, not certain" needs at least 1.11. For imprecision we count the people who improved, in both groups together.
  - **Averages and shares are never pooled together.** If the main outcome is a share, a trial that prints only averages counts in words. If no trial prints a share, the averages are pooled, and the grade loses a point because the main outcome is missing. A trial that names the main outcome only in words does not change that.
  - **In plain numbers:** the page also shows how many more people out of 100 improved. For the pooled result we start from the middle one of the shares that improved without the treatment.
  - **When we wrote this:** the risk ratio and the number of people needed stood here before we read any study that needs them. The details above were added on 19 December 2026, after the papers on double chin and under-eye bags had been read.
- **A difference printed only as an interval:** some papers print the average of each group and the interval of the difference, but not the difference itself. Then the averages give the difference and the interval gives only its error. If the averages are missing too, we take the middle of the interval.
- **Split-body trials:** each person counts once, although both sides are measured. If the trial had further groups, only the people who had the two sides we compare count.
- **Different results at different places on the body:** if a trial measures two places, finds a difference at only one, and gives no usable numbers for the other, we do not use the number it prints. The trial counts as one that reports different results in words.
- **Numbers for several places on the body:** we average them, unless we rank the places apart. They come from the same people, so the interval of the average is as wide as the average interval, not narrower.
- **Separate results for one cause**, such as men, women, the frown lines or the lines beside the eyes, count only for that cause. A result for all of them together is used only for a cause without a result of its own. If one of the compared groups has no men at all, the trial says nothing about men, and the other way round.
- **Several doses in one trial:** the approved dose for this problem counts, for example 1 mg of finasteride. If several are approved, the highest of them, for example 5% minoxidil solution rather than 2% for men. If no dose is approved, the highest one.
- **p printed only as a limit:** many older papers print a difference and "p < 0.001", without an interval.
  - **Not pooled:** we show the difference but do not pool it. The Cochrane Handbook allows reading "p < 0.001" as "p = 0.001". In a large trial that would shrink a big effect to a small fraction of its size and then make the other trials look inconsistent with it.
  - **Patients count:** if the limit is 0.05 or lower, the interval must exclude zero, so the patients of that trial count for imprecision.
  - **Direction counts:** its direction is compared with the other trials. If no trial can be pooled, it decides the direction.
  - **Weak point:** only significant results are printed this way. So we never prefer such a result to a later measurement in the same trial, and trials that only say "no difference" still count against it as inconsistency.
  - **Added late:** we wrote this rule after reading the papers on finasteride tablets, and their grade then depended on it. Since the FDA review of these trials was entered (version 0.10), it no longer does: the review prints the intervals that the 1998 paper leaves out, 95 to 117 hairs in one half of the trial and 94 to 121 in the other.
- **Numbers that stand only in a figure:** if the text of a paper gives no usable number, we look at its figures. We use a figure only if it prints the number. We never measure bars or lines.
- **Counting area (hair loss):** hairs counted on a stated area, for example a circle of 5.1 cm², are converted to hairs per cm². Changes in percent are not.
- **Patients for imprecision:** those in trials with usable numbers, and those covered by the rule on p limits above.
- **Trials that mixed causes**, for example men and women, without separate results count for both causes. If they hold over half of the patients, that is one indirectness problem. A trial that we read for two problems, for example skin and nails, gives each problem only its own results. Having a cause in each of them does not make it a mix.
- **Unpublished trials:** a registered trial without results lowers the grade only if it asks the same question. We judge each one and keep the reason.
- **Trials we cannot read:** a published trial with neither an abstract nor a free copy is judged from its title. If it asks the graded question, the page says that it exists and that we have not read it. It never changes a grade. If it is the only trial of the question, we give no grade and do not say "No fair test".
- **Direction:** benefit or harm when the 95% interval excludes zero, also with the other values that we try for our assumptions and with the papers' own tests. Mixed when trials with at least a quarter of the patients contradict the overall result. Otherwise "may help" from 0.2 standard deviations on, and no clear benefit below that (section 2). If no trial gives usable numbers, the page says "Cannot tell yet" instead, because "no clear benefit" would sound like a tested result.

**Where the thresholds come from:**

| Threshold | Source |
|---|---|
| 800 patients, 240 for two points | Core GRADE, paper 2: 400 per group, and under 30% of that for two points. That many people are needed to find a small difference (0.2 standard deviations) reliably. |
| 0.2 standard deviations for "may help", and for "hardly matters" between two treatments (section 8c) | IQWiG General Methods 8.0 uses 0.2 as the limit for a relevant difference. IQWiG asks that the whole interval lies beyond it. For "may help" we do not ask that: there it only chooses between two words for an uncertain result. For "about the same" the whole interval has to lie within it. |
| Risk ratio of 1.25 and 0.8 for an important difference | The usual limit of NICE. GRADE uses 1.25 and 0.75. 0.8 is the same distance as 1.25 the other way round (1 ÷ 1.25), so the answer does not depend on which group is named first. |
| Risk ratio of 1.11 for "may help", and 0.90 to 1.11 for "hardly matters" between two treatments | IQWiG General Methods 8.0, tables 3 and 4: for symptoms that are not serious, its smallest relevant effect is a risk ratio of 0.90 or 0.2 standard deviations. 1.11 is 0.90 the other way round. |
| 300 events | The GRADE handbook's rule of thumb. 90 is the same 30%. |
| Three trials before two treatments get a grade, two before we call one of them easier to recover from (section 8c) | Ours. A single trial should not decide the answer. |
| Same side of "no effect" | Core GRADE, paper 3: no point is lost if most trials are on one side of the threshold, even when I² is high. |
| A quarter of the patients | Ours. Core GRADE says "a substantial proportion" and gives no number. |
| I² above 50% | Ours, within the range the Cochrane Handbook calls moderate to substantial. Core GRADE judges the overlap of intervals by eye. |
| Important difference: 0.5 standard deviations | Ours, where the card has no published value. The Cochrane Handbook calls 0.5 a moderate difference. |
| Small trial: under 200 patients | Ours. Core GRADE gives no number; its example had trials of 40 to 234 people. |
| The ordinary interval for two trials | [Cochrane Handbook, section 10.10.4](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10): Hartung-Knapp is advised only for more than two trials. In its example with two trials the ordinary interval may be preferred, but must be read with caution. |
| Changes before final values, even without a printed spread | [NICE Guidelines Technical Support Unit, 2021](https://www.bristol.ac.uk/media-library/sites/social-community-medicine/documents/mpes/gmd-2-continuous-jan2021.pdf), section 5.2.2. The formula stands in the [Cochrane Handbook, section 6.5.2.8](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06), which asks to use it sparingly and to try other values. |
| Correlation of 0.5 between start and end | The same NICE document, which calls it slightly conservative on average. In the collection of trials it cites the middle half lies between 0.40 and 0.81, with 0.83 as the median for device measurements and 0.44 for symptoms. In our hair trials that print enough to work it out (46 groups in 11 studies) the median is 0.91. |
| Small-study test | Core GRADE, paper 4, and the Cochrane Handbook, section 13.3.4.4: only with 10 or more trials, and only if their sizes differ. We use Egger's test. The usual error depends on the size of the effect itself and can give a false alarm, so we use one that depends only on the number of people ([Pustejovsky and Rodgers 2019](https://pubmed.ncbi.nlm.nih.gov/30506832/)). |

**Where we differ from Core GRADE on purpose:**

| Core GRADE | We | Why |
|---|---|---|
| Experts judge each problem and explain it | Fixed rules run by code | The same data must always give the same grade. |
| Looks at the number of patients only when the effect is large | Always | Most trials in aesthetic medicine are small, and early results of small trials often do not hold. |
| Trials at high risk of bias must hold about 55 to 65% of the weight | Over half of the patients, and "unclear" counts as high | Stricter. Old trials are often free to read only as an abstract. |
| If good and poor trials agree, no point is lost for bias | Only if the good trials would be enough alone | Stricter. With few people, trials seem to agree even if they do not. |
| Judges measured averages in their own unit | Standardized difference | Trials use different scales. |

**Score to grade:**
- **4** = A
- **3** = B
- **2** = C
- **1** = D

**Overrides:**
- The rules are run by code, so the same data always gives the same grade.
- A grade may be overridden only with a written reason, which is published next to the grade with the name of the person who decided.

## 8b. Linked factors: the rules

This follows Core GRADE for studies without randomization.

**Start:**
- A body of observational studies starts at **2 (C)**. Nobody can be assigned by lot to smoke or to have low iron, so people with and without the factor may also differ in ways that nobody measured. The low start already counts that.
- No studies gives **No studies**.
- Several papers about the same people count once, as in section 8.

**Risk of bias:** the missing randomization alone never costs another point. Six questions look for other problems:

| Question | Example of a problem |
|---|---|
| Were both groups chosen in the same way? | Patients of a hair clinic are compared with its staff. |
| Was the factor measured well, and before the concern could change it? | People are asked about stress only after their hair fell out. |
| Was the concern checked in the same way in both groups? | A doctor examines one group, the other fills in a questionnaire. |
| Were known differences between the groups taken into account? | Smokers also spend more time in the sun, and the study ignores it. |
| Are the results of nearly everyone known? | Blood tests are missing for many people, or mostly in one group. |
| Are all results reported? | Only the blood tests that differ are mentioned. |

- **High risk** means at least one problem serious enough that it may have changed the result. **Low risk** means none, apart from the missing randomization. **Unclear** means that we could read only the abstract.
- **What it costs:** 1 point, never 2, if over half of the people are in studies at high or unclear risk.
- **Some concerns** means a smaller doubt, such as something the paper does not describe. It is shown on the page, but costs nothing.
- **Known differences:** they stand on the card (section 3). For each one we record what the study did, and the code judges it:

| What the study did | Most important differences | Others on the card |
|---|---|---|
| Took it into account in the calculation, paired people, studied only people who are the same in this, or prints separate results for each group | fine | fine |
| None of these, but prints the numbers of both groups, and they are close | some concerns | fine |
| Did it only in part, for example in one of the two groups, or does not say clearly | some concerns | some concerns |
| Ignored it | **serious problem** | some concerns |

  Close means: averages less than a quarter of a standard deviation apart, or shares less than 10 in 100 apart. The sentence "the groups did not differ" alone does not count.
- **Ratings from reviews:** if we cannot read a study, but a qualifying review answered such questions about it, we use the review's answers and say so. We do not use totals, such as the number of stars on the Newcastle-Ottawa Scale, because a total does not show which problem a study has.
- **Mendelian randomization studies:** checked mainly for whether the genes used could affect the concern through another route. This replaces the question about known differences.

**How results are combined:** some studies compare averages, such as the ferritin level of people with and without hair loss. Others count how many people in each group have a shortage, or print only a ratio. Each study gives one number in the same unit, standard deviations. Above zero means that the factor goes together with the problem.

- **Which result of a study counts:** the first of these that has usable numbers. The order is the same for every study and never depends on how large the results are.
  1. a ratio or difference that takes other differences between people into account. With several, the one that takes the most into account.
  2. average levels, or medians with quartiles
  3. shares of people. If a paper uses several limits, such as ferritin below 15 and below 30, we take the one that splits all its people most evenly.
  4. a ratio or difference that takes nothing else into account
  5. averages with an exact p value
- **Which measurement counts:** the most direct one on the card with usable numbers. One that shows the factor only indirectly, such as haemoglobin for iron stores, counts only if the paper reports no direct one.
- **Separate results**, such as before and after menopause, are combined and used instead of the plain total.
- **Women and men:** a study of women only says nothing about male pattern hair loss, and a study of men only says nothing about female pattern hair loss, so it is left out there. A study of both without separate results counts, but see indirectness below.
- **Studies we cannot read:** named next to the grade, never counted, as in section 8.
- **Ratios and shares:** an odds ratio becomes standard deviations with a fixed factor: its natural logarithm times 0.55. An odds ratio of 2 is 0.38 standard deviations. A ratio per step of the factor, such as "per 10 ng/mL", is converted with the spread between people, if the paper prints it.
- **Blood levels** are compared on a log scale, because a few people have very high values and pull the average up. Printed averages are converted with a published formula. If the standard deviation is more than twice the average, a few people decide the average, so we do not use it and take the next result.
- **Limits picked to fit:** some authors search for the limit that separates their two groups best. Such a result is shown, but never counts.
- **Shown, but not pooled:** how bad the problem is among people who have it, and whether a treatment works better with or without the factor. Studies that use genes (Mendelian randomization) also stand apart, because they make other mistakes than the rest.
- **Numbers in doubt:** if the printed numbers of a result cannot all be right, the study waits until a person has looked at it.
- **Only words:** a study that says "no difference" without numbers is not pooled, but it counts against a link as in section 8.
- **How many people a study counts for** follows from its precision: as many as two equal groups would need to be equally exact, if everybody's own value were known. So 50 patients against 5,000 others count as about 200 people. A rare shortage or a median also tells less than the number of people suggests.
- **Pooling:** random effects, with the same intervals as in section 8. Each cause gets its own grade. The page also shows the result in plain numbers: by how many percent the level differs, and the odds ratio from the studies that count people.

**Downgrades:** the same five problems as in section 8, with four changes:
- Risk of bias is judged with the six questions above and costs 1 point at most.
- Indirectness has two parts here: over half of the people are in studies that measured the factor only indirectly, or in studies that mix causes without separate results.
- Imprecision uses the same limits of 800 and 240 people, counted as described above. An interval that includes zero costs nothing if all of it is too close to zero to matter (see "Not linked" below), because then the answer is clear.
- Reporting bias is judged only with the small-study test. Such studies are rarely registered, so nobody can tell how many were never published.

**Upgrades:** add points only if none of the five problems took a point off. We expect that to be rare.

| Reason | Add 1 when… | Add 2 when… |
|---|---|---|
| **Large association** | the whole 95% confidence interval of the risk or hazard ratio lies above 2, or all of it below 0.5 | all of it lies above 5, or below 0.2 |
| **Dose-response** | the further the factor is from normal, the stronger the link, and the pattern passes all four checks below | — |
| **Confounding would hide the link** | every likely bias would make the link look weaker than it is | — |

**Why the whole interval:** a ratio of 5.2 looks strong. But if its interval runs from 1.5 to 18, the true link may also be weak, so it earns nothing.

**Odds ratios become risk ratios first.** Many studies print an odds ratio. If the problem is common, it looks larger than the difference in risk. Say 30 in 100 people without the factor have the problem. An odds ratio of 2 then means 46 in 100 people with the factor: 1.5 times as many, not twice as many.
- **Formula:** risk ratio = odds ratio ÷ (1 − share + share × odds ratio), used for both ends of the interval. The share is how many of the people without the factor have the problem.
- **Example:** an odds ratio of 3.1 with an interval from 2.3 to 4.2. If 5 in 100 people without the factor have the problem, it becomes 2.8 (2.2 to 3.6) and earns a point. If 30 in 100 have it, it becomes 1.9 (1.7 to 2.1) and earns nothing.
- **Where the share comes from:** studies that did not pick people because of the problem. With several, we take the median. With none, we take a population study of people of similar age and sex. If nobody has measured it, an odds ratio earns nothing.
- **No conversion:** if a paper also prints a risk or prevalence ratio, we use that. Hazard ratios stay as they are.

**Dose-response, four checks:**
1. The pattern was tested over at least three levels of the factor, or over its whole range. High against low is not enough.
2. Known differences between people were taken into account, and nothing else that we know of is likely to explain the pattern.
3. It shows within single studies, not only when different studies are compared.
4. At least two studies of different people tested it, and they agree.

**Only real counts:** a large association is judged only from studies that count people or print a ratio. An average turned into a ratio does not count.

**One finding, one point:** for a large association we compare everyone who has the factor with people who do not. If only the most extreme group shows a strong link, that is dose-response and not a second reason.

**Score to grade:** the same as in section 8, never below 1 (D) or above 4 (A).

**Direction:** it follows from the pooled result and its 95% interval.
- **Linked**: the whole interval lies above zero. The factor is more common, or the level worse, in people with the problem.
- **Opposite**: the whole interval lies below zero.
- **Not linked**: the whole interval lies between −0.2 and 0.2 standard deviations. Any link is too small to matter.
- **Unclear**: everything else. Also if studies that report only in words contradict the pooled result and hold at least a quarter of the people.

"Linked" does not mean that the factor causes the problem.

**Where these numbers come from:**

| Number | Source |
|---|---|
| 0.55 for the logarithm of an odds ratio | [Cochrane Handbook, section 10.6](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10), after [Chinn 2000](https://pubmed.ncbi.nlm.nih.gov/11113947/). Exactly √3 ÷ π. |
| Averages to the log scale | [Higgins, White and Anzures-Cabrera 2008](https://pmc.ncbi.nlm.nih.gov/articles/PMC2978323/), method 1. The technical support unit of NICE prints the same formula. |
| Spread from quartiles: their distance ÷ 1.35 | [Cochrane Handbook, section 6.5.2.5](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06) |
| Too small to matter: 0.2 standard deviations | IQWiG, General Methods 8.0, section 10.3.3. It is also the small difference behind our limit of 800 people. |
| Standard deviation more than twice the average | Ours. In our test, such an average told almost nothing. |
| The limit that splits people most evenly | Ours. It is the most exact one, and choosing it needs no look at who has the problem. |

## 8c. Two treatments against each other: the rules

"Laser or needles?" Sections 8 and 8b cannot answer that. They ask whether a treatment does more than none. So a comparison of two treatments gets a grade of its own, on a page of its own. It never enters the ranking and never changes a grade from section 8.

**The question:** which of the two does more for the main outcome on the card?

**Which trials count:**
- Randomized trials in which one group got the first treatment, one group got the second, and neither got anything else. The two "groups" may be two sides of the same face.
- Not trials in which both groups also got the same third treatment. It can make the two look more alike than they are. The usual care around a session, such as a numbing cream before it or a soothing cream for the first days, is no treatment. A product used for weeks is one, if it is on our list or sold for the same problem.
- Never two treatments that were each compared with a placebo, but not with each other. The people in those trials differ, so the result would say as much about the trials as about the treatments.
- Numbers from the table of a guideline (section 6) are not used here.

**From three trials on:** with one or two, we show the trials on the pages of the treatments and give no grade.

**What is the same as in section 8:** which outcome counts, how numbers are read and pooled, the five checks, and the way from points to a letter. If the card names two shortest follow-ups, the longer one of the two treatments holds.

**What differs**, because the question has two sides. "Hardly matters" means closer to no difference than 0.2 standard deviations, or for a yes/no outcome a risk ratio between 0.90 and 1.11:

| Check | For two treatments |
|---|---|
| **Imprecision** | 2 points off as soon as the interval reaches past what hardly matters on both sides, because then either of the two may be the better one. In section 8 that takes an important benefit and an important harm. No point for the interval if all of it hardly matters: that is an answer, too. |
| **Inconsistency** | The same test. But if all trials together favour neither of the two, because the difference hardly matters and may be chance, then no trial can be on the "other side". The trials contradict each other only if at least a quarter of the people are in trials that found the first one better, and another quarter in trials that found the second one better. |
| **Indirectness** | "Only measured, seen by nobody" is asked about the treatment that did better. |

**The answers.** The first one that fits counts:

| Answer | When |
|---|---|
| **Trials contradict each other** | The check for inconsistency took a point. |
| **Cannot tell yet** | No trial prints a difference for this outcome that we can use. |
| **About the same** | All of the interval hardly matters, also with the other values that we try for our assumptions. |
| **One did better** | The 95% interval excludes "no difference", also with those other values. With grade D we add "but not certain". |
| **No clear difference** | Everything else. The trials cannot tell the two apart. This does not mean that they are equally good, and not that both work. The page says so every time. |

Unlike in section 2, there is no "may do more" here. Which treatment is named first changes nothing.

**What each trial found** stands next to its title. It comes from its numbers if we can use them, otherwise from its words. If its numbers and its own test of the same result do not agree, we write "no clear difference". The answer above comes from all numbers together, never from counting the trials.

**Recovery and side effects** stand next to the answer, from the same trials, without a grade:
- For every sign, such as redness, crusts or dark spots, we take what the trial says about the difference. If it only prints how many people had the sign, we compare the two shares as in section 8. A sign that nobody had, or that everybody had after both treatments, says nothing.
- We call one treatment easier to recover from only if at least two trials report a shorter recovery or fewer side effects after it, and no trial reports the opposite for any sign. "No clear difference" needs two trials as well. Otherwise the page says how many trials found what.
- Pain, burning and bleeding belong to the session itself. They are shown, but they are not part of the recovery.
- A table side by side takes its numbers from one trial, the one that prints the most of them. Numbers from different trials do not belong in one row, because the people and the devices differ. A note under the table says what the same trial reports without numbers, and what other trials found and this one did not.
- We never count how many rows a treatment "wins". Two more days of redness do not weigh as much as a scar.

## 9. Durability, downtime and cost

- **Durability:** how long the effect lasts. For many treatments the honest answer is "only while you keep using it" or "until it wears off", and we say so.
- **Downtime:** taken from trials where reported, otherwise from regulatory documents or professional guidance, with the source named. How we compare the recovery after two treatments: section 8c.
- **Cost:** shown only with a source, country and date.
- **Prescription-only medicines:** where local rules require, cost is not shown.

## 10. Independence

- We take no money from clinics, manufacturers or anyone selling treatments.
- We show no advertising and sell no ranking positions.
- We do not publish reviews of doctors or clinics.
- "Patient satisfaction" means satisfaction measured in published studies.

## 11. Corrections

- **Changes:** every changed grade and every corrected error is listed in the public corrections log, with its date and the reason.
- **Reporting errors:** readers can report errors.

## 12. Use of AI

- **Where we use it:** language models help search, screen and extract data, and draft most of the text on the site.
- **Which models:** two different AI models read every new study, and a third reading settles what differs. From time to time we check the data again with other or newer models.
- **What it never does:** set a grade. Grades are calculated by the rules in section 8.
- **Human check:** a person reads every page before it goes online. This is not a check of every number against its source.

## How these rules developed

When a rule decides a result, we do not settle it by habit. We look up how the main institutions handle the same problem today, compare their answers, test the options on numbers, and write down what we chose and what we turned down. Often the answer is that nothing changes, and we write that down too. Every three months we check whether the sources have changed. The newest question stands first.

The dates are those of the sources. The site opened on 16 December 2026. Everything up to version 0.17 was settled before that. Later changes carry their own date in the change log.

### Do weak trials spoil the grade of good ones?

A treatment lost a point as soon as more than half of the people were in weak trials, even if good trials found the same. So a new weak trial could lower a grade, although the good evidence was as strong as before.

- `Dec 2025` **[IQWiG General Methods 8.0](https://www.iqwig.de/methoden/general-methods_version-8-0.pdf)**: look at the better trials first. Adding the others can make the conclusion stronger, not weaker. If the better trials alone show no significant effect, all trials count, and the weakest one sets how sure we can be (3.1.4).
- `Oct 2026` **[GRADE Book](https://book.gradepro.org/guideline/risk-of-bias-randomized-trials)**: compare trials at low and at high risk of bias. If they agree, taking off a point is probably not right. But if there are few people, the comparison will hardly find a difference that is there.
- `2025` **[Core GRADE, paper 4](https://doi.org/10.1136/bmj-2024-083864)**: no point is lost if good and poor trials agree. We read it earlier in December 2026 and could not open it again for this change.
- `Aug 2022` **[Cochrane Handbook, chapter 7](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-07)**: one way is to rest the main result on the trials at low risk of bias. That the two kinds do not differ significantly does not show that there is no bias (7.6.2).
- `Dec 2026` **[NICE guidelines manual, chapter 6](https://www.nice.org.uk/process/pmg20/chapter/reviewing-evidence)**: very weak trials may be left out, or their influence tested. Decide that beforehand.

- `Our test` We computed all 654 grades of treatments that rest on at least one trial. 514 lose a point for risk of bias, and in 120 of these at least one trial is sounder. In only one of the 120 do the sounder trials have enough people of their own.
- `What we chose` The point is not taken if the sounder trials would be enough alone (section 8).
- `Turned down` Agreement as the only condition: 22 letters would rise, some because of a single sounder trial with as few as 13 people. Keeping the old rule: it was simpler, but it let weak trials lower a grade that good trials had earned.
- `Weak point` We knew the result when we wrote the rule. The one letter that changes is close to the limit: without any one of three of its four sounder trials, it would be a C again. Makers paid for all four, and all four have some concerns, none a low risk of bias.
- `Effect` Skin boosters for wrinkles go from C to B. No other letter changes.

### What if our numbers and the paper's own test disagree?

In a trial of a collagen drink for wide pores with 50 people (Chang and colleagues, 2021), the table marks the difference from placebo as not significant. The paper prints averages, but not how much the changes vary, so we work out the interval ourselves. Ours excludes no effect. The page would have said "smaller pores", although the trial itself does not claim that.

- `Aug 2023` **[Cochrane Handbook, chapter 6](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06)**: if a paper prints only "p < 0.05", take p = 0.05 as a cautious choice. For "not significant" it says that this is not a solution (6.5.2.3). If a spread had to be filled in, test what other values change (6.5.2.7).
- `Nov 2026` **[Cochrane Handbook, chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)**: repeat the result with other choices wherever a decision was unclear, for example where a spread is missing (10.14).
- `Nov 2026` **[Cochrane Handbook, chapter 15](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-15)**: "no evidence of an effect" is not "evidence of no effect". Do not divide results into significant and not significant (15.3.2 and 15.6.4).
- `Mar 2020` **[GRADE guidelines, paper 26](https://doi.org/10.1016/j.jclinepi.2019.10.014)**: the wording follows the best estimate and the certainty, for example "may increase".
- `Dec 2025` **IQWiG General Methods 8.0** and `Dec 2026` **[NICE guidelines manual, chapter 6](https://www.nice.org.uk/process/pmg20/chapter/reviewing-evidence)**: we found no rule for this case.

- `Our test` We looked at all 472 trial results with numbers behind our 519 grades. In 4 of them the paper reports no significant difference and our interval excludes no effect. With the rule, one answer changes. In the other three, more trials or a wide interval had already decided it.
- `The other way round` In 36 of the 472 the paper reports a better result, but our interval includes no effect. Most of these answers already say "may help, not certain". So now both kinds of disagreement usually end with the same words.
- `What we chose` One more try, as for our other assumptions: it can change the words, never the letter or the numbers shown. We take the smallest error that still fits "not significant", so the rule is as mild as it can be.
- `Turned down` Saying "no clear benefit" as soon as a paper finds nothing significant: small trials miss real effects, and the numbers do favour the treatment. Using the wider interval for the result itself: the real p is not known, so we would show a number that nobody measured. Believing the paper whenever it reports a better result: 22 answers would then sound surer than our numbers are.
- `Weak point` We knew the result: the rule began with this one trial. A paper can also test something else than we compare, for example final values instead of changes, or several results at once with a stricter limit. We cannot always tell.
- `Effect` No letter. When we tested the rule, one answer changed: collagen powders and drinks for wide pores, from "smaller pores, but not certain" to "may help, not certain". Later the same day we read one more trial in full. With it, the trials together exclude no effect either way, so the page says "smaller pores, but not certain". On the day the rule went online, it changed no answer.

### Which of two treatments does more?

"Laser or needles?" is what many people want to know. Until now we showed the trials that compare two treatments, but gave no grade for the comparison.

- `Nov 2026` **[Cochrane Handbook, chapter 15](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-15)**: if the interval is wide and includes no difference, it is wrong to say that there is none (15.6.4). Whoever says that one treatment may be better has to add that the other one may be, too.
- `Oct 2019` **[Cochrane Handbook, chapter 11](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-11)**: two treatments that were each compared with a third one, but not with each other, were never assigned by chance against each other. Such an indirect comparison is an observation, even if every trial is randomized (11.2.2).
- `Dec 2025` **[IQWiG General Methods 8.0](https://www.iqwig.de/methoden/general-methods_version-8-0.pdf)**: a result that is not significant does not show that two treatments are equal (10.3.2). For that, the whole interval has to lie in a range of differences that do not matter, and the range has to be fixed beforehand (10.3.5). Comparing results from different trials without any adjustment is rejected (10.3.8).
- `Dec 2026` **[NICE guidelines manual, chapter 6](https://www.nice.org.uk/process/pmg20/chapter/reviewing-evidence)**: if no meaningful difference was found, say whether the two are equal or whether nobody can tell. Counting trials like votes is not an acceptable summary (6.5).
- `Apr 2025` **[Core GRADE, paper 2](https://doi.org/10.1136/bmj-2024-081904)**: if an effect is too small to matter, rate how sure we are of "little to no effect". Take two levels off if the interval includes both an important benefit and an important harm.
- `Abstract only` Core GRADE, paper 5 (BMJ 2025), and GRADE guidelines, paper 8 (2011): treatments that were never compared directly lose one or two levels.

- `Our test` Our data hold 226 pairs of treatments that at least one trial compared directly, and 21 pairs with three trials or more. We tried the rules on these 21.
  - Naming the two in the other order gives the same letter and the same answer every time.
  - With the limit of section 8 for two points (0.5 standard deviations on both sides), three pairs get a better letter. Two of them would be "B, no clear difference", although the interval of one runs from −0.27 to +1.01. That reads like proof that the two are equal.
  - In two pairs the trials together show a difference of about zero. Taking the sign of such a number seriously would have made the trials "contradict each other".
  - "May do more", as in section 2, would have appeared in five pairs. In all five, most of the people were in trials that found no clear difference.
- `What we chose` Section 8c: direct comparisons only, three trials or more, the limit of 0.2 standard deviations on both sides, and "no clear difference" always with the sentence that this does not mean equally good.
- `Turned down` Comparing two grades against placebo. "May do more". Trials in which both groups also got a third treatment: it would add one pair to the 21. A score for how many rows of a table a treatment wins.
- `Weak point` We knew the results of these trials when we wrote the rules, and we tried several versions. The limit of three trials is ours. "About the same" has not been reached by any pair yet. One trial of two lasers prints two ratings, and only one of them shows a difference. We count the one that the paper names first, a rule from before we read it. With the other one, "no clear difference" with grade C would become "trials contradict each other" with grade D. That C also rests on a trial that does not say how many people took part and so counts as 0. With 19 people or more, it would be a D.
- `Effect` First grades of five pairs, all for acne scars: one C and four D. A fractional laser did better than platelet-rich plasma, but that is not certain. In the other four there is no clear difference. No grade of a single treatment has changed.

### What if a paper does not say how many people were randomized?

We weigh trials by the number of people randomized. Some papers print only how many were analysed. Our program then counted 0 people, so a large weak trial weighed nothing. We noticed it while reading a trial of calcium for brittle nails (PMID 11185608): 683 women were analysed, and it counted as 0.

- `Oct 2019` **[Cochrane Handbook, chapter 5](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05)**: write down both numbers for each group, the people randomized and the people analysed (5.3.6). It does not say which one to use if the other is missing.
- `Nov 2026` **[Cochrane Handbook, chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)**: papers often leave unclear whether their numbers cover everybody who was randomized. Ask the authors if possible, and say openly what you assume (10.12).
- `Dec 2025` **[IQWiG General Methods 8.0](https://www.iqwig.de/methoden/allgemeine-methoden_v8-0.pdf)**: a result is generally not used if more than 30% of the people are missing from the analysis (10.3.11). It does not say what to do if nobody knows how many are missing.
- `Not read` The Core GRADE paper on imprecision (BMJ 2025) and the NICE guidelines manual were closed to our program.

- `Our test` We computed all 290 grades again. In 82 of the 895 trials behind them, the number randomized is missing. Seven of these print the number analysed, 1,327 people in all. Six grades change, two of them by a letter.
- `What we chose` The number analysed stands in. It is printed, and it is closer to the truth than 0.
- `Turned down` Keeping 0: the trials that report worst would then weigh least, and their weaknesses would not count. Leaving such trials out: their results would be lost. Using the number analysed for every trial: a trial that lost many people would look as if it had been planned small.
- `Weak point` We knew the results when we made this change. We made it because 0 is wrong, and it moves one letter down and one up. We have not asked the authors. The other 75 trials print neither number and still count as 0 people.
- `Effect` Tretinoin cream for wrinkles goes from B to C: 59% of the people are now in trials at high or unclear risk of bias, more than half. Before, it was 45%. Other supplements for the nails go from D to C: with the calcium trial they rest on 843 people instead of 160. Four more grades keep their D with a new number of people.

### Must a cream and an injection be followed for the same time?

Creams against wrinkles are used every day for months, and the FDA counted the result after 24 weeks of use. Injections and needles are given in one or a few sessions, and then nothing more is done. Our card for wrinkles had one shortest follow-up for both, 24 weeks.

- `Aug 2023` **[Cochrane Handbook, chapter 3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-03)**: choose the time of measurement beforehand, by the course of the condition and the length of the treatment (3.2.4). It names no shortest time.
- `Dec 2025` **[IQWiG General Methods 8.0](https://www.iqwig.de/methoden/general-methods_version-8-0.pdf)**: the shortest duration of a trial follows the accepted standards for showing that this kind of treatment works, above all the guidance of regulators (3.2.3). What is used for years needs long trials.
- `2021 to 2026` **FDA, five approvals of injections for fine lines or aging skin**: the share of people who improved was counted 4 weeks after the last session in two of them ([P110033/S059](https://www.accessdata.fda.gov/cdrh_docs/pdf11/P110033S059B.pdf), [P110033/S099](https://www.accessdata.fda.gov/cdrh_docs/pdf11/P110033S099B.pdf)), after 8 weeks in one ([P170002/S012](https://www.accessdata.fda.gov/cdrh_docs/pdf17/P170002S012B.pdf)), after 12 weeks in one ([P050052/S162](https://www.accessdata.fda.gov/cdrh_docs/pdf5/P050052S162B.pdf)), and a year after the first session in one ([P030050/S039](https://www.accessdata.fda.gov/cdrh_docs/pdf3/P030050S039B.pdf)).
- `Not read` The Core GRADE paper on indirectness (BMJ 2025) and the NICE guidelines manual were closed to our program.

- `Our test` We graded the 14 treatments with 4, 8, 12 and 24 weeks. With 12 or 24 weeks, hyaluronic acid filler has a C instead of a B, because its largest trial counted the result after 8 weeks. With 4 weeks, skin boosters have a C instead of a D. All other letters stay the same.
- `What we chose` A card may name a second shortest follow-up for treatments given in sessions, counted from the last one. For wrinkles it is 8 weeks, the same as for under-eye bags. Creams and tablets keep 24 weeks. We wrote this down before we read a result of these trials.
- `Turned down` 24 weeks for everything: most trials of injections end before that, and the reason would be our card, not the trials. 4 weeks: part of what is seen then can be swelling. 12 weeks: it would set aside a trial that the FDA accepted.
- `Effect` First grades of 14 treatments with needles and injections for wrinkles: one B (hyaluronic acid filler), nine D, and four without a trial that has a comparison group. The B depends on this rule: with 24 weeks it would be a C. No other grade has changed.

Lamps came next, and they are neither. A light mask for home use is worn for some minutes several times a week, for weeks on end.

- `2012 to 2026` **FDA, four clearances of lamps for wrinkles**: the result was counted 8 weeks after the start and again 3 months after the last use in two of them ([K120775](https://www.accessdata.fda.gov/cdrh_docs/pdf12/K120775.pdf), [K140471](https://www.accessdata.fda.gov/cdrh_docs/pdf14/K140471.pdf)), after a course of 6 weeks in one ([K242382](https://www.accessdata.fda.gov/cdrh_docs/pdf24/K242382.pdf)), and in week 14 in one ([K260598](https://www.accessdata.fda.gov/cdrh_docs/pdf26/K260598.pdf)).
- `Our test` With 24 weeks from the start, or with 8 weeks after the last use, lamps for wrinkles get the same letter, a D: the trials are few, small and mostly at risk of bias.
- `What we chose` Lamps count like creams, 24 weeks from the start, because they are used in the same way: often, at home, and as long as the person wants the result to last. We wrote this down before we read a result of these trials.
- `Turned down` A third time for lamps alone: it would follow what the makers chose, and it would change no letter.

### Left eye or right eye?

Some trials give everybody one treatment for the whole face, measure the lines beside both eyes, and print one result for the left eye and another for the right. One person must not count twice, and whoever may choose between the two results can choose the nicer one.

- `2023` **[Cochrane Handbook, chapter 6](https://training.cochrane.org/handbook/current/chapter-06)** (version 6.5, chapter last updated in August 2023): counting eyes instead of people is a mistake, because the two eyes of one person are alike.
- `2019` **[Cochrane Handbook, chapter 5](https://training.cochrane.org/handbook/current/chapter-05)** (chapter last updated in October 2019): how to choose between several results of one study must be fixed beforehand. It names an order of preference, the middle result, or an average.
- `Our test` Eight of our trials about wrinkles print the two sides apart. In six of them both sides lead to the same answer. In two, the right side shows a clear difference between the groups and the left side does not. No letter depends on the choice.
- `What we chose` The right side counts and the left one is named next to it. The choice has nothing to do with the skin. It is only fixed for every trial.
- `Turned down` An average of both sides: its spread depends on how alike the two sides are, and no paper prints that. The side with the clearer result: that would be picking.

### What about trials published as letters?

Journals print short trials as letters to the editor. PubMed has no abstract for a letter, only a title. Our search looked for words such as "randomized" or "placebo", so it missed several trials that reviews cite.

- `Mar 2025` **[Cochrane Handbook, chapter 4](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04)**: do not exclude letters, because they may contain important additional information (4.4.5). For PubMed it recommends a tested filter for randomized trials (4.4.7). We found nothing there about records without an abstract.

- `Our test` Papers without an abstract that name one of our treatments, in five concerns: 511, of which 459 were new to us.
- `What we chose` A second search without any word for the design. Two readings of the title, then the text if a free copy exists. Nothing is graded from a title.
- `Turned down` Leaving it at the reference lists of reviews. They name only the letters that somebody else found. Counting a letter that we cannot read as a trial: the title rarely says how the groups were made.
- `Effect` Of the 459, ten report a study that fits, 375 do not, and for 74 the title does not settle it. Only two of the ten have a free copy. No grade has changed.

### How do we count people who improved?

For double chin and under-eye bags, trials count how many people improved. Section 8 said that such shares are pooled as a risk ratio. It did not say what to do if nobody improved without the treatment, or from which ratio on a treatment "may help".

- `Nov 2026` **[Cochrane Handbook, chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)**: pool ratios, not differences, because ratios vary less between trials (10.4.3). If one group has no events, software adds half a person. That pulls the result towards "no difference". Trials without events in both groups are left out (10.4.4).
- `Nov 2026` **[Cochrane Handbook, chapter 15](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-15)**: turn the pooled ratio back into numbers of people. The middle one of the shares in the comparison groups is often a reasonable start (15.4.4).
- `Dec 2025` **[IQWiG General Methods 8.0](https://www.iqwig.de/methoden/general-methods_version-8-0.pdf)**, section 3.3.3: limits for risk ratios and for averages stand side by side, 0.90 next to 0.2 standard deviations. Whether the good or the bad result is counted has to be decided for each outcome.
- `2024` **[NICE, methods of guideline NG239](https://www.ncbi.nlm.nih.gov/books/NBK603364/bin/NG239-Methods.pdf)**: 0.8 and 1.25 as the usual limits. NICE changed the 0.75 of GRADE to 0.8 to make both sides equal. We know only the summary of a search.
- `Oct 2013` **[GRADE handbook](https://gdt.gradepro.org/app/handbook/handbook.html)**: a quarter more or fewer as the usual limit.
- `Not read` The Core GRADE paper on imprecision (BMJ 2025) was closed to our program.

- `Our test` We calculated the two questions with the most trials in other ways. Deoxycholic acid, 7 trials: risk ratio 2.83 (2.03 to 3.95). As a difference it is 45 more people out of 100 (35 to 55), in standard deviations 1.07 (0.79 to 1.35). Fillers in hollows under the eyes, 6 trials: risk ratio 7.88 (3.61 to 17.19). Without the two trials where at most one person improved without the filler it is 6.27 (4.14 to 9.51). Every way gives a benefit.
- `What we chose` Risk ratios, half a person for an empty group, 0.8 and 1.25 for an important difference, 1.11 for "may help".
- `Turned down` Pooling differences, because they depend on how many people improve without the treatment. Turning shares into standard deviations, because few readers can picture them. 0.75 for an important harm, which we had written down before: then the answer could change with the name of the first group.
- `Effect` No grade of hair loss or dark circles changed. 0.75 instead of 0.8 would change no letter today, and no result needs the limit of 1.11. These are the first grades of double chin and under-eye bags.

### May we take numbers from somebody else's table?

The abstracts of four trials from 1988, with 934 men, say that minoxidil solution grew more hair than placebo. They print no usable numbers, and the papers cost money. PubMed does not have these trials, so we found them late, in the reference list of the European guideline of 2017. Without numbers they could count as words only. The authors of the guideline had the papers and printed the numbers of each trial in a table.

- `Aug 2023` **[Cochrane Handbook, chapter V](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-v)**: in an overview of reviews, the numbers come from the reviews, and authors go back to the papers if something is missing. In an ordinary review they read the papers.
- `Jun 2014` **[AHRQ, review centers in the United States](https://pmc.ncbi.nlm.nih.gov/articles/PMC4066698/)**: numbers from a good earlier review may be used. Some should be checked, but there is no agreement on how many.
- `Dec 2026` **[NICE guidelines manual, chapter 6](https://www.nice.org.uk/process/pmg20/chapter/reviewing-evidence)**: allows the use of existing reviews and of NICE's own earlier tables. It says nothing about single trials from somebody else's guideline.
- `Dec 2025` **[IQWiG General Methods 8.0](https://www.iqwig.de/methoden/general-methods_version-8-0.pdf)**: no. From an earlier review it takes over only the list of studies, not the numbers (section 9.2.1).
- `Oct 2026` **[GRADE Book](https://book.gradepro.org/map)**: we searched eight chapters for such a rule and found none.
- `May 2022` **[Study in the BMJ](https://pmc.ncbi.nlm.nih.gov/articles/PMC9086856/)**: of 10,386 trials in reviews of side effects, the numbers of 17% could not be reproduced. In 3.5% of the pooled results the direction changed.

- `Our test` We checked the table against 26 trials whose numbers we have from elsewhere. 20 were right and 6 were wrong, for example with the numbers of another trial. Of 11 p values, 7 were right.
- `What we chose` Such numbers may fill a gap, under the conditions in section 6. They can never lift a grade above C, and they count only if the letter stays the same in all checks.
- `Turned down` Never using them, as IQWiG does. It is the cleanest way, but then a trial that nobody may read for free hardly counts. So this rule is a way to bridge the time until we have the papers. Using a table without checking it: 6 of 26 rows were wrong. Giving every trial without a p value our common spread: Cochrane allows a borrowed spread only for a small part of the trials, and here it would be most of them.
- `Effect` One letter of 77 questions on hair loss: minoxidil on the scalp for men against placebo, from D to C, and from "May help, not certain" to "More hair". Trials with usable numbers now hold 1,555 men instead of 621. The pooled result is smaller and more exact: 0.67 standard deviations (0.27 to 1.06) instead of 0.89 (−0.04 to 1.83). C holds without any one of the trials from the table, with half their difference and with our common spread. Two more results changed only their numbers: minoxidil on the scalp for women and finasteride on the scalp added to minoxidil for men. Light devices for men stay at D with one reason less: the table gives the size of one more trial, 123 men, and its abstract does not say who paid. So trials paid for by the maker no longer hold most of the people (44% instead of 54%).
- `Weak point` **We knew the result before we wrote the rule.** It began with the question why minoxidil has such a low grade for men. We set the limit of one third wrong after we had counted our 6 of 26. The p values of three of the four trials stand only in the table. We cannot rule out that some men of the national trials also took part in the European one. For the German and the Scandinavian trial, only the guideline says that the groups were drawn by lot. Four trials from 1985 to 1987 with three groups still count as words only, because neither the abstract nor the table says how large the groups were. With groups of equal size the grade would be the same (0.66, 0.38 to 0.94).

### What do we call the lowest grade?

Until version 0.22 grade D was called "Very weak" and was orange-red. That looks like "does not work", but it means that nobody can tell yet.

- `Nov 2026` **[Cochrane Handbook, chapter 15](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-15)**: for very low certainty, say that the evidence is very uncertain, or that a treatment may help but the evidence is very uncertain (table 15.6.b).

- `Our check` The trials show a benefit or a possible benefit for 17 of our 47 grades D on hair loss. For the other 30 they show no clear benefit or contradict each other.
- `What we chose` "Uncertain", in yellow. What the trials found stands before the letter, with "but not certain" at grade D.
- `Turned down` Calling the grade "May help". It would be wrong for 30 of the 47, and Cochrane keeps "may" without a warning for low certainty, our grade C. Grey, because it already means that nobody has tested it properly.
- `Effect` None on any letter. Only the name, the colour and the words changed.

### What do we call a treatment that has no such trial?

Until January 2027 the label was "No RCTs", short for "no randomized controlled trials". Few people outside research know the abbreviation, and it sounded as if nobody had studied the treatment at all.

- `Jun 2024` **[James Lind Library, essay 1.2](https://www.jameslindlibrary.org/essays-essay/1-2-why-treatment-comparisons-are-essential/)**: many problems get better on their own, and placebo has effects too. So only a comparison can tell what a treatment does, and the comparison has to be fair.
- `Jul 2026` **[Cochrane Handbook, chapter III](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-iii)**: if no study gives data on a result that matters, say so. "No evidence of an effect" is not "evidence of no effect".

- `Our check` The label stood next to 1,088 of our grades. For 678 of them there are randomized trials of the same treatment and problem, but they compared it with something else, for example with another treatment.
- `What we chose` "No fair test". The explanation next to it stays the same: no randomized trial has compared the treatment with placebo, a sham procedure or no treatment, or added it to another treatment.
- `Turned down` "Not tested". It would be wrong for those 678. "No placebo trial", because a trial against no treatment counts too.
- `Effect` None on any letter. Only the name changed.

### Who paid, if the paper does not say?

We take off a point if all trials are small and most people were in trials paid for by the maker of the product. Of the nine trials of light devices in women, only one paper says that a company paid. For four more, the trial register names a company as the lead sponsor.

- `Aug 2022` **[Cochrane Handbook, chapter 7](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-07)**: if it is unclear who paid and the authors declare nothing, search ClinicalTrials.gov and other public sources (section 7.8.5).
- `Dec 2026` **[NICE guidelines manual, chapter 6](https://www.nice.org.uk/process/pmg20/chapter/reviewing-evidence)**: who paid can be one of the points that guide the rating of a trial, where company money is a known concern. Report it if it is known. The chapter does not say where to look.
- `Dec 2025` **[IQWiG General Methods 8.0](https://www.iqwig.de/methoden/general-methods_version-8-0.pdf)**: we found no rule for this case.

- `Our test` We filled in the payer from the register for every trial in our database. Ten trials changed, eight of light devices and two of minoxidil on the scalp.
- `What we chose` A company as lead sponsor in the register counts as the payer, if the paper is silent. What the paper says goes first.
- `Turned down` Counting a hospital as proof that no company paid. A company can pay for a trial that a hospital registers.
- `Effect` One letter: light devices alone for women, from C to D, before the page was published. For men it was D already. Nothing changed for minoxidil. **We asked readers to use the register before we had a grade, but we knew the grade when we applied it to all trials.** So judge this rule by its source.
- `Weak point` The letter for women lies close to two limits. Company money covers 57% of the people, and the limit is one half. Trials at high or unclear risk of bias hold just under one half.

### What if one paper reports four trials?

A paper on a laser comb (PMID 24474647) reports four trials, two with women and two with men. Each has its own groups, its own sham device and its own number in the trial register. The register prints the results of each. The paper also adds them all up.

- `Oct 2019` **[Cochrane Handbook, chapter 5](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05)**: the trial is the unit, not the paper. One paper may describe several trials (section 5.2.1).

- `Our test` As one trial with 269 people, the paper would give light devices a C for women and for men: women and men would be mixed, and one trial would be large enough to escape the rule on small trials paid for by the maker.
- `What we chose` Each trial has its own entry under its register number, with the results the register prints for it. The paper is shown and not counted.
- `Turned down` Using the added-up result of the paper. It hides that women and men were studied separately, and that four small trials are not one large one.
- `Effect` D instead of C for men. For women this and the rule above decide together. **We knew neither letter when we split the paper.**

### When do we say "may help, not certain"?

Where a paper leaves something out, we have to assume it, and then we try other values (section 8). "Benefit" and "harm" had to hold every time. "May help, not certain" needs 0.2 standard deviations, but we looked at that limit only once.

- `Nov 2026` **[Cochrane Handbook, chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)**: test how much the result depends on assumptions and filled-in numbers. If it does, interpret it with caution (section 10.14).
- `Nov 2026` **[Cochrane Handbook, chapter 15](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-15)**: "may" belongs to low certainty. For very low certainty, say that the evidence is very uncertain.
- `Dec 2025` **[IQWiG General Methods 8.0](https://www.iqwig.de/methoden/general-methods_version-8-0.pdf)**: test results with other methods, and interpret them very cautiously if the flaws may matter. We found no rule on words.
- `Dec 2026` **[NICE guidelines manual, chapter 6](https://www.nice.org.uk/process/pmg20/chapter/reviewing-evidence)**: try leaving out doubtful trials. We found no rule on words.

- `Our test` Light devices added to another treatment give women +0.19 standard deviations. With another value for one assumption it is +0.30, so the words would change with a guess.
- `What we chose` The words need at least 0.2 with every value we try. Otherwise the page says "no clear benefit".
- `Turned down` Keeping the words and adding a note about the assumption. Few readers would see the note.
- `Effect` None on the words or letters of today. The rule stops them from changing with a guess.

### By which spread do we divide?

Trials count hairs in different ways, so we turn each difference into standard deviations. Until version 0.19 every trial was divided by its own spread. In one trial of minoxidil with 15 women and men at the end, people hardly differed from each other. Its ordinary gain of 14 hairs per cm² then looked several times as large as the same gain elsewhere, and that decided the letter for women.

- `Jan 2021` **[NICE technical support unit, guide to continuous outcomes](https://www.bristol.ac.uk/media-library/sites/social-community-medicine/documents/mpes/gmd-2-continuous-jan2021.pdf)**: use one spread per scale, never each trial's own. Best is a spread from a separate group of people, then the average spread between people at the start of the trials. Analyse changes in percent separately.
- `Mar 2025` **[Downing and colleagues](https://doi.org/10.1017/rsm.2025.7)**: with one spread per scale, trials differed 13% less from each other.
- `Aug 2023` **[Cochrane Handbook, chapter 6](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06)**: each trial's own spread is the usual way. One from outside can be better for small trials or if people really differ more in some trials (section 6.5.1.2).
- `Nov 2026` **[Cochrane Handbook, chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)**: changes and final values should not be mixed once they are standardized, because their spreads differ (section 10.5.2).
- `Dec 2025` **IQWiG General Methods 8.0**: standardized differences with Hedges' correction, no rule on whose spread.
- `Our test` Every grade with eight values from 12 to 40 hairs per cm². **No letter depends on the number chosen.** Against version 0.19 one letter changes: minoxidil on the scalp for women, from D to C. It stays C if any one of the five pooled trials is left out.

- `What we chose` 20 hairs per cm², how much the change differs between people: the median of the 32 trials we had read that state the area counted is 19.7. It is close for thick hairs alone (19.0) and for all hairs (20.4).
- `Why not the spread at the start` NICE prefers it, and in our trials it is about 40. But eight trials use percent, another scale or an area that we cannot convert. They can only be divided by their own spread, and that is the spread of the change. Dividing the others by 40 would make the same gain look half as large.
- `Turned down` Each trial's own spread, and analysing the trials in percent separately, as NICE advises. Too few trials would be left in each part.
- `Weak point` **We chose the number after seeing the results.** That is why every grade is repeated with 15 and with 25. Two results lie on the edge: minoxidil on the scalp against placebo and microneedling added to another treatment, both for men. They include no effect with one number and exclude it with another, so the page says "May help, not certain". A trial with an unusually small spread also still weighs a lot, because its interval is narrow.

### When do trials contradict each other?

Our page said "Trials contradict each other" about minoxidil on the scalp, although every trial with usable numbers favoured it. The old rule counted "better" in words as a contradiction when the pooled result was unsure.

- `May 2025` **[Core GRADE, paper 3](https://doi.org/10.1136/bmj-2024-081905)**: look at which side of the limit the trials lie. If most lie on the same side, there is little reason to call them inconsistent, even if their sizes differ.
- `Mar 2020` **[GRADE guidelines, paper 26](https://doi.org/10.1016/j.jclinepi.2019.10.014)**: the wording follows the best estimate and the certainty, for example "may increase". An interval that includes no effect must not be reported as "no effect".
- `Dec 2025` **IQWiG General Methods 8.0**: a standardized difference matters from 0.2 on.

- `What we chose` The word and the point for inconsistency now come from one test. New is "May help, not certain", for results that favour the treatment by at least 0.2 standard deviations but do not exclude no effect.
- `Turned down` Counting how many trials found a significant benefit. Small trials miss real effects, so such a count misleads.
- `Weak point` There is no matching "may harm". Such a result is called "no clear benefit". Today none is that far on the other side.
- `Effect` No letter. Four results no longer carry the word. One now does: microneedling added to another treatment for women, where one trial with 57% of the people found slightly less hair and two found more. It had already lost the point.

### What if the printed numbers are impossible?

In one trial of minoxidil with 21 men (PMID 23807837), two average ranks are higher than the size of the group allows, and placebo loses 41% of the counted hairs in 32 weeks. This trial alone made the result for men look like guesswork.

- `Oct 2026` **[Cochrane policy on problematic studies](https://www.cochranelibrary.com/cdsr/editorial-policies)**, in an archived copy from that month: a study with serious open questions stays out of the analysis until they are settled. The policy covers honest mistakes too.
- `Sep 2026` **INSPECT-SR**, a checklist for the trustworthiness of trials. We read its [preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC12424918/) and its [guidance of August 2026](https://osf.io/b74wj), not the final paper in the BMJ. One problem does not condemn a trial. With some concerns, show the result with and without it.
- `Oct 2019` **[Cochrane Handbook, chapter 5](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05)**: ask the authors, and show what changes without the trial (section 5.5.10).
- `Dec 2025` **IQWiG General Methods 8.0**: show what changes, and be careful with conclusions.

- `What we chose` The trial waits for a person, as studies of linked factors already do. The page names it with the reason and gives the result with it.
- `Our check` We went through the notes on every trial that feeds a number into a grade. Two have impossible numbers: the one above, and a trial with 20 people in this comparison (PMID 33156005) that prints more groups of hairs than hairs. Others have p values or intervals that do not fit, or very small spreads. They stay in.
- `Turned down` Leaving out every trial with a strange number. That would let us pick.
- `Effect` No letter. With the first trial, the result for men would be 1.12 standard deviations, interval −0.50 to 2.75. Without it, it is 0.61, interval 0.01 to 1.21.

### What if a paper does not say how many people it analysed?

A trial of platelet-rich plasma with 35 people (PMID 32653577) found no clear difference from saline. Its summary prints averages with a spread, but not how many of the 35 were measured at the end. Our rule left its numbers out, while the numbers of three trials that favour the treatment were in.

- `Aug 2023` **[Cochrane Handbook, chapter 6](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06)**: look for the number of people who were measured (section 6.5.2). It does not say what to do if that number is missing.
- `Nov 2026` **[Cochrane Handbook, chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)**: a missing group size is one kind of missing data, and missing data are no reason to exclude a trial from a review. Ask the authors, say openly what you assume, and try other assumptions. Filling in a value once makes the interval too narrow (section 10.12).
- `Dec 2025` **IQWiG General Methods 8.0**: a result is generally not used if more than 30% of the people are missing from the analysis (section 10.3.11).
- `Jan 2021` **NICE technical support unit**, documents 1 and 2, and **Core GRADE** (2025): we found no rule for this case.

- `Our test` Every graded question, with everybody and with 85% and 70% of the people. The letters and the words are the same each time.
- `Chosen` The number randomized stands in, less the people lost if the paper says how many. It comes last, after every other way to get a number. 70% is the lowest share that IQWiG accepts, so we test with it.
- `Also chosen` A benefit must now hold with other values for all our assumptions, not only for the common spread. With the trial above, the interval for men excludes no effect only while we assume a correlation of 0.5 between start and end, not with 0.8.
- `Turned down` Leaving such trials out. Their results in words still counted, but the pooled number then came only from trials that print more.
- `Weak point` We have not asked the authors, and the real number may be lower than 70%.
- `Effect` No letter. Platelet-rich plasma changes from "Trials contradict each other" to "May help, not certain", for men and for women. Finasteride tablets for men get one more trial with numbers (PMID 34703265), and the result stays the same.

### What if a paper prints only the interval of the difference?

Two older trials of minoxidil solution, with 477 people, print how much each group gained and the interval of the difference, but not the difference.

- `Aug 2023` **[Cochrane Handbook, chapter 6](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06)** shows how to get the error from an interval (section 6.5.2.3). It does not discuss a difference that is missing, or an interval that does not lie evenly around it.
- `Our test` In one trial the averages differ by 12.0 hairs and the middle of the interval is 11.7. In the other it is 28.8 and 35.8, so one printed number may be a misprint, or the interval was adjusted for other differences.
- `Chosen` The averages give the difference, the interval only its error (version 0.19). This keeps to what the groups really gained, and here it is also the smaller of the two numbers where they do not fit.
- `Turned down` The middle of the interval as the difference, and leaving the trials out.
- `Effect` None on the letters: both ways, and also without the two trials, minoxidil solution or foam gets the same D for men and for women.

### Which dose counts if several are approved?

Some trials compare 2% and 5% minoxidil with one placebo group. Both strengths are sold.

- `Nov 2026` **[Cochrane Handbook, chapter 23](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23)** recommends combining all groups on the drug into one (section 23.3.4). Choosing one pair loses information and leaves room for picking the result one likes.
- `Chosen` One pair, fixed in advance: the highest approved dose (version 0.19). For minoxidil on the scalp that is 5% for men, and 2% solution or 5% foam for women.
- `Why not combined` Readers want to know what the product they can buy does. Most of these papers also print too little to combine their groups. Because the rule names the pair before the results are read, nobody can pick.
- `Weak point` We wrote it down while reading the papers on minoxidil, not before.
- `Effect` None on the letters.

### Can a study of women count for a kind of hair loss that only men get?

Many studies of iron mix several kinds of hair loss and give one result for all of them. We count such a study for each kind it may contain, and take a point off if most people are in such studies. But some of them looked only at women. Our first calculation for iron still counted them for male pattern hair loss.

- `Aug 2023` **[Cochrane Handbook, chapter 3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-03)**: decide beforehand which people a review is about. If only some people in a study fit, use their separate results. If there are none, weigh what is lost by leaving the study out against how well it fits, and write the choice down. It has no rule for a study in which nobody fits.
- `Our data` Of the studies of iron that compare people with and without hair loss, three mixed ones looked only at women and had been counted for men.
- `Our test` With them, iron comes out as linked with male pattern hair loss: 0.47 standard deviations, interval 0.04 to 0.91. Without them it is unclear: 0.48, interval −0.04 to 0.99. The letter is D both times.

- `What we chose` A study of one sex is left out for a kind that only the other sex gets. Studies of both stay in, with a point off if they hold most of the people.
- `Turned down` Keeping them with a point off, because nobody in them can have the kind we ask about. Leaving out every mixed study, because then most of what is known about iron would be lost.
- `What is left` We found this after we had seen the results for iron. The change makes the result weaker, not stronger.
- `Effect` Iron and male pattern hair loss: from linked to unclear, before the grade was saved (version 0.18). Treatments already followed this rule, and no grade of a treatment changed.

### What if one trial treats several places and we rank each place apart?

Trials of the forehead often treat the frown lines, the lines across the forehead and the lines beside the eyes of the same people. A treatment can work well at one place and poorly at another, so we rank the three apart. Until version 0.30 our rule on separate results named only men and women.

- `Aug 2023` **[Cochrane Handbook, chapter 3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-03)**: say beforehand what happens to studies in which only some people fit the question, and use the results of those who do.
- `Aug 2023` **[Cochrane Handbook, chapter 6, section 6.2.7](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06)**: if several places on one person get the same treatment and each is judged, counting places as if they were people makes the result look more certain than it is.
- `Our test` We computed all 382 saved grades again with the wider rule. None changed. Apart from men and women, one trial so far prints a result for a single kind of the problem, chronic shedding, and no grade rests on it.

- `What we chose` A result for one place counts only in the ranking of that place, with the number of people. A result for all places together counts for a place only if the trial prints none for it, and then as a trial that mixed causes.
- `Turned down` Averaging the places, as we do when we rank them together: it would hide that a treatment works at one of them only. Adding the places up as if they were people: the same person would count three times.
- `What is left` The three rankings are not independent of each other. Many of the people in them are the same.
- `Effect` No grade changed. We wrote the rule before we screened any paper for these lines. We already knew the results of about 110 trials that we had read for other problems, such as wrinkles, and that also rated lines at one of these places.

### How do we combine averages with counts of people?

One study prints the average ferritin of people with and without hair loss. The next one counts how many of them are below 30. A third prints only an odds ratio. Section 8 covers differences between treatment groups, so it did not say how to put these together.

- `Nov 2026` **[Cochrane Handbook, chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)**: averages and odds ratios may be pooled after conversion with a fixed factor. Blood levels are often lopsided. Then a log scale helps, but results on a log scale and on the plain scale must not be mixed.
- `Jul 2026` **[GRADE on studies of exposures](https://pmc.ncbi.nlm.nih.gov/articles/PMC13501407/)**: says how to rate such studies, but not how to pool averages with ratios.
- `Dec 2025` **[IQWiG, General Methods 8.0](https://www.iqwig.de/methoden/allgemeine-methoden_v8-0.pdf)**: 0.2 standard deviations is the limit below which a difference may be too small to matter. We found nothing on pooling averages with shares.
- `Aug 2024` **[Cochrane Handbook, chapter 13](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-13)**: small studies may be tested for stronger results only from 10 studies on. The original test does not suit standardized differences.
- `Mar 2023` **[Jing, Murad and Lin](https://pmc.ncbi.nlm.nih.gov/articles/PMC9895126/)**: the fixed factor can mislead if a link is strong, or if the limit is so extreme that almost nobody passes it. They suggest a more complex model.
- `Jan 2021` **[NICE, technical support unit](https://www.bristol.ac.uk/media-library/sites/social-community-medicine/documents/mpes/gmd-2-continuous-jan2021.pdf)**: laboratory values are often lopsided, so use the log scale. It prints the formula for averages and the same fixed factor for ratios.
- `Oct 2019` **[Cochrane Handbook, chapter 24](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-24)**: in studies without randomization, prefer results that take other differences between people into account.
- `Feb 2013` **[GRADE guidelines, paper 13](https://pubmed.ncbi.nlm.nih.gov/23116689/)**: the standardized difference is the most common way to combine different scales, but hard to picture. So show plain numbers beside it. We know only the summary.
- `Oct 2012` **[da Costa and colleagues](https://pubmed.ncbi.nlm.nih.gov/23045205/)** checked the conversion in 29 trials that printed both kinds of result. On average the converted odds ratios were 0.97 of the real ones. We know only the summary.
- `Jan 2006` **[Royston, Altman and Sauerbrei](https://pubmed.ncbi.nlm.nih.gov/16217841/)**: a limit that authors pick from their own data makes a link look much stronger than it is. We know only the summary.
- `Our data` We searched 206 abstracts of studies on linked factors for keywords, without looking at the results. 63 mention averages and no ratio, 33 a ratio and no averages. Pooling only one kind would lose many studies.
- `Our test` We drew made-up people with the ferritin spread of [7,498 healthy women in the US](https://pmc.ncbi.nlm.nih.gov/articles/PMC8948503/) and built in a link of 0.4 standard deviations. Eight studies that each print something else gave 0.44 after conversion, and the 95% interval held the true value in 94% of cases. Where we built in no link, they found one in 5% of cases, as they should. Using only the three studies with averages found the link in 56% of cases instead of 99%.
- `Our test` What if the authors pick the limit that fits best? In a single study without any link, they then find one in about 30% of cases instead of 5%. Eight such studies gave 0.59 instead of 0.4.
- `Our test` What do a few extreme values do? If 2 in 100 people have 30 times more ferritin, the standard deviation is mostly more than twice the average. Such an average of 180 people then tells less than one person measured exactly. In healthy women it never came that far.
- `Chosen` One unit for all, one result per study in a fixed order, and the log scale for blood levels. Limits picked to fit never count. All of this is settled before the papers on iron are read, except for four that we used to try out the instructions.
- `Turned down` Two separate results, one from averages and one from shares, because each would rest on half of the evidence. Plain averages without the log scale: with a few extreme values the link comes out too small. The more complex model, because nobody could check it with a calculator. One limit per blood test for all studies, because experts disagree on the right one.
- `What is left` Converted averages come out somewhat too high: 0.47 instead of 0.4 in our test. Converted shares can be too low or too high, depending on the limit.
- `Effect` None, because no linked factor has a grade yet (version 0.17).

### Which differences between people must a study take into account?

People who lose hair are often older than people who do not. Thyroid problems also get more common with age. So a study that ignores age finds a link between the two, even if there is none. Section 8b asked whether a study took such known differences into account, but did not say which ones, or what counts as taking them into account.

- `Dec 2026` **[NICE, guidelines manual](https://www.nice.org.uk/process/pmg20/chapter/reviewing-evidence)**: look at whether all likely differences were accounted for. It gives no list and no limits.
- `Jul 2026` **[GRADE on studies of exposures](https://pmc.ncbi.nlm.nih.gov/articles/PMC13501407/)**: in its example, the list was fixed beforehand. Every study took age and sex into account. Those that left out some of the other differences were rated "some concerns".
- `Dec 2025` **[IQWiG, General Methods 8.0](https://www.iqwig.de/methoden/allgemeine-methoden_v8-0.pdf)** asks for this when a new drug is studied in everyday use without randomization: find all relevant differences in a systematic way before the study starts, record them all, and use them in the calculation.
- `Dec 2022` **[What Works Clearinghouse](https://ies.ed.gov/ncee/wwc/Docs/referenceresources/Final_WWC-HandbookVer5_0-0-508.pdf)**, which rates studies in education: up to 0.05 standard deviations, two groups count as alike. Up to 0.25, the difference must be taken into account in the calculation. Above that, the groups are not comparable.
- `Oct 2019` **[Cochrane Handbook, chapter 25](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-25)**: write the important ones down before reading the studies. Such a difference goes with both the problem and the factor. People who know the field should help with the list.
- `May 2011` **[Austin](https://pmc.ncbi.nlm.nih.gov/articles/PMC3144483/)**: no limit is agreed. Less than 0.1 standard deviations has been called negligible.
- `No date` **[Newcastle-Ottawa Scale](https://ohri.ca/en/who-we-are/core-facilities-and-platforms/ottawa-methods-centre/newcastle-ottawa-scale)**: one star for the most important difference, one for another. Pairing or calculation counts. The statement that the groups did not differ does not.
- `Our data` We have 209 observational studies of linked factors. The abstracts of 69 say anything about pairing people or taking other differences into account. Only 10 mention inflammation, which changes ferritin.
- `Our test` How large a link can age alone produce? We took the shares of men with pattern hair loss per age group from [the survey in China](https://pubmed.ncbi.nlm.nih.gov/20105167/) and a made-up factor that does nothing to hair but gets more common with age. If 10% of the youngest and 50% of the oldest have it, the study finds an odds ratio of 1.6. If it starts at 5%, 1.8. If two groups differ only in average age, by a quarter of a standard deviation, it finds 1.14. By a whole one, 1.6.
- `Chosen` A list on the card of each concern, with a source for every entry, and a few more for single factors. A study that ignores one of the most important ones has a serious problem. Ignoring another one is a smaller doubt. Close averages help, but for the most important differences they are not enough for a clean rating. The limit is a quarter of a standard deviation.
- `Turned down` Family history of hair loss. It goes with hair loss, but nothing suggests that it goes with low iron or the other factors, so it cannot make them look linked. Counting every listed difference as essential, because then no study would be left and the rating would say nothing. A limit of 0.1 standard deviations, because two groups of 50 people often differ by more than that by chance alone.
- `What is left` The list is ours. If you know a difference that is missing, [tell us](https://lookfacts.com/reviewers/). A change after the first grade will be logged.
- `Effect` None, because no linked factor has a grade yet (version 0.16).

### Does an odds ratio of 2 mean twice the risk?

Studies of linked factors mostly print an odds ratio. For a rare problem it is almost the same as the risk ratio. For a common problem it looks larger, and hair loss is common. Our limits for a strong link (section 8b) treated both alike.

- `Dec 2026` **[NICE, guidelines manual](https://www.nice.org.uk/process/pmg20/chapter/reviewing-evidence)** points to GRADE and gives no advice of its own.
- `Nov 2026` **[Cochrane Handbook, chapter 15](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-15)** prints the formula that we use now. One has to know how common the problem is without the factor. The handbook suggests the median of the studies.
- `Dec 2025` **[IQWiG, General Methods 8.0](https://www.iqwig.de/methoden/allgemeine-methoden_v8-0.pdf)**: its limits for the size of a benefit hold for the risk ratio. If needed, IQWiG works it out itself.
- `2025` **[Core GRADE, paper 4](https://doi.org/10.1136/bmj-2024-083864)**: similar limits for both kinds of ratio.
- `Aug 2023` **[Cochrane Handbook, chapter 6](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06)**: many papers read an odds ratio as if it were a risk ratio. That makes an effect look too large, above all if more than 20 in 100 people have the problem.
- `Dec 2021` **[GRADE on hidden differences](https://pmc.ncbi.nlm.nih.gov/articles/PMC13817580/)** turns an odds ratio of 1.65 into a risk ratio of 1.5 before it judges the link. There, 15 in 100 people had the problem.
- `Nov 2017` **[VanderWeele](https://pmc.ncbi.nlm.nih.gov/articles/PMC5617805/)**: for a common problem, the square root of the odds ratio comes close to the risk ratio. Nobody has to know how common the problem is.
- `Oct 2013` **[GRADE handbook](https://gdt.gradepro.org/app/handbook/handbook.html)**: the limits are meant for risk and hazard ratios. It suggests converting odds ratios first.
- `May 2003` **[McNutt and colleagues](https://doi.org/10.1093/aje/kwg074)** warn that the formula is not exact if the odds ratio already takes other differences between people into account. We know only the summary.
- `Our data` Hair loss is common: in [an Australian study](https://pubmed.ncbi.nlm.nih.gov/14674898/), 31% of men aged 40 to 55 had lost hair on the crown, and 53% of men aged 65 to 69. We went back to the 15 odds ratios of the question below. Without conversion, 3 of them earn a point. If 10 in 100 people without the factor have the problem, all 3 still do. At 20 in 100 it is 2, at 30 in 100 it is 1, and from 35 in 100 on it is none.
- `Our test` How far off is the formula if a study also takes other differences into account, such as age? We calculated this for odds ratios from 2 to 10 and for problems that 5 to 50 in 100 people have. If these differences matter moderately, the formula comes out 4% too high in the middle case. If they matter much, it is 12%. The odds ratio itself is then 68% or 87% too high.
- `Chosen` Odds ratios are turned into risk ratios before we judge them. If a paper prints its own risk ratio, we use that. If nobody knows how common the problem is, an odds ratio earns nothing.
- `Turned down` The square root, because it gives the same answer however common the problem is. For an odds ratio of 4 that is always 2. The risk ratio is 3.5 if 5 in 100 people have the problem, and 1.6 if 50 in 100 have it. Converting only when a problem is common, because for a rare one the formula changes almost nothing anyway.
- `What follows` If half of the people without the factor have the problem, nothing can more than double the risk. So if a problem is that common, a factor that raises the risk cannot earn this point.
- `Effect` None, because no linked factor has a grade yet (version 0.15).

### When may dose-response add a point?

If a problem grows with the amount of a factor, the factor is a likelier cause. This is called dose-response. But something else can paint the same picture. In older studies, people who drank more coffee had pancreatic cancer more often. The reason was that they also smoked more.

- `Dec 2026` **[NICE, guidelines manual](https://www.nice.org.uk/process/pmg20/chapter/reviewing-evidence)** points to GRADE and gives no advice of its own.
- `Oct 2026` **[GRADE Book](https://book.gradepro.org/guideline/overview-of-the-grade-approach)**: one level at most. The same finding must not count twice, and a dose-response pattern can look like a large effect if one compares only its two ends.
- `Dec 2025` **[IQWiG, General Methods 8.0](https://www.iqwig.de/methoden/allgemeine-methoden_v8-0.pdf)** has no rule on this for rating evidence.
- `2025` **[Core GRADE, paper 4](https://doi.org/10.1136/bmj-2024-083864)**: no point if the factor may only go along with the real cause, as coffee did with smoking.
- `Dec 2023` **[GRADE guidance 38](https://doi.org/10.1016/j.jclinepi.2023.09.011)**: first ask whether the pattern is real, then add one level at most. There are five questions, and the first two count most. Was it tested properly, with at least three levels? Could other differences between people cause it? Does it show within studies? Do the studies agree? Does anything else support it, such as a biological reason?
- `Our gap` Section 8b asked only whether the link grows with the factor.
- `Our data` We have 241 studies and reviews on linked factors. The abstracts of 4 mention dose-response or a test for a trend. One of them found such a pattern for one of our factors: [a survey of people on weight-loss treatment](https://pubmed.ncbi.nlm.nih.gov/42579223/). Of those who had lost less than 10% of their weight, 17% reported hair loss. After a loss of 10 to 20% it was 30%, and after more than that 52%. By the old wording, this could have earned a point. We read the paper: it does not take age or sex into account. [A smaller survey](https://pubmed.ncbi.nlm.nih.gov/41799300/) that took other differences into account points the same way. We know only its summary.
- `Our check` The large survey seems to stand in [a second paper](https://pubmed.ncbi.nlm.nih.gov/42639588/) too: the same number of people and mostly the same authors. It would have passed for two studies that agree.
- `Chosen` Four checks, and a pattern must pass all of them. They follow the first four questions of GRADE. Asking for at least two studies is our own choice, because a single study cannot show whether studies agree.
- `Turned down` Asking for a biological reason as well, because one can be found for almost anything. Deciding case by case, because readers could not check that.
- `Effect` None, because no linked factor has a grade yet (version 0.15).

### When may a strong link add points?

Studies without randomization start at C. If a factor and a problem go together very strongly, differences that nobody measured can hardly explain all of it, so the grade may rise. How strong must the link be, and how sure must we be of it?

- `Dec 2026` **[NICE, guidelines manual](https://www.nice.org.uk/process/pmg20/chapter/reviewing-evidence)** points to GRADE and names no limits of its own.
- `Oct 2026` **[GRADE Book](https://book.gradepro.org/guideline/overview-of-the-grade-approach)**, the new manual of the GRADE group: add points only if nothing takes one off. That holds for all three reasons to add points.
- `Dec 2025` **[IQWiG, General Methods 8.0](https://www.iqwig.de/methoden/allgemeine-methoden_v8-0.pdf)** asks for far more before it accepts that a treatment works without randomized trials: a risk ratio above 10, significant at the 1% level. It calls this a guide, not a fixed limit. In its scale for the size of a benefit, the whole interval must lie beyond the limit, as in our rule.
- `2025` **[Core GRADE, paper 4](https://doi.org/10.1136/bmj-2024-083864)**: one level for a ratio above 2 or below 0.5, two levels above 5 or below 0.2. The grade must not have been lowered before, and the interval must exclude weaker values.
- `Aug 2023` **[Cochrane Handbook, chapter 14](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14)**: the same limits, for well-done studies with consistent and precise results. If the interval reaches well below 2, it advises hesitation.
- `Jun 2022` **[Eble and colleagues](https://doi.org/10.1016/j.jclinepi.2022.02.009)** looked at reviews on nutrition. Of the results that got a point for dose-response, 55% had already lost one, against the advice of GRADE. We know only the summary.
- `Dec 2021` **[GRADE on hidden differences](https://pmc.ncbi.nlm.nih.gov/articles/PMC13817580/)**: a formula for how strong an unmeasured difference would have to be to explain a link away. For a risk ratio of 2, it must be tied to both the factor and the problem with a ratio of 3.4. For 1.5, 2.4 is enough. So a link that may be only 1.5 is much easier to explain away. The paper warns that age or sex can easily reach 3.4.
- `Our gap` Section 8b looked at the ratio, not at its interval, and at only one of the five problems, the risk of bias. A vague or inconsistent result could still have earned points.
- `Our data` In the abstracts of the 241 studies and reviews that we selected on linked factors, 15 odds ratios above 2 tie one of the factors to hair loss and are printed with their interval. They come from 9 papers. Five more are printed without one. By the old limits, 11 of them would earn one point and 4 would earn two. Now 3 earn one point and none earns two. The interval of one of the 15 runs from 0.5 to 37, so it does not even show a link. The rule looks at the pooled result of all studies, so this only shows how the limit works.
- `Chosen` Points are added only if none of the five problems took one off. For a strong link, the whole interval must also lie beyond the limit.
- `Turned down` The limit of 10, because it decides whether a treatment can do without randomized trials. Our question is smaller: one or two levels. Judging case by case how far an interval may reach below 2, because readers could not check that.
- `What is left` The odds ratios of common problems, and what counts as dose-response. Both are settled in the two questions above (version 0.15).
- `Effect` None, because no linked factor has a grade yet (version 0.14).

### Does AI judge trials the way people do?

Language models read our trials and rate how far each one could mislead (section 7). Code turns their answers into the overall rating. So we compared these ratings with those that published reviews gave to the same trials. We wrote the plan before we looked at any of them. The bar stood before we compared the first one: agree with the reviews at least as often as they agree with each other.

- `Nov 2026` **[Journal of Medical Internet Research](https://doi.org/10.2196/108001)**: a model trained for this task and 24 trials. 73 to 74% of its ratings were right. After clinicians had checked them, 82 to 85% were.
- `Sep 2026` **[Journal of Medical Internet Research](https://doi.org/10.2196/84915)**: one model and 29 trials from Cochrane reviews. It agreed with the Cochrane authors on where there is a problem in 75% of the ratings.
- `Jul 2026` **[PLOS One](https://doi.org/10.1371/journal.pone.0353155)**: 50 trials. The model rated 34% of them high, a panel of experts 22%, and the reviews they came from 12%.
- `Mar 2026` **[EBioMedicine](https://doi.org/10.1016/j.ebiom.2026.106238)**: four models and 100 trials. They agreed with people hardly more often than by chance, and so do people with each other. The models saw too much risk rather than too little.
- `2022` **[Minozzi and colleagues](https://doi.org/10.1016/j.jclinepi.2021.09.021)**: four trained raters agreed no better than by chance. With a written instruction their agreement became moderate.
- `Our test` 14 reviews had rated 19 of our trials. Where we read the paper, our ratings equal theirs in 43% of cases, and the reviews equal each other in 63%. **We missed our bar there.** Where we read an agency's file, it is 52% against 47%, so we reached it.
- `Our check` Where we read the paper and differ, we are the stricter side in three of four cases. Our overall rating was never milder than the one a review prints. The main reason: if nobody can find the plan of a trial, the tool asks for "some concerns". We follow that, most reviews do not. We also went back to the eight trials that we had rated high for one serious flaw. The flaw was there each time.
- `Effect` No grade changes, because our ratings stay. With the middle rating of the reviews instead of ours, every letter would stay the same, and with the mildest one too. With the strictest rating that any review gave, four would fall: finasteride tablets and dutasteride capsules for men from A to B, finasteride on the scalp for men from B to D, spironolactone for women from C to D. If no trial at all were rated high, one would rise: minoxidil tablets for men, from D to C.
- `Chosen` We keep the rules of the tool and the stricter ratings.
- `What is left` For five trials, a different rating alone would change a letter. No person has checked those ratings yet.

### Should we switch to the new checklist for trials?

We judge each trial with RoB 2, the tool that Cochrane uses. It is from 2019. In 2025 a shorter one came out, ROBUST-RCT.

- `Jul 2026` **[A test of its reliability](https://doi.org/10.1016/j.jclinepi.2026.112418)**: four less experienced raters and 85 papers. Their agreement was moderate.
- `Mar 2026` **[IQWiG](https://www.iqwig.de/projekte/ga26-04.html)** points out that it was made only for trials that compare separate groups of people.
- `Oct 2025` **[One of the authors of RoB 2](https://methods.cochrane.org/bias/system/files/2025-10/bmg-annual-meeting-2025-sterne_0.pdf)** criticizes that it gives no overall rating. The same talk announces the next version of RoB 2.
- `Mar 2025` **[ROBUST-RCT](https://doi.org/10.1136/bmj-2024-081199)**: six questions, answered in two steps each. Leading authors of GRADE are among its makers. We read its [manual](https://www.clarityresearch.ca/storage/Appendix_6_Manual.pdf), not the paper itself.
- `Our data` 7 of the 99 randomized trials we have read so far treat two parts of the same head. The new tool does not cover them.
- `Chosen` RoB 2 stays.
- `Turned down` ROBUST-RCT, because our rules for the grade need an overall rating.
- `Effect` None. We compare again when the next version of RoB 2 is out.

### Where should studies without randomization start?

Nobody can be assigned by lot to smoke or to have low iron. People who smoke also differ from others in other ways, so such studies can mislead even if they are done well. That must cost something, but only once.

- `Dec 2026` **[NICE, guidelines manual](https://www.nice.org.uk/process/pmg20/chapter/reviewing-evidence)**: every kind of study gets its own checklist. ROBINS-I, made for treatments that were tested without randomization, is recommended only for controlled trials without randomization and for studies that follow people over time.
- `Jul 2026` **[GRADE on studies of exposures](https://pmc.ncbi.nlm.nih.gov/articles/PMC13501407/)** knows two ways. With ROBINS-E, made for factors such as smoking, start at the top and then usually take off two levels or more. With a tool that leaves out the missing randomization, start low: these two levels are then already counted.
- `Dec 2025` **[IQWiG, General Methods 8.0](https://www.iqwig.de/methoden/allgemeine-methoden_v8-0.pdf)** usually gives such studies no overall rating, because without randomization the risk is always high. It looks at single problems, above all at whether other differences between the groups were taken into account. In its scale for new treatments, studies that look at people only once or compare patients with healthy people stand below careful studies over time.
- `2025` **[Core GRADE, paper 4](https://doi.org/10.1136/bmj-2024-083864)**: start low and use a simple checklist for the other problems. Both ways should end at the same grade.
- `2024` **[Kelly and colleagues](https://pubmed.ncbi.nlm.nih.gov/38844117/)** looked at 64 checklists. None covers every problem of studies that look at people only once.
- `Aug 2023` **[Cochrane Handbook, chapter 14](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14)**: the same two ways. Sound studies without randomization generally end at "low", which is our C.
- `2019` **[GRADE guidelines, paper 18](https://pmc.ncbi.nlm.nih.gov/articles/PMC6692166/)**: whoever starts low and then takes off points for differences that nobody measured counts them twice. A point for known differences that a study ignored is fair.
- `Our mistake` Section 8b started at C and took a point off for what ROBINS-E finds. It did not say that the missing randomization must not count again. A careful study could have ended at D only because nobody can be assigned to smoke.
- `Our data` ROBINS-E exists only for studies that follow people over time. We have selected 209 observational studies on factors linked to hair loss (and one study of genes), and 19 of them do that. The other 190 look at people once or compare patients with people who do not have the problem.
- `Chosen` The start stays at C. A point comes off only for problems beyond the missing randomization, and six questions look for them. They follow the list in Core GRADE, paper 4. That the order in time matters comes from the [Newcastle-Ottawa Scale](https://ohri.ca/en/who-we-are/core-facilities-and-platforms/ottawa-methods-centre/newcastle-ottawa-scale), which Core GRADE suggests.
- `Turned down` Starting at A with ROBINS-E, because it fits only 19 of our 209 studies. Counting the stars of the Newcastle-Ottawa Scale, because a total does not show which problem a study has. A lower start for some kinds of study, as in the scale of IQWiG, because GRADE has none and our questions about the groups and the timing look for the same weak points.
- `Effect` None, because no linked factor has a grade yet (version 0.13).

### Which interval from three trials on?

From three trials on we use the wider of two intervals, the ordinary one and the Hartung-Knapp one. A newer method, Edgington's, could be better.

- `Nov 2026` **[Cochrane Handbook, chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)** stands by Hartung-Knapp when there are more than two trials and they differ. It does not mention Edgington's method.
- `Oct 2026` **[Kronthaler and Held](https://doi.org/10.1093/biomtc/ujag167)** improved Edgington's method. With more than three trials that differ, its interval is about as wide as it should be. They ask for further study.
- `Jun 2025` **[Held and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC12527540/)** tested the first version. Hartung-Knapp was more reliable, but much wider.
- `Our test` 20,000 made-up sets of trials for each of 64 settings. With three trials, the improved method found a real effect of half a standard deviation in 72% of the sets, ours in 62%. With trials of equal size, both saw an effect that was not there in 1 to 6% of the sets. Ours has a weak spot: if one trial is ten times as large as the others and the trials really differ, it errs in 5 to 9%.
- `Our data` Four of our results rest on three or more pooled trials. Their letters and directions are the same with every method, and no trial is more than four times as large as the middle one.
- `Chosen` Our interval stays.
- `Turned down` Edgington's method, until an institution that writes such rules recommends it.
- `Effect` None.

### Should the spread between trials decide the grade?

A pooled result is an average. A prediction interval says something else: where the effect of one more such trial would probably lie.

- `Nov 2026` **[Cochrane Handbook, chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)** encourages it from about five trials on. With fewer it can be far too wide or too narrow.
- `Nov 2024` **[Murad and colleagues](https://doi.org/10.1016/j.jclinepi.2024.111543)** propose to judge inconsistency and imprecision together by this interval. In 2,516 Cochrane analyses the rating stayed the same in 59%, fell in 27% and rose in 14%. They ask for more tests. We know only the summary.
- `Our test` Two of our results rest on five or more pooled trials. For finasteride tablets for men the interval runs from 0.39 to 1.63 standard deviations, so the A would stay. For dutasteride capsules for men it runs from −0.68 to 2.18. That includes zero, so the A would be lost, although all five trials favour the capsules.
- `Chosen` We do not use it for grades. Five trials say too little about how far such trials lie apart.
- `Effect` None.

### How should exactly two trials be pooled?

Two trials may both be right, but they are too few to show how much such trials differ from each other. The ordinary interval is then too narrow. The usual correction (Hartung-Knapp) is so wide that it hides real effects.

- `Nov 2026` **[Cochrane Handbook, chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)**, the newest version. It works through an example with two trials and calls the corrected interval excessively wide. The ordinary one might be preferred there, but must be read with caution. Cochrane's own software suggests the correction only above two trials.
- `Jul 2026` **[IQWiG](https://www.iqwig.de/download/ga25-06_untersuchung-der-edgington-methode-fuer-metaanalysen-mit-2-studien_kurzfassung_arbeitspapier_v1-0.pdf)**, the German institute for quality and efficiency in health care, with the University of Zurich. They tried another method, Edgington's, on 1,226 pooled results of two trials each. They call it a sensible alternative, possibly a better one, and want a simulation study before they switch. Until then IQWiG assumes that two such trials measure the same effect ("fixed effect").
- `2018` **[Bender and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC6175308/)**, advice for two to four trials. The corrected interval has very little power to find an effect.
- `2015` **[Gonnermann and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC4471592/)** simulated two trials. Where the two do not really differ, the ordinary interval found a real effect in 61% of cases, the corrected one in 15%.
- `Our test` 60,000 made-up pairs of trials for each setting, 50 people per group. The ordinary interval found a real effect of half a standard deviation in 86% of the pairs, the corrected one in 21%. The price: where the trials really differ (I² 50%), the ordinary one saw an effect that was not there in 10% of the pairs, the corrected one in 2% and the fixed-effect method in 16%.
- `Chosen` The ordinary interval. The page says next to the result that it is probably too narrow.
- `Turned down` The correction, because it hides real effects. The fixed-effect method, because it errs most often when trials differ. A Bayesian method, because its answer depends on how much trials are assumed to differ, and nobody has measured that for these treatments. Edgington's method, until the announced study is out.
- `Effect` No letter changed. Two results went from "no clear benefit" to "benefit" (version 0.12).

### What if the two groups did not start equal?

By chance one group can have more hair from the start. Comparing the final counts then takes that head start for an effect. Comparing the changes does not, but many papers leave out how much the changes vary.

- `Aug 2023` **[Cochrane Handbook, chapter 6](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06)** gives the formula for the missing spread. It asks to use it sparingly and to try other values.
- `Jan 2021` **[The technical support unit of NICE](https://www.bristol.ac.uk/media-library/sites/social-community-medicine/documents/mpes/gmd-2-continuous-jan2021.pdf)**, the institute that writes treatment guidelines for England, goes further: use changes whenever possible, even without a printed spread. It says openly that this differs from the usual advice.
- `2016` **[Fu and Holmer](https://doi.org/10.1016/j.jclinepi.2016.01.034)** worked out 63 pooled results both ways. In 5 of them the conclusion changed.
- `2013` **[Riley and colleagues](https://doi.org/10.1002/sim.5726)**: if groups start unequal, an analysis should be adjusted for the start. Where no paper gives one, they advise to pool only trials that started equal.
- `Our data` 46 groups in 11 of our hair studies print enough to show how closely the start predicts the end. The correlation is 0.91 (median), so changes come close to an adjusted analysis.
- `Our test` Every grade again with a correlation of 0.2, 0.4, 0.8 and 0.9. No letter and no direction changed.
- `Chosen` Changes, with a cautious correlation of 0.5 where the spread is missing.
- `Turned down` Leaving out trials that started unequal, because we would have drawn the line after seeing the numbers.
- `Effect` The size of two results changed, no conclusion (version 0.12).

### What do medicines agencies know that papers leave out?

Before a medicine is approved, an agency sees its trials in far more detail than a paper prints. Some agencies publish what they saw.

- `1997` **[FDA, United States](https://www.accessdata.fda.gov/drugsatfda_docs/nda/97/20788_PROPECIA%20TABLETS,%201MG_STATR.PDF)**: the review of finasteride 1 mg. Five trials with 2,572 men, and intervals that the 1998 paper leaves out.
- `2015` **[PMDA, Japan](https://www.pmda.go.jp/drugs/2015/P20151001001/340278000_22700AMX01012_K100_1.pdf)**: the file on dutasteride capsules, in Japanese. Three trials with 650 men in the groups we compare.
- `2021` **[BfArM, Germany](https://mri.cts-mrp.eu/portal/details?productnumber=DE/H/6478/001)**: the report on a finasteride spray. Of the 458 men who took part, the planned analysis covered 250.
- `Chosen` We read these files like papers, in any language. Where they say more than the paper, they count instead of it.
- `Effect` Finasteride tablets for men went from B to A, dutasteride capsules for men from C to A (versions 0.10 and 0.11).

### Do our limits match the original GRADE papers?

- `2025` **[Core GRADE](https://doi.org/10.1136/bmj-2024-081903)**, seven papers in the BMJ by leading authors of GRADE. We put our rules next to theirs, one by one.
- `Our mistake` We had asked for 400 patients in all. The source means 400 in each group, so our limit is now 800.
- `Chosen` Four rules changed. Two became stricter and two milder.
- `Effect` Finasteride tablets for men went from C to B. No other grade moved (version 0.9).

### What does "p < 0.001" tell us?

Many older papers print a difference and "p < 0.001", but no interval.

- `Aug 2023` **[Cochrane Handbook, chapter 6](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06)** allows reading this as p = 0.001, as the cautious choice.
- `Our test` The 1998 paper on finasteride tablets prints a difference of 107 hairs after a year. Read that way, its interval would run from 43 to 171 hairs. The FDA file later showed the real ones for the two halves of the trial: 95 to 117 and 94 to 121.
- `Chosen` We show such a difference, but do not pool it (version 0.7).

### Did our own screening lose studies?

- `Our check` A random 10% of the agreed rejections, 158 records, was read again. Two were wrong, both for the same reason. So the other 122 rejections with that reason were read again as well: 6 studies came back, 3 got the label "unclear fit".
- `What is left` Among the 143 rejections with other reasons we found no mistake. A sample of that size cannot rule out that up to about 2% are wrong.

### What we are waiting for

- The simulation study on two trials that IQWiG has announced.
- The next version of RoB 2, which one of its authors announced in October 2025.
- A good answer to open question 9: one kind of spread for every trial.

---

## Open questions

1. What is the smallest change that patients would notice, for hair counts and for the main outcomes of other concerns? Until it is known, we report effect sizes without calling them clinically meaningful.
2. Are 24 weeks the right minimum follow-up for hair counts?
3. Should surgery (hair transplant) be graded on the same scale, given that randomized trials mostly compare techniques with each other?
4. Should low-dose oral minoxidil and other off-label uses appear in the main ranking, or in a separate group?
5. Which guidelines should we follow for blood tests? Should we show the ferritin level that guidelines use to define iron deficiency, given that hair-specific thresholds are disputed?
6. Should alopecia areata get its own list of linked factors later, for example vitamin D?
7. Is 20 randomized patients the right floor for calling a single trial "Inconclusive" (section 2b)?
8. Is "four of five domains" the right point for calling a trial high risk of bias when no single domain is high (section 7)? The guidance for RoB 2 allows it and gives no number. Published reviews of our trials do it rarely: none of their 6 ratings with four or five doubtful domains was high, and 6 of their 45 with two or three were. It decides no letter today. With three instead of four, one letter would change: spironolactone added to minoxidil for women, from C to D.
9. Is a person needed to settle the three trials with impossible numbers, or should we write to their authors first, as the Cochrane Handbook advises?
10. For treatments given in sessions, the shortest follow-up should be counted from the last session (section 3). Our data on hair loss hold only the time since the first one, so some trials there pass as long enough although they are not. Should we read the date of the last session from every paper? It can change no letter today, because every such treatment that we have graded, microneedling and platelet-rich plasma, is already at D.
