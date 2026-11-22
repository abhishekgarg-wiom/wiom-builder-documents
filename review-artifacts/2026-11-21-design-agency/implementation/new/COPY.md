# Proposed Hindi copy — not final language acceptance

Primary scenario: existing final rating action, not a new installation workflow. Current code uses “होम पेज पर जाएँ” for a rating write followed by navigation. Proposed primary button “रेटिंग भेजें” names the action. No star preselected; keep “5 यानी अच्छा, 1 यानी बुरा”. A confirmed outcome says only the task record is complete.

| Meaning / eligibility | Heading | Body / action |
|---|---|---|
| Local tap; delivery not confirmed | अभी पुष्टि नहीं मिली | अभी यह पता नहीं चला है कि आपका भेजा हुआ जवाब दर्ज हुआ या नहीं। दोबारा न भेजें। / स्थिति देखें |
| Actual server receipt, result pending | जवाब मिल गया है | दर्ज होने की पुष्टि अभी बाकी है। दोबारा भेजने की ज़रूरत नहीं है। / स्थिति देखें |
| Offline, outcome unknown | अभी स्थिति नहीं देख सकते | इंटरनेट से जुड़ने पर स्थिति देखें। आपका जवाब दर्ज हुआ या नहीं, अभी पता नहीं है। |
| Stale status | नई स्थिति नहीं मिली | पुरानी जानकारी से नतीजा तय नहीं कर सकते। दोबारा भेजने से पहले नई स्थिति देखें। |
| Status unavailable | स्थिति अभी उपलब्ध नहीं है | अभी दर्ज होने की पुष्टि नहीं कर सकते। कुछ देर बाद स्थिति देखें। |
| Unresolved/unrecognised response | पुष्टि अभी बाकी है | अभी नतीजा नहीं मिला। दोबारा न भेजें। स्थिति देखें या मदद लें। |
| Authoritative final rating/task outcome, no required task step | इंस्टॉल टास्क दर्ज हो गया | रेटिंग दर्ज हो गई है। इस टास्क में अब कोई कदम बाकी नहीं है। / टास्क पर जाएँ |
| Authoritative code outcome, rating still required | हैप्पी कोड दर्ज हो गया | इंस्टॉल टास्क में रेटिंग देना बाकी है। / रेटिंग दें only on supported authorized running route; reopened route conditional |
| Current reopened-rating access suppressed | Same required-step heading | यहाँ से रेटिंग अभी नहीं खोल सकते। आगे बढ़ने के लिए मदद लें। |
| Permission lost | अभी यह कदम नहीं कर सकते | इस टास्क पर आपकी अनुमति बदल गई है। दोबारा न भेजें। अपने भेजे जवाब के लिए मदद लें। |
| Reassigned | अब यह टास्क आपके पास नहीं है | अपने भेजे जवाब की पुष्टि के लिए मदद लें। दोबारा न भेजें। |
| Cancelled task | यह इंस्टॉल टास्क बंद है | इस टास्क पर अब आगे नहीं बढ़ सकते। पहले भेजे जवाब की जानकारी के लिए मदद लें। |
| Proven terminal rejection | जवाब स्वीकार नहीं हुआ | इस कोशिश पर आगे नहीं बढ़ सकते। कारण और अगला कदम जानने के लिए मदद लें। |

Use verified reason-specific rejection wording when backend supplies a safe reason and permitted remedy. Do not substitute this generic terminal case for correctable errors. Generic network failures remain unknown; no retry is offered without safe replay capability.

Persistent on-site guard in uncertain/required states: “कस्टमर के साथ ज़रूरी काम बाकी हो सकते हैं। स्क्रीन बंद करना वहाँ से जाने की पुष्टि नहीं है।” Close dialog: “भेजा हुआ जवाब रद्द नहीं होगा। कस्टमर के साथ बाकी ज़रूरी काम पूरे रखें। पुष्टि देखने के लिए यही टास्क खोलें।” Buttons: “स्क्रीन बंद करें”, “यहीं रहें”. This distinguishes screen navigation from departure; it is not new permission to leave.

Task-specific help: “इस टास्क के लिए मदद”; “Trust Line से बात करते समय बताएँ कि भेजे हुए जवाब की पुष्टि नहीं मिली है।” Existing route represented; prototype makes no call and promises no callback/time. Backend must ensure help/resolution remains authorized and available after reassignment/closure before real rollout.

Craft choices: short factual Hindi, no congratulation, blame, lottery, payment or service assurance. “जवाब” spans rating/code but should be comprehension-tested against explicitly naming “रेटिंग”. Hindi wording/Devanagari rendering and system-font fallback need language-owner review and low-cost Android field testing. No user comprehension test run.

## Revision2 additions

- Storage failure before dispatch: **जवाब अभी नहीं भेजा** — “इस फ़ोन पर जवाब सहेज नहीं पाए। रेटिंग यहीं है। सहेजने के बाद ही भेजेंगे।” Action: **सहेजकर भेजें**. No delivery occurs until persistence succeeds.
- Offline before delivery: **जवाब अभी नहीं भेजा** — “इंटरनेट नहीं है। रेटिंग इस फ़ोन पर सहेजी गई है। इंटरनेट आने पर भेजें।” Action sends the original unsent intent only when fake connectivity is restored.
- Confirmed result with newer status unavailable: “नई स्थिति अभी उपलब्ध नहीं है। पहले मिली पुष्टि यहाँ बनी रहेगी।”
- Stale information adds **आखिरी जानकारी: {projection timestamp}**. Prototype uses fictional fixture time labelled outside phone; production must use the server projection timestamp, not device age inference.
- Storage warning: “इस फ़ोन पर नई जानकारी सहेज नहीं पा रहे हैं। पहले भेजे जवाब को दोबारा न भेजें।” Blocked/unsent close dialogs explicitly distinguish unsaved rating from locally saved unsent rating.
- Happy-code neighbour now has no input or submit: **हैप्पी कोड की पुष्टि बाकी है** — “पहले भेजे हैप्पी कोड का नतीजा देखें। दोबारा कोड न भेजें।” Action: **स्थिति देखें**.

- Storage read failure: **पहले भेजे जवाब की जानकारी नहीं खुल रही** — “इस फ़ोन पर पिछली जानकारी अभी नहीं पढ़ सकते। दोबारा न भेजें। ऐप फिर खोलें या मदद लें।” Action: **ऐप फिर खोलें**. No fresh submit is shown.
