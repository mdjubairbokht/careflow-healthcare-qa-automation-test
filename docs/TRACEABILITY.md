# Requirements Traceability Matrix

| ID | Requirement | Automated test(s) | Layer |
|---|---|---|---|
| R-01 | API health endpoint responds successfully | `test_health_endpoint`, `test_health_and_openapi_contract` | API |
| R-02 | Register and retrieve a valid patient | `test_register_and_retrieve_patient` | API |
| R-03 | Reject invalid patient fields | `test_patient_validation_rejects_invalid_data`, `test_blank_patient_name_is_rejected`, `test_future_birth_date_is_rejected` | API |
| R-04 | Return 404 for unknown patient | `test_unknown_patient_returns_404` | API |
| R-05 | List registered patients | `test_patient_list_contains_created_patient` | API |
| R-06 | Schedule appointment for valid patient | `test_schedule_appointment` | API |
| R-07 | Cancel an appointment | `test_cancel_appointment` | API |
| R-08 | Reject appointments for nonexistent patient | `test_appointment_requires_existing_patient` | API |
| R-09 | Return 404 for unknown appointment | `test_unknown_appointment_cannot_be_cancelled` | API |
| R-10 | Reject invalid appointment date format | `test_invalid_appointment_date_rejected` | API |
| R-11 | Register patient through UI | `test_register_patient_in_browser` | UI |
| R-12 | Schedule appointment through UI | `test_schedule_appointment_in_browser` | UI |
| R-13 | Reject impossible birth dates | `test_impossible_birth_date_is_rejected` | API |
| R-14 | Reject impossible appointment dates | `test_impossible_appointment_date_is_rejected` | API |
| R-15 | Reject appointments in the past | `test_past_appointment_is_rejected`, `test_appointment_cannot_be_moved_into_the_past`, `test_appointment_today_is_allowed` | API |
| R-16 | Reject booking the same appointment twice | `test_duplicate_appointment_is_rejected`, `test_appointment_cannot_be_moved_onto_a_duplicate`, `test_similar_appointments_are_not_duplicates`, `test_cancelled_appointment_can_be_booked_again`, `test_rescheduling_to_the_same_day_is_allowed` | API |
| R-17 | Publish an OpenAPI description of the patient and appointment endpoints | `test_health_and_openapi_contract` | API |
| R-18 | Search patients by name, ignoring case | `test_patient_search_is_case_insensitive` | API |
| R-19 | Treat SQL-like search text as plain text | `test_sql_injection_like_search_is_data_not_sql` | API |
| R-20 | List a patient's appointments, with 404 for an unknown patient | `test_patient_appointment_history`, `test_missing_patient_appointment_history_404` | API |
| R-21 | Reschedule an appointment and save the new date | `test_reschedule_updates_persisted_appointment` | API |
| R-22 | Reject rescheduling a cancelled appointment | `test_cancelled_appointment_cannot_be_rescheduled` | API |
| R-23 | Reject cancelling an appointment twice | `test_duplicate_cancellation_returns_conflict` | API |
| R-24 | Reject an invalid reschedule date | `test_invalid_reschedule_date_rejected` | API |
| R-25 | Report patient, scheduled and cancelled counts | `test_metrics_follow_lifecycle` | API |
| R-26 | Reject a blank department | `test_blank_department_rejected` | API |
| R-27 | Cancel an appointment through UI, without changing others | `test_cancel_appointment_in_browser`, `test_cancelling_one_appointment_leaves_others_scheduled`, `test_cancelled_status_survives_page_reload` | UI |
| R-28 | Update the counts on the page after a cancellation | `test_cancellation_updates_counts` | UI |
| R-29 | Show a clear message in the UI when a request is rejected | `test_future_birth_date_shows_error`, `test_blank_patient_name_shows_error`, `test_blank_department_shows_error`, `test_already_cancelled_appointment_shows_error`, `test_past_appointment_date_shows_error`, `test_double_booking_shows_error` | UI |
| R-30 | Stop an empty required field in the browser before sending | `test_missing_patient_name_is_stopped_by_the_browser` | UI |
| R-31 | Show a readable message when a field is too short (known bug, expected to fail until fixed) | `test_too_short_department_shows_readable_error` | UI |
| R-32 | Save a screenshot and trace when a browser test fails | `test_failing_test_saves_screenshot_and_trace` | UI |
