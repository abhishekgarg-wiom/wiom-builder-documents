---
name: deployment
description: Deploy Spring Boot services on Kubernetes with Namespace/Deployment/Service/Ingress/HPA YAML, local development docker-compose setup, performance monitoring with Prometheus/Grafana, and troubleshooting runbooks
---

## CRITICAL RULES — Read Before Generating

1. **Kubernetes Deployment must use the service's actual image name** — substitute `enforcement-svc` in the template with the real `csp-<name>-service` artifact ID. Never use the template service name in generated files.
2. **All secrets (DB password, API keys, tokens) must come from Kubernetes `secretKeyRef`** — never literal values in Deployment YAML. Literal secrets in Kubernetes manifests committed to source control is a security blocker.
3. **`livenessProbe` and `readinessProbe` are mandatory** — without them Kubernetes cannot detect unhealthy pods and will route traffic to failed instances.
4. **`prometheus.io/scrape: "true"` annotation must be present on the Pod template** — without it the pod is invisible to Prometheus and no metrics are collected.
5. **`SPRING_PROFILES_ACTIVE` must be set to the correct environment** — the value drives Flyway locations, logging format (JSON vs line), and parameter values. Omitting it defaults to the local profile.

# Deployment Skill

Use this skill when deploying Spring Boot services to Kubernetes, setting up local development environments, configuring observability, or troubleshooting production issues.

## Kubernetes Deployment

### Namespace and Service Account

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: enforcement
  labels:
    name: enforcement
    tier: business-logic
---
apiVersion: v1
kind: ServiceAccount
metadata:
  name: enforcement-svc-sa
  namespace: enforcement
  annotations:
    eks.amazonaws.com/role-arn: arn:aws:iam::123456789012:role/enforcement-svc-role
```

### Deployment Configuration

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: enforcement-svc
  namespace: enforcement
  labels:
    app: enforcement-svc
    version: v1.2.0
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxUnavailable: 1
      maxSurge: 1
  selector:
    matchLabels:
      app: enforcement-svc
  template:
    metadata:
      labels:
        app: enforcement-svc
        version: v1.2.0
      annotations:
        prometheus.io/scrape: "true"
        prometheus.io/port: "8081"
        prometheus.io/path: "/actuator/prometheus"
    spec:
      serviceAccountName: enforcement-svc-sa
      containers:
        - name: enforcement-svc
          image: enforcement-svc:v1.2.0
          ports:
            - containerPort: 8082
              name: http
            - containerPort: 8081
              name: management
          env:
            - name: SPRING_PROFILES_ACTIVE
              value: "prod"
            - name: DB_HOST
              valueFrom:
                secretKeyRef:
                  name: enforcement-db-secret
                  key: host
            - name: DB_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: enforcement-db-secret
                  key: password
          resources:
            requests:
              cpu: 250m
              memory: 512Mi
            limits:
              cpu: 500m
              memory: 1Gi
          livenessProbe:
            httpGet:
              path: /actuator/health/liveness
              port: 8081
            initialDelaySeconds: 30
            periodSeconds: 10
            failureThreshold: 3
          readinessProbe:
            httpGet:
              path: /actuator/health/readiness
              port: 8081
            initialDelaySeconds: 20
            periodSeconds: 5
            failureThreshold: 3
```

### Service and Ingress

```yaml
apiVersion: v1
kind: Service
metadata:
  name: enforcement-svc
  namespace: enforcement
spec:
  selector:
    app: enforcement-svc
  ports:
    - name: http
      port: 80
      targetPort: 8082
    - name: management
      port: 8081
      targetPort: 8081
  type: ClusterIP
---
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: enforcement-svc-ingress
  namespace: enforcement
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
    cert-manager.io/cluster-issuer: letsencrypt-prod
spec:
  ingressClassName: nginx
  tls:
    - hosts:
        - enforcement-svc.wiom.internal
      secretName: enforcement-svc-tls
  rules:
    - host: enforcement-svc.wiom.internal
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: enforcement-svc
                port:
                  name: http
```

