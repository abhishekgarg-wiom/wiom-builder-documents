---
name: file-upload
description: Add AWS S3 file upload and view via pre-signed URLs to a Spring Boot service — pom.xml dependency, S3Properties configuration, upload URL generation, view URL generation, and application.yml / env yml patterns. App never handles file bytes — client uploads/downloads directly to/from S3.
version: 1.0.0
---

## CRITICAL RULES — Read Before Generating

1. **App never handles file bytes** — the app only generates pre-signed URLs. The client uploads directly to S3 using the pre-signed PUT URL and downloads directly using the pre-signed GET URL. Never stream bytes through the service.
2. **S3_BUCKET_NAME is a plain key-value in application-qa.yml and application-prod.yml** — never hardcode the bucket name in `application.yml` or Java source.
3. **application-local.yml must set a local S3_BUCKET_NAME and override the endpoint** — point to LocalStack (`http://localhost:4566`) so local startup never connects to real AWS S3.
4. **Pre-signed PUT URL for upload, pre-signed GET URL for view** — use `PUT` (not `POST`) for the upload pre-signed URL. It is simpler and directly supported by the AWS SDK v2 presigner.
5. **File key must include a context prefix** — e.g. `evidence/{cspId}/{uuid}.{ext}`. Never store files at the bucket root.
6. **Expiry durations come from `@ConfigurationProperties`** — never hardcode `Duration.ofMinutes(15)` in the service layer.
7. **Return the file key alongside the upload URL** — callers must persist the key to later request a view URL. Without the key, the uploaded file is inaccessible.
8. **Content type is required when generating the upload URL** — include it in the `PutObjectPresignRequest` so the client must upload with the matching `Content-Type` header. Mismatches cause `403`.

---

# Skill: File Upload via S3 Pre-signed URLs

## When to use this skill

Load this skill when a service needs to:
- Accept file uploads from the app/client (evidence photos, documents, images)
- Serve file downloads/previews back to the app/client
- Store files in AWS S3 without routing bytes through the service

**Do NOT use this skill if:**
- Files are generated server-side (e.g. PDFs, reports) — write directly to S3 using `S3Client.putObject()`
- Files must be scanned/validated server-side before storage — stream bytes through a dedicated upload endpoint instead

---

## Architecture

```
UPLOAD FLOW
──────────────────────────────────────────────────────────────────
Client                   Service                    AWS S3
  │                         │                          │
  │  POST /files/upload-url │                          │
  │  { context, filename,   │                          │
  │    contentType }        │                          │
  │ ──────────────────────► │                          │
  │                         │  presign PUT URL         │
  │                         │  (expires in N minutes)  │
  │                         │ ────────────────────────►│
  │                         │ ◄────────────────────────│
  │  { uploadUrl, fileKey } │                          │
  │ ◄────────────────────── │                          │
  │                         │                          │
  │  PUT {uploadUrl}        │                          │
  │  Content-Type: image/jpeg                          │
  │  (binary file bytes)    │                          │
  │ ───────────────────────────────────────────────── ►│
  │ ◄─────────────────────────────────────────────────│
  │  200 OK (from S3 directly)                        │
  │                         │                          │

VIEW FLOW
──────────────────────────────────────────────────────────────────
Client                   Service                    AWS S3
  │                         │                          │
  │  GET /files/{fileKey}/view-url                     │
  │ ──────────────────────► │                          │
  │                         │  presign GET URL         │
  │                         │  (expires in N minutes)  │
  │                         │ ────────────────────────►│
  │                         │ ◄────────────────────────│
  │  { viewUrl }            │                          │
  │ ◄────────────────────── │                          │
  │                         │                          │
  │  GET {viewUrl}          │                          │
  │  (directly from S3)     │                          │
  │ ───────────────────────────────────────────────── ►│
  │ ◄─────────────────────────────────────────────────│
  │  file bytes (from S3 directly)                    │
```

---

## 1. pom.xml Dependency

Add the Spring Cloud AWS S3 starter (version resolved from the `spring-cloud-aws-dependencies` BOM already present):

