# Interface reading: csp-app-3 (recharge-to-isp-renewal)

Source: candidates list at
`/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/interfaces/parts/recharge-to-isp-renewal-csp-app-3.md`
("ISP renewal proof capture screens csp-app-1 reported only by call site"). Code read from
`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/wiom-csp-app/`. `csp-app-1.md` already covers
the Recharge Proof status banner, claim CTA and Proof Education sheet rows; not repeated here.

## Rows

### Interface: CSP app — Recharge Proof, Picker sheet ("How to add a photo?")
- **Reached from:** Proof Education sheet's "Send Photo" or the status banner's "Resend Photo" sets
  `showProofPickerSheet=true` (`TaskDrilldownScreen.kt:1525-1527,981`); rendered at
  `TaskDrilldownScreen.kt:1531-1542` → `ProofPickerSheet.kt:42-46`.
- **Shows, and what decides it:** two static rows, Camera and Gallery; no server data
  (`ProofPickerSheet.kt:61-86`).
- **Actions:** "Open Camera" row → `onCameraSelected` → closes sheet, opens camera
  (`TaskDrilldownScreen.kt:1534-1537`). "Choose from Gallery" row → `onGallerySelected` → closes
  sheet, launches `proofGalleryLauncher` (`OpenMultipleDocuments`, mime `image/jpeg,image/png`,
  `:1538-1540,353-355`). Sheet dismisses via `onDismissRequest` (`ModalBottomSheet`, no guard,
  `ProofPickerSheet.kt:49-53`) → `showProofPickerSheet=false` (`TaskDrilldownScreen.kt:1533`).
- **Defaults and ranges:** none.
- **Messages:** `proof.picker.title` "How to add a photo?" (`home_labels_hi_en.json:2106`);
  `proof.picker.camera_title` "Open Camera" (`:2110`); `proof.picker.camera_subtitle` "Take a photo
  of the portal screen" (`:2114`); `proof.picker.gallery_title` "Choose from Gallery" (`:2118`);
  `proof.picker.gallery_subtitle` "Previously taken screenshot or photo" (`:2122`).
- **Failure and status screens; polling:** none on this screen.
- **Ends as:** action: CSP app: send ISP renewal proof

### Interface: CSP app — Recharge Proof, Camera capture
- **Reached from:** Picker sheet's "Open Camera", or Preview's "Retake"/"Add another"
  (`TaskDrilldownScreen.kt:1536,1591-1592,1596-1597`). Rendered at `:1544-1570` →
  `ProofCameraScreen.kt:75-81`.
- **Shows, and what decides it:** full-screen `CameraX` viewfinder (back camera,
  `ProofCameraScreen.kt:137-139`) with 4-corner scan markers and guidance text; no server data.
  `identifierType` label passed in is computed from `task.ispIdentifierType`
  (`TaskDrilldownScreen.kt:1545-1550`) but the screen never renders it (`ProofCameraScreen.kt:75-80`,
  unused parameter). Blocks on camera permission: if not granted, shows a black screen with
  `nbrec.camera.permission_required` and returns before drawing the viewfinder
  (`ProofCameraScreen.kt:86-113`) — this label is borrowed from the unrelated NetBox-recovery label
  file, not this workflow's own `proof.*` keys.
- **Actions:** shutter → `imageCapture.takePicture` to a cache file → `onPhotoCaptured(uri)` → batch
  gets the photo, camera closes, preview opens (`ProofCameraScreen.kt:253-272`,
  `TaskDrilldownScreen.kt:1553-1556`); capture errors are logged only, no user-facing message
  (`ProofCameraScreen.kt:267-269`). Gallery icon → `onGalleryClick` → closes camera, launches the
  same gallery picker (`:1558-1560`). Flash toggle controls torch if the camera has one
  (`ProofCameraScreen.kt:279-288`); not persisted. ✕ close → `onClose`: if the batch is still empty
  this is a no-op back to the drilldown with no explicit navigation call; if photos exist already it
  opens Preview instead of closing (`TaskDrilldownScreen.kt:1562-1569`). Help icon (`?`) in the top
  bar has no click handler (`ProofCameraScreen.kt:175-178`). System back is intercepted the same way
  as ✕ (`BackHandler`, `TaskDrilldownScreen.kt:308-313`).
- **Defaults and ranges:** none; camera permission is requested once on entry
  (`ProofCameraScreen.kt:92-98`).
- **Messages:** `proof.capture.title` "Recharge Proof" (`home_labels_hi_en.json:2094`);
  `proof.capture.guidance` "Show customer's plan details" (`:2086`); `proof.capture.requirements`
  "Plan expiry date, Plan duration, and PPPoE/ Static IP/ MAC must be clearly visible" (`:2090`);
  `nbrec.camera.permission_required` "Camera permission required"
  (`netbox_recovery_labels_hi_en.json:306`).
- **Failure and status screens; polling:** no polling; a denied permission is a dead-end screen with
  no retry button (only the OS permission dialog, shown once per entry).
- **Ends as:** action: CSP app: send ISP renewal proof

### Interface: CSP app — Recharge Proof, Preview (2x2 grid) / Submit
- **Reached from:** Camera capture (`onPhotoCaptured`), or the gallery picker's callback when
  validation passes (`TaskDrilldownScreen.kt:1556,373-376`). Rendered at `:1572-1603` →
  `ProofPreviewScreen.kt:59-70`.
