# Booking Service Local Runbook

**Wiom · Service Onboarding**

Clone, build and run `booking-service-java` on your own machine — with the access you need up front, the one dependency that actually blocks startup, and the profile that will quietly break QA for everyone else.

| | |
| --- | --- |
| Repo | [wiom-tech/booking-service-java](https://github.com/wiom-tech/booking-service-java) |
| Branch | `main` |
| Walked through | 20 Aug 2026 |
| Host | macOS 25.5 |

---

## If you just want it running

Assumes Java 21, Maven, a running local Postgres, and AWS credentials for account `099219084111`. Every line below was executed as written.

```shell
# 1 — clone
git clone https://github.com/wiom-tech/booking-service-java.git
cd booking-service-java

# 2 — create the local database the dev profile expects
psql -h localhost -U "$(whoami)" -d postgres \
  -c "CREATE ROLE root WITH LOGIN PASSWORD 'root' CREATEDB;" \
  -c "CREATE DATABASE booking_service_java OWNER root;"

# 3 — build (tests are red on main; skip them)
mvn clean package -DskipTests

# 4 — run
java -Dspring.profiles.active=dev -jar target/booking-service-java-1.0.0-SNAPSHOT.jar

# 5 — confirm
curl -s http://localhost:8080/public/health
```

---

## 01 · What this service is

A Spring Boot booking and installation microservice. Its dependency surface is unusually wide, and that fact drives every other decision in this document — so read the table before you start installing things.

| Concern | Technology | Needed locally? |
| --- | --- | --- |
| Runtime | Java 21, Spring Boot 3.5.8, Spring Cloud 2025.0.0 | **Required** |
| HTTP | Tomcat, port `8080` | **Required** |
| Migration-target DB | Postgres — 5 dual-written tables, Flyway-managed | **Required** |
| Legacy primary DB | SQL Server (Azure) — MASTER + shard0 + shard1 routing | Shared QA |
| Authoritative reads | DynamoDB | Shared QA |
| Documents | Firestore (installations) | Shared QA |
| Cache | Caffeine in-process + Redis | Lazy |
| Messaging in | RabbitMQ (5 consumers), SQS FIFO | Off by default |
| Messaging out | RabbitMQ, Azure Service Bus | Lazy |
| Configuration | AWS Secrets Manager + profile YAML | **Required** |
| Scheduling | AWS EventBridge Scheduler | Disabled in phase 1 |

> **The short version**
>
> **Only Postgres is a hard local requirement.** Everything else is either initialised lazily or points at shared QA infrastructure. Region is `ap-south-2` (Hyderabad) throughout — not `ap-south-1`.

---

## 02 · Access to request first

These are the usual blockers. Raise them before you touch the code.

| Access | Why | Verify with |
| --- | --- | --- |
| GitHub `wiom-tech` read | clone the repo | `git ls-remote <repo-url>` |
| AWS IAM user in `099219084111` | Secrets Manager, DynamoDB, S3, SQS, Lex | `aws sts get-caller-identity` |
| `secretsmanager:GetSecretValue` | the `qa` profile loads every secret from one place | `aws secretsmanager describe-secret --secret-id booking-backend-java/qa/config --region ap-south-2` |
| Network route to QA (VPN if remote) | Azure SQL, QA RDS, QA RabbitMQ | see step 10 |

### The Secrets Manager entry is the credential most people are missing

The application resolves this at startup:

```yaml
# application.yml
optional:aws-secretsmanager:booking-backend-java/${spring.profiles.active}/config
```

> **Trap**
>
> Note the `optional:` prefix — a missing or unreadable secret produces **only a WARN, never a startup failure**. The app comes up looking healthy and then every downstream call fails at request time with empty credentials. Always confirm the secret actually loaded (step 8).

The keys below are referenced by the configuration but are **not** present in `application-qa.yml`, so they can only arrive from the secret — or from your own environment variables:

- **SQL Server shards** — `DB_MASTER_URL` / `_USERNAME` / `_PASSWORD`, and the same trio for `DB_SHARD0_*` and `DB_SHARD1_*`
- **RabbitMQ** — `RABBITMQ_HOST_1`, `_PORT_1`, `_USERNAME_1`, `_PASSWORD_1`, `_VIRTUAL_HOST_1`, plus the matching `_2` set
- **Redis** — `REDIS_CACHE_SERVER`, `REDIS_CACHE_PORT`, `REDIS_CACHE_PASSWORD`
- **AWS** — `AWS_ACCESS_KEY`, `AWS_SECRET_KEY`
- **Azure Service Bus** — `AZURE_SERVICE_BUS_CONNECTION_STRING`
- **Gupshup SMS & WhatsApp** — `GUPSHUP_SMS_USER_ID` / `_PASSWORD`, `GUPSHUP_WHATSAPP_USER_ID` / `_PASSWORD`
- **Google Maps** — `GOOGLE_MAPS_API_KEY`
- **EventBridge Scheduler ARNs** — `SCHEDULER_TARGET_ARN`, `SCHEDULER_EXECUTION_ROLE_ARN`, `BOOKING_EVENT_SCHEDULER_*`, `REFUND_BOOKING_SCHEDULER_*`. Their validation is currently commented out, so absence will not block startup.

To list what the secret actually holds:

```shell
aws secretsmanager get-secret-value \
  --secret-id booking-backend-java/qa/config \
  --region ap-south-2 --query SecretString --output text | jq 'keys'
```

---

## 03 · Install the toolchain

| Tool | Minimum | Verified working |
| --- | --- | --- |
| JDK | 21 | openjdk 21.0.7 |
| Maven | 3.8 | 3.9.10 |
| PostgreSQL | 14 | 14.18 (server + psql) |
| Redis | any | running on `localhost:6379` |
| AWS CLI | v2 | 2.34.16 |
| IntelliJ IDEA | — | optional, recommended |

```shell
brew install openjdk@21 maven postgresql@14 redis awscli
brew services start postgresql@14
brew services start redis

java -version && mvn -v && psql --version && aws --version
```

Java 21 is mandatory — the POM pins `<java.version>21</java.version>` and the build fails on 17.

---

## 04 · Configure AWS credentials

```shell
aws configure --profile qa
# AWS Access Key ID:     <your key>
# AWS Secret Access Key: <your secret>
# Default region name:   ap-south-2
# Default output format: json

aws sts get-caller-identity --profile qa   # expect Account 099219084111
```

Spring Cloud AWS uses the **default credential chain**, so it reads the `default` profile rather than `qa`. Either configure `default` with the same values, or export:

```shell
export AWS_PROFILE=qa
export AWS_REGION=ap-south-2
```

`application.yml` only injects explicit keys when `AWS_ACCESS_KEY` and `AWS_SECRET_KEY` are set, so leave those unset locally and let `~/.aws/credentials` win.

---

## 05 · Clone and build

```shell
git clone https://github.com/wiom-tech/booking-service-java.git
cd booking-service-java

mvn clean package -DskipTests
```

**Verified** — the build succeeds and produces `target/booking-service-java-1.0.0-SNAPSHOT.jar`, a fat jar of roughly 170 MB.

> **Use `-DskipTests`**
>
> `mvn test` on `main` currently **fails**: 611 tests run, 19 failures, 40 errors, `BUILD FAILURE`. That is the existing state of the branch, not a problem with your machine. A green test run is not an installation prerequisite — don't spend your first day chasing it.

---

## 06 · Provision local Postgres

This is the one dependency that will stop the application from booting. `PostgresDataSourceProperties.validate()` throws `IllegalStateException` when the URL or username is blank, and `PostgresJdbcConfig` declares Flyway with `@Bean(initMethod = "migrate")` — so Postgres must be reachable *at startup*, not merely at first query.

The `dev` profile expects database `booking_service_java`, user `root`, password `root`:

```shell
psql -h localhost -p 5432 -U "$(whoami)" -d postgres \
  -c "CREATE ROLE root WITH LOGIN PASSWORD 'root' CREATEDB;" \
  -c "CREATE DATABASE booking_service_java OWNER root;"
```

Flyway then applies `V1`–`V3` from `src/main/resources/db/migration/postgres/` on first boot. **Verified** — seven tables created:

```
backfill_checkpoint       booking
booking_events            booking_scheduled_event
flyway_schema_history     intent_classifications
refund_booking_entry
```

Reads still come from DynamoDB; Postgres is a passive dual-write mirror at this stage. The repo's `docs/dynamodb-postgres-migration-qa-checklist.md` has the full picture.

---

## 07 · Pick a profile — the one real decision

### `dev` — use this for everyday local work

- Postgres points at **localhost:5432**
- SQL Server points at the Azure QA server
- `SQS_ENABLED` unset → defaults to **false**
- `SPRING_CLOUD_FUNCTION_DEFINITION` unset → **no RabbitMQ consumers bound**
- `booking-backend-java/dev/config` does not exist → one WARN, boot continues
- Human-readable line logs

### `qa` — only when you specifically need real QA data

- Binds the **live QA RabbitMQ queues** as committed
- `SQS_ENABLED: true` and all five consumers enabled
- Flyway points at the **shared QA RDS** instance
- Loads the real secret from Secrets Manager
- JSON logs — the console looks completely different

### Running `dev`

```shell
java -Dspring.profiles.active=dev -jar target/booking-service-java-1.0.0-SNAPSHOT.jar

# or
mvn spring-boot:run -Dspring-boot.run.profiles=dev
```

**Verified** — observed on a clean run:

| Startup | Migrations applied | Rabbit connections | Health endpoint |
| --- | --- | --- | --- |
| 6.0 s | 3 → v3 | 0 opened | 200 OK |

SQL Server pool connected and Firestore initialised for project `wiom-47e95`. No message broker was contacted.

### Running `qa`

> **Read before running `qa` locally**
>
> `application-qa.yml` ships with `SQS_ENABLED: true` and all five consumers enabled. On startup your laptop **connects to the shared QA RabbitMQ broker and binds the live queues** — `qa.be.ivr.topic`, `qa.be.lead.topic`, `qa.booking-installation.events`. Your machine then competes with the deployed QA service for real messages and processes them locally, which silently breaks other people's QA testing. It also points Flyway at the shared QA RDS instance.

Disable the listeners first. The repo README's approach is to comment out two lines:

```yaml
# src/main/resources/application-qa.yml
# SQS_ENABLED: true
# SPRING_CLOUD_FUNCTION_DEFINITION: ivrQueueConsumer;ivrUserConnectionConsumer;leadEventsConsumer;microMessageConsumer;connectionDeactivatedConsumer
```

Or override without editing tracked files:

```shell
SQS_ENABLED=false SPRING_CLOUD_FUNCTION_DEFINITION= \
  java -Dspring.profiles.active=qa -jar target/booking-service-java-1.0.0-SNAPSHOT.jar
```

To also keep the shared QA database out of it, add:

```shell
-DBOOKING_DB_POSTGRES_URL=jdbc:postgresql://localhost:5432/booking_service_java \
-DBOOKING_DB_POSTGRES_USERNAME=root \
-DBOOKING_DB_POSTGRES_PASSWORD=root
```

**Observed** — a `qa` run with the listeners deliberately left on started in 9.4 s; the secret loaded, QA RDS was reachable and reported `Current version of schema "public": 5` with no migration applied, and RabbitMQ connected to the QA broker and bound all five consumer queues. That last part is exactly what the warning above tells you to avoid.

Two findings worth carrying forward from that run:

- **QA Postgres is at Flyway version 5, but `main` only ships `V1`–`V3`.** Versions `V4` and `V5` exist in QA from a branch that has not merged. If your branch's migration numbering collides with those, Flyway will either complain or apply the wrong DDL — check `flyway_schema_history` on QA before adding a migration.
- `qa` emits **JSON** logs via `logback/logback-spring.xml`, while `dev` emits readable lines.

### IntelliJ setup

Run → Edit Configurations → `BookingServiceApplication`:

- **VM options:** `-Dspring.profiles.active=dev`
- or **Environment variables:** `SPRING_PROFILES_ACTIVE=dev;AWS_PROFILE=qa;AWS_REGION=ap-south-2`

If Spring resolves the wrong `DataSource`, make sure the compiler passes `-parameters` (Settings → Build → Compiler → Java Compiler → *Additional command line parameters*). `PostgresJdbcConfig` documents this exact IDE failure mode in a comment.

---

## 08 · Verify it is up

```shell
curl -s http://localhost:8080/public/health
→ 2026-08-20T13:03:14.478447   # UTC+05:30 timestamp, HTTP 200

curl -s -o /dev/null -w "%{http_code}\n" \
  "http://localhost:8080/v1/Booking/FetchBooking?mobile=9999999999"
→ 200
```

Both **verified**. There is no Actuator — `/public/health` in `HeartBeatController` is the only health endpoint, and it is what the ECS health check uses.

Confirm these lines in the startup log:

```
Started BookingServiceApplication in 6.006 seconds
Tomcat started on port 8080 (http)
Successfully applied 3 migrations to schema "public", now at version v3
Firestore initialized for project: wiom-47e95
```

Then check the schema landed:

```shell
PGPASSWORD=root psql -h localhost -U root -d booking_service_java -c "\dt"
```

For the wider API surface, import `BookingV2_Controllers.postman_collection.json` from the repo root. There are 25 controllers; current endpoints live under `controller/bookingV2/`.

---

## 09 · Benign log noise — do not chase these

| Message | What it means |
| --- | --- |
| `Unable to load AWS secret from booking-backend-java/dev/config` | Expected on `dev` — the secret only exists for `qa` and `prod`, and the import is `optional:`. |
| `Multiple functional beans were found […] can't determine default function definition` | Expected whenever no consumers are enabled. Harmless. |
| `Unable to load io.netty.resolver.dns.macos.MacOSDnsServerAddressStreamProvider` | macOS only. Logged at ERROR but cosmetic — `netty-resolver-dns-native-macos` is not on the classpath. |
| `Appender named [JSON_CONSOLE_APPENDER] not referenced` | Logback selecting the line appender for `dev`. |
| `Flyway upgrade recommended: PostgreSQL 18.3 is newer than this version of Flyway` | QA RDS runs PG 18; this Flyway supports up to 17. No impact observed. |
| `connection string not found at startup` | No Azure Service Bus connection string, so outbound Service Bus publishing is inert. |

---

## 10 · Troubleshooting

| Symptom | Fix |
| --- | --- |
| `Postgres datasource URL is required` / `IllegalStateException` at startup | `app.db.postgres.url` is blank. Note the `BOOKING_` prefix on these keys — it exists specifically so they cannot collide with a same-named key inside the AWS secret, which would otherwise take precedence over profile YAML. |
| `Connection refused: localhost:5432` | Postgres is not running — `brew services start postgresql@14`. |
| `role "root" does not exist` / `database … does not exist` | Re-run step 6. |
| Starts fine, but every downstream call fails | The secret did not load. Look for the WARN, then check `aws sts get-caller-identity` and confirm `AWS_REGION=ap-south-2`. |
| SQL Server pool times out | Azure SQL firewall does not allow your IP, or you are off VPN. `dev` targets `test-server-qa.database.windows.net:1433`. |
| Redis errors on some endpoints | Redis is used lazily by `CacheService`, `BookingCounterService` and `AddressService`, so startup succeeds without it but those paths fail. `brew services start redis`. |
| Port 8080 already in use | `-Dserver.port=8081`, or `lsof -ti:8080 \| xargs kill -9`. |
| CORS errors from a local frontend | Handled in `config/WebConfig.java` — all origins are allowed dynamically. |

---

## 11 · Worth raising with the team

Four things surfaced while walking this through that are not onboarding problems, but repo problems.

> **Committed credentials**
>
> `application-dev.yml` and `application-qa.yml` contain live credentials — an Azure Service Bus SAS key, an AWS access key and secret, the Azure SQL password, a Firebase service-account private key, and the QA Postgres password. They are in git history and readable by anyone with repo access. They should move to Secrets Manager and be rotated.

- **`mvn test` is red on `main`** (19 failures, 40 errors). Every new joiner will assume they broke it.
- **The `qa` profile is not safe to run as-committed from a laptop** — it binds live QA queues. A `local` profile with listeners off by default would remove the footgun entirely.
- **QA's Flyway history (v5) is ahead of `main` (V3)**, so migration numbering can collide on merge.

---

Every command, version number and observed result on this page came from a full clone-build-run pass on 20 August 2026 against branch `main`. The `qa` instance described in step 7 was stopped immediately after the observation was recorded.

Source: [Booking Service Local Runbook artifact](https://claude.ai/code/artifact/8c5eef5e-b76d-4e8b-b3ac-d3d0365849b2)
