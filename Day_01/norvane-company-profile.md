# Case brief: Norvane Filtration Group

> **Fictional company.** Norvane Filtration Group, its sites, products and data were created for this course. Any
> resemblance to a real company is unintended. All data are synthetic.

## The company

Norvane makes replacement filter elements for industrial equipment. It runs a make-to-stock business: distribution
centres (DCs) hold finished goods and are replenished weekly from the plants. Customers order from their local DC.

| Product family | Code | SKUs | North American plant | International plant |
|---|---|---|---|---|
| Hydraulic filter elements | HYD | 12 | CKV | QMP |
| Air filter elements | AIR | 10 | CKV | QMP |
| Fuel filters | FUE | 8 | SLP | QMP |
| Process filters | PRO | 10 | SLP | QMP |

## Sites

| Code | Site | Type | Country | Role |
|---|---|---|---|---|
| QMP | Quimper Plant | plant | France | Makes all four families for Europe and the international markets |
| CKV | Clarksville Plant | plant | USA | Makes hydraulic and air elements for North America |
| SLP | San Luis Potosí Plant | plant | Mexico | Makes fuel and process filters for North America |
| PDC | Antwerp Central DC | DC | Belgium | Serves European customers; forwards stock to the international DCs |
| SDC | Dallas South DC | DC | USA | Serves North American customers |
| EDC | Columbus East DC | DC | USA | Serves North American customers |
| AUS | Melbourne Australia DC | DC | Australia | Serves Australian customers |
| JHB | Johannesburg DC | DC | South Africa | Serves southern African customers |
| PUN | Pune DC | DC | India | Serves Indian customers |
| SHA | Shanghai DC | DC | China | Serves Chinese customers |

## Lanes

There are 11 directed lanes. Transit times are planned values in calendar days.

| Lane | Mode | Mean (days) | SD (days) | Role |
|---|---|---|---|---|
| QMP → PDC | road | 5 | 1.5 | primary |
| PDC → AUS | sea | 38 | 7 | primary |
| PDC → SHA | sea | 34 | 6 | primary |
| PDC → PUN | sea | 30 | 8 | primary |
| PDC → JHB | sea | 26 | 6 | primary |
| CKV → SDC | road | 4 | 1.2 | primary |
| CKV → EDC | road | 3 | 1 | primary |
| SLP → SDC | road | 6 | 2 | primary |
| SLP → EDC | road | 8 | 2.5 | primary |
| SDC → EDC | road | 3 | 1 | lateral backup (priority 2) |
| EDC → SDC | road | 3 | 1 | lateral backup (priority 2) |

## The engagement

Norvane's supply-chain director has asked for an independent analysis after this message from the international sales
team:

> "We are hearing more and more complaints about late deliveries in some of our international markets. We need to
> understand what is happening and what to do about it."

Nobody has yet established when the problem started, which markets are affected, or what is causing it. Your team's job
over the fifteen days is:

- to build the evidence;
- to test explanations, not assume them;
- to recommend actions with their trade-offs;
- to show how a planning product such as SLICE would support the work, stating honestly what it does and does not do
  today.

## How the data arrives

The data come in releases, the way an engagement receives extracts. Each release has its own README describing grain
and units.

| Release | Day | Adds |
|---|---|---|
| day-01 | 1 | Network structure, sourcing rules, Year 1 demand by DC and Year 1 flow by lane |
| later releases | 2 onwards | Further years and further data types, as the course needs them (announced on the day) |

Do not assume that later data will confirm today's hypotheses.
