"""The LookFacts formula: from the numbers in single studies to a grade.

Every grade on lookfacts.com is calculated with this file. METHODOLOGY.md explains the rules in words and names their
sources (sections 8, 8b and 8c).

    1. Read      what a paper prints becomes a difference and its error
    2. Compare   the difference becomes standard deviations, a unit that all studies share
    3. Pool      all studies become one result
    4. Check     five questions take points off
    5. Grade     the points become a letter, the result becomes a word
    6. Compare two treatments   the same steps, where they need another rule

An invented example. Five trials of 60 + 60 people count hairs. People differ by 20 hairs, and the treated groups gained
8 to 12 more than placebo:

>>> error = error_of_difference(20, 60, 20, 60)
>>> result = pool([standardized(gain, error, spread=20) for gain in (9, 12, 8, 11, 10)])
>>> f"{result.value:.2f} standard deviations, 95% interval {result.ci_low:.2f} to {result.ci_high:.2f}"
'0.50 standard deviations, 95% interval 0.34 to 0.66'

70% of the people are in trials at high or unclear risk of bias. Nothing else is wrong, but 600 people are too few:

>>> off = risk_of_bias(doubtful=0.7) + inconsistency(0) + indirectness(0) + imprecision(600, result) + reporting_bias(False)
>>> grade(off), direction([result])
('C', 'benefit')
"""

from __future__ import annotations

from dataclasses import dataclass
from math import atan, cos, exp, lgamma, log, pi, sqrt
from statistics import NormalDist
from typing import NamedTuple

TRIALS, OBSERVATIONAL = 4, 2  # points to start with: randomized trials, studies without randomization

ENOUGH_PEOPLE = 800  # 400 in each group find a difference of 0.2 standard deviations
FAR_TOO_FEW = 240  # 30% of that
RELEVANT = 0.2  # standard deviations; a smaller difference hardly matters
IMPORTANT = 0.5  # standard deviations
MOST = 0.5  # more than this share of the people
SUBSTANTIAL = 0.25  # at least this share of the people contradicts the overall result
ENOUGH_EVENTS = 300  # for a yes/no outcome: people who had the result we count, in both groups together
FAR_TOO_FEW_EVENTS = 90  # 30% of that
RELEVANT_RATIO = 1 / 0.9  # risk ratio; what RELEVANT is for averages
IMPORTANT_RATIO = 1.25  # risk ratio; 0.8 is the same the other way round
BEYOND_CHANCE = 50  # I², in percent
ENOUGH_STUDIES = 10  # for the test of small studies
ENOUGH_TO_COMPARE = 3  # trials of two treatments against each other; with fewer we do not grade the pair


class Limits(NamedTuple):
    """The limits for one kind of outcome, in the unit in which its results are pooled."""

    relevant: float
    important: float
    enough: float
    far_too_few: float


AVERAGES = Limits(RELEVANT, IMPORTANT, ENOUGH_PEOPLE, FAR_TOO_FEW)  # standard deviations, and people
YES_NO = Limits(log(RELEVANT_RATIO), log(IMPORTANT_RATIO), ENOUGH_EVENTS, FAR_TOO_FEW_EVENTS)  # logarithm of the risk ratio, and events

# What we assume when a paper does not say it, and what else we try. A benefit must hold with every one of these.
CORRELATION, OTHER_CORRELATIONS = 0.5, (0.4, 0.8)  # between the start and the end
OTHER_SPREADS = (0.75, 1.25)  # times the common spread of a scale
FEWEST_ANALYSED = 0.7  # share of the people randomized
NOT_SIGNIFICANT = 0.051  # the smallest p that a paper still calls "not significant"

# Numbers of a trial that we take from the table of a guideline or review, because we cannot read the trial itself.
ROWS_TO_CHECK, MOST_WRONG = 10, 1 / 3  # rows we can compare with numbers of our own, and how many of them may be wrong
SECOND_HAND_CUT = 0.5  # the letter must hold if every such difference is only half as big
SECOND_HAND_LIMIT = 2  # points: grade C


# 1. Read ----------------------------------------------------------------------------------------------------------------


def z(percent: float = 95) -> float:
    """Half the width of an interval, in standard errors."""
    return 1.96 if percent == 95 else NormalDist().inv_cdf(0.5 + percent / 200)


