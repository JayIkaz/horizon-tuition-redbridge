# Open items

Known gaps and deferred work. Remove an item when the release that closes it
ships. Last reviewed 2026-12-30.

## Release standard
- **First pull request.** This repository previously updated only through
  drag-and-drop zip uploads in the GitHub web UI. From this release on,
  changes go through pull requests and the checks in `docs/release-standard.md`
  instead; the old upload method skips those checks and should not be used
  for ordinary changes. A previous upload this way once flattened the folder
  structure and overwrote `CNAME` with HTML, which is exactly what the link
  check now catches automatically.

## Analytics
- **Decision, 2026-12-30: no analytics on this site for now.** The question it
  was meant to answer is how many people arrive from the African News Feed
  adverts. The ICO counts measuring advert campaigns as an advertising purpose,
  so analytics that store or read information on a visitor's device for it need
  consent, even without cookies
  (https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/how-do-the-rules-apply-to-online-advertising/).
  A consent banner on a small site costs more than the count is worth.
- **Count advert clicks on African News Feed instead.** Link the adverts through
  a redirect on its own server that adds one to a daily total per advert and
  keeps no visitor data. Not built. Until then, advert clicks are not counted.
- **Ask about the adverts on the enquiry forms.** Add "African News Feed" to
  "How did you hear about us?" on the contact and registration pages. This
  counts enquiries, which matter more than visits. Not done.
- **If analytics are reconsidered,** note that the advert links send no referrer,
  so the tool must read the `utm_` tags already on them. Update the privacy
  policy in the same pull request.

## Privacy
- **Web3Forms transfer paperwork.** Web3Forms is run from India. Its agreement
  (https://web3forms.com/dpa) says the UK transfer addendum has to be completed
  separately. Confirm whether this has been done.
- **Web3Forms retention.** The default is three years, and it can be shortened
  for each form. Choose a period, set it in the dashboard, and update the
  privacy policy if it changes.
- **Gaps in the privacy policy.** It does not give the lawful basis for using
  the data, how long the centre itself keeps it, or the right to complain to the
  ICO. The centre has to decide the first two.

## Registration page
- **No confirmation after sending.** The form returns to `/registration/?sent=1`,
  but `assets/script.js` looks for `contact-form-wrap` and this page uses
  `reg-form-wrap`. Parents see the empty form again and may send it twice. The
  contact page works.

## Hosting
- **Old Vercel project.** `horizon-tuition-redbridge` in the Aukizan team is
  still there. It has no custom domain and last deployed in September 2026. The
  live site is on GitHub Pages and does not use it. The owner needs to delete it
  in the Vercel dashboard.
