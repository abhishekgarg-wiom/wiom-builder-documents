# Light mode (parked)
> **In plain words** · A faster path for small problems, set aside on 2026-12-09 by the owner ("let's have the full mode as of now, we will improve later"). Not in use: the agent always runs Full mode.

**What it was:** for small problems (about 5 screens or fewer, no money ask, no OS rule change): one concept plus 2 to 4 directions dropped with why, one combined check helper (job, number that moves first, gaps, values), a persona paragraph from the canon instead of the lane, 1 or 2 drafts, about 30 to 45 minutes. The decider could switch to Full at any time.

**What still supports it:** `conceptcheck.py` accepts `"mode": "light"` (one concept, 1 to 2 drafts, at least 2 directions dropped); `build_concept_page.py` words the page for one concept; the example is `examples/netbox-return-light/`.

**Open question before bringing it back:** one concept plus the dropped list, or two short concepts? A one-concept page risks anchoring on the first idea; a forced second concept on a small problem is often weak.
