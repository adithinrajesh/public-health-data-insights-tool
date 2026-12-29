import pandas as pd
import pytest

from src.analysis import (
    build_summary,
    filter_patients,
    get_summary,
    get_unique_values,
    group_summary,
)


def test_filter_without_arguments_returns_all_patients(test_db):
    assert len(filter_patients()) == 4


def test_filter_by_age_range(test_db):
    df = filter_patients(min_age=30, max_age=50)

    assert sorted(df["Age"]) == [33, 45]


def test_filter_by_gender_and_hospital(test_db):
    df = filter_patients(gender="Female", hospital="General Hospital")

    assert sorted(df["Name"]) == ["alice smith", "carol white"]


def test_condition_and_doctor_use_partial_matches(test_db):
    assert len(filter_patients(condition="diab")) == 2
    assert len(filter_patients(doctor="Adams")) == 2


def test_filter_by_admission_date_range(test_db):
    df = filter_patients(ad_start="2023-01-01", ad_end="2023-03-31")

    assert sorted(df["Name"]) == ["alice smith", "bob jones"]


def test_filter_by_billing_range(test_db):
    df = filter_patients(bill_min=1000, bill_max=4000)

    assert sorted(df["BillingAmount"]) == [1200.0, 3400.0]


def test_filter_with_no_matches_is_empty(test_db):
    assert filter_patients(min_age=120).empty


def test_get_unique_values_only_allows_known_columns(test_db):
    assert get_unique_values("Hospital") == ["City Hospital", "General Hospital"]
    assert get_unique_values("Name; DROP TABLE patients") == []


SAMPLE = pd.DataFrame(
    {"Hospital": ["A", "A", "B"], "BillingAmount": [100.0, 300.0, 50.0]}
)


@pytest.mark.parametrize(
    "agg_type, expected", [("mean", 150.0), ("min", 50.0), ("max", 300.0), ("count", 3)]
)
def test_get_summary(agg_type, expected):
    assert get_summary(SAMPLE, "BillingAmount", agg_type) == expected


def test_get_summary_unknown_column_and_function():
    assert get_summary(SAMPLE, "Missing") is None
    with pytest.raises(ValueError):
        get_summary(SAMPLE, "BillingAmount", "median")


def test_group_summary():
    result = group_summary(SAMPLE, "Hospital", "BillingAmount", "mean")

    assert result.to_dict("list") == {"Hospital": ["A", "B"], "BillingAmount": [200.0, 50.0]}


def test_build_summary_group_only_counts_rows():
    result = build_summary(SAMPLE, group_by="Hospital")

    assert result.to_dict("list") == {"Hospital": ["A", "B"], "Count": [2, 1]}


def test_build_summary_group_with_aggregation():
    result = build_summary(SAMPLE, "Hospital", "BillingAmount", "max")

    assert result.to_dict("list") == {"Hospital": ["A", "B"], "BillingAmount": [300.0, 50.0]}


def test_build_summary_aggregation_without_grouping():
    result = build_summary(SAMPLE, agg_column="BillingAmount", agg_func="mean")

    assert result.to_dict("list") == {"BillingAmount": [150.0]}


def test_build_summary_with_nothing_selected_counts_records():
    assert build_summary(SAMPLE).to_dict("list") == {"Total Records": [3]}


def test_build_summary_rejects_unknown_columns():
    with pytest.raises(ValueError):
        build_summary(SAMPLE, group_by="Missing")