def error_from_interval(low: float, high: float, percent: float = 95) -> float:
    return (high - low) / 2 / z(percent)


def error_from_p(difference: float, p: float) -> float:
    return abs(difference) / NormalDist().inv_cdf(1 - p / 2)


def error_by_own_test(difference: float, error: float) -> float:
    """The error that we worked out, or a larger one if the paper's own test found no significant difference: then the interval
    of the trial has to include "no effect". One more try for direction(), never the result itself, so it cannot change a letter."""
    return max(error, error_from_p(difference, NOT_SIGNIFICANT))


def spread_from_error(error: float, n: float) -> float:
    """How much people differ (standard deviation), from how exact their average is (standard error)."""
    return error * sqrt(n)


def spread_of_gain(start: float, end: float, correlation: float = CORRELATION) -> float:
    """How much gains differ, from how much people differ at the start and at the end. Cochrane Handbook 6.5.2.8."""
    return sqrt(start**2 + end**2 - 2 * correlation * start * end)


def joint_spread(spread1: float, n1: float, spread2: float, n2: float) -> float:
    """One spread for both groups."""
    return sqrt(((n1 - 1) * spread1**2 + (n2 - 1) * spread2**2) / (n1 + n2 - 2))


def error_of_difference(spread1: float, n1: float, spread2: float, n2: float) -> float:
    return sqrt(spread1**2 / n1 + spread2**2 / n2)


def spread_from_difference(error: float, n1: float, n2: float) -> float:
    """One spread for both groups, if a paper prints only the difference and its error."""
    return error / sqrt(1 / n1 + 1 / n2)


# 2. Compare -------------------------------------------------------------------------------------------------------------


class Result(NamedTuple):
    """What one study found, and the standard error of it."""

    value: float
    error: float

    @property
    def interval(self) -> tuple[float, float]:
        return self.value - z() * self.error, self.value + z() * self.error


def standardized(difference: float, error: float, spread: float) -> Result:
    """The difference in standard deviations. `spread` is the common one of the scale, so that a trial of people who happen
    to be alike does not look better than the others."""
    return Result(difference / spread, error / spread)


def standardized_by_own_spread(difference: float, error: float, spread: float, n1: float, n2: float) -> Result:
    """For scales without a common spread, with Hedges' correction for small samples."""
    hedges = 1 - 3 / (4 * (n1 + n2) - 9)
    return Result(hedges * difference / spread, hedges * error / spread)


def log_odds_ratio(yes1: float, no1: float, yes2: float, no2: float) -> Result:
    """From four counts of people. An empty cell gets half a person in every cell."""
    cells = [yes1, no1, yes2, no2]
    if min(cells) == 0:
        cells = [x + 0.5 for x in cells]
    a, b, c, d = cells
    return Result(log(a * d / b / c), sqrt(1 / a + 1 / b + 1 / c + 1 / d))


def log_risk_ratio(yes1: float, n1: float, yes2: float, n2: float) -> Result | None:
    """For a yes/no outcome, such as the share of people who improved: how many had it in each group, as a logarithm. If
    nobody had it in one group, or everybody in both, half a person is added everywhere. If nobody had it in either group,
    the trial does not tell which one does better: None. Cochrane Handbook 10.4.4."""
    if yes1 == yes2 == 0:
        return None
    if min(yes1, yes2) == 0 or (yes1 == n1 and yes2 == n2):
        yes1, n1, yes2, n2 = yes1 + 0.5, n1 + 1, yes2 + 0.5, n2 + 1
    return Result(log(yes1 / n1 / (yes2 / n2)), sqrt(1 / yes1 - 1 / n1 + 1 / yes2 - 1 / n2))


def difference_in_shares(yes1: float, n1: float, yes2: float, n2: float) -> Result:
    """The same as a difference, 0.2 for 20 more people out of 100. Only to show one trial: shares are pooled as ratios."""
    p1, p2 = yes1 / n1, yes2 / n2
    return Result(p1 - p2, sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2))


def more_in_100(log_ratio: float, share: float) -> float:
    """How many more people out of 100 have the result, if without the treatment this share of them has it. Never more than
    everybody. Cochrane Handbook 15.4.4."""
    return 100 * (min(1, share * exp(log_ratio)) - share)


