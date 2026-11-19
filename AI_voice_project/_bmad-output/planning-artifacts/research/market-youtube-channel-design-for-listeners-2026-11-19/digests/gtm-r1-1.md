# Digest: gtm r1

## Claims
- claim: YouTube’s banner guidelines set a minimum upload of 2048 x 1152 px at a 16:9 aspect ratio, a recommended size of 2560 x 1440 px especially for TV, and a maximum file size of 6 MB.
  source: https://support.google.com/youtube/answer/10456525?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: spec
  note: The page calls these recommendations “for your banner to render properly.” No publication date was shown on the page.
- claim: At the minimum banner size, the safe area for text and logos is 1235 x 338 px.
  source: https://support.google.com/youtube/answer/10456525?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: spec
  note: The page does not publish a second safe-area size for the 2560 x 1440 canvas.
- claim: The same banner image is used on computer, mobile, and TV, it displays differently by device, and it is cropped on certain views and devices; the Help page does not give separate mobile, desktop, or TV crop pixel sizes.
  source: https://support.google.com/youtube/answer/10456525?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: spec
  note: The page also says not to add shadows, borders, or frames.
- claim: A profile picture must be JPG, GIF, BMP, or PNG, must not be an animated GIF, must not exceed 15 MB, and is an image that renders at 98 x 98 px.
  source: https://support.google.com/youtube/answer/10456525?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: spec
  note: This page does not state a recommended upload pixel size such as 800 x 800.
- claim: The Data API returns channel thumbnails at 88 x 88 px (default), 240 x 240 px (medium), and 800 x 800 px (high), and says thumbnail images might be empty for a newly created channel for up to one day.
  source: https://developers.google.com/youtube/v3/docs/channels
  publisher: Google for Developers (YouTube Data API)
  pub_date: 2026-11
  accessed: 2026-11-19
  confidence: high
  class: spec
  note: Page footer says “Last updated 2026-11-16 UTC.” These are returned thumbnail renditions, not the upload rule on the Help page. The Help page’s render size is 98 x 98 px.
- claim: On the Data API, `brandingSettings.channel.title` has a maximum length of 30 characters.
  source: https://developers.google.com/youtube/v3/docs/channels
  publisher: Google for Developers (YouTube Data API)
  pub_date: 2026-11
  accessed: 2026-11-19
  confidence: high
  class: spec
  note: The YouTube Help profile page opened this run does not state a character limit for the channel name. `snippet.title` on the same API page also has no stated maximum.
- claim: A channel description has a maximum length of 1000 characters on both `snippet.description` and `brandingSettings.channel.description`.
  source: https://developers.google.com/youtube/v3/docs/channels
  publisher: Google for Developers (YouTube Data API)
  pub_date: 2026-11
  accessed: 2026-11-19
  confidence: high
  class: spec
  note: The Help profile page says the description is accessible in the channel header and must follow the Community Guidelines, and it does not restate the 1000-character cap.
- claim: The channel name must follow the Community Guidelines; it can be changed twice within a 14-day period; changing the name removes the verification badge; after a change it may take a few days to display across YouTube.
  source: https://support.google.com/youtube/answer/2657964?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: policy
  note: The same page says a handle can be changed twice within a 14-day period. Handle character rules were not on this page.
- claim: A channel can showcase up to 14 links on the Home tab; the first link is displayed in the profile section near the subscribe button, and the rest appear when the viewer opens more links.
  source: https://support.google.com/youtube/answer/2657964?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: spec
- claim: The Data API marks `brandingSettings.image` and its device-specific banner URL properties as deprecated, including sizes such as a mobile banner of 640 x 175 px; `bannerExternalUrl` is the property for the banner image YouTube uses to generate sizes.
  source: https://developers.google.com/youtube/v3/docs/channels
  publisher: Google for Developers (YouTube Data API)
  pub_date: 2026-11
  accessed: 2026-11-19
  confidence: high
  class: spec
  note: Those deprecated pixel sizes are not the current banner spec. The current spec is the Help page above.
- claim: A channel trailer is a preview for people who have not subscribed; by default ads do not show on it unless the video contains third-party claimed content; after a viewer watches it, it is not shown to that viewer again.
  source: https://support.google.com/youtube/answer/3219384?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: spec
  note: This page states no duration, resolution, aspect ratio, or file-type limit for the trailer or for a separate intro video.
- claim: `brandingSettings.channel.unsubscribedTrailer` is the video that plays in the featured-video module of the channel page’s browse view for unsubscribed viewers, and it must be a public or unlisted video owned by the channel; subscribed viewers may see a different video that highlights more recent channel activity.
  source: https://developers.google.com/youtube/v3/docs/channels
  publisher: Google for Developers (YouTube Data API)
  pub_date: 2026-11
  accessed: 2026-11-19
  confidence: high
  class: spec
  note: “Browse view” here is the channel page wording on the API page. It is not a statement about an analytics traffic source named Browse.
- claim: Returning subscribers can be shown a featured video added as a Spotlight section, and once a viewer watches that featured video it is not shown to them again.
  source: https://support.google.com/youtube/answer/3219384?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: spec
