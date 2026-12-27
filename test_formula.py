"""Tests for the LookFacts formula, in the order of its steps.

Run them with `uv run pytest`. The example at the top of lookfacts_formula.py runs, too.
"""

from math import exp, log, sqrt

import pytest

import lookfacts_formula as formula
from lookfacts_formula import OBSERVATIONAL, YES_NO, Pooled, Result, pool

# 1. Read ------------------------------------------------------------------------------


def test_an_error_becomes_a_spread():
    assert formula.spread_from_error(2, n=25) == 10


def test_an_interval_becomes_a_spread():
    error = formula.error_from_interval(-1.96, 1.96)
    assert formula.spread_from_error(error, n=100) == pytest.approx(10)


def test_an_interval_wider_than_95_percent_is_read_as_such():
    """A trial that tests three doses may print 98.33% intervals."""
    ordinary = formula.error_from_interval(4, 16)
    wider = formula.error_from_interval(4, 16, percent=98.33)
    assert ordinary == pytest.approx(6 / 1.96)
    assert wider == pytest.approx(6 / 2.394, abs=0.001)


def test_p_of_5_percent_means_1_96_errors_from_zero():
    error = formula.error_from_p(10, p=0.05)
    assert 10 / error == pytest.approx(1.96, abs=0.001)


@pytest.mark.parametrize("difference", [0.2, -0.2])
def test_not_significant_in_the_paper_means_that_no_effect_is_possible(difference):
    """Pores, 25 women against 25: our error looks sure, the paper says it is not."""
    ours = Result(difference, 0.059)
    low, high = ours.interval
    assert low > 0 or high < 0

    by_own_test = Result(difference, formula.error_by_own_test(*ours))
    low, high = by_own_test.interval
    assert low < 0 < high
    assert by_own_test.error == pytest.approx(0.2 / 1.951, abs=0.0001)  # p = 0.051


def test_the_own_test_changes_nothing_if_we_are_unsure_already():
    assert formula.error_by_own_test(0.2, 0.15) == 0.15


def test_a_benefit_that_the_own_test_does_not_confirm_may_help():
    ours = pool([Result(0.94, 0.28)])
    by_own_test = pool([Result(0.94, formula.error_by_own_test(0.94, 0.28))])
    assert formula.direction([ours]) == "benefit"
    assert formula.direction([ours, by_own_test]) == "possible_benefit"


@pytest.mark.parametrize(
    ("correlation", "spread"),
    [(0, 28.28), (0.5, 20), (1, 0)],
)
def test_gains_differ_less_if_start_and_end_go_together(correlation, spread):
    found = formula.spread_of_gain(20, 20, correlation)
    assert found == pytest.approx(spread, abs=0.01)


def test_we_assume_half_if_the_paper_does_not_say_how_much_they_go_together():
    assert formula.spread_of_gain(20, 20) == pytest.approx(20)


def test_the_spread_can_be_found_again_from_the_difference():
    error = formula.error_of_difference(10, 50, 10, 50)
    assert error == pytest.approx(2)
    assert formula.joint_spread(10, 50, 10, 50) == pytest.approx(10)
    assert formula.spread_from_difference(error, 50, 50) == pytest.approx(10)


# 2. Compare ---------------------------------------------------------------------------


def test_people_who_happen_to_be_alike_do_not_make_a_trial_look_better():
    alike = formula.standardized(10, 1, spread=20)
    mixed = formula.standardized(10, 4, spread=20)
    assert alike.value == mixed.value == 0.5


def test_a_scale_without_a_common_spread_uses_that_of_the_trial():
    """The value is Hedges' g, as from effectsize_smd() in statsmodels."""
    result = formula.standardized_by_own_spread(10, 3, spread=2, n1=50, n2=50)
    assert result.value == pytest.approx(4.961637)
    assert result.error == pytest.approx(1.488491)