```xml
<!-- AWS S3 -->
<dependency>
    <groupId>io.awspring.cloud</groupId>
    <artifactId>spring-cloud-aws-starter-s3</artifactId>
</dependency>
```

**Check before adding:** `grep spring-cloud-aws-starter-s3 pom.xml` — only add if missing.

---

## 2. Configuration

### `@ConfigurationProperties`

```java
@ConfigurationProperties(prefix = "aws.s3")
public record S3Properties(
    String bucket,
    Duration uploadUrlExpiry,
    Duration viewUrlExpiry
) {}
```

Register in the main application class or a `@Configuration` class:

```java
@SpringBootApplication
@EnableConfigurationProperties(S3Properties.class)
public class Application { ... }
```

### Spring bean — `S3Presigner`

```java
@Configuration
@RequiredArgsConstructor
public class S3Config {

    private final S3Properties props;

    @Bean
    public S3Presigner s3Presigner(AwsCredentialsProvider credentialsProvider,
                                   Region region) {
        return S3Presigner.builder()
                .credentialsProvider(credentialsProvider)
                .region(region)
                .build();
    }
}
```

For local profile with LocalStack, override the endpoint (see §6 — application-local.yml).

---

## 3. application.yml — Bucket Config (no hardcoded values)

```yaml
aws:
  s3:
    bucket: ${S3_BUCKET_NAME}
    upload-url-expiry: ${S3_UPLOAD_URL_EXPIRY:PT15M}   # ISO-8601 duration, default 15 min
    view-url-expiry: ${S3_VIEW_URL_EXPIRY:PT60M}        # ISO-8601 duration, default 60 min
```

- `S3_BUCKET_NAME` has **no default** — must be provided by the env yml or Parameter Store.
- `S3_UPLOAD_URL_EXPIRY` and `S3_VIEW_URL_EXPIRY` have inline defaults so local startup works without AWS.

---

## 4. application-qa.yml / application-prod.yml — Env Variable Only

Add only the bucket name. Expiry durations are optional overrides.

```yaml
# application-qa.yml
S3_BUCKET_NAME: csp-os-yaml-qa

# application-prod.yml
S3_BUCKET_NAME: csp-os-yaml-prod
```

**Do NOT add** `aws.s3.bucket: <value>` directly — always use the `S3_BUCKET_NAME` env var so the value can be overridden at the container/task level without a redeploy.

---

## 5. application-local.yml — LocalStack Endpoint Override

```yaml
S3_BUCKET_NAME: csp-local-dev

spring:
  cloud:
    aws:
      s3:
        endpoint: http://localhost:4566   # LocalStack S3 endpoint
      region:
        static: ap-south-1
      credentials:
        access-key: test
        secret-key: test
```

LocalStack must be running locally (`docker run -p 4566:4566 localstack/localstack`). Create the bucket once:

```bash
aws --endpoint-url=http://localhost:4566 s3 mb s3://csp-local-dev
```

---

## 6. Service Layer

```java
@Service
@RequiredArgsConstructor
public class FileUploadService {

    private final S3Presigner s3Presigner;
    private final S3Properties props;

    /**
     * Generates a pre-signed PUT URL. Client must upload directly to this URL
     * within the expiry window using the matching Content-Type.
     *
     * @param context     logical grouping prefix, e.g. "evidence", "documents"
     * @param entityId    domain entity owning the file, e.g. cspId
     * @param filename    original filename including extension
     * @param contentType MIME type, e.g. "image/jpeg", "application/pdf"
     * @return upload URL and the stable file key to store for later retrieval
     */
    public FileUploadResponse generateUploadUrl(String context, String entityId,
                                                String filename, String contentType) {
        String ext = filename.contains(".")
                ? filename.substring(filename.lastIndexOf('.'))
                : "";
        String fileKey = context + "/" + entityId + "/" + UUID.randomUUID() + ext;

        PutObjectRequest objectRequest = PutObjectRequest.builder()
                .bucket(props.bucket())
                .key(fileKey)
                .contentType(contentType)
                .build();

        PutObjectPresignRequest presignRequest = PutObjectPresignRequest.builder()
                .signatureDuration(props.uploadUrlExpiry())
                .putObjectRequest(objectRequest)
                .build();

        String uploadUrl = s3Presigner.presignPutObject(presignRequest)
                .url()
                .toString();

        return new FileUploadResponse(uploadUrl, fileKey);
    }

    /**
     * Generates a pre-signed GET URL. Client uses this URL directly to
     * view or download the file within the expiry window.
     *
     * @param fileKey stable key returned at upload time
     * @return time-limited view URL
     */
    public String generateViewUrl(String fileKey) {
        GetObjectRequest objectRequest = GetObjectRequest.builder()
                .bucket(props.bucket())
                .key(fileKey)
                .build();

        GetObjectPresignRequest presignRequest = GetObjectPresignRequest.builder()
                .signatureDuration(props.viewUrlExpiry())
                .getObjectRequest(objectRequest)
                .build();

        return s3Presigner.presignGetObject(presignRequest)
                .url()
                .toString();
    }
}
```

