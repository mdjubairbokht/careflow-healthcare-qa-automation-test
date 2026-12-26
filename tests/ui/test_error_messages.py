"""Messages a user sees when something goes wrong."""
from datetime import date, timedelta

import pytest
from helpers import (
    BASE_URL,
    appointment_row,
    cancel_button,
    create_appointment,
    create_patient,
    future_date,
    open_app,
)
from playwright.sync_api import expect


@pytest.mark.ui
def test_future_birth_date_shows_error(page):
    open_app(page)
    page.get_by_label('Patient name').fill('Future Sample')
    page.get_by_label('Date of birth').fill((date.today() + timedelta(days=2)).isoformat())
    page.get_by_role('button', name='Register patient').click()

    expect(page.get_by_role('status')).to_have_text('Invalid patient name or birth date')
    expect(page.locator('#patient')).not_to_contain_text('Future Sample')


@pytest.mark.ui
def test_blank_patient_name_shows_error(page):
    open_app(page)
    page.get_by_label('Patient name').fill('   ')
    page.get_by_role('button', name='Register patient').click()

    expect(page.get_by_role('status')).to_have_text('Invalid patient name or birth date')


@pytest.mark.ui
def test_blank_department_shows_error(page):
    patient_id = create_patient(page, 'Department Sample')
    open_app(page)
    page.locator('#patient').select_option(str(patient_id))
    page.get_by_label('Appointment date').fill(future_date())
    page.get_by_label('Department').fill('   ')
    page.get_by_role('button', name='Schedule appointment').click()

    expect(page.get_by_role('status')).to_have_text('Department is required')
    saved = page.request.get(f'{BASE_URL}/api/patients/{patient_id}/appointments').json()
    assert saved == []


@pytest.mark.ui
def test_already_cancelled_appointment_shows_error(page):
    """Someone else cancels the appointment while this page is still open."""
    appointment_id = create_appointment(page, create_patient(page, 'Stale Page Sample'))
    open_app(page)
    expect(appointment_row(page, appointment_id)).to_contain_text('scheduled')
    response = page.request.patch(f'{BASE_URL}/api/appointments/{appointment_id}/cancel')
    assert response.ok

    cancel_button(page, appointment_id).click()

    expect(page.get_by_role('status')).to_have_text('Appointment already cancelled')


@pytest.mark.ui
def test_missing_patient_name_is_stopped_by_the_browser(page):
    """The browser blocks an empty required field, so nothing is sent to the server."""
    open_app(page)
    sent = []
    page.on('request', lambda request: sent.append(request.method))
    page.get_by_label('Patient name').fill('')
    page.get_by_role('button', name='Register patient').click()

    name = page.get_by_label('Patient name')
    expect(name).to_be_focused()
    assert name.evaluate('field => field.validity.valueMissing')
    assert 'POST' not in sent


@pytest.mark.ui
@pytest.mark.xfail(strict=True, raises=AssertionError, reason='Known bug: the page shows "[object Object]" when the API rejects a field')
def test_too_short_department_shows_readable_error(page):
    patient_id = create_patient(page, 'Short Department Sample')
    open_app(page)
    page.locator('#patient').select_option(str(patient_id))
    page.get_by_label('Appointment date').fill(future_date())
    page.get_by_label('Department').fill('X')
    page.get_by_role('button', name='Schedule appointment').click()

    status = page.get_by_role('status')
    expect(status).not_to_be_empty()
    expect(status).not_to_contain_text('[object Object]', timeout=1000)
