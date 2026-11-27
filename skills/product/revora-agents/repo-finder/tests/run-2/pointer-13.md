# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: question · question
Ask: where the booking fee for new customers in Gurgaon lives (customer side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| polygon | - | "booking fee" by location ("Gurgaon") matches Owns | high |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| booking-service-java | - | downstream | "booking fee" in Search words; live booking path | medium |
| customer-internet-service | - | downstream | "booking fee" in Owns of the new booking journey | medium |

## Not in index

- none

## Open question

- none

## Index warnings

- booking-service-java: customer-internet-service is being built to replace it
- customer-internet-service: replacing booking-service-java (in progress)

Next: return to caller
