# Today's app, from the screenshot repos
> **In plain words** · How the agent shows today's app: real screenshots, copied unchanged, never drawn.

Pass this file in full to the code-truth agent at step 4. It adds one output to that lane's contract; everything else in the lane holds.

- **The repos.** Customer `wiom-tech/customer-app-screenshots`, CSP `wiom-tech/csp-app-screenshots`, branch `main`, cloned in `design-runs/_repos/`, commit recorded. They hold Maestro end-to-end runs: one folder per flow, one PNG per step (`step-<nnn>-<command>[-<target>].png`) and `final.png`. There is no index: find flows by folder and step names, then open the images. A Technician App screen has no screenshot repo: say so.
- **Pick the settled frame.** The step after the screen has finished loading (after `waitForAnimationToEnd`, or the `assertCondition` naming one of its elements). Never a loading skeleton, a permission dialog or a frame mid-animation, unless that state is the point. Names, numbers and addresses on screen are test data.
- **Copy, never change.** Each chosen PNG goes byte for byte to `<run>/today/<screen-id>.png`. Never crop, resize, retouch or draw on it: the concept page draws its notes on top, in the browser.
- **TODAY.md.** One section per screen: what it is for the customer, the source line `` `today/<id>.png` ← `<repo>@<commit>:<folder>/<file>.png` ``, and what the code at the recorded app commit says the screen does (file:line). If the code and the capture disagree, say so; the code wins for what the app does today.
- **A screen no run shows** is `NOT CAPTURED` with the flows searched. It is described in words on the page, never drawn.
- **Scope.** Only the screens the problem's journey passes through today, and the entry points to it. Usually 3 to 10.
