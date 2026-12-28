"""Messages a user sees when a booking breaks a rule."""
import pytest
from helpers import BASE_URL, create_appointment, create_patient, future_date, open_app
from playwright.sync_api import expect


def book(page, patient_id, day):
    page.locator('#patient').select_option(str(patient_id))
    page.get_by_label('Appointment date').fill(day)
    page.get_by_label('Department').fill('Cardiology')
    page.get_by_role('button', name='Schedule appointment').click()


def saved_appointments(page, patient_id):
    return page.request.get(f'{BASE_URL}/api/patients/{patient_id}/appointments').json()


@pytest.mark.ui
def test_past_appointment_date_shows_error(page):
    patient_id = create_patient(page, 'Past Date Sample')
    open_app(page)

    book(page, patient_id, future_date(-2))

    expect(page.get_by_role('status')).to_have_text('Appointment date cannot be in the past')
    assert saved_appointments(page, patient_id) == []


@pytest.mark.ui
def test_double_booking_shows_error(page):
    patient_id = create_patient(page, 'Double Booking Sample')
    create_appointment(page, patient_id, 'Cardiology', days=30)
    open_app(page)

    book(page, patient_id, future_date(30))

    expect(page.get_by_role('status')).to_have_text('This appointment is already booked')
    assert len(saved_appointments(page, patient_id)) == 1
