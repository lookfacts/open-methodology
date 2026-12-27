"""The LookFacts formula: from the numbers in single studies to a grade.

Every grade on lookfacts.com is calculated with this file. METHODOLOGY.md explains the
rules in words and names their sources (sections 8, 8b and 8c).

    1. Read      what a paper prints becomes a difference and its error
    2. Compare   all studies get the same unit: standard deviations, or a ratio
    3. Pool      all studies become one result
    4. Check     five questions take points off
    5. Grade     the points become a letter, the result becomes a word
    6. Two treatments against each other: the same steps, with three rules of their own

The names are plain words. In statistics they are called:

    spread       standard deviation
    error        standard error
    scatter      Cochran's Q
    between      tau squared, the variance between studies
    worth        effective sample size

An invented example. Five trials of 60 + 60 people count hairs. People differ by 20
hairs, and the treated groups gained 8 to 12 more than placebo:

>>> error = error_of_difference(20, 60, 20, 60)
>>> trials = [standardized(gain, error, spread=20) for gain in (9, 12, 8, 11, 10)]
>>> result = pool(trials)
>>> [round(x, 2) for x in (result.value, result.ci_low, result.ci_high)]
[0.5, 0.34, 0.66]

The treated groups did better by 0.5 standard deviations, 95% interval 0.34 to 0.66.
Three of the five trials, with 60% of the people, are at high or unclear risk of bias.
Nothing else is wrong, but 600 people are too few:

>>> points_off = (
...     risk_of_bias(doubtful=0.6)
...     + inconsistency(contradicting=0)
...     + indirectness(problems=0)
...     + imprecision(people=600, pooled=result)
...     + reporting_bias(False)
... )
>>> grade(points_off), direction([result])
('C', 'benefit')
"""

from dataclasses import dataclass
from math import atan, cos, exp, lgamma, log, pi, sqrt
from statistics import NormalDist
from typing import Literal, NamedTuple

# The limits ---------------------------------------------------------------------------
# The program around this file needs some of them, too: where links start, how many
# trials two treatments need, and what to try again with other values.

# Points to start with.
TRIALS = 4  # randomized trials
OBSERVATIONAL = 2  # studies without randomization

# How large a difference is, in standard deviations.
RELEVANT = 0.2  # a smaller one hardly matters
IMPORTANT = 0.5

# The same for a yes/no outcome, as a risk ratio.
RELEVANT_RATIO = 1 / 0.9
IMPORTANT_RATIO = 1.25  # 0.8 is the same the other way round

# How many people are enough.
ENOUGH_PEOPLE = 800  # 400 in each group find a difference of 0.2 standard deviations
FAR_TOO_FEW = 240  # 30% of that

# For a yes/no outcome: people who had the result we count, in both groups together.
ENOUGH_EVENTS = 300
FAR_TOO_FEW_EVENTS = 90  # 30% of that

# How many studies are enough.
ENOUGH_TO_COMPARE = 3  # two treatments against each other; with fewer there is no grade
ENOUGH_STUDIES = 10  # for the test of small studies
DIFFERENT_SIZES = 1.5  # the same test: largest error, as a multiple of the smallest

# When studies speak against the answer.
MOST = 0.5  # "most of the people" means more than this share
SUBSTANTIAL = 0.25  # at least this share is in studies that contradict the result
BEYOND_CHANCE = 50  # I², in percent

# When results could be missing.
SMALL_TRIAL = 200  # a trial with fewer people is small

# When a link is strong, as a risk ratio.
STRONG = 2
VERY_STRONG = 5

# What we assume when a paper does not say it, and what else we try. A benefit must hold
# with every one of these.
CORRELATION = 0.5  # between the start and the end
OTHER_CORRELATIONS = (0.4, 0.8)
OTHER_SPREADS = (0.75, 1.25)  # times the common spread of a scale
FEWEST_ANALYSED = 0.7  # share of the people randomized
NOT_SIGNIFICANT = 0.051  # the smallest p that a paper still calls "not significant"