def odds_in_spreads(log_odds: Result) -> Result:
    """An odds ratio in standard deviations: 0.55 times its logarithm. Cochrane Handbook 10.6."""
    factor = sqrt(3) / pi
    return Result(factor * log_odds.value, factor * log_odds.error)


def log_average(mean: float, spread: float, n: float) -> tuple[Result, float]:
    """The average of the logarithms and their spread, from a printed average and spread.
    Higgins, White and Anzures-Cabrera 2008, method 1."""
    w = 1 + (spread / mean) ** 2
    by_mean, by_square = 2 / mean - 1 / (mean * w), -0.5 / (mean**2 * w)
    third = mean**3 * (w - 1) ** 2 * (w + 2)
    fourth = mean**4 * (w - 1) ** 2 * (w**4 + 2 * w**3 + 3 * w**2 - 3)
    variance = (by_mean**2 * spread**2 + by_square**2 * (fourth - spread**4) + 2 * by_mean * by_square * third) / n
    return Result(log(mean) - 0.5 * log(w), sqrt(variance)), sqrt(log(w))


def median_as_average(q1: float, median: float, q3: float, n: float) -> tuple[Result, float]:
    """The average and the spread, from a median with quartiles. Cochrane Handbook 6.5.2.5."""
    spread = (q3 - q1) / 1.35
    return Result(median, sqrt(pi / 2 * spread**2 / n)), spread


def risk_ratio(odds_ratio: float, share: float) -> float:
    """`share`: how many of the people without the factor have the problem."""
    return odds_ratio / (1 - share + share * odds_ratio)


def worth(error: float) -> float:
    """How many people in two equal groups would give a standardized result with this error."""
    return 4 / error**2


def worth_of_groups(n1: float, n2: float) -> float:
    """The same from the group sizes: 50 patients against 5,000 others tell as much as 99 against 99."""
    return 4 * n1 * n2 / (n1 + n2)


# 3. Pool ----------------------------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Pooled:
    """All studies together, with the 95% interval. i2: how much of their scatter is more than chance, in percent."""

    value: float
    ci_low: float
    ci_high: float
    i2: float

    @property
    def side(self) -> int:
        return 1 if self.value > 0 else -1

    @property
    def sure(self) -> bool:
        """The interval excludes "no effect"."""
        return not self.ci_low <= 0 <= self.ci_high

    @property
    def negligible(self) -> bool:
        """The whole interval is too close to zero to matter."""
        return self.within(RELEVANT)

    def within(self, limit: float) -> bool:
        """The whole interval lies closer to zero than this, on both sides."""
        return -limit < self.ci_low and self.ci_high < limit

    def beyond(self, limit: float) -> bool:
        """The interval reaches at least this far on both sides, so it allows opposite answers."""
        return self.ci_low <= -limit and self.ci_high >= limit


def weigh(results: list[Result]) -> tuple[list[float], float]:
    """The weight of each study and I². Random effects, DerSimonian and Laird: an exact study weighs more, but the more the
    studies differ, the more equal their weights become."""
    exact, df = [1 / error**2 for _, error in results], len(results) - 1
    mean = average(results).value
    q = sum(w * (value - mean) ** 2 for w, (value, _) in zip(exact, results, strict=True))
    if not df or q <= df:
        return exact, 0.0
    between = (q - df) / (sum(exact) - sum(w * w for w in exact) / sum(exact))
    return [1 / (error**2 + between) for _, error in results], 100 * (q - df) / q


def average(results: list[Result], weights: list[float] | None = None) -> Result:
    """The weighted average. Without weights each result counts by how exact it is."""
    weights = weights or [1 / error**2 for _, error in results]
    mean = sum(w * value for w, (value, _) in zip(weights, results, strict=True)) / sum(weights)
    return Result(mean, sqrt(1 / sum(weights)))


def pool(results: list[Result]) -> Pooled:
    """From three studies on the Hartung-Knapp interval, never narrower than the ordinary one. One or two get the ordinary
    interval. Cochrane Handbook 10.10.4."""
    weights, i2 = weigh(results)
    mean, error = average(results, weights)
    half = z() * error
    if (df := len(results) - 1) > 1:
        scatter = sum(w * (value - mean) ** 2 for w, (value, _) in zip(weights, results, strict=True)) / df
        half = max(half, t_quantile(0.975, df) * sqrt(scatter / sum(weights)))
    return Pooled(mean, mean - half, mean + half, i2)