def test_an_odds_ratio_of_2_is_0_38_standard_deviations():
    log_odds = formula.log_odds_ratio(50, 50, 100, 200)
    assert exp(log_odds.value) == pytest.approx(2)
    assert log_odds.error == pytest.approx(sqrt(1 / 50 + 1 / 50 + 1 / 100 + 1 / 200))

    in_spreads = formula.odds_in_spreads(log_odds)
    assert in_spreads.value == pytest.approx(0.38, abs=0.005)
    assert in_spreads.error == pytest.approx(0.129, abs=0.0005)


def test_with_an_empty_cell_every_cell_gets_half_a_person():
    log_odds = formula.log_odds_ratio(0, 10, 5, 5)
    assert log_odds.value == pytest.approx(log((0.5 / 10.5) / (5.5 / 5.5)))


def test_shares_of_people_become_a_risk_ratio():
    """60 of 100 against 30 of 100: twice as many, and 30 more out of 100."""
    result = formula.log_risk_ratio(60, 100, 30, 100)
    assert exp(result.value) == pytest.approx(2)
    assert result.error == pytest.approx(sqrt(1 / 60 - 1 / 100 + 1 / 30 - 1 / 100))
    assert formula.more_in_100(result.value, share=0.3) == pytest.approx(30)


def test_shares_of_people_become_a_difference():
    result = formula.difference_in_shares(60, 100, 30, 100)
    assert result.value == pytest.approx(0.3)
    assert result.error == pytest.approx(sqrt(0.6 * 0.4 / 100 + 0.3 * 0.7 / 100))


def test_never_more_than_everybody():
    assert formula.more_in_100(log(5), share=0.4) == pytest.approx(60)


def test_nobody_improved_in_either_group_says_nothing_about_which_one_is_better():
    assert formula.log_risk_ratio(0, 20, 0, 20) is None


def test_nobody_improved_in_one_group():
    result = formula.log_risk_ratio(17, 23, 0, 23)
    assert exp(result.value) == pytest.approx(17.5 / 0.5)


def test_everybody_improved_in_one_group():
    """Nothing to correct: 20 of 20 is twice as many as 10 of 20."""
    result = formula.log_risk_ratio(20, 20, 10, 20)
    assert exp(result.value) == pytest.approx(2)


def test_everybody_improved_in_both_groups():
    result = formula.log_risk_ratio(20, 20, 20, 20)
    assert result.value == 0
    assert result.error > 0


def test_swapping_the_groups_only_turns_the_sign():
    there = formula.log_risk_ratio(43, 50, 27, 48)
    back = formula.log_risk_ratio(27, 48, 43, 50)
    assert there.value == pytest.approx(-back.value)
    assert there.error == pytest.approx(back.error)


def test_the_limits_for_ratios_are_the_same_the_other_way_round():
    assert YES_NO.important == pytest.approx(-log(0.8))
    assert YES_NO.relevant == pytest.approx(-log(0.9))


@pytest.mark.parametrize(
    ("odds_ratio", "share", "expected"),
    [
        (1.65, 0.15, 1.50),  # example in the GRADE paper on hidden differences, 2021
        (0.73, 0.30, 0.79),  # Cochrane Handbook 15.4.4: 62 fewer per 1000 than 300
        (2.00, 0.30, 1.54),
        (2.00, 0.02, 1.96),  # a rare problem: hardly any change
    ],
)
def test_an_odds_ratio_becomes_a_risk_ratio(odds_ratio, share, expected):
    assert formula.risk_ratio(odds_ratio, share) == pytest.approx(expected, abs=0.005)


def test_averages_become_logarithms():
    """If the logarithms follow a normal curve, both numbers come back exactly.

    The error is that of 60,000 simulated trials.
    """
    middle, spread, n = 3.4, 0.5, 400
    printed_mean = exp(middle + spread**2 / 2)
    printed_spread = printed_mean * sqrt(exp(spread**2) - 1)

    result, found = formula.log_average(printed_mean, printed_spread, n)
    assert result.value == pytest.approx(middle)
    assert found == pytest.approx(spread)
    assert result.error == pytest.approx(0.0258, rel=0.01)
    assert result.error > spread / sqrt(n)  # everybody's own value would tell more


