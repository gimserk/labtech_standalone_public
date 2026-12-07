# Cyber City course reservation pilot

Reservations are local database allocations only. Student Guacamole access remains disabled. The existing instructor console route is unchanged.

## Expiration

The existing Celery Beat scheduler can run local expiry every 60 seconds when `CYBERCITY_COURSE_RESERVATION_EXPIRY_ENABLED=True` is set in the deployment environment. Keep exactly one Beat scheduler running and restart Beat and workers after changing settings. The reservation creation pilot is separately controlled by `CYBERCITY_COURSE_RESERVATIONS_ENABLED` (default false). Do not enable either in production until migration and staging checks pass. For manual expiration instead, run:

```sh
python manage.py expire_cybercity_course_reservations
```

Review stderr for allocations requiring manual reconciliation. The command processes at most 500 expired rows per invocation. No separate timer is required; do not schedule the manual command alongside Beat. Do not treat expiry as remote session revocation.

## Console acceptance gate

Before enabling student consoles, demonstrate that both new and already-established sessions are denied after reservation expiry, owner release, instructor release, course access removal, or VM replacement. Verify provider-side session termination, correct destination ownership, and inability to reconnect using previously issued credentials. If revocation cannot be confirmed, retain the allocation and require instructor reconciliation; never reassign the machine based solely on JWT expiry.

Until then, leave CYBERCITY_COURSE_RESERVATIONS_ENABLED false in production. The instructor can manage existing local reservations even when new reservations are disabled.

## Validation

Run Django checks, migration validation and the reservation regression suite on the development server. No live provider validation is implied by this pilot.