# Second-hand numbers: from the table of a guideline or review, because we cannot read
# the trial itself.
ROWS_TO_CHECK = 10  # rows of the table that we can compare with numbers of our own
MOST_WRONG = 1 / 3  # how many of them may be wrong
SECOND_HAND_CUT = 0.5  # the letter must hold if every such difference is half as big
SECOND_HAND_LIMIT = 2  # points: grade C


class Limits(NamedTuple):
    """The limits for one kind of outcome, in the unit its results are pooled in."""

    relevant: float
    important: float
    enough: float
    far_too_few: float


# Standard deviations, and people.
AVERAGES = Limits(
    relevant=RELEVANT,
    important=IMPORTANT,
    enough=ENOUGH_PEOPLE,
    far_too_few=FAR_TOO_FEW,
)

# The logarithm of the risk ratio, and people who had the result.
YES_NO = Limits(
    relevant=log(RELEVANT_RATIO),
    important=log(IMPORTANT_RATIO),
    enough=ENOUGH_EVENTS,
    far_too_few=FAR_TOO_FEW_EVENTS,
)


# 1. Read ------------------------------------------------------------------------------


def z(percent: float = 95) -> float:
    """Half the width of a confidence interval, in standard errors."""
    if percent == 95:
        return 1.96  # the usual rounding of 1.95996
    return NormalDist().inv_cdf(0.5 + percent / 200)


def error_from_interval(low: float, high: float, percent: float = 95) -> float:
    """The error behind a printed confidence interval."""
    return (high - low) / 2 / z(percent)


def error_from_p(difference: float, p: float) -> float:
    """The error behind a printed p value (two-sided)."""
    return abs(difference) / NormalDist().inv_cdf(1 - p / 2)


def error_by_own_test(difference: float, error: float) -> float:
    """The error, if the paper's own test found no significant difference.

    Then the interval of the trial has to include "no effect", so our error may have to
    grow. This is one more try for direction(), never the result itself: it cannot
    change a letter.
    """
    return max(error, error_from_p(difference, NOT_SIGNIFICANT))


def spread_from_error(error: float, n: float) -> float:
    """How much people differ, from how exact their average is."""
    return error * sqrt(n)


def spread_of_gain(start: float, end: float, correlation: float = CORRELATION) -> float:
    """How much gains differ, from how much people differ at the start and at the end.

    Cochrane Handbook 6.5.2.8.
    """
    return sqrt(start**2 + end**2 - 2 * correlation * start * end)


def error_of_difference(spread1: float, n1: float, spread2: float, n2: float) -> float:
    """How exact the difference between two groups is."""
    return sqrt(spread1**2 / n1 + spread2**2 / n2)


def joint_spread(spread1: float, n1: float, spread2: float, n2: float) -> float:
    """One spread for both groups."""
    return sqrt(((n1 - 1) * spread1**2 + (n2 - 1) * spread2**2) / (n1 + n2 - 2))


def spread_from_difference(error: float, n1: float, n2: float) -> float:
    """One spread for both groups, if only the difference and its error are printed."""
    return error / sqrt(1 / n1 + 1 / n2)


# 2. Compare ---------------------------------------------------------------------------


class Result(NamedTuple):
    """What one study found, and the standard error of it."""

    value: float
    error: float

    @property
    def interval(self) -> tuple[float, float]:
        """The 95% confidence interval."""
        return self.value - z() * self.error, self.value + z() * self.error


def standardized(difference: float, error: float, spread: float) -> Result:
    """The difference in standard deviations.

    `spread` is the common one of the scale, so that a trial of people who happen to be
    alike does not look better than the others.
    """
    return Result(difference / spread, error / spread)


def standardized_by_own_spread(
    difference: float, error: float, spread: float, n1: float, n2: float
) -> Result:
    """The difference in standard deviations of the trial itself: Hedges' g.

    For a scale without a common spread. The error leaves out that `spread` is itself an
    estimate, so it is too small: with 25 + 25 people by 3% for a difference of 0.5, and
    by 20% for one of 2.
    """
    hedges = 1 - 3 / (4 * (n1 + n2) - 9)
    return Result(hedges * difference / spread, hedges * error / spread)