@pytest.mark.parametrize(("spread", "n"), [(10, 175), (20, 12400)])
def test_the_error_of_a_logarithm_can_be_worked_out_by_hand(spread, n):
    """The variance times n is 2.25 + 2.5 - 3 and 12.96 + 151.36 - 40.32."""
    result, _ = formula.log_average(10, spread, n)
    assert result.error == pytest.approx(0.1)


def test_a_median_with_quartiles_becomes_an_average():
    """The error is a quarter larger than that of an average: sqrt(pi / 2) = 1.25."""
    result, spread = formula.median_as_average(q1=7.3, median=10, q3=12.7, n=100)
    assert result.value == 10
    assert spread == pytest.approx(4)
    assert result.error == pytest.approx(1.2533 * 4 / sqrt(100), abs=0.0001)


def test_a_small_group_is_not_made_up_for_by_a_large_one():
    assert formula.worth_of_groups(50, 5000) == pytest.approx(2 * 99, abs=0.1)


def test_a_result_is_worth_the_people_behind_it():
    error = formula.error_of_difference(1, 100, 1, 100)
    assert formula.worth(error) == pytest.approx(200)


# 3. Pool ------------------------------------------------------------------------------


def test_an_exact_result_counts_more():
    """Half the error, four times the weight."""
    average = formula.average([Result(10, 2), Result(5, 1)])
    assert average.value == pytest.approx((10 + 4 * 5) / 5)
    assert average.error == pytest.approx(sqrt(4 / 5))


def test_the_interval_is_never_narrower_than_the_ordinary_one():
    pooled = pool([Result(10, 2)] * 3)
    assert pooled.value == pytest.approx(10)
    assert pooled.ci_low == pytest.approx(10 - 1.96 * 2 / sqrt(3))
    assert pooled.i2 == 0


def test_two_trials_get_the_ordinary_interval():
    pooled = pool([Result(10, 1), Result(4, 1)])
    assert pooled.ci_high - pooled.value == pytest.approx(1.96 * 3)


def test_three_trials_get_the_hartung_knapp_interval():
    pooled = pool([Result(10, 1), Result(4, 1), Result(7, 1)])
    assert pooled.ci_high - pooled.value == pytest.approx(4.303 * sqrt(3), abs=0.01)


def test_the_bcg_trials_give_the_same_as_other_software():
    """Tuberculosis with and without the vaccine: 13 trials, a textbook example.

    Data: Colditz et al. 1994, dat.colditz1994 in the R package metadat. Expected:
    statsmodels 0.15, combine_effects(..., method_re="dl", use_t=True), the line "random
    effect wls". That is the Hartung-Knapp interval.
    """
    ill_and_well = [
        ((4, 119), (11, 128)),
        ((6, 300), (29, 274)),
        ((3, 228), (11, 209)),
        ((62, 13536), (248, 12619)),
        ((33, 5036), (47, 5761)),
        ((180, 1361), (372, 1079)),
        ((8, 2537), (10, 619)),
        ((505, 87886), (499, 87892)),
        ((29, 7470), (45, 7232)),
        ((17, 1699), (65, 1600)),
        ((186, 50448), (141, 27197)),
        ((5, 2493), (3, 2338)),
        ((27, 16886), (29, 17825)),
    ]
    trials = [
        formula.log_risk_ratio(ill1, ill1 + well1, ill2, ill2 + well2)
        for (ill1, well1), (ill2, well2) in ill_and_well
    ]
    pooled = pool(trials)
    assert pooled.value == pytest.approx(-0.714117, abs=1e-6)
    assert pooled.ci_low == pytest.approx(-1.107821, abs=1e-6)
    assert pooled.ci_high == pytest.approx(-0.320413, abs=1e-6)
    assert pooled.i2 == pytest.approx(92.1173, abs=1e-4)


