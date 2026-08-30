-- Types and renames raw.bookings, loaded by src/pipeline/load.py.

select
    booking_id,
    guest_name,
    booking_date::date as booking_date,
    checkin_date::date as checkin_date,
    checkout_date::date as checkout_date,
    nights::int as nights,
    amount::numeric(10, 2) as amount,
    currency
from {{ source('raw', 'bookings') }}
