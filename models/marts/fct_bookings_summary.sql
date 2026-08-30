-- Daily booking count and revenue, aggregated from stg_bookings.

select
    booking_date,
    count(*) as booking_count,
    sum(amount) as total_revenue,
    round(avg(amount), 2) as avg_booking_value
from {{ ref('stg_bookings') }}
group by 1
order by 1
