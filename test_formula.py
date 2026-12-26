"""Run with: python -m pytest"""

import doctest
from math import exp, log, sqrt

import lookfacts_formula as formula
import pytest
from lookfacts_formula import Pooled, Result, pool

close = pytest.approx


def test_the_example_at_the_top_of_the_file():
    assert doctest.testmod(formula).failed == 0


# 1. Read


def test_error_and_interval_become_a_spread():
    assert formula.spread_from_error(2, 25) == 10
    assert formula.spread_from_error(formula.error_from_interval(-1.96, 1.96), 100) == close(10)


def test_an_interval_wider_than_95_percent_is_read_as_such():
    """A trial that tests three doses may print 98.33% intervals."""
    assert formula.error_from_interval(4, 16) == close(6 / 1.96)
    assert formula.error_from_interval(4, 16, percent=98.33) == close(6 / 2.394, abs=0.001)


def test_a_p_value_of_5_percent_lies_1_96_errors_from_zero():
    assert 10 / formula.error_from_p(10, 0.05) == close(1.96, abs=0.001)


def test_no_significant_difference_in_the_paper_means_that_the_interval_includes_no_effect():
    """Pores, 25 women against 25: 0.2 less with an error of 0.059 looks sure, but the paper marks it as not significant."""
    assert Result(0.2, 0.059).interval[0] > 0
    for difference in (0.2, -0.2):
        low, high = Result(difference, formula.error_by_own_test(difference, 0.059)).interval
        assert low < 0 < high
    assert formula.error_by_own_test(0.2, 0.15) == 0.15  # already unsure: nothing changes


def test_a_benefit_that_the_own_test_does_not_confirm_may_help():
    ours, by_own_test = (pool([Result(0.94, error)]) for error in (0.28, formula.error_by_own_test(0.94, 0.28)))
    assert formula.direction([ours]) == "benefit"
    assert formula.direction([ours, by_own_test]) == "possible_benefit"


@pytest.mark.parametrize(("correlation", "spread"), [(0, 28.28), (0.5, 20), (1, 0)])
def test_the_closer_start_and_end_go_together_the_less_gains_differ(correlation, spread):
    assert formula.spread_of_gain(20, 20, correlation) == close(spread, abs=0.01)


def test_the_spread_can_be_found_again_from_the_difference():
    error = formula.error_of_difference(10, 50, 10, 50)
    assert error == close(2) and formula.spread_from_difference(error, 50, 50) == close(formula.joint_spread(10, 50, 10, 50)) == close(10)


# 2. Compare


def test_people_who_happen_to_be_alike_do_not_make_a_trial_look_better():
    assert formula.standardized(10, 1, spread=20).value == formula.standardized(10, 4, spread=20).value == 0.5
    assert formula.standardized_by_own_spread(10, 1, 2, 50, 50).value > 4  # what the common spread prevents


def test_an_odds_ratio_of_2_is_0_38_standard_deviations():
    assert formula.odds_in_spreads(formula.log_odds_ratio(50, 50, 100, 200)).value == close(0.38, abs=0.005)
    assert formula.log_odds_ratio(0, 10, 5, 5).value == close(log(0.5 * 5.5 / 10.5 / 5.5))  # an empty cell


def test_averages_become_logs_as_in_the_published_formula():
    """Higgins 2008: if the logarithms follow a normal curve, their average and spread come back exactly."""
    middle, spread = 3.4, 0.8
    mean = exp(middle + spread**2 / 2)
    result, found = formula.log_average(mean, mean * sqrt(exp(spread**2) - 1), 100)
    assert result.value == close(middle) and found == close(spread)
    assert result.error > spread / sqrt(100)  # less exact than if everybody's own value were known