### Response record

```java
public record FileUploadResponse(
    String uploadUrl,   // pre-signed PUT URL — client uploads directly here
    String fileKey      // stable S3 key — persist this to request a view URL later
) {}
```

---

## 7. Controller

```java
@RestController
@RequestMapping("/files")
@RequiredArgsConstructor
public class FileUploadController {

    private final FileUploadService fileUploadService;

    /**
     * Returns a pre-signed S3 PUT URL. Client uses it to upload the file
     * directly to S3 — no bytes flow through this service.
     */
    @PostMapping("/upload-url")
    public ResponseEntity<FileUploadResponse> requestUploadUrl(
            @Valid @RequestBody UploadUrlRequest request) {

        FileUploadResponse response = fileUploadService.generateUploadUrl(
                request.context(),
                request.entityId(),
                request.filename(),
                request.contentType()
        );
        return ResponseEntity.ok(response);
    }

    /**
     * Returns a pre-signed S3 GET URL. Client uses it to view or download
     * the file directly from S3.
     */
    @GetMapping("/view-url")
    public ResponseEntity<ViewUrlResponse> requestViewUrl(
            @RequestParam String fileKey) {

        String viewUrl = fileUploadService.generateViewUrl(fileKey);
        return ResponseEntity.ok(new ViewUrlResponse(viewUrl));
    }
}
```

### Request / response DTOs

```java
public record UploadUrlRequest(
    @NotBlank String context,      // e.g. "evidence", "documents", "photos"
    @NotBlank String entityId,     // domain entity id owning the file, e.g. cspId
    @NotBlank String filename,     // original filename with extension, e.g. "photo.jpg"
    @NotBlank String contentType   // MIME type, e.g. "image/jpeg", "application/pdf"
) {}

public record ViewUrlResponse(
    String viewUrl   // pre-signed GET URL — valid for configured expiry duration
) {}
```

---

## 8. File Key Convention

```
{context}/{entityId}/{uuid}{.ext}

Examples:
  evidence/c5a00001-0000-0000-0000-000000000001/3f2e1a4b-....jpg
  documents/c5a00001-0000-0000-0000-000000000001/7a8b9c0d-....pdf
  photos/c5a00001-0000-0000-0000-000000000001/1d2e3f4a-....png
```

| Segment | Rule |
|---------|------|
| `context` | Lowercase noun — `evidence`, `documents`, `photos`. Caller-supplied via request. |
| `entityId` | Domain entity owning the file. Always included so files are queryable by owner. |
| `{uuid}{.ext}` | UUID v4 generated server-side. Extension derived from original filename. |

**Never** use the original filename as the S3 key — it allows path traversal and collisions.

---

## 9. Test Cases

### Unit — `FileUploadServiceTest`

