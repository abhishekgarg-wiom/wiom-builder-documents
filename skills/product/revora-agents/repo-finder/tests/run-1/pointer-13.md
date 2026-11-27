# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: question · question
Ask: where the booking fee for new customers in one city (Gurgaon) is set (customer side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| polygon | - | "booking fee" for a location matches its Owns (booking fee by location) and word-index price by location | high |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| booking-service-java | - | downstream | "booking fee" in its search words; live booking path | medium |
| customer-internet-service | - | downstream | "booking fee" in its Owns; new booking journey | medium |
| payments-service | - | downstream | booking payments | low |

## Not in index

- none

## Open question

- none

## Index warnings

- booking-service-java: customer-internet-service is being built to replace it
- customer-internet-service: replacing booking-service-java (in progress)

Next: return to caller
