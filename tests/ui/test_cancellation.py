"""Cancelling an appointment in the browser."""
import pytest
from helpers import (
    BASE_URL,
    appointment_row,
    cancel_button,
    create_appointment,
    create_patient,
    open_app,
)
from playwright.sync_api import expect


@pytest.mark.ui
def test_cancel_appointment_in_browser(page):
    appointment_id = create_appointment(page, create_patient(page, 'Cancel Sample'))
    open_app(page)
    row = appointment_row(page, appointment_id)
    expect(row).to_contain_text('scheduled')

    cancel_button(page, appointment_id).click()

    expect(page.get_by_role('status')).to_have_text('Appointment cancelled successfully')
    expect(row).to_contain_text('cancelled')
    expect(cancel_button(page, appointment_id)).to_have_count(0)


@pytest.mark.ui
def test_cancelling_one_appointment_leaves_others_scheduled(page):
    patient_id = create_patient(page, 'Two Visits Sample')
    cancelled_id = create_appointment(page, patient_id, 'Cardiology', days=30)
    kept_id = create_appointment(page, patient_id, 'Radiology', days=31)
    open_app(page)

    cancel_button(page, cancelled_id).click()

    expect(appointment_row(page, cancelled_id)).to_contain_text('cancelled')
    expect(appointment_row(page, kept_id)).to_contain_text('scheduled')
    expect(cancel_button(page, kept_id)).to_be_visible()


@pytest.mark.ui
def test_cancellation_updates_counts(page):
    appointment_id = create_appointment(page, create_patient(page, 'Counts Sample'))
    before = page.request.get(f'{BASE_URL}/api/metrics').json()
    open_app(page)
    metrics = page.get_by_label('Operational metrics')
    expect(metrics).to_contain_text(f"Scheduled: {before['scheduled']} · Cancelled: {before['cancelled']}")

    cancel_button(page, appointment_id).click()

    expect(metrics).to_contain_text(
        f"Scheduled: {before['scheduled'] - 1} · Cancelled: {before['cancelled'] + 1}")


@pytest.mark.ui
def test_cancelled_status_survives_page_reload(page):
    appointment_id = create_appointment(page, create_patient(page, 'Reload Sample'))
    open_app(page)
    cancel_button(page, appointment_id).click()
    expect(page.get_by_role('status')).to_have_text('Appointment cancelled successfully')

    page.reload()

    expect(appointment_row(page, appointment_id)).to_contain_text('cancelled')