- **Shows, and what decides it:** a 2x2 grid — filled slots show the captured/picked photo with a ✕
  remove, empty slots show a pink "Add another +" tile (`ProofPreviewScreen.kt:111-146,246-311`,
  max 4 photos, enforced upstream by `ProofValidator.remainingSlots`/`validate`,
  `TaskDrilldownScreen.kt:357-362`, not opened — outside candidate set). When `uploadError` is
  non-null it replaces the instruction text with a red banner + "photo is saved, try resending"
  copy; the banner text branches on whether the error string contains "timeout"/"network"/"connect"
  (case-insensitive) — network wording vs. a generic try-again-later wording
  (`ProofPreviewScreen.kt:150-196`). `uploadError` and `isUploading` are passed straight from
  `proofSubmitError`/`proofSubmitInProgress` (`TaskDrilldownScreen.kt:1582-1583`).
- **Actions:** ✕ on a filled slot → `onRemovePhoto(index)`; if that empties the batch the screen
  closes itself (`ProofPreviewScreen.kt:270-283`, `TaskDrilldownScreen.kt:1584-1588`). Pink slot tap
  → `onAddAnother` → closes preview, reopens camera (`:290-293`, `TaskDrilldownScreen.kt:1590-1592`).
  Back arrow → `onBack`, which defaults to `onRetake` (clears the whole batch and reopens camera,
  `ProofPreviewScreen.kt:68`, `TaskDrilldownScreen.kt:1594-1597`) — no separate plain-back path exists
  in the wiring. CTA button: label is "..." while `isUploading`, "Resend" (`proof.upload.retry`) if
  `uploadError != null`, else "Send Proof" (`proof.cta.submit_proof`); disabled unless at least one
  photo exists and not currently uploading (`ProofPreviewScreen.kt:224-237`). Tap → `onSubmit`, which
  re-checks `proofSubmitInProgress` client-side and no-ops if already in flight (debounce, comment
  cites AC-DUP-3) before calling `onProofSubmit(task.authorityEntityId, proofBatch)`
  (`TaskDrilldownScreen.kt:1599-1602`) — this is the call into `HomeViewModel.submitRechargeProof`
  documented in `csp-app-1.md`.
- **Defaults and ranges:** grid capped at 4 slots (`GridSlot` indices 0-3,
  `ProofPreviewScreen.kt:113-146`).
- **Messages:** `proof.capture.title` "Recharge Proof" (`home_labels_hi_en.json:2094`);
  `proof.upload.failed_banner` "Photo could not be sent — check internet" (`:2146`);
  `proof.upload.failed_banner_generic` "Photo could not be sent — try again later" (`:2150`);
  `proof.upload.failed_title` "Photo is saved — try resending" (`:2154`) — states what happened to
  the photo, not the proof; `proof.upload.failed_subtitle` "This same photo can be resent... no need
  to retake" (`:2158`); `proof.preview.blur_warning` "Blurry or cropped photos may be rejected"
  (`:2102`); `proof.upload.retry` "Resend" (`:2162`); `proof.cta.submit_proof` "Send Proof" (`:2042`).
- **Failure and status screens; polling:** no polling; the error banner persists until the next
  submit attempt changes `proofSubmitError`; no retry limit enforced on this screen (limit, if any,
  lives in the ViewModel per `csp-app-1.md`).
- **Ends as:** action: CSP app: send ISP renewal proof

### Interface: CSP app — Recharge Proof, Fullscreen photo viewer
- **Reached from:** tapping the submitted proof photo on the status banner
  (`onProofPhotoClick` → `showProofFullscreen=true`, `TaskDrilldownScreen.kt:985-987`). Rendered at
  `:1605-1609`, gated on `task.rechargeProof != null` → `ProofFullscreenViewer.kt:38-43`.
- **Shows, and what decides it:** a swipeable pager over `task.rechargeProof.photos[].url`
  (`TaskDrilldownScreen.kt:1607`); pagination dots only when more than one photo
  (`ProofFullscreenViewer.kt:81-101`). No caption, status, or rejection-reason text on this screen.
- **Actions:** back arrow (top-left) → `onClose` → `showProofFullscreen=false`
  (`ProofFullscreenViewer.kt:65-78`, `TaskDrilldownScreen.kt:1608`). System back does the same via the
  screen-level `BackHandler` (`TaskDrilldownScreen.kt:301-303`). Swipe between photos only; no
  pinch-zoom, no share/download action.
- **Defaults and ranges:** opens at page 0 always — `initialPage` is never passed a non-default
  value at this call site (`TaskDrilldownScreen.kt:1606-1609`, default in
  `ProofFullscreenViewer.kt:40`).
- **Messages:** none — no label keys used on this screen.
- **Failure and status screens; polling:** none; a photo URL that fails to load shows whatever
  `AsyncImage` does by default (not configured here).
- **Ends as:** not design-level: shows the CSP its own sent photos; no status, no action

## Not this workflow
(none — all four candidates belong to this workflow.)

## Not read
- `ProofValidator` (`TaskDrilldownScreen.kt:357,360`) — gallery-picker validation (slot limit, image
  type, size) called from the host screen; not itself a screen and outside the candidate set, so not
  opened.

## Experiment arms / remote config
- None found. No experiment arm or remote-config value selects among these four screens; entry is
  deterministic from local overlay-visibility state and `task.rechargeProof?.state` (see `csp-app-1.md`
  for the state→banner mapping that triggers them).