### Horizontal Pod Autoscaler

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: enforcement-svc-hpa
  namespace: enforcement
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: HorizontalPodAutoscaler
    name: enforcement-svc
  minReplicas: 3
  maxReplicas: 10
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 70
    - type: Resource
      resource:
        name: memory
        target:
          type: Utilization
          averageUtilization: 80
  behavior:
    scaleUp:
      stabilizationWindowSeconds: 60
      policies:
        - type: Pods
          value: 2
          periodSeconds: 60
    scaleDown:
      stabilizationWindowSeconds: 300
      policies:
        - type: Pods
          value: 1
          periodSeconds: 120
```

### NetworkPolicy and RBAC

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: enforcement-svc-network-policy
  namespace: enforcement
spec:
  podSelector:
    matchLabels:
      app: enforcement-svc
  policyTypes:
    - Ingress
    - Egress
  ingress:
    - from:
        - namespaceSelector:
            matchLabels:
              name: quality
        - namespaceSelector:
            matchLabels:
              name: intervention
      ports:
        - protocol: TCP
          port: 8082
  egress:
    - to:
        - namespaceSelector:
            matchLabels:
              name: database
      ports:
        - protocol: TCP
          port: 5432
---
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: enforcement-svc-role
  namespace: enforcement
rules:
  - apiGroups: [""]
    resources: ["configmaps", "secrets"]
    verbs: ["get", "list", "watch"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: enforcement-svc-rolebinding
  namespace: enforcement
subjects:
  - kind: ServiceAccount
    name: enforcement-svc-sa
    namespace: enforcement
roleRef:
  kind: Role
  name: enforcement-svc-role
  apiGroup: rbac.authorization.k8s.io
```

---

## Local Development Setup

### Prerequisites

- Java 21 (SDKMAN: `sdk install java 21.0.1-tem`)
- Maven 3.8+ (`brew install maven`)
- Docker 20.10+ with Docker Compose
- IDE: IntelliJ IDEA 2023.x or VS Code

### docker-compose.dev.yml

```yaml
version: '3.8'
services:
  postgres:
    image: postgres:15.3
    environment:
      POSTGRES_DB: enforcement_test
      POSTGRES_USER: developer
      POSTGRES_PASSWORD: dev_password
    ports:
      - "5434:5432"
    volumes:
      - postgres_dev_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U developer -d enforcement_test"]
      interval: 10s
      timeout: 5s
      retries: 5

  redis:
    image: redis:7.0-alpine
    ports:
      - "6379:6379"

  localstack:
    image: localstack/localstack:latest
    ports:
      - "4566:4566"
    environment:
      SERVICES: sqs,sns,s3
      DEBUG: 1

  wiremock:
    image: wiremock/wiremock:latest
    ports:
      - "8090:8080"
    volumes:
      - ./wiremock/mappings:/home/wiremock/mappings

volumes:
  postgres_dev_data:
```

### Start local environment

```bash
# Start infrastructure
docker compose -f docker-compose.dev.yml up -d

# Wait for postgres
docker compose -f docker-compose.dev.yml exec postgres pg_isready

# Run database migrations
mvn flyway:migrate -Dflyway.url=jdbc:postgresql://localhost:5434/enforcement_test \
    -Dflyway.user=developer -Dflyway.password=dev_password

# Run application (local profile)
mvn spring-boot:run -Dspring-boot.run.profiles=local

# Run unit tests
mvn test

# Run integration tests
mvn verify -P integration-tests

# Build Docker image
docker build -t enforcement-svc:latest .
```

### Testing Strategy Commands

```bash
# Unit tests only (fast, no infrastructure)
mvn test

# Integration tests (requires Docker for TestContainers)
mvn verify -P integration-tests

# All tests with coverage report
mvn verify jacoco:report

# Specific test class
mvn test -Dtest=EnforcementServiceTest

# Skip tests (production build)
mvn package -P production

# API smoke test
curl -X POST http://localhost:8082/enforcement/quality-at-risk \
  -H "Content-Type: application/json" \
  -H "X-Source-Service: quality-svc" \
  -d '{"event_id": "test-001", "csp_id": "csp-123", "quality_state": "AT_RISK"}'
```