def t_quantile(p: float, df: int) -> float:
    """Student's t for p above 0.5: halves the range until the area below fits. The area comes from Simpson's rule."""
    scale = exp(lgamma((df + 1) / 2) - lgamma(df / 2)) / sqrt(pi)

    def area_below(t: float) -> float:
        step = atan(t / sqrt(df)) / 400
        heights = [cos(i * step) ** (df - 1) for i in range(401)]
        return 0.5 + scale * step / 3 * (heights[0] + 4 * sum(heights[1:-1:2]) + 2 * sum(heights[2:-1:2]) + heights[-1])

    low, high = 0.0, 1000.0
    for _ in range(80):
        middle = (low + high) / 2
        low, high = (middle, high) if area_below(middle) < p else (low, middle)
    return (low + high) / 2


def small_studies_stand_out(studies: list[tuple[float, float, float]], side: int) -> bool:
    """Do small studies report bigger effects than large ones? Then small ones without an effect may be missing.

    studies: standardized result, people in group 1, people in group 2. Egger's regression with an error that depends only on
    the number of people (Pustejovsky and Rodgers 2019). Needs ten studies of clearly different sizes."""
    if len(studies) < ENOUGH_STUDIES:
        return False
    x, y = [sqrt(1 / n1 + 1 / n2) for _, n1, n2 in studies], [value for value, _, _ in studies]
    if max(x) < 1.5 * min(x):
        return False
    w, df = [1 / a**2 for a in x], len(studies) - 2
    mean_x, mean_y = (sum(a * b for a, b in zip(w, values, strict=True)) / sum(w) for values in (x, y))
    width = sum(c * (a - mean_x) ** 2 for c, a in zip(w, x, strict=True))
    slope = sum(c * (a - mean_x) * (b - mean_y) for c, a, b in zip(w, x, y, strict=True)) / width
    rest = sum(c * (b - mean_y - slope * (a - mean_x)) ** 2 for c, a, b in zip(w, x, y, strict=True)) / df
    return slope * side > t_quantile(0.95, df) * sqrt(rest / width)


# 4. Check ---------------------------------------------------------------------------------------------------------------
# Every share is a share of the people, from 0 to 1. Every check returns the points it takes off.


def risk_of_bias(doubtful: float, high: float = 0, high_unblinded: float = 0) -> int:
    """Could the studies be misleading? Shares in studies at high or unclear risk, at high risk, and at high risk without
    blinding. Observational studies lose one point at most, so for them only the first counts."""
    return 2 if high > MOST and high_unblinded > MOST else int(doubtful > MOST)


def contradicts(side: int, overall: int, sure: bool, i2: float | None = None) -> bool:
    """Does one study contradict the overall result? Sides: 1 for the treatment, -1 against it, 0 no clear difference.

    A study with numbers (i2 is given) does if it lies on the other side and the studies differ by more than chance. A study
    that only reports in words does if it says something else. But "no clear difference" does not contradict an overall
    result that is not sure either."""
    if side == overall:
        return False
    return sure or side != 0 if i2 is None else i2 > BEYOND_CHANCE


def inconsistency(contradicting: float) -> int:
    """Do the studies contradict each other? Results that differ only in size do not."""
    return int(contradicting >= SUBSTANTIAL)


def indirectness(problems: int) -> int:
    """Do they answer this very question? The number of problems from the list in section 8."""
    return min(2, problems)


def too_few(people: float, limits: Limits = AVERAGES) -> int:
    """For a yes/no outcome count the people who had the result, not everybody: without them a large trial tells little."""
    return 2 if people < limits.far_too_few else int(people < limits.enough)


def too_wide(pooled: Pooled | None, limits: Limits = AVERAGES) -> int:
    """The interval includes "no effect", or even both an important benefit and an important harm."""
    if pooled is None or pooled.sure:
        return 0
    return 2 if pooled.beyond(limits.important) else 1


