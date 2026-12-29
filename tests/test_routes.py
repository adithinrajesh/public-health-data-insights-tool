import pytest


@pytest.mark.parametrize("path", ["/", "/filter", "/summary", "/visualisation", "/crud"])
def test_pages_render(client, path):
    assert client.get(path).status_code == 200


def test_filter_returns_html_table(client):
    response = client.post("/filter", json={"min_age": "30", "max_age": "50"})

    assert b"<table" in response.data
    assert b"bob jones" in response.data
    assert b"alice smith" not in response.data


@pytest.mark.parametrize(
    "payload, message",
    [
        ({"min_age": "-1"}, b"Age has to be positive"),
        ({"max_age": "200"}, b"Age has to be less than 150"),
        ({"bill_min": "-5"}, b"Billing amount cannot be negative"),
        ({"min_age": "120"}, b"No matching patients found"),
    ],
)
def test_filter_validation_messages(client, payload, message):
    assert message in client.post("/filter", json=payload).data


def test_summary_groups_and_aggregates(client):
    response = client.post(
        "/summary", json={"group_by": "Hospital", "column": "BillingAmount", "agg_func": "mean"}
    )

    assert b"<table" in response.data
    assert b"General Hospital" in response.data
    assert b"2100" in response.data  # City Hospital: mean of 3400 and 800


def test_summary_requires_a_selection(client):
    assert b"Please select an option" in client.post("/summary", json={}).data


def test_curated_visualisation_returns_png(client):
    response = client.post("/visualisation/curated", json={"plot_name": "age_histogram"})

    assert response.status_code == 200
    assert response.mimetype == "image/png"


def test_unknown_visualisation_is_rejected(client):
    assert client.post("/visualisation/curated", json={"plot_name": "nope"}).status_code == 400


def test_crud_create_read_update_delete(client):
    created = client.post("/crud/create", json={"Name": "Eve Black", "Age": 52, "Gender": "Female"})
    assert created.status_code == 201
    patient_id = created.get_json()["id"]

    assert client.get(f"/crud/get/{patient_id}").get_json()["Name"] == "Eve Black"
    assert client.get("/crud/read").get_json()["total"] == 5

    assert client.put(f"/crud/update/{patient_id}", json={"Age": 53}).status_code == 200
    assert client.get(f"/crud/get/{patient_id}").get_json()["Age"] == 53

    assert client.delete(f"/crud/delete/{patient_id}").status_code == 200
    assert client.get(f"/crud/get/{patient_id}").status_code == 404


def test_crud_missing_patient_returns_404(client):
    assert client.put("/crud/update/999", json={"Age": 1}).status_code == 404
    assert client.delete("/crud/delete/999").status_code == 404


def test_export_filtered_csv(client):
    response = client.post("/export/filtered", json={"gender": "Male"})

    assert response.mimetype == "text/csv"
    lines = response.data.decode().strip().splitlines()
    assert len(lines) == 3  # header + two male patients


def test_export_summary_csv(client):
    response = client.post("/export/summary", json={"group_by": "MedicalCondition"})

    assert response.mimetype == "text/csv"
    assert "Diabetes,2" in response.data.decode()