@pytest.mark.parametrize(("odds_ratio", "share", "expected"), [
    (1.65, 0.15, 1.50),  # the example in the GRADE paper on hidden differences, December 2021
    (0.73, 0.30, 0.79),  # Cochrane Handbook 15.4.4: 62 fewer per 1000 than 300
    (2.00, 0.30, 1.54),
    (2.00, 0.02, 1.96),  # a rare problem: hardly any change
])
def test_odds_ratio_becomes_a_risk_ratio(odds_ratio, share, expected):
    assert formula.risk_ratio(odds_ratio, share) == close(expected, abs=0.005)


def test_a_small_group_is_not_made_up_for_by_a_large_one():
    assert formula.worth_of_groups(50, 5000) == close(198, abs=0.1)
    assert formula.worth(formula.error_of_difference(1, 100, 1, 100)) == close(200)


# 3. Pool


@pytest.mark.parametrize(("df", "t"), [(1, 12.706), (2, 4.303), (3, 3.182), (10, 2.228), (30, 2.042)])
def test_t_matches_the_printed_tables(df, t):
    assert formula.t_quantile(0.975, df) == close(t, abs=0.0006)


def test_equal_trials_do_not_differ():
    p = pool([Result(10, 2)] * 3)
    assert p.value == close(10) and p.i2 == 0 and p.ci_low == close(10 - 1.96 * 2 / sqrt(3), abs=0.01)


def test_two_trials_get_the_ordinary_interval_and_three_the_wider_one():
    two, three = pool([Result(10, 1), Result(4, 1)]), pool([Result(10, 1), Result(4, 1), Result(7, 1)])
    assert two.ci_high - two.value == close(1.96 * 3)
    assert three.ci_high - three.value == close(4.303 * sqrt(3), abs=0.01)


def test_small_studies_with_stronger_results_are_noticed():
    sizes = [20, 25, 30, 40, 50, 80, 120, 200, 300, 500]
    wiggle = [0.02 if i % 2 else -0.02 for i in range(10)]
    lopsided = [(0.1 + 3 * sqrt(2 / n) + w, n, n) for n, w in zip(sizes, wiggle, strict=True)]
    assert formula.small_studies_stand_out(lopsided, 1)
    assert formula.small_studies_stand_out([(-value, a, b) for value, a, b in lopsided], -1)
    assert not formula.small_studies_stand_out([(0.4 + w, n, n) for n, w in zip(sizes, wiggle, strict=True)], 1)
    assert not formula.small_studies_stand_out(lopsided[:9], 1)  # only from ten studies on
    assert not formula.small_studies_stand_out([(value, 100, 100) for value, *_ in lopsided], 1)  # all of the same size


# 4. Check


def test_risk_of_bias():
    assert [formula.risk_of_bias(x) for x in (0.5, 0.51)] == [0, 1]
    assert formula.risk_of_bias(0.9, high=0.6, high_unblinded=0.6) == 2 and formula.risk_of_bias(0.9, high=0.6, high_unblinded=0.5) == 1


@pytest.mark.parametrize(("side", "sure", "i2", "expected"), [
    (1, True, 90, False),  # same side: a different size is no contradiction
    (-1, True, 51, True),
    (-1, True, 50, False),  # may be chance
    (0, True, None, True),  # "no difference" in words against a sure result
    (0, False, None, False),
    (-1, False, None, True),
])
def test_contradicts(side, sure, i2, expected):
    assert formula.contradicts(side, 1, sure, i2) == expected


@pytest.mark.parametrize(("people", "low", "high", "points"), [
    (800, 0.1, 0.9, 0), (799, 0.1, 0.9, 1), (240, 0.1, 0.9, 1), (239, 0.1, 0.9, 2),
    (800, -0.1, 0.9, 1),  # includes "no effect"
    (800, -0.5, 0.5, 2),  # includes an important benefit and an important harm
])
def test_imprecision(people, low, high, points):
    assert formula.imprecision(people, Pooled((low + high) / 2, low, high, 0)) == points


def test_the_other_checks():
    assert [formula.inconsistency(x) for x in (0.24, 0.25)] == [0, 1]
    assert [formula.indirectness(x) for x in (0, 1, 2, 4)] == [0, 1, 2, 2]
    assert [formula.reporting_bias(False, x) for x in (False, True)] == [0, 1]


