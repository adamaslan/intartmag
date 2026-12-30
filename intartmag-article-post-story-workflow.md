# @intartmag Article + Post + Story Workflow

Turn an artwork photo + a photo of its wall label / caption into three things, in this order:

1. An **Instagram feed post** on **@intartmag** (International Art Magazine)
2. An **Instagram Story** with the same tags
3. A **website article** on the intartmag site, with a **card on the landing page** linking to it

Everyone connected to the work gets tagged — and every tag is verified as the real account.

Worked example (2026-12-28): John Baldessari, *Penguin*, 2018, at Art Basel Miami Beach with Sprüth Magers.
- Post: https://www.instagram.com/p/DhgbcQ9E9VW/
- Article: `pages/john-baldessari-penguin-art-basel-miami.html` in the `adamaslan/intartmag` GitHub repo
- Landing card: top of `index.html` in the same repo

---

## Inputs

Adam provides:

1. **Artwork photo** — the image that will be posted.
2. **Label photo** — a photo of the wall text / caption card.
3. **Context** — where it was seen, e.g. "Miami Art Basel".

If any of these are missing, ask for them before drafting. Do not invent artwork details.

---

# Part 1 — Instagram feed post

## Step 1 — Read the label

Transcribe the label exactly before writing anything:

- Artist
- Title, year
- Medium / materials
- Dimensions (metric and imperial, if both are shown)
- Edition, if shown
- Gallery / presenter named on the label

Example transcription:

> John Baldessari
> *Penguin*, 2018
> Polyurethane, stainless steel, acrylic, epoxy resin, paint
> 200.7 × 73.7 × 81.3 cm | 79 × 29 × 32 inches
> Edition of 3 + 2 AP
> Sprüth Magers

Show Adam the transcription so a misread can be caught early.

## Step 2 — Draft the feed caption

Structure:

```text
<Short, human hook> <emoji that fits the work>

<Artist> (@<artist-or-foundation>), <Title>, <Year>, at @<fair> <City/edition> with @<gallery>.

<Medium>
<Dimensions>
<Edition, if any>

#<FairHashtag> #<ArtistHashtag> #ContemporaryArt #Sculpture
```

Rules:

- Keep it factual. Every claim comes from the label or from Adam.
- 3–5 hashtags, on one line after the caption.
- Use the artwork photo only for the feed post — not the label photo — unless Adam asks for a carousel.
- Show Adam the **exact** caption and media, and get approval before publishing. A changed caption, crop, or account needs fresh approval.
- If several Instagram accounts are linked, ask which account to post to. Never pick one arbitrarily. For art coverage the default candidate is @intartmag, but confirm.

## Step 3 — Tag everyone connected to the photo

Identify everyone connected to the work:

- [ ] Artist — or the artist's estate / family foundation if the artist has no official account
- [ ] Gallery / presenter named on the label
- [ ] Fair / event (e.g. Art Basel)
- [ ] Venue, curator, or collaborator, if Adam names them or the label does

### Verify every handle — do not guess

This is the step that went wrong in the worked example, so it is mandatory:

1. Search Instagram for each name.
2. **Open the profile of the candidate handle** and check:
   - Is it verified / a business account?
   - Does the bio describe the actual gallery, artist, or fair?
   - Follower count and post count — does it look like the real institution?
   - Does it link to the official website / email domain?
3. **Watch for umlauts and transliteration.** German names often spell `ü` as `ue` in handles.
   - ❌ `@spruthmagers` — personal account, 5 followers, 0 posts
   - ✅ `@spruethmagers` — verified, "Contemporary Art Gallery since 1983 — Berlin | London | Los Angeles | New York…", 168k+ followers
4. If the intended account is still unclear after checking, show Adam the candidates (username + full name) and let him choose. Never guess a username.

Verified tags from the worked example:

| Role | Handle |
|---|---|
| Artist's foundation | `@johnbaldessarifamilyfoundation` |
| Gallery | `@spruethmagers` |
| Fair | `@artbasel` |

Add the tags to the caption text. Show Adam the updated caption and get approval before editing a live post.

### Also tag the photo itself, and add a location

Caption mentions alone do not put the post in a gallery's or fair's tagged grid, and they do not help people browsing the venue find it. So, with the same verified handles:

- [ ] Add every verified account as a **photo tag** on the feed image (not just a caption mention), placed where it does not cover the artwork.
- [ ] Add a **location tag** for the fair / venue (e.g. Art Basel Miami Beach), verified as the real venue listing.
- [ ] Read the published post back and confirm `tagged_users` and location are actually set — the 2026-12-28 Penguin post had caption mentions only, no photo tags and no location, and its first ~2.5 hours reached only existing followers.

## Step 4 — Publish the feed post

1. Publish the approved photo + caption to the approved account.
2. Read the post back after publishing and confirm the caption stored matches what was approved.
3. Send Adam the live post link. Keep the link — the article in Part 3 links back to it.

Never retry a publish automatically — a failed or uncertain attempt may already have posted. Check first.

---

# Part 2 — Instagram Story

## Step 5 — Post a Story with the same tags (template, approved 2026-12-29)

Use the saved template — do not redesign it each time:
`intartmag-story-template.py` (next to this file; also in `adamaslan/intartmag`).

```bash
python3 intartmag-story-template.py ARTWORK.jpg OUT.jpg \
  "<Hook line>" "<Artist> — <Title> (<Year>) · <Fair>" @tag1 @tag2 ...
```

Template spec (from Adam's 2026-12-29 revisions on *66 Books*):

- 1080×1920 canvas; blurred, darkened artwork as background; artwork centered, not covered by text.
- **Top:** exactly two wide lines, black text on white pills, fully visible:
  hook line, then `Artist — Title (Year) · Fair`. Fewer lines, wider captions.
- **Bottom:** every verified tag from Step 3, same white-pill/black-text style as the top
  (top and bottom match), black `@` (never orange), clean and ~33% smaller than native
  mention stickers. Keep all tags — do not trim to fewer.
- **No site/link tag** unless Adam asks for one.
- Note: at this size tags are printed on the image, not tappable mention stickers
  (the CLI locks native mention scale to 1). All tags remain tappable photo tags +
  caption mentions in the feed post. If Adam wants tappable Story mentions instead,
  use native `monotone` mention stickers (black @) and accept the larger size.

### Reproduction prompt

> Make the @intartmag Story from the template in
> `intartmag-article-post-story-workflow.md` Part 2: run
> `intartmag-story-template.py` with the edited artwork photo, a one-line hook,
> `Artist — Title (Year) · Fair`, and every verified tag. Two wide white pills
> on top, smaller matching white tag pills with black @ at the bottom, no site
> tag. Show me the draft before scheduling/publishing.

1. Render the draft with the template, show it to Adam, get approval.
2. Publish/schedule at the time Adam set, then send him the live Story link.

---

# Part 3 — Website article + landing-page card

The site lives in the GitHub repo **`adamaslan/intartmag`** (branch `main`). Articles are static HTML files in `pages/`; the landing page is `index.html`, a feed of cards. Push with the GitHub connector (`github push-files`, account `adamaslan`) and read the files back from GitHub to verify. The live site updates when it deploys from the repo — say so plainly if deployment is not confirmed.

## Step 6 — Research the article

The article is based on the Instagram post, so start from the label transcription and the live post. Then research and verify, from real sources, the three histories the article needs:

1. **The artist** — life dates, movement, defining works/gestures, teaching or influence.
2. **The fair / event** — when and where it was founded, when the local edition started, why it matters.
3. **The gallery** — when and by whom it was founded, its program, its history with this artist.

Do not write history from memory alone. Check dates and names against sources, and keep every claim traceable. If a fact cannot be verified, leave it out.

## Step 7 — Write the article (3 paragraphs)

Structure — exactly the shape Adam asked for in the worked example:

- **Title:** a hook + the facts, e.g. "A Penguin in Miami: John Baldessari at Art Basel Miami Beach"
- **Byline:** By Adam Aslan
- **Photo** with a caption giving artist, title, year, medium, dimensions, edition, gallery, fair, and photo credit.
- **Paragraph 1 — the artist.** History and defining work, then this piece: what it is, when it was made, and how it carries the artist's ideas.
- **Paragraph 2 — the fair.** The fair's history, how the local edition came to be, and how the setting frames the work.
- **Paragraph 3 — the gallery.** A bit about the gallery: founding, founders, program, and its connection to the artist. End by tying the three histories together.
- **Closing link** to the original @intartmag Instagram post.

Voice: magazine, not press release. Specific, dry where the work is dry, no invented quotes, no prices unless Adam provides them.

## Step 8 — Build the article page

1. Start from `pages/article-template.html` in the repo — same head, navbar, top-header, section structure and footer as the other articles. Do not invent a new layout.
2. Set the `<title>` to "<Article title> | International Art Magazine" and write a real meta description for this article.
3. Save as `pages/<artist>-<work>-<fair-or-place>.html` (lowercase, hyphens), e.g. `pages/john-baldessari-penguin-art-basel-miami.html`. Check the path does not already exist in the repo before creating it.
4. Image: put the artwork photo in `images/` and reference it as `../images/<file>`, with descriptive `alt` text and the caption from Step 7.
   - Note: the GitHub connector's snapshot push is UTF-8 text only, so a binary JPEG cannot be pushed that way. Workaround used in the worked example: resize the photo (max ~1400px tall, JPEG quality ~72) and embed it as a base64 data URI inside an SVG file, e.g. `images/john-baldessari-penguin.svg`, referenced like any other image. If a real binary upload route is available, prefer a plain `.jpg` in `images/` like the other articles use.

## Step 9 — Add the landing-page card

In `index.html`, cards are `<div class="section">` blocks inside `<div class="section_content">`, newest first. Add the new card at the **top** of `section_content`, matching the others:

```html
<div class="section">
  <div class="post-header">
    <h1><Article title></h1>
    <p>By Adam Aslan</p>
  </div>
  <article>
    <figure>
      <img src="./images/<file>" alt="<Artist, Title, Year, at Fair with Gallery>" loading="eager" decoding="async" width="<w>" height="<h>">
      <figcaption><Artist>, <em>Title</em>, Year, presented by <Gallery> at <Fair>. Photo by Adam Aslan</figcaption>
    </figure>
    <p><2–3 sentence teaser: the hook, the work, and what the article covers.></p>
    <p><a href="./pages/<article-file>.html">Read about <short description></a></p>
  </article>
</div>
```

Rules:

- Edit the current `index.html` from the repo — download it fresh, insert the card, and change nothing else. Check the repo head has not moved since the download before pushing.
- The card link must point to the new article file exactly.
- Keep the teaser honest and short; it is not a fourth paragraph of the article.

## Step 10 — Push and verify

1. Push the article page, the image, and the edited `index.html` to `adamaslan/intartmag` on `main` in one commit, e.g. "Add <Artist> <Work> article and landing card".
2. Read the article and `index.html` back from GitHub and confirm: title present, card link present, image path correct.
3. Send Adam the GitHub links to the article and the repo. Note that the live site shows it once deployed from the repo, unless deployment is confirmed.
4. If a push fails or its outcome is uncertain, check the repo state before retrying — the first attempt may have succeeded.

---

## Fix mistakes fast

- **Wrong tag in a feed caption:** edit the caption with the corrected, verified handle, then read the post back to confirm.
- **Wrong tag in a Story:** Stories cannot be edited in place.
  1. Archive the wrong Story.
  2. Render a corrected draft and get approval.
  3. Post the corrected Story and send the new link.
- **Wrong fact in the article or card:** fix it in the repo with a new commit, read it back, and tell Adam what changed. Fix the card teaser too if it repeats the error.
- Apologize plainly, say what was wrong and what it is now. Do not quietly swap tags or facts.

## Checklist

### Post
- [ ] Label transcribed and shown to Adam
- [ ] Exact caption + photo approved
- [ ] Account confirmed (default candidate: @intartmag)
- [ ] Artist / foundation handle verified from its profile
- [ ] Gallery handle verified from its profile (check umlaut spelling)
- [ ] Fair / event handle verified from its profile
- [ ] Photo tags added for every verified account (not caption mentions only)
- [ ] Location tag added for the fair / venue
- [ ] Feed post published, read back (caption, photo tags, location), link sent and saved for the article

### Story
- [ ] Story draft approved
- [ ] Story published with all mention tags, link sent

### Article + card
- [ ] Artist, fair and gallery histories researched and verified from sources
- [ ] Article written: 3 paragraphs (artist / fair / gallery), photo + full caption, link to the Instagram post
- [ ] Article page built from `pages/article-template.html`, saved under `pages/` with a clear slug
- [ ] Landing card added at the top of `index.html`, same style as the others, linking to the article
- [ ] Article, image and `index.html` pushed to `adamaslan/intartmag` and read back from GitHub
- [ ] Adam sent the links; deployment status stated plainly
- [ ] Any correction applied to **all three**: post, Story, and article/card