def log_odds_ratio(yes1: float, no1: float, yes2: float, no2: float) -> Result:
    """The odds ratio of four counts of people, as a logarithm.

    If one of the four is 0, half a person is added to each of them.
    """
    if min(yes1, no1, yes2, no2) == 0:
        yes1, no1, yes2, no2 = yes1 + 0.5, no1 + 0.5, yes2 + 0.5, no2 + 0.5
    value = log(yes1 * no2 / no1 / yes2)
    error = sqrt(1 / yes1 + 1 / no1 + 1 / yes2 + 1 / no2)
    return Result(value, error)


def log_risk_ratio(yes1: float, n1: float, yes2: float, n2: float) -> Result | None:
    """The risk ratio of a yes/no outcome, such as "improved", as a logarithm.

    In the first group `yes1` of `n1` people had the result. If nobody had it in one
    group, half a person is added to those who had it and to those who did not, in both
    groups (Cochrane Handbook 10.4.4). The same if everybody had it in both groups,
    because the error would be 0. If nobody had it in either group, the trial does not
    tell which one does better: None.
    """
    if yes1 == yes2 == 0:
        return None
    nobody_in_one = min(yes1, yes2) == 0
    everybody_in_both = yes1 == n1 and yes2 == n2
    if nobody_in_one or everybody_in_both:
        yes1, n1, yes2, n2 = yes1 + 0.5, n1 + 1, yes2 + 0.5, n2 + 1
    value = log(yes1 / n1 / (yes2 / n2))
    error = sqrt(1 / yes1 - 1 / n1 + 1 / yes2 - 1 / n2)
    return Result(value, error)


def difference_in_shares(yes1: float, n1: float, yes2: float, n2: float) -> Result:
    """The difference between two shares of people: 0.2 for 20 more out of 100.

    Only to show a single trial. Shares are pooled as ratios.
    """
    share1, share2 = yes1 / n1, yes2 / n2
    error = sqrt(share1 * (1 - share1) / n1 + share2 * (1 - share2) / n2)
    return Result(share1 - share2, error)


def more_in_100(log_ratio: float, share: float) -> float:
    """How many more people out of 100 have the result. Never more than everybody.

    `share` is how many have it without the treatment. Cochrane Handbook 15.4.4.
    """
    return 100 * (min(1, share * exp(log_ratio)) - share)


def odds_in_spreads(log_odds: Result) -> Result:
    """An odds ratio in standard deviations: 0.55 times its logarithm.

    Cochrane Handbook 10.6.
    """
    factor = sqrt(3) / pi
    return Result(factor * log_odds.value, factor * log_odds.error)


def log_average(mean: float, spread: float, n: float) -> tuple[Result, float]:
    """The average and the spread of the logarithms, from a printed average and spread.

    Assumes that the logarithms follow a normal curve.
    Higgins, White and Anzures-Cabrera 2008, method 1.
    """
    w = 1 + (spread / mean) ** 2
    value = log(mean) - 0.5 * log(w)

    # Delta method: how much the value moves with the printed average, and with the
    # squared spread.
    by_mean = 2 / mean - 1 / (mean * w)
    by_square = -0.5 / (mean**2 * w)

    # How exact these two are. The variance of the average is spread**2 / n, that of the
    # squared spread is (fourth - spread**4) / n, and their covariance is third / n.
    # `third` and `fourth` are the central moments of a log-normal curve.
    third = mean**3 * (w - 1) ** 2 * (w + 2)
    fourth = mean**4 * (w - 1) ** 2 * (w**4 + 2 * w**3 + 3 * w**2 - 3)
    variance = (
        by_mean**2 * spread**2
        + by_square**2 * (fourth - spread**4)
        + 2 * by_mean * by_square * third
    ) / n
    return Result(value, sqrt(variance)), sqrt(log(w))


def median_as_average(
    q1: float, median: float, q3: float, n: float
) -> tuple[Result, float]:
    """The average and the spread, from a median with quartiles.

    Assumes a normal curve. The spread: Cochrane Handbook 6.5.2.5. The error of a median
    from a large sample is sqrt(pi / 2) times that of an average.
    """
    spread = (q3 - q1) / 1.35  # quartiles of a normal curve lie 1.35 spreads apart
    error = sqrt(pi / 2 * spread**2 / n)
    return Result(median, error), spread