---

## Performance Monitoring

### Performance Characteristics

| Metric | Target |
|--------|--------|
| Event Processing | 1,000 events/minute per pod |
| API Response Time | P95 < 500ms, P99 < 1000ms |
| Database Operations | Average < 50ms |
| State Transitions | < 100ms per transition |
| CPU request/limit | 250m / 500m |
| Memory request/limit | 512Mi / 1Gi |

### Application Metrics (Micrometer)

```java
@Component
public class EnforcementMetrics {

    private final MeterRegistry meterRegistry;

    public EnforcementMetrics(MeterRegistry meterRegistry) {
        this.meterRegistry = meterRegistry;
    }

    public void recordEventProcessed(String eventType, String outcome) {
        Counter.builder("enforcement.events.processed.total")
            .tag("event_type", eventType)
            .tag("outcome", outcome)
            .register(meterRegistry)
            .increment();
    }

    public Timer.Sample startStateTransitionTimer() {
        return Timer.start(meterRegistry);
    }

    public void recordStateTransition(Timer.Sample sample, String fromState, String toState) {
        sample.stop(Timer.builder("enforcement.state.transition.duration")
            .tag("from_state", fromState)
            .tag("to_state", toState)
            .register(meterRegistry));
    }

    public void recordActivePostures(String posture, long count) {
        Gauge.builder("enforcement.active.postures", () -> count)
            .tag("posture", posture)
            .register(meterRegistry);
    }
}
```

### Prometheus Scrape Configuration

```yaml
scrape_configs:
  - job_name: 'enforcement-svc'
    kubernetes_sd_configs:
      - role: pod
        namespaces:
          names: ['enforcement']
    relabel_configs:
      - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_scrape]
        action: keep
        regex: true
      - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_path]
        action: replace
        target_label: __metrics_path__
        regex: (.+)
      - source_labels: [__address__, __meta_kubernetes_pod_annotation_prometheus_io_port]
        action: replace
        regex: ([^:]+)(?::\d+)?;(\d+)
        replacement: $1:$2
        target_label: __address__
```

### Alerting Rules

```yaml
groups:
  - name: enforcement-svc-alerts
    rules:
      - alert: HighEventProcessingLatency
        expr: histogram_quantile(0.95, enforcement_event_processing_duration_seconds_bucket) > 0.5
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Event processing P95 latency above 500ms"
          runbook_url: "https://wiki.internal/enforcement/runbooks/high-latency"

      - alert: EnforcementServiceDown
        expr: up{job="enforcement-svc"} == 0
        for: 1m
        labels:
          severity: critical
        annotations:
          summary: "Enforcement service is down"
          runbook_url: "https://wiki.internal/enforcement/runbooks/service-down"

      - alert: HighErrorRate
        expr: rate(enforcement_events_processed_total{outcome="error"}[5m]) > 0.05
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Error rate above 5%"

      - alert: DatabaseConnectionPoolExhausted
        expr: hikaricp_connections_pending > 5
        for: 2m
        labels:
          severity: critical
        annotations:
          summary: "DB connection pool exhausted"
```

---

## Troubleshooting Runbook

### Quick Diagnostics

```bash
# Overall health
curl -s https://enforcement-svc.wiom.internal/actuator/health | jq

# Detailed health components
curl -s https://enforcement-svc.wiom.internal/actuator/health | jq '.components'

# Recent application logs
kubectl logs -n enforcement -l app=enforcement-svc --tail=100

# Follow logs in real-time
kubectl logs -n enforcement -l app=enforcement-svc -f

# Error logs only
kubectl logs -n enforcement -l app=enforcement-svc | grep ERROR

# Find specific correlation ID
kubectl logs -n enforcement -l app=enforcement-svc | grep "correlation-id-123"

# Current metrics
curl -s https://enforcement-svc.wiom.internal/actuator/metrics | jq

# JVM memory usage
curl -s https://enforcement-svc.wiom.internal/actuator/metrics/jvm.memory.used | jq
```

### Common Issues

#### Service fails to start — database connection refused