def imprecision(people: float, pooled: Pooled | None, limits: Limits = AVERAGES, two_treatments: bool = False) -> int:
    """Were there enough people? two_treatments: against each other, see step 6."""
    return max(too_few(people, limits), (too_wide_for_two if two_treatments else too_wide)(pooled, limits))


def reporting_bias(*signs: bool) -> int:
    """Could results be missing? One sign is enough: only small trials, mostly paid for by the maker; registered trials that
    were never published; small studies that stand out."""
    return int(any(signs))


def table_is_good_enough(checked: int, wrong: int) -> bool:
    """May we take numbers from this table at all?"""
    return checked >= ROWS_TO_CHECK and wrong <= MOST_WRONG * checked


def second_hand(off: int, off_without: int) -> int:
    """More points to take off, as risk of bias, when numbers from a table would lift a grade above C. off: the points with
    these numbers, off_without: the points without them."""
    return max(0, min(off_without, SECOND_HAND_LIMIT) - off)


def second_hand_holds(results: list[tuple[str, str]]) -> bool:
    """Do numbers from a table count? results: letter and direction with them, then the same without any one of these trials,
    with every such difference cut in half, and with the common spread instead of p values that only the table prints."""
    return len(set(results)) == 1


def large_association(low: float, high: float) -> int:
    """Points a link can gain: the whole interval of its risk ratio lies beyond 2 or 5, or below their inverse."""
    return 2 if low > 5 or high < 1 / 5 else int(low > 2 or high < 1 / 2)


# 5. Grade ---------------------------------------------------------------------------------------------------------------


def grade(off: int, added: int = 0, start: int = TRIALS) -> str:
    return "DCBA"[min(4, max(1, start - off + added)) - 1]


def holds(tries: list[Pooled]) -> bool:
    """Every try lies wholly on the same side of "no effect"."""
    return all(p.ci_low > 0 for p in tries) or all(p.ci_high < 0 for p in tries)


def direction(tries: list[Pooled], contradicting: float = 0, limits: Limits = AVERAGES) -> str:
    """What the trials found. tries: the result, then the same with every other assumption."""
    if inconsistency(contradicting):
        return "mixed"
    if holds(tries):
        return "benefit" if tries[0].side > 0 else "harm"
    return "possible_benefit" if all(p.value >= limits.relevant for p in tries) else "no_clear_benefit"


def link_direction(pooled: Pooled, contradicting: float = 0) -> str:
    """The same for a factor. contradicting: people in studies that say something else, in words only."""
    if inconsistency(contradicting):
        return "unclear"
    if pooled.negligible:
        return "not_linked"
    if not pooled.sure:
        return "unclear"
    return "linked" if pooled.side > 0 else "opposite"


# 6. Two treatments against each other -----------------------------------------------------------------------------------
# Section 8c. Steps 1 to 5 hold here too. Three rules differ, because the question has two sides: what speaks for one of the
# two speaks against the other. 1 stands for the first treatment, -1 for the second. Which one is named first changes nothing.


def lean(pooled: Pooled, limits: Limits = AVERAGES) -> int:
    """Which of the two all trials together favour. 0, neither: the difference hardly matters and may be chance.

    Then the sign of the result means nothing, so no trial can contradict it. The trials contradict each other only if they
    would do so whichever of the two came out ahead: use the smaller share of the people."""
    return pooled.side if pooled.sure or abs(pooled.value) >= limits.relevant else 0


def too_wide_for_two(pooled: Pooled | None, limits: Limits = AVERAGES) -> int:
    """Instead of too_wide(). Two points as soon as the interval reaches past what hardly matters on both sides, because then
    either of the two may be the better one. None if all of it hardly matters: that is an answer, too."""
    if pooled is None or pooled.sure or pooled.within(limits.relevant):
        return 0
    return 2 if pooled.beyond(limits.relevant) else 1


def did_better(tries: list[Pooled], contradicting: float = 0, limits: Limits = AVERAGES) -> str:
    """Instead of direction(). "no_clear_difference" does not mean that the two are equally good."""
    if inconsistency(contradicting):
        return "mixed"
    if all(p.within(limits.relevant) for p in tries):
        return "about_the_same"
    if holds(tries):
        return "first" if tries[0].side > 0 else "second"
    return "no_clear_difference"
