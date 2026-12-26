"""Shared steps for the browser tests."""
import os
from datetime import date, timedelta

from playwright.sync_api import expect

BASE_URL = os.getenv('BASE_URL', 'http://127.0.0.1:8000')


def future_date(days=30):
    return (date.today() + timedelta(days=days)).isoformat()


def create_patient(page, name):
    """Add a patient through the API, so a test can start at the step it is about."""
    response = page.request.post(f'{BASE_URL}/api/patients', data={'name': name, 'birth_date': '1990-01-01'})
    assert response.status == 201, response.text()
    return response.json()['id']


def create_appointment(page, patient_id, department='Cardiology', days=30):
    response = page.request.post(f'{BASE_URL}/api/appointments', data={
        'patient_id': patient_id, 'date': future_date(days), 'department': department})
    assert response.status == 201, response.text()
    return response.json()['id']


def open_app(page):
    """Open the page and wait until its first load of data has finished."""
    page.goto(BASE_URL)
    expect(page.get_by_label('Operational metrics')).to_contain_text('Patients:')


def cancel_button(page, appointment_id):
    return page.get_by_role('button', name=f'Cancel appointment {appointment_id}', exact=True)


def appointment_row(page, appointment_id):
    """The table row whose first column is exactly this appointment ID."""
    return page.locator('#appointments tr').filter(
        has=page.locator(f'xpath=self::tr/td[1][normalize-space()="{appointment_id}"]'))