```java
@ExtendWith(MockitoExtension.class)
class FileUploadServiceTest {

    @Mock S3Presigner s3Presigner;
    @InjectMocks FileUploadService fileUploadService;

    private final S3Properties props = new S3Properties(
        "test-bucket", Duration.ofMinutes(15), Duration.ofMinutes(60));

    @BeforeEach
    void setup() {
        // inject props manually since @InjectMocks won't inject records
        fileUploadService = new FileUploadService(s3Presigner, props);
    }

    @Test
    void generateUploadUrl_returnsUrlAndKey_withCorrectPrefix() {
        PresignedPutObjectRequest presigned = mock(PresignedPutObjectRequest.class);
        when(presigned.url()).thenReturn(URI.create("https://s3.amazonaws.com/test-bucket/evidence/csp-1/uuid.jpg?X-Amz-Signature=abc").toURL());
        when(s3Presigner.presignPutObject(any(PutObjectPresignRequest.class))).thenReturn(presigned);

        FileUploadResponse response = fileUploadService.generateUploadUrl(
            "evidence", "csp-1", "photo.jpg", "image/jpeg");

        assertThat(response.uploadUrl()).contains("s3.amazonaws.com");
        assertThat(response.fileKey()).startsWith("evidence/csp-1/");
        assertThat(response.fileKey()).endsWith(".jpg");
    }

    @Test
    void generateUploadUrl_fileKeyContainsUuid_notOriginalFilename() {
        PresignedPutObjectRequest presigned = mock(PresignedPutObjectRequest.class);
        when(presigned.url()).thenReturn(URI.create("https://s3.amazonaws.com/bucket/key").toURL());
        when(s3Presigner.presignPutObject(any())).thenReturn(presigned);

        FileUploadResponse response = fileUploadService.generateUploadUrl(
            "evidence", "csp-1", "my secret file name.jpg", "image/jpeg");

        assertThat(response.fileKey()).doesNotContain("my secret file name");
    }

    @Test
    void generateViewUrl_returnsPresignedGetUrl() {
        PresignedGetObjectRequest presigned = mock(PresignedGetObjectRequest.class);
        when(presigned.url()).thenReturn(URI.create("https://s3.amazonaws.com/test-bucket/evidence/csp-1/uuid.jpg?X-Amz-Signature=xyz").toURL());
        when(s3Presigner.presignGetObject(any(GetObjectPresignRequest.class))).thenReturn(presigned);

        String viewUrl = fileUploadService.generateViewUrl("evidence/csp-1/uuid.jpg");

        assertThat(viewUrl).contains("X-Amz-Signature");
    }

    @Test
    void generateUploadUrl_noExtension_keyHasNoTrailingDot() {
        PresignedPutObjectRequest presigned = mock(PresignedPutObjectRequest.class);
        when(presigned.url()).thenReturn(URI.create("https://s3.amazonaws.com/bucket/key").toURL());
        when(s3Presigner.presignPutObject(any())).thenReturn(presigned);

        FileUploadResponse response = fileUploadService.generateUploadUrl(
            "documents", "csp-2", "filewithoutext", "application/octet-stream");

        assertThat(response.fileKey()).doesNotEndWith(".");
    }
}
```

### Integration — `FileUploadControllerIT`

```java
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
class FileUploadControllerIT {

    @Autowired TestRestTemplate restTemplate;
    @MockBean FileUploadService fileUploadService;

    @Test
    void uploadUrl_returns200_withUploadUrlAndFileKey() {
        when(fileUploadService.generateUploadUrl(any(), any(), any(), any()))
            .thenReturn(new FileUploadResponse(
                "https://s3.presigned-url.example/put",
                "evidence/csp-1/uuid.jpg"));

        var request = Map.of(
            "context", "evidence",
            "entity_id", "csp-1",
            "filename", "photo.jpg",
            "content_type", "image/jpeg"
        );

        ResponseEntity<Map> response = restTemplate.postForEntity(
            "/files/upload-url", request, Map.class);

        assertThat(response.getStatusCode()).isEqualTo(HttpStatus.OK);
        assertThat(response.getBody()).containsKey("upload_url");
        assertThat(response.getBody()).containsKey("file_key");
    }

    @Test
    void viewUrl_returns200_withViewUrl() {
        when(fileUploadService.generateViewUrl("evidence/csp-1/uuid.jpg"))
            .thenReturn("https://s3.presigned-url.example/get");

        ResponseEntity<Map> response = restTemplate.getForEntity(
            "/files/view-url?fileKey=evidence/csp-1/uuid.jpg", Map.class);

        assertThat(response.getStatusCode()).isEqualTo(HttpStatus.OK);
        assertThat(response.getBody()).containsKey("view_url");
    }

    @Test
    void uploadUrl_returns400_whenContextMissing() {
        var request = Map.of(
            "entity_id", "csp-1",
            "filename", "photo.jpg",
            "content_type", "image/jpeg"
        );

        ResponseEntity<Map> response = restTemplate.postForEntity(
            "/files/upload-url", request, Map.class);

        assertThat(response.getStatusCode()).isEqualTo(HttpStatus.BAD_REQUEST);
    }
}
```