def test_an_interval_that_touches_no_effect_is_not_sure():
    for pooled in (between(0, 1), between(-1, 0)):
        assert not pooled.sure
        assert not formula.holds([pooled])


@pytest.mark.parametrize(
    ("df", "t"),
    [(1, 12.706), (2, 4.303), (3, 3.182), (10, 2.228), (30, 2.042)],
)
def test_t_matches_the_printed_tables(df, t):
    assert formula.t_quantile(0.975, df) == pytest.approx(t, abs=0.0006)


# 4. Check -----------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("doubtful", "high", "high_unblinded", "points"),
    [
        (0.5, 0, 0, 0),
        (0.51, 0, 0, 1),
        (0.9, 0.6, 0.5, 1),
        (0.9, 0.6, 0.6, 2),
    ],
)
def test_risk_of_bias(doubtful, high, high_unblinded, points):
    assert formula.risk_of_bias(doubtful, high, high_unblinded) == points


def test_doubtful_trials_cost_nothing_if_the_sounder_ones_are_enough():
    assert formula.risk_of_bias(0.9, 0.6, 0.6, sounder_are_enough=True) == 0


CLEAR = formula.Pooled(0.5, 0.3, 0.7, 0)


@pytest.mark.parametrize(
    ("changed", "expected"),
    [
        ({}, True),
        ({"doubtful": None}, True),  # they say the same in words only
        ({"sounder": []}, False),
        ({"sounder": [formula.Pooled(0.5, -0.1, 1.1, 0)]}, False),  # not sure alone
        ({"sounder": [CLEAR, formula.Pooled(0.3, -0.1, 0.7, 0)]}, False),  # one try
        ({"sounder": [formula.Pooled(-0.5, -0.7, -0.3, 0)]}, False),  # the other side
        ({"together": [formula.Pooled(0.5, -0.1, 1.1, 0)]}, False),
        ({"doubtful": formula.Pooled(1.5, 1.3, 1.7, 0)}, False),  # far bigger effect
        ({"points_off": {"imprecision": 1}}, False),  # too few people of their own
        ({"points_off": {"indirectness": 1}}, False),  # hidden by the doubtful ones
        (
            {
                "points_off": {"reporting_bias": 1},
                "points_off_together": {"risk_of_bias": 1, "reporting_bias": 1},
            },
            True,  # both lose this point
        ),
        (
            {"points_off_together": {"risk_of_bias": 1, "inconsistency": 1}},
            False,
        ),
    ],
)
def test_sounder_suffice(changed, expected):
    given = {
        "sounder": [CLEAR],
        "together": [formula.Pooled(0.6, 0.4, 0.8, 0)],
        "doubtful": formula.Pooled(0.7, 0.4, 1.0, 0),
        "points_off": {},
        "points_off_together": {"risk_of_bias": 1},
    }
    assert formula.sounder_suffice(**(given | changed)) is expected


def test_two_groups_differ_beyond_the_same_limit_as_single_trials():
    # Errors of 0.1 each: I² is 50% when the difference is twice the error of one.
    one = formula.Pooled(0, -0.196, 0.196, 0)
    assert not formula.differ(one, formula.Pooled(0.199, 0.003, 0.395, 0))
    assert formula.differ(one, formula.Pooled(0.201, 0.005, 0.397, 0))


@pytest.mark.parametrize(("contradicting", "points"), [(0.24, 0), (0.25, 1)])
def test_inconsistency(contradicting, points):
    assert formula.inconsistency(contradicting) == points


@pytest.mark.parametrize(
    ("side", "sure", "i2", "expected"),
    [
        (1, True, 90, False),  # same side: a different size is no contradiction
        (-1, True, 51, True),
        (-1, True, 50, False),  # may be chance
        (0, True, None, True),  # "no difference" in words against a sure result
        (0, False, None, False),
        (-1, False, None, True),
    ],
)
def test_contradicts(side, sure, i2, expected):
    assert formula.contradicts(side, 1, sure, i2) == expected
    assert formula.contradicts(-side, -1, sure, i2) == expected