def risk_ratio(odds_ratio: float, share: float) -> float:
    """The risk ratio behind an odds ratio.

    `share` is how many of the people without the factor have the problem.
    Cochrane Handbook 15.4.4.4.
    """
    return odds_ratio / (1 - share + share * odds_ratio)


def worth(error: float) -> float:
    """How many people, in two equal groups, give a standardized result this error."""
    return 4 / error**2


def worth_of_groups(n1: float, n2: float) -> float:
    """How many people, in two equal groups, tell as much as these two groups.

    50 patients against 5,000 others tell as much as 99 against 99.
    """
    return 4 * n1 * n2 / (n1 + n2)


# 3. Pool ------------------------------------------------------------------------------


@dataclass(frozen=True)
class Pooled:
    """All studies together, with the 95% interval."""

    value: float
    ci_low: float
    ci_high: float
    i2: float  # how much of the scatter is more than chance, in percent

    @property
    def side(self) -> int:
        """1 above zero, otherwise -1."""
        return 1 if self.value > 0 else -1

    @property
    def sure(self) -> bool:
        """The interval excludes "no effect"."""
        return not self.ci_low <= 0 <= self.ci_high

    @property
    def negligible(self) -> bool:
        """The whole interval is too close to zero to matter, in standard deviations."""
        return self.within(RELEVANT)

    def within(self, limit: float) -> bool:
        """The whole interval lies closer to zero than this, on both sides."""
        return -limit < self.ci_low and self.ci_high < limit

    def beyond(self, limit: float) -> bool:
        """The interval reaches this far on both sides: it allows opposite answers."""
        return self.ci_low <= -limit and self.ci_high >= limit


def pool(results: list[Result]) -> Pooled:
    """All results as one.

    One or two studies get the ordinary interval. Three or more get the Hartung-Knapp
    interval (Cochrane Handbook 10.10.4), or the ordinary one if that is wider: hybrid
    method 2 of Jackson and colleagues 2017.
    """
    weights, i2 = weigh(results)
    mean, error = average(results, weights)
    half = z() * error

    df = len(results) - 1
    if df > 1:
        scatter = _scatter(results, weights, mean)
        half = max(half, t_quantile(0.975, df) * sqrt(scatter / df / sum(weights)))

    return Pooled(value=mean, ci_low=mean - half, ci_high=mean + half, i2=i2)


def weigh(results: list[Result]) -> tuple[list[float], float]:
    """The weight of each study, and I².

    Random effects, DerSimonian and Laird: an exact study weighs more, but the more the
    studies differ, the more equal their weights become.
    """
    weights = [1 / error**2 for _, error in results]
    scatter = _scatter(results, weights, average(results).value)
    by_chance = len(results) - 1
    if by_chance == 0 or scatter <= by_chance:
        return weights, 0.0

    total = sum(weights)
    between = (scatter - by_chance) / (total - sum(w * w for w in weights) / total)
    i2 = 100 * (scatter - by_chance) / scatter
    return [1 / (error**2 + between) for _, error in results], i2


def average(results: list[Result], weights: list[float] | None = None) -> Result:
    """The weighted average.

    `weights`: one over the squared error, as from weigh(). Without them, each result
    counts by how exact it is.
    """
    if weights is None:
        weights = [1 / error**2 for _, error in results]
    value = _weighted_mean([value for value, _ in results], weights)
    return Result(value, sqrt(1 / sum(weights)))


def _weighted_mean(values: list[float], weights: list[float]) -> float:
    return sum(w * x for w, x in zip(weights, values, strict=True)) / sum(weights)


def _scatter(results: list[Result], weights: list[float], middle: float) -> float:
    """How far the studies lie from the middle, squared, each by its weight."""
    return sum(
        w * (value - middle) ** 2
        for w, (value, _) in zip(weights, results, strict=True)
    )


