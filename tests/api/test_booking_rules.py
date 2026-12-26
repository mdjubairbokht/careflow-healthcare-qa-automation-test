"""Regression tests for the date and double booking bugs.

Dates are worked out from today, so these tests never expire.
"""
from datetime import date, timedelta

import pytest

pytestmark = pytest.mark.api


def days_from_today(days):
    return (date.today() + timedelta(days=days)).isoformat()


@pytest.fixture
def patient_id(client):
    r = client.post('/api/patients', json={'name': 'Taylor Synthetic', 'birth_date': '1992-06-02'})
    return r.json()['id']


def book(client, patient_id, day, department='Cardiology'):
    return client.post('/api/appointments', json={'patient_id': patient_id, 'date': day, 'department': department})


# Bug 1: an impossible birth date crashed the server

def test_impossible_birth_date_is_rejected(client):
    r = client.post('/api/patients', json={'name': 'Taylor Synthetic', 'birth_date': '2023-02-30'})
    assert r.status_code == 422
    assert client.get('/api/patients').json() == []


# Bug 2: an impossible appointment date was accepted

def test_impossible_appointment_date_is_rejected(client, patient_id):
    r = book(client, patient_id, '2027-02-30')
    assert r.status_code == 422
    assert r.json()['detail'] == 'Invalid date'
    assert client.get('/api/appointments').json() == []


# Bug 3: appointments could be booked in the past

def test_past_appointment_is_rejected(client, patient_id):
    r = book(client, patient_id, days_from_today(-1))
    assert r.status_code == 422
    assert client.get('/api/appointments').json() == []


def test_appointment_today_is_allowed(client, patient_id):
    assert book(client, patient_id, days_from_today(0)).status_code == 201


def test_appointment_cannot_be_moved_into_the_past(client, patient_id):
    original = days_from_today(10)
    aid = book(client, patient_id, original).json()['id']
    r = client.patch(f'/api/appointments/{aid}/reschedule', params={'new_date': days_from_today(-1)})
    assert r.status_code == 422
    assert client.get('/api/appointments').json()[0]['date'] == original


# Bug 4: the same appointment could be booked twice

@pytest.mark.parametrize('department', ['Cardiology', ' cardiology '])
def test_duplicate_appointment_is_rejected(client, patient_id, department):
    day = days_from_today(10)
    assert book(client, patient_id, day).status_code == 201
    assert book(client, patient_id, day, department).status_code == 409
    assert len(client.get('/api/appointments').json()) == 1


def test_appointment_cannot_be_moved_onto_a_duplicate(client, patient_id):
    book(client, patient_id, days_from_today(10))
    aid = book(client, patient_id, days_from_today(11)).json()['id']
    r = client.patch(f'/api/appointments/{aid}/reschedule', params={'new_date': days_from_today(10)})
    assert r.status_code == 409


def test_similar_appointments_are_not_duplicates(client, patient_id):
    day = days_from_today(10)
    other = client.post('/api/patients', json={'name': 'Jordan Example', 'birth_date': '1990-04-20'}).json()['id']
    assert book(client, patient_id, day).status_code == 201
    assert book(client, patient_id, day, 'Radiology').status_code == 201
    assert book(client, patient_id, days_from_today(11)).status_code == 201
    assert book(client, other, day).status_code == 201


def test_cancelled_appointment_can_be_booked_again(client, patient_id):
    day = days_from_today(10)
    aid = book(client, patient_id, day).json()['id']
    client.patch(f'/api/appointments/{aid}/cancel')
    assert book(client, patient_id, day).status_code == 201


def test_rescheduling_to_the_same_day_is_allowed(client, patient_id):
    day = days_from_today(10)
    aid = book(client, patient_id, day).json()['id']
    r = client.patch(f'/api/appointments/{aid}/reschedule', params={'new_date': day})
    assert r.status_code == 200