@pytest.mark.parametrize(("problems", "points"), [(0, 0), (1, 1), (2, 2), (4, 2)])
def test_indirectness(problems, points):
    assert formula.indirectness(problems) == points


@pytest.mark.parametrize(
    ("people", "low", "high", "points"),
    [
        (800, 0.1, 0.9, 0),
        (799, 0.1, 0.9, 1),
        (240, 0.1, 0.9, 1),
        (239, 0.1, 0.9, 2),
        (800, -0.1, 0.9, 1),  # includes "no effect"
        (800, -0.49, 0.9, 1),  # an important benefit, but no important harm
        (800, -0.5, 0.5, 2),  # includes an important benefit and an important harm
    ],
)
def test_imprecision(people, low, high, points):
    assert formula.imprecision(people, between(low, high)) == points


@pytest.mark.parametrize(
    ("events", "low", "high", "points"),
    [
        (300, 1.1, 2, 0),
        (299, 1.1, 2, 1),
        (90, 1.1, 2, 1),
        (89, 1.1, 2, 2),
        (400, 0.9, 1.6, 1),
        (400, 0.79, 1.26, 2),
        (400, 0.81, 1.26, 1),
    ],
)
def test_imprecision_of_a_yes_no_outcome(events, low, high, points):
    pooled = between(log(low), log(high))
    assert formula.imprecision(events, pooled, YES_NO) == points


@pytest.mark.parametrize("two_treatments", [False, True])
def test_without_a_pooled_result_only_the_people_count(two_treatments):
    points = [
        formula.imprecision(people, None, two_treatments=two_treatments)
        for people in (800, 799, 239)
    ]
    assert points == [0, 1, 2]


def test_one_sign_is_enough_for_reporting_bias():
    assert formula.reporting_bias(False, False) == 0
    assert formula.reporting_bias(False, True) == 1


@pytest.mark.parametrize(
    ("largest", "sponsored", "expected"),
    [(199, 0.51, True), (200, 0.51, False), (199, 0.5, False)],
)
def test_small_trials_paid_for_by_the_maker(largest, sponsored, expected):
    assert formula.small_and_sponsored(largest, sponsored) == expected


TEN_SIZES = [20, 25, 30, 40, 50, 80, 120, 200, 300, 500]


@pytest.mark.parametrize(
    ("slope", "noticed"),
    [(0, False), (0.28, False), (0.30, True), (3, True)],
)
def test_small_studies_stand_out_if_it_is_more_than_chance(slope, noticed):
    """For ten studies t has to be above 1.86. WLS() in statsmodels: 1.79 and 1.97."""
    studies = lopsided(TEN_SIZES, slope)
    assert formula.small_studies_stand_out(studies, side=1) == noticed


def test_small_studies_stand_out_on_the_other_side_too():
    turned = [(-value, n1, n2) for value, n1, n2 in lopsided(TEN_SIZES, slope=3)]
    assert formula.small_studies_stand_out(turned, side=-1)
    assert not formula.small_studies_stand_out(turned, side=1)


def test_small_studies_are_judged_only_from_ten_studies_on():
    studies = lopsided(TEN_SIZES, slope=3)
    assert not formula.small_studies_stand_out(studies[:9], side=1)


@pytest.mark.parametrize(
    ("largest", "judged"),
    [(100, False), (220, False), (230, True)],
)
def test_small_studies_are_judged_only_if_the_sizes_differ(largest, judged):
    """One error has to be 1.5 times another: 2.25 times as many people."""
    studies = lopsided([100] * 5 + [largest] * 5, slope=3)
    assert formula.small_studies_stand_out(studies, side=1) == judged


@pytest.mark.parametrize(
    ("checked", "wrong", "good"),
    [(26, 6, True), (12, 4, True), (12, 5, False), (10, 3, True), (9, 0, False)],
)
def test_a_table_is_used_only_after_a_check(checked, wrong, good):
    assert formula.table_is_good_enough(checked, wrong) == good