def t_quantile(p: float, df: int) -> float:
    """The point of Student's t curve that has the share `p` below it, for p above 0.5.

    Python has no t curve of its own, so we halve the range until the area fits.
    """
    low, high = 0.0, 1000.0  # far enough: a 95% interval never needs more than 12.7
    for _ in range(80):
        middle = (low + high) / 2
        if _t_area_below(middle, df) < p:
            low = middle
        else:
            high = middle
    return (low + high) / 2


def _t_area_below(t: float, df: int) -> float:
    """The area under Student's t curve below `t`, for t above 0. Simpson's rule.

    Along the angle atan(t / sqrt(df)) the curve is a plain power of the cosine.
    """
    strips = 400  # enough for ten digits
    scale = exp(lgamma((df + 1) / 2) - lgamma(df / 2)) / sqrt(pi)
    step = atan(t / sqrt(df)) / strips
    heights = [cos(i * step) ** (df - 1) for i in range(strips + 1)]
    odd, even = sum(heights[1:-1:2]), sum(heights[2:-1:2])
    return 0.5 + scale * step / 3 * (heights[0] + 4 * odd + 2 * even + heights[-1])


# 4. Check -----------------------------------------------------------------------------
# Five questions: risk_of_bias(), inconsistency(), indirectness(), imprecision() and
# reporting_bias() return the points they take off. The other functions help to answer
# them. Every share is a share of the people, from 0 to 1.


def risk_of_bias(
    doubtful: float,
    high: float = 0,
    high_unblinded: float = 0,
    sounder_are_enough: bool = False,
) -> int:
    """Could the studies be misleading?

    The shares in studies at high or unclear risk, at high risk, and at high risk
    without blinding. Observational studies lose one point at most, so for them only the
    first counts. `sounder_are_enough`: see sounder_suffice().
    """
    if sounder_are_enough:
        return 0
    if high > MOST and high_unblinded > MOST:
        return 2
    return 1 if doubtful > MOST else 0


def sounder_suffice(
    sounder: list[Pooled],
    together: list[Pooled],
    doubtful: Pooled | None,
    points_off: dict[str, int],
    points_off_together: dict[str, int],
) -> bool:
    """Would the sounder trials do on their own? Then doubtful ones cost no point.

    Sounder: at low risk of bias or with some concerns. Doubtful: at high or unclear
    risk. A good answer should not get a worse grade because weaker trials that find the
    same stand next to it (IQWiG General Methods 8.0, section 3.1.4).

    `sounder`, `together`: the result, then the same with every other assumption, as for
    direction(). `doubtful`: None if none of them has usable numbers. `points_off`: what
    the sounder trials alone lose, by question. `points_off_together`: what all trials
    lose, by question.
    """
    if not sounder or not together:
        return False
    same_answer = (
        holds(sounder) and holds(together) and sounder[0].side == together[0].side
    )
    if not same_answer or points_off_together.get("inconsistency", 0):
        return False
    if doubtful is not None and differ(sounder[0], doubtful):
        return False

    # Enough people of their own, and no other weakness that the doubtful ones hide.
    others = sum(n for name, n in points_off_together.items() if name != "risk_of_bias")
    return not points_off.get("imprecision", 0) and sum(points_off.values()) <= others


def differ(one: Pooled, other: Pooled) -> bool:
    """Do two groups of studies differ by more than chance?"""
    results = [
        Result(p.value, error_from_interval(p.ci_low, p.ci_high)) for p in (one, other)
    ]
    return weigh(results)[1] > BEYOND_CHANCE


def inconsistency(contradicting: float) -> int:
    """Do the studies contradict each other? Results that differ only in size do not."""
    return 1 if contradicting >= SUBSTANTIAL else 0


def contradicts(side: int, overall: int, sure: bool, i2: float | None = None) -> bool:
    """Does one study contradict the overall result?

    Sides: 1 for the treatment, -1 against it, 0 no clear difference.

    A study with numbers (`i2` is given) does if it lies on the other side and the
    studies differ by more than chance. A study that only reports in words does if it
    says something else. But "no clear difference" does not contradict an overall result
    that is not sure either.
    """
    if side == overall:
        return False
    if i2 is not None:
        return i2 > BEYOND_CHANCE
    return sure or side != 0


