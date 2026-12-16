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
Add to `umrah_monthly` in `src/data/site-data.json` (past months are hidden at build time):

    {"month": "2027-01", "days": 14, "depart": "", "return": "", "airline": "", "makkah": "", "madinah": "", "room": "", "transport": "", "included": ""}