@pytest.mark.parametrize(
    ("points_off", "points_off_without", "letter"),
    [
        (2, 3, "C"),  # D becomes C
        (1, 3, "C"),
        (0, 4, "C"),  # never more than C
        (0, 1, "B"),  # a B without these numbers stays B
        (0, 0, "A"),
        (3, 2, "D"),  # they may lower a grade
    ],
)
def test_second_hand_numbers_never_lift_a_grade_above_c(
    points_off, points_off_without, letter
):
    more = formula.second_hand(points_off, points_off_without)
    assert formula.grade(points_off + more) == letter


@pytest.mark.parametrize(
    ("answers", "count"),
    [
        ([("C", "benefit")] * 3, True),
        ([("C", "benefit"), ("D", "benefit")], False),
        ([("C", "benefit"), ("C", "possible_benefit")], False),
    ],
)
def test_second_hand_numbers_count_only_if_every_check_agrees(answers, count):
    assert formula.second_hand_holds(answers) == count


@pytest.mark.parametrize(
    ("low", "high", "points"),
    [
        (2.0, 2.9, 0),
        (2.1, 2.9, 1),
        (5.0, 11.6, 1),
        (5.5, 11.6, 2),
        (0.26, 0.5, 0),
        (0.26, 0.37, 1),
        (0.05, 0.2, 1),
        (0.05, 0.19, 2),
        (0.03, 0.75, 0),
    ],
)
def test_a_strong_link_needs_the_whole_interval(low, high, points):
    assert formula.large_association(low, high) == points


# 5. Grade -----------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("points_off", "letter"),
    [(0, "A"), (1, "B"), (2, "C"), (3, "D"), (4, "D"), (5, "D")],
)
def test_points_become_letters(points_off, letter):
    assert formula.grade(points_off) == letter


def test_observational_studies_start_lower_and_can_gain_points():
    assert formula.grade(0, start=OBSERVATIONAL) == "C"
    assert formula.grade(0, added=3, start=OBSERVATIONAL) == "A"


BENEFIT = Pooled(0.5, 0.1, 0.9, 0)
UNSURE = Pooled(0.3, -0.1, 0.7, 0)
JUST_ENOUGH = Pooled(0.2, -0.1, 0.5, 0)
WEAK = Pooled(0.1, -0.1, 0.3, 0)
HARM = Pooled(-0.5, -0.9, -0.1, 0)


@pytest.mark.parametrize(
    ("tries", "contradicting", "word"),
    [
        ([BENEFIT], 0, "benefit"),
        ([BENEFIT], 0.25, "mixed"),
        ([BENEFIT, UNSURE], 0, "possible_benefit"),  # it must hold every time
        ([UNSURE, JUST_ENOUGH], 0, "possible_benefit"),
        ([UNSURE, WEAK], 0, "no_clear_benefit"),
        ([HARM], 0, "harm"),
    ],
)
def test_direction(tries, contradicting, word):
    assert formula.direction(tries, contradicting) == word


@pytest.mark.parametrize(
    ("ratio", "word"),
    [
        (1.12, "possible_benefit"),
        (1.1, "no_clear_benefit"),
        (0.5, "no_clear_benefit"),
    ],
)
def test_words_for_an_uncertain_risk_ratio(ratio, word):
    assert formula.direction([around(ratio, 1)], limits=YES_NO) == word


@pytest.mark.parametrize(
    ("low", "high", "contradicting", "word"),
    [
        (0.1, 0.9, 0, "linked"),
        (-0.9, -0.1, 0, "opposite"),
        (-0.1, 0.1, 0, "not_linked"),
        (0.02, 0.18, 0, "not_linked"),  # more than chance, but too small to matter
        (-0.1, 0.9, 0, "unclear"),
        (0.1, 0.9, 0.3, "unclear"),
    ],
)
def test_link_direction(low, high, contradicting, word):
    assert formula.link_direction(between(low, high), contradicting) == word


# 6. Two treatments against each other -------------------------------------------------


