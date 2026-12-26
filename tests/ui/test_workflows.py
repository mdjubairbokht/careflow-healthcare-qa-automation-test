"""Browser tests run against the local demo server started by scripts/run_ui_tests.py.

The page updates itself in the background after each click, so these tests use
Playwright's expect(), which keeps checking until the page is ready or time runs out.
A plain assert looks only once and can run before the page has changed.
"""
import os
import re

import pytest
from playwright.sync_api import expect

BASE_URL = os.getenv('BASE_URL', 'http://127.0.0.1:8000')

def open_app(page):
    """Open the app and wait for its first data load, which fills in the metrics last."""
    page.goto(BASE_URL)
    expect(page.get_by_label('Operational metrics')).to_have_text(re.compile(r'^Patients: \d+'))

@pytest.mark.ui
def test_register_patient_in_browser(page):
    open_app(page)
    page.get_by_label('Patient name').fill('Morgan Demo')
    page.get_by_label('Date of birth').fill('1994-07-23')
    page.get_by_role('button', name='Register patient').click()
    expect(page.get_by_role('status')).to_have_text('Patient registered successfully')
    expect(page.locator('#patient')).to_contain_text('Morgan Demo')

@pytest.mark.ui
def test_schedule_appointment_in_browser(page):
    open_app(page)
    page.get_by_label('Patient name').fill('Jamie Synthetic')
    page.get_by_role('button', name='Register patient').click()
    expect(page.get_by_role('status')).to_have_text('Patient registered successfully')

    # Wait for the new patient to reach the dropdown, then choose them explicitly:
    # the dropdown otherwise defaults to the first patient in the database.
    new_patient = page.locator('#patient option').filter(has_text='Jamie Synthetic').last
    expect(new_patient).to_be_attached()
    patient_id = new_patient.get_attribute('value')
    page.locator('#patient').select_option(patient_id)

    page.get_by_role('button', name='Schedule appointment').click()
    expect(page.get_by_role('status')).to_have_text('Appointment scheduled successfully')
    row = page.locator('#appointments tr').filter(
        has=page.locator(f'td:nth-child(2):text-is("{patient_id}")'))
    expect(row).to_have_count(1)
    expect(row).to_contain_text('Cardiology')
    expect(row).to_contain_text('scheduled')