def indirectness(problems: int) -> int:
    """Do the studies answer this very question?

    The number of problems from the list in section 8.
    """
    return min(2, problems)


def imprecision(
    people: float,
    pooled: Pooled | None,
    limits: Limits = AVERAGES,
    two_treatments: bool = False,
) -> int:
    """Were there enough people?

    `people`: for a yes/no outcome only those who had the result, for a link what they
    are worth(). `pooled`: None if no study has usable numbers, and for a negligible
    link, because a clear "no link" costs nothing for its interval (section 8b).
    `two_treatments`: against each other, see step 6.
    """
    if two_treatments:
        for_interval = too_wide_for_two(pooled, limits)
    else:
        for_interval = too_wide(pooled, limits)
    return max(too_few(people, limits), for_interval)


def too_few(people: float, limits: Limits = AVERAGES) -> int:
    """Points for the number of people alone.

    For a yes/no outcome count the people who had the result, not everybody: without
    them a large trial tells little.
    """
    if people < limits.far_too_few:
        return 2
    return 1 if people < limits.enough else 0


def too_wide(pooled: Pooled | None, limits: Limits = AVERAGES) -> int:
    """Points for the interval alone.

    One if it includes "no effect", two if it includes both an important benefit and an
    important harm.
    """
    if pooled is None or pooled.sure:
        return 0
    return 2 if pooled.beyond(limits.important) else 1


def reporting_bias(*signs: bool) -> int:
    """Could results be missing? One sign is enough.

    The signs: small_and_sponsored(), small_studies_stand_out(), and registered trials
    that were never published.
    """
    return 1 if any(signs) else 0


def small_and_sponsored(largest: float, sponsored: float) -> bool:
    """Are all trials small, and most of the people in trials paid for by the maker?

    `largest`: the people in the largest trial. `sponsored`: a share of all people.
    """
    return largest < SMALL_TRIAL and sponsored > MOST


def small_studies_stand_out(
    studies: list[tuple[float, float, float]], side: int
) -> bool:
    """Do small studies report bigger effects than large ones?

    Then small ones without an effect may be missing. A study is its standardized result
    and the number of people in each of its two groups.

    Egger's regression with an error that depends only on the number of people
    (Pustejovsky and Rodgers 2019). Needs ten studies of clearly different sizes.
    """
    if len(studies) < ENOUGH_STUDIES:
        return False
    values = [value for value, _, _ in studies]
    errors = [sqrt(1 / n1 + 1 / n2) for _, n1, n2 in studies]
    if max(errors) < DIFFERENT_SIZES * min(errors):
        return False

    # A weighted line through all studies: does the result rise with the error?
    weights = [1 / error**2 for error in errors]
    mean_error = _weighted_mean(errors, weights)
    mean_value = _weighted_mean(values, weights)
    points = [
        (w, error - mean_error, value - mean_value)
        for w, error, value in zip(weights, errors, values, strict=True)
    ]
    width = sum(w * x**2 for w, x, _ in points)
    slope = sum(w * x * y for w, x, y in points) / width

    # Is that more than chance? One-sided test at the 5% level.
    df = len(studies) - 2
    rest = sum(w * (y - slope * x) ** 2 for w, x, y in points) / df
    return slope * side > t_quantile(0.95, df) * sqrt(rest / width)


# Second-hand numbers are not a sixth question: they count as risk of bias.


def table_is_good_enough(checked: int, wrong: int) -> bool:
    """May we take second-hand numbers from this table at all?"""
    return checked >= ROWS_TO_CHECK and wrong <= MOST_WRONG * checked


def second_hand(points_off: int, points_off_without: int) -> int:
    """More points to take off if second-hand numbers would lift a grade above C.

    They count as risk of bias. `points_off_without`: without the second-hand numbers.
    """
    return max(0, min(points_off_without, SECOND_HAND_LIMIT) - points_off)


def second_hand_holds(results: list[tuple[str, str]]) -> bool:
    """Do second-hand numbers count? Only if every check gives the same answer.

    The answer is a letter and a direction. The checks: with these numbers, leaving out
    each of these trials in turn, with every such difference cut in half, and with the
    common spread instead of p values that only the table prints.
    """
    return len(set(results)) == 1


