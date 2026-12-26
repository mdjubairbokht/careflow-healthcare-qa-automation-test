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
| R-13 | Publish an OpenAPI description of the patient and appointment endpoints | `test_health_and_openapi_contract` | API |
| R-14 | Search patients by name, ignoring case | `test_patient_search_is_case_insensitive` | API |
| R-15 | Treat SQL-like search text as plain text | `test_sql_injection_like_search_is_data_not_sql` | API |
| R-16 | List a patient's appointments, with 404 for an unknown patient | `test_patient_appointment_history`, `test_missing_patient_appointment_history_404` | API |
| R-17 | Reschedule an appointment and save the new date | `test_reschedule_updates_persisted_appointment` | API |
| R-18 | Reject rescheduling a cancelled appointment | `test_cancelled_appointment_cannot_be_rescheduled` | API |
| R-19 | Reject cancelling an appointment twice | `test_duplicate_cancellation_returns_conflict` | API |
| R-20 | Reject an invalid reschedule date | `test_invalid_reschedule_date_rejected` | API |
| R-21 | Report patient, scheduled and cancelled counts | `test_metrics_follow_lifecycle` | API |
| R-22 | Reject a blank department | `test_blank_department_rejected` | API |