### Test coverage requirements

| Scenario | Test type |
|----------|-----------|
| Upload URL returned with correct context/entityId prefix in file key | Unit |
| File key contains UUID — not original filename | Unit |
| File extension preserved in key | Unit |
| File key has no trailing dot when filename has no extension | Unit |
| View URL contains AWS signature query params | Unit |
| `POST /files/upload-url` → 200 with `upload_url` and `file_key` | Integration |
| `GET /files/view-url?fileKey=...` → 200 with `view_url` | Integration |
| Missing required field → 400 | Integration |
| `S3Presigner` mocked in all tests — no real AWS calls | Both |

---

## 10. YAML Summary

| File | Change |
|------|--------|
| `application.yml` | Add `aws.s3.bucket: ${S3_BUCKET_NAME}`, `upload-url-expiry`, `view-url-expiry` |
| `application-qa.yml` | Add `S3_BUCKET_NAME: csp-os-yaml-qa` |
| `application-prod.yml` | Add `S3_BUCKET_NAME: csp-os-yaml-prod` |
| `application-local.yml` | Add `S3_BUCKET_NAME: csp-local-dev` + LocalStack endpoint override |

---

## 11. Checklist

| # | Check | Blocker? |
|---|-------|----------|
| C1 | `spring-cloud-aws-starter-s3` in `pom.xml` | Yes |
| C2 | `S3Presigner` bean defined in `@Configuration` | Yes |
| C3 | `S3Properties` bound via `@ConfigurationProperties(prefix = "aws.s3")` | Yes |
| C4 | `S3_BUCKET_NAME` in `application-qa.yml` and `application-prod.yml` (plain key-value) | Yes |
| C5 | `application-local.yml` has `S3_BUCKET_NAME` and LocalStack `endpoint` override | Yes |
| C6 | `aws.s3.bucket: ${S3_BUCKET_NAME}` in `application.yml` — no hardcoded bucket name | Yes |
| C7 | Upload endpoint uses pre-signed `PUT` URL — no file bytes through service | Yes |
| C8 | View endpoint uses pre-signed `GET` URL — no file bytes through service | Yes |
| C9 | File key includes context prefix and entityId — never stores at bucket root | Yes |
| C10 | File key uses server-generated UUID — never uses original filename | Yes |
| C11 | Expiry durations come from `S3Properties` — no hardcoded `Duration` literals | Yes |
| C12 | `FileUploadResponse` returns both `uploadUrl` and `fileKey` | Yes |
| C13 | `S3Presigner` mocked in all unit and integration tests | Yes |

---

## 12. Anomalies — Agent must raise error if

- [BLOCKER] File bytes are streamed through the service (e.g. `MultipartFile` endpoint) — must use pre-signed URL; client uploads directly to S3.
- [BLOCKER] Bucket name is hardcoded in `application.yml` or Java source — must use `${S3_BUCKET_NAME}`.
- [BLOCKER] File key is derived from the original filename without UUID — allows path traversal and collisions.
- [BLOCKER] `S3_BUCKET_NAME` is missing from `application-qa.yml` or `application-prod.yml` — service will fail to start.
- `application-local.yml` does not override the S3 endpoint — local startup will attempt a real AWS connection.
- Upload pre-signed URL uses `GET` instead of `PUT` — client cannot upload a new object with a `GET` pre-signed URL.
- Expiry durations hardcoded in `FileUploadService` — must come from `S3Properties` to be configurable per environment.
- `fileKey` is not returned alongside the upload URL — caller cannot later retrieve or view the file.
- `content_type` is not included in the `PutObjectRequest` — S3 will accept any content type and clients get `403` if their upload headers do not match the signed headers.