def test_shares_of_people_become_a_risk_ratio():
    """60 of 100 against 30 of 100: twice as many, and 30 more out of 100."""
    value, error = formula.log_risk_ratio(60, 100, 30, 100)
    assert exp(value) == close(2) and error == close(sqrt(1 / 60 - 1 / 100 + 1 / 30 - 1 / 100))
    assert formula.more_in_100(value, 0.3) == close(30)
    assert formula.difference_in_shares(60, 100, 30, 100).value == close(0.3)


def test_never_more_than_everybody():
    assert formula.more_in_100(log(5), 0.4) == close(60)


def test_groups_where_nobody_or_everybody_improved():
    assert formula.log_risk_ratio(0, 20, 0, 20) is None  # says nothing about which one is better
    assert exp(formula.log_risk_ratio(17, 23, 0, 23).value) == close(17.5 / 0.5)
    everybody = formula.log_risk_ratio(20, 20, 20, 20)
    assert everybody.value == 0 and everybody.error > 0


def test_swapping_the_groups_only_turns_the_sign():
    there, back = formula.log_risk_ratio(43, 50, 27, 48), formula.log_risk_ratio(27, 48, 43, 50)
    assert there.value == close(-back.value) and there.error == close(back.error)
    assert formula.YES_NO.important == close(-log(0.8)) and formula.YES_NO.relevant == close(-log(0.9))


@pytest.mark.parametrize("events, low, high, points", [
    (300, 1.1, 2, 0), (299, 1.1, 2, 1), (89, 1.1, 2, 2), (400, 0.9, 1.6, 1), (400, 0.79, 1.26, 2), (400, 0.81, 1.26, 1)])
def test_imprecision_of_a_yes_no_outcome(events, low, high, points):
    middle = (log(low) + log(high)) / 2
    assert formula.imprecision(events, Pooled(middle, log(low), log(high), 0), formula.YES_NO) == points


@pytest.mark.parametrize("ratio, word", [(1.12, "possible_benefit"), (1.1, "no_clear_benefit"), (0.5, "no_clear_benefit")])
def test_words_for_an_uncertain_risk_ratio(ratio, word):
    assert formula.direction([Pooled(log(ratio), log(ratio) - 1, log(ratio) + 1, 0)], limits=formula.YES_NO) == word


@pytest.mark.parametrize(("low", "high", "points"), [(2.0, 2.9, 0), (2.1, 2.9, 1), (5.5, 11.6, 2), (0.26, 0.37, 1), (0.05, 0.19, 2), (0.03, 0.75, 0)])
def test_a_strong_link_needs_the_whole_interval(low, high, points):
    assert formula.large_association(low, high) == points


def test_a_table_is_used_only_after_a_check():
    assert formula.table_is_good_enough(checked=26, wrong=6)
    assert formula.table_is_good_enough(checked=12, wrong=4)
    assert not formula.table_is_good_enough(checked=12, wrong=5)
    assert not formula.table_is_good_enough(checked=9, wrong=0)


@pytest.mark.parametrize(("off", "off_without", "letter"), [
    (2, 3, "C"),  # D becomes C
    (1, 3, "C"), (0, 4, "C"),  # never more than C
    (0, 1, "B"),  # a B without these numbers stays B
    (0, 0, "A"),
    (3, 2, "D"),  # they may lower a grade
])
def test_numbers_from_a_table_never_lift_a_grade_above_c(off, off_without, letter):
    assert formula.grade(off + formula.second_hand(off, off_without)) == letter


def test_numbers_from_a_table_count_only_if_every_check_agrees():
    assert formula.second_hand_holds([("C", "benefit")] * 3)
    assert not formula.second_hand_holds([("C", "benefit"), ("D", "benefit")])
    assert not formula.second_hand_holds([("C", "benefit"), ("C", "possible_benefit")])


# 5. Grade


