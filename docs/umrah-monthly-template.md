# Umrah monthly packages: template

Har mahine yeh bhar kar WhatsApp / chat mein bhej dein. Website par "Umrah packages by month" mein khud aa jayega.
Jo cheez abhi pakki nahi, khali chhor dein. Qeemat website par nahi lagti.

Package 1 (14 days)
- Month:              (e.g. January 2027)
- Departure date:
- Return date:
- Airline:
- Makkah hotel, distance, nights:
- Madinah hotel, distance, nights:
- Room sharing:       (quad / triple / double)
- Transport:          (shared bus / private car)
- Included:           (visa, ticket, breakfast, ziarat)

Package 2 (21 days)
- (same details)

## For the developer
Departures live in `umrah_monthly` in `src/data/site-data.json`; set `umrah_monthly_updated` too. Hotel names are in `UMRAH_HOTELS` in `src/build.py`.
`hotels` is [key, Makkah nights, Madinah nights, "about" or ""]; use "about" when the nights do not exactly match the flight dates, and 0, 0 when not given. `days` is 14 or 21 (which page shows it), `label` is the text.
Passed dates disappear by themselves. The owner's sheet has agent rates: never publish them.