- claim: The channel Home tab can be turned on or off, can have up to 12 custom sections, and defaults to four sections named Short videos, Uploads, Created playlists, and Subscriptions you've made public.
  source: https://support.google.com/youtube/answer/3219384?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: spec
  note: Addable section types named on the page are For you, Videos, Playlists, Memberships, Channels, Top community clips, Effects, and Posts, in addition to Channel trailer and Spotlight.
- claim: The “For you” Home-tab section shows a mix of personalized content based on what that viewer has watched, and the channel can limit it to content posted within the last 12 months.
  source: https://support.google.com/youtube/answer/3219384?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: policy
- claim: “Top community clips” on the Home tab are publicly visible and organized by popularity and how recently the clip was uploaded; clips can be made by the channel or by viewers.
  source: https://support.google.com/youtube/answer/3219384?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: spec
- claim: Signed-in viewers see recommendations on the homepage as a personalized mix of recommendations, subscriptions, and news; the homepage is primarily a personalized surface, and homepage video recommendations primarily rely on watch history.
  source: https://support.google.com/youtube/answer/16089387?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: policy
  note: The page does not use the analytics label “Browse,” and it does not describe how a new channel is selected for the homepage.
- claim: Up Next appears while a viewer is watching a video and suggests videos based on the video being watched; the video currently playing is the main signal for what plays next.
  source: https://support.google.com/youtube/answer/16089387?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: policy
  note: The page says “Up Next,” not “Suggested.”
- claim: YouTube’s recommendation system compares a viewer’s habits with similar viewers and names these primary signals: watch history, search history, channel subscriptions, likes, dislikes, “Not interested,” “Don’t recommend channel,” and satisfaction surveys; it says the system learns from over 80 billion signals.
  source: https://support.google.com/youtube/answer/16089387?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: policy
  note: Subscriptions are described as a recommendation signal and as part of the signed-in homepage mix. The page does not describe a Subscriptions feed or notification delivery.
- claim: If watch history is off and there is no significant prior watch history, the homepage still shows the search bar and the left-side menu so the viewer can search, browse subscribed channels, and find trending videos in the Explore menu.
  source: https://support.google.com/youtube/answer/16089387?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: policy
- claim: Videos made with AI can be recommended as broadly as videos made without AI.
  source: https://support.google.com/youtube/answer/16089387?hl=en
  publisher: YouTube Help
  pub_date: unknown
  accessed: 2026-11-19
  confidence: high
  class: policy

## Leads
- Search ranking (relevance, engagement, quality; title, tags, description, and video content; watch time for a query; expertise, authoritativeness, and trustworthiness; search and watch history): https://support.google.com/youtube/answer/16090438?hl=en — seen in search results, not opened.
- Handle length and character rules: https://support.google.com/youtube/answer/11585688?hl=en — seen in search results, not opened. Do not treat the search snippet’s 3–30 character figure as a claim from this run.
- Viewer navigation (Home, Search, Subscriptions feed, Explore): https://support.google.com/youtube/answer/2398242 — seen in search results, not opened.
- What happens after subscribe: https://support.google.com/youtube/answer/4489286 — seen in search results, not opened.
- A second recommendations article: https://support.google.com/youtube/answer/16533387?hl=en — seen in search results, not opened.
- Channel-banner upload method on the Data API (search snippet restated 2048 x 1152 minimum and 2560 x 1440 recommended): https://developers.google.com/youtube/v3/docs/channelBanners — not opened.
- YouTube Blog culture reports dated in the search snippets as Sep 10, 2026 and Oct 20, 2026 are about mainstream culture and generative video, not upload cadence or new-channel growth: https://blog.youtube/culture-and-trends/youtube-culture-trends-modern-mainstream-research/ and https://blog.youtube/culture-and-trends/youtube-generative-ai-video-creativity-report/ — not opened, so no numbers from them are claimed.

## Looked for and could not find
- A current YouTube Help pixel crop for mobile versus desktop versus TV banners. The live Help page only gives the 1235 x 338 safe area at the minimum upload size and says the image is cropped by view and device. Device-specific banner sizes on the Data API are marked deprecated.
- A channel-name character limit on the YouTube Help profile page. The 30-character maximum is only on the Data API title field opened this run.
- A recommended profile-picture upload resolution on YouTube Help beyond the 98 x 98 render size and the 15 MB file cap.
- An official duration, resolution, or file spec for a channel trailer or a separate intro video.
- Official text, on a page opened this run, that uses the analytics names Browse and Suggested, or that explains notifications for new videos.
- A YouTube Help checklist that says what a new channel must set up before it can be discovered. The opened pages describe how to set the name, description, picture, banner, links, Home tab, trailer, and featured video. They do not state a discovery prerequisite.
- A posting-cadence or new-channel growth benchmark from a credible publisher with a publication date on or after 2025-11. The query “YouTube culture trends report 2026” returned YouTube culture reports, and those articles were not opened because the snippets were not about cadence or new-channel growth. No quantitative growth claim is made.

## Sources read
Count: 5

1. https://support.google.com/youtube/answer/10456525?hl=en
2. https://support.google.com/youtube/answer/2657964?hl=en
3. https://developers.google.com/youtube/v3/docs/channels
4. https://support.google.com/youtube/answer/3219384?hl=en
5. https://support.google.com/youtube/answer/16089387?hl=en