def test_points_become_letters():
    assert [formula.grade(off) for off in range(6)] == ["A", "B", "C", "D", "D", "D"]
    assert formula.grade(0, start=formula.OBSERVATIONAL) == "C"
    assert formula.grade(0, added=3, start=formula.OBSERVATIONAL) == "A"


BENEFIT, UNSURE, WEAK = Pooled(0.5, 0.1, 0.9, 0), Pooled(0.3, -0.1, 0.7, 0), Pooled(0.1, -0.1, 0.3, 0)


@pytest.mark.parametrize(("tries", "contradicting", "word"), [
    ([BENEFIT], 0, "benefit"),
    ([BENEFIT], 0.25, "mixed"),
    ([BENEFIT, UNSURE], 0, "possible_benefit"),  # it must hold with every assumption
    ([UNSURE, WEAK], 0, "no_clear_benefit"),
    ([Pooled(-0.5, -0.9, -0.1, 0)], 0, "harm"),
])
def test_direction(tries, contradicting, word):
    assert formula.direction(tries, contradicting) == word


@pytest.mark.parametrize(("low", "high", "contradicting", "word"), [
    (0.1, 0.9, 0, "linked"), (-0.9, -0.1, 0, "opposite"), (-0.1, 0.1, 0, "not_linked"), (-0.1, 0.9, 0, "unclear"), (0.1, 0.9, 0.3, "unclear"),
])
def test_link_direction(low, high, contradicting, word):
    assert formula.link_direction(Pooled((low + high) / 2, low, high, 0), contradicting) == word


# 6. Two treatments against each other


def turn(p):
    """The same result with the other treatment named first."""
    return Pooled(-p.value, -p.ci_high, -p.ci_low, p.i2)


FIRST, CLOSE, EITHER = Pooled(0.5, 0.1, 0.9, 0), Pooled(0.05, -0.1, 0.15, 0), Pooled(0.1, -0.3, 0.5, 0)


@pytest.mark.parametrize(("tries", "contradicting", "word"), [
    ([FIRST], 0, "first"),
    ([FIRST], 0.25, "mixed"),
    ([FIRST, EITHER], 0, "no_clear_difference"),  # it must hold with every assumption
    ([EITHER], 0, "no_clear_difference"),
    ([CLOSE], 0, "about_the_same"),
    ([CLOSE, EITHER], 0, "no_clear_difference"),
    ([Pooled(0.1, 0.02, 0.18, 0)], 0, "about_the_same"),  # not chance, but too small to matter
])
def test_which_of_two_did_better_does_not_depend_on_which_is_named_first(tries, contradicting, word):
    assert formula.did_better(tries, contradicting) == word
    assert formula.did_better([turn(p) for p in tries], contradicting) == {"first": "second"}.get(word, word)


@pytest.mark.parametrize(("low", "high", "points"), [
    (0.1, 0.9, 0),
    (-0.19, 0.19, 0),  # all of it hardly matters: about the same
    (-0.1, 0.9, 1),  # no difference, or the first is better
    (-0.2, 0.2, 2),  # either may be the better one
])
def test_an_interval_that_allows_both_answers_costs_two_points(low, high, points):
    p = Pooled((low + high) / 2, low, high, 0)
    assert formula.too_wide_for_two(p) == formula.too_wide_for_two(turn(p)) == points
    assert formula.imprecision(1000, p, two_treatments=True) == points and formula.imprecision(300, p, two_treatments=True) == max(1, points)


def test_a_ratio_of_1_1_is_too_close_to_choose_a_side():
    at = lambda ratio, width: Pooled(log(ratio), log(ratio) - width, log(ratio) + width, 0)  # noqa: E731
    assert [formula.lean(at(x, 1), formula.YES_NO) for x in (0.89, 0.91, 1.1, 1.12)] == [-1, 0, 0, 1]
    assert formula.lean(at(1.1, 0.05), formula.YES_NO) == 1  # unless it is not chance
    assert formula.too_wide_for_two(at(1, log(1.1)), formula.YES_NO) == 0 and formula.too_wide_for_two(at(1, log(1.12)), formula.YES_NO) == 2
