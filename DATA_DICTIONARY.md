# Data dictionary

| Column | Type | Meaning |
|---|---|---|
| distance_km | numeric | Simulated route distance in km |
| traffic_level | category | low / medium / high |
| weather | category | clear / rain / snow |
| packages_on_route | integer | Simulated parcel count on route |
| dispatch_hour | integer | Dispatch hour, 7–19 |
| delivery_zone | category | urban / suburban / rural |
| weekday | integer | 0=Monday ... 6=Sunday |
| promised_minutes | numeric | Simulated promised duration |
| actual_delivery_minutes | numeric | Simulated actual duration (regression target) |
| delay_minutes | numeric | Positive lateness relative to promise |
| late_over_15min | binary | 1 if delay exceeds 15 minutes |

All rows are synthetically generated. They are not sourced from SAMEDAY or its customers.