# 5. Grade -----------------------------------------------------------------------------

type Letter = Literal["A", "B", "C", "D"]
type Direction = Literal[
    "benefit", "possible_benefit", "no_clear_benefit", "harm", "mixed"
]
type LinkDirection = Literal["linked", "opposite", "not_linked", "unclear"]

LETTERS: dict[int, Letter] = {4: "A", 3: "B", 2: "C", 1: "D"}


def large_association(low: float, high: float) -> int:
    """Points a link can gain, if the whole interval of its risk ratio is far from 1."""
    if low > VERY_STRONG or high < 1 / VERY_STRONG:
        return 2
    return 1 if low > STRONG or high < 1 / STRONG else 0


def grade(points_off: int, added: int = 0, start: int = TRIALS) -> Letter:
    """How sure we can be of the answer.

    `start`: TRIALS or OBSERVATIONAL. `added`: the points a link gains. Leave them out
    if any check took a point off (section 8b).
    """
    points = start - points_off + added
    return LETTERS[min(4, max(1, points))]


def direction(
    tries: list[Pooled], contradicting: float = 0, limits: Limits = AVERAGES
) -> Direction:
    """What the trials found.

    `tries`: the result, then the same with every other assumption.
    """
    if inconsistency(contradicting):
        return "mixed"
    if holds(tries):
        return "benefit" if tries[0].side > 0 else "harm"
    if all(pooled.value >= limits.relevant for pooled in tries):
        return "possible_benefit"
    return "no_clear_benefit"


def holds(tries: list[Pooled]) -> bool:
    """Every try lies wholly on the same side of "no effect"."""
    above = all(pooled.ci_low > 0 for pooled in tries)
    below = all(pooled.ci_high < 0 for pooled in tries)
    return above or below


def link_direction(pooled: Pooled, contradicting: float = 0) -> LinkDirection:
    """What the studies found on a factor.

    An interval wholly within RELEVANT is "not_linked", even if it excludes zero.
    `contradicting`: the share in studies that say something else, in words only.
    """
    if inconsistency(contradicting):
        return "unclear"
    if pooled.negligible:
        return "not_linked"
    if not pooled.sure:
        return "unclear"
    return "linked" if pooled.side > 0 else "opposite"


# 6. Two treatments against each other -------------------------------------------------
# Section 8c. Steps 1 to 5 hold here too. Three rules differ, because the question has
# two sides: what speaks for one of the two speaks against the other. 1 stands for the
# first treatment, -1 for the second. Which one is named first changes nothing.

type Better = Literal[
    "first", "second", "about_the_same", "no_clear_difference", "mixed"
]


def lean(pooled: Pooled, limits: Limits = AVERAGES) -> int:
    """Which of the two all trials together favour: 1, -1, or 0 for neither.

    Neither: the difference hardly matters and may be chance. Then no trial can be on
    the other side. Work out the contradicting share twice, as if the first and as if
    the second treatment had come out ahead, and give inconsistency() the smaller one.
    """
    if pooled.sure or abs(pooled.value) >= limits.relevant:
        return pooled.side
    return 0


def too_wide_for_two(pooled: Pooled | None, limits: Limits = AVERAGES) -> int:
    """Points for the interval alone, if two treatments are compared.

    Takes the place of too_wide(). Two points as soon as the interval reaches past what
    hardly matters on both sides, because then either of the two may be the better one.
    No point if all of it hardly matters: that is an answer, too.
    """
    if pooled is None or pooled.sure or pooled.within(limits.relevant):
        return 0
    return 2 if pooled.beyond(limits.relevant) else 1


def did_better(
    tries: list[Pooled], contradicting: float = 0, limits: Limits = AVERAGES
) -> Better:
    """Which of two treatments did better.

    Takes the place of direction(). "no_clear_difference" does not mean that the two are
    equally good.
    """
    if inconsistency(contradicting):
        return "mixed"
    if all(pooled.within(limits.relevant) for pooled in tries):
        return "about_the_same"
    if holds(tries):
        return "first" if tries[0].side > 0 else "second"
    return "no_clear_difference"