```
ERROR - Failed to initialize the database
Caused by: org.postgresql.util.PSQLException: Connection to postgres-cluster:5432 refused
```

**Solution**:
```bash
# Check database pod status
kubectl get pods -n database

# Verify secret values
kubectl get secret enforcement-db-secret -n enforcement -o jsonpath='{.data.host}' | base64 -d

# Test connectivity from pod
kubectl exec -it $(kubectl get pods -n enforcement -l app=enforcement-svc -o jsonpath='{.items[0].metadata.name}') \
  -- nc -zv postgres-cluster 5432
```

#### Configuration validation failure at startup

```
Failed to bind properties under 'enforcement.parameters'
```

**Solution**: Check parameter constraints (P101 <= P06). Verify all required env vars are set via `kubectl describe deployment enforcement-svc`.

#### State transition failures — 403 Unauthorized

```
LOG_AUTHORIZATION_FAILED: Caller not permitted. caller=unknown-svc endpoint=/enforcement/quality-at-risk
```

**Solution**: Verify `X-Source-Service` header is present. Check Permit.io PDP connectivity and policies.

#### High API latency (P95 > 500ms)

**Diagnosis**:
```bash
# Check DB slow queries
kubectl logs -n enforcement -l app=enforcement-svc | grep "LOG_DATABASE_SLOW_QUERY"

# Check connection pool
curl -s .../actuator/metrics/hikaricp.connections.pending | jq

# Check JVM heap
curl -s .../actuator/metrics/jvm.memory.used | jq
```

**Solution**: Increase connection pool size, add missing indexes, check for lock contention in optimistic locking retries.

#### High CPU — optimistic locking contention

```
LOG_OPTIMISTIC_LOCK_RETRY: Attempt 4 of 5 for entityId=...
```

**Solution**: Linear backoff (`attempt * 10ms`) is by design. If consistently hitting max retries, partition events more granularly per `csp_id`.

#### Flyway migration failures

```
ERROR: Flyway migration failed: Version 3 failed
Caused by: ERROR: relation "enforcement_events" already exists
```

**Solution**:
```bash
# Check current migration state
kubectl exec -it <pod> -- curl -s localhost:8081/actuator/flyway | jq

# Repair (only for failed non-versioned migrations)
# Never delete versioned migrations already applied to production
```

#### Outbox retry exhaustion

```
LOG_OUTBOX_MAX_RETRIES_EXCEEDED: eventId=... retryCount=10
```

**Solution**: Check downstream service (`compensation-svc`, `allocation-svc`) availability. Events in `outbox_records` with status `FAILED` need manual review.

### Log Analysis Patterns

```bash
# State transition audit trail for a CSP
kubectl logs -n enforcement -l app=enforcement-svc | \
  grep "cspId=csp-12345" | \
  grep "LOG_STATE_TRANSITION" | \
  jq '{timestamp: .timestamp, from: .fromState, to: .toState}'

# Event processing latency analysis
kubectl logs -n enforcement -l app=enforcement-svc | \
  grep "LOG_EVENT_PROCESSED" | \
  awk '{print $NF}' | sort -n | tail -20

# Find all optimistic lock failures
kubectl logs -n enforcement -l app=enforcement-svc | \
  grep "ObjectOptimisticLockingFailureException"
```

---

## Service Architecture

**Upstream dependencies** (ES consumes events from):
- `quality-svc` — Quality state transitions and evaluation cycles
- `allocation-svc` — Integrity violation events
- `intervention-svc` — CI lifecycle signals and exit recommendations
- `custody-svc` — Asset custody integrity violations

**Downstream dependencies** (ES emits events to):
- `compensation-svc` — Enforcement posture updates for bonus/payout decisions
- `allocation-svc` — Posture updates for routing
- `intervention-svc` — Capability reset triggers and recovery signals

**Infrastructure**:
- PostgreSQL — State store, audit trail, event processing
- Permit.io — Service authorization
- Kubernetes — Container orchestration
- Prometheus/Grafana — Metrics and alerting
- ELK Stack — Log aggregation
- Jaeger/OpenTelemetry — Distributed tracing