FIRST = Pooled(0.5, 0.1, 0.9, 0)
CLOSE = Pooled(0.05, -0.1, 0.15, 0)
EITHER = Pooled(0.1, -0.3, 0.5, 0)
TOO_SMALL_TO_MATTER = Pooled(0.1, 0.02, 0.18, 0)


@pytest.mark.parametrize(
    ("tries", "contradicting", "word"),
    [
        ([FIRST], 0, "first"),
        ([FIRST], 0.25, "mixed"),
        ([FIRST, EITHER], 0, "no_clear_difference"),  # it must hold every time
        ([EITHER], 0, "no_clear_difference"),
        ([CLOSE], 0, "about_the_same"),
        ([CLOSE, EITHER], 0, "no_clear_difference"),
        ([TOO_SMALL_TO_MATTER], 0, "about_the_same"),  # although it is not chance
    ],
)
def test_which_of_two_did_better(tries, contradicting, word):
    assert formula.did_better(tries, contradicting) == word

    # Naming the other treatment first changes nothing else.
    turned = [turn(pooled) for pooled in tries]
    other_word = "second" if word == "first" else word
    assert formula.did_better(turned, contradicting) == other_word


@pytest.mark.parametrize(
    ("low", "high", "points"),
    [
        (0.1, 0.9, 0),
        (-0.19, 0.19, 0),  # all of it hardly matters: about the same
        (-0.1, 0.9, 1),  # no difference, or the first is better
        (-0.1, 0.2, 1),
        (-0.2, 0.2, 2),  # either may be the better one
    ],
)
def test_an_interval_that_allows_both_answers_costs_two_points(low, high, points):
    pooled = between(low, high)
    assert formula.too_wide_for_two(pooled) == points
    assert formula.too_wide_for_two(turn(pooled)) == points


def test_two_treatments_need_enough_people_as_well():
    unsure = between(-0.1, 0.9)
    either = between(-0.2, 0.2)
    assert formula.imprecision(1000, unsure, two_treatments=True) == 1
    assert formula.imprecision(1000, either, two_treatments=True) == 2
    assert formula.imprecision(300, FIRST, two_treatments=True) == 1


@pytest.mark.parametrize(
    ("value", "side"),
    [(-0.2, -1), (-0.19, 0), (0.19, 0), (0.2, 1)],
)
def test_a_small_difference_favours_neither(value, side):
    assert formula.lean(Pooled(value, -1, 1, 0)) == side


@pytest.mark.parametrize(
    ("ratio", "side"),
    [(0.89, -1), (0.91, 0), (1.1, 0), (1.12, 1)],
)
def test_a_ratio_close_to_1_favours_neither(ratio, side):
    assert formula.lean(around(ratio, 1), YES_NO) == side


def test_a_ratio_close_to_1_favours_one_if_it_is_more_than_chance():
    assert formula.lean(around(1.1, 0.05), YES_NO) == 1


@pytest.mark.parametrize(("reach", "points"), [(1.1, 0), (1.12, 2)])
def test_what_hardly_matters_for_a_ratio(reach, points):
    assert formula.too_wide_for_two(around(1, log(reach)), YES_NO) == points


# Helpers ------------------------------------------------------------------------------


def between(low, high):
    """A pooled result in the middle of this interval."""
    return Pooled((low + high) / 2, low, high, 0)


def around(ratio, half):
    """A pooled risk ratio, as a logarithm, with an interval this wide on each side."""
    return Pooled(log(ratio), log(ratio) - half, log(ratio) + half, 0)


def lopsided(sizes, slope):
    """Trials with a result that rises with their error, and a little chance."""
    chance = [-0.02, 0.02] * 5
    return [
        (0.1 + slope * sqrt(2 / n) + wiggle, n, n)
        for n, wiggle in zip(sizes, chance, strict=True)
    ]


def turn(pooled):
    """The same result with the other treatment named first."""
    return Pooled(-pooled.value, -pooled.ci_high, -pooled.ci_low, pooled.i2)
