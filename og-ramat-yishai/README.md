# Link preview image: Claude Code course in Ramat Yishai

`og-image.jpg` (1200×630) replaces `assets/hila.jpg` as the link preview of
https://leadshift-claude-code-course.vercel.app/

## Installing it on the site
1. Copy `og-image.jpg` into the site's `assets/` folder.
2. In the `<head>` of `index.html`, replace the line:
   ```html
   <meta property="og:image" content="https://leadshift-claude-code-course.vercel.app/assets/hila.jpg">
   ```
   with:
   ```html
   <meta property="og:image" content="https://leadshift-claude-code-course.vercel.app/assets/og-image.jpg?v=2">
   <meta property="og:image:width" content="1200">
   <meta property="og:image:height" content="630">
   <meta property="og:image:alt" content="קורס Claude Code פרונטלי לבעלי עסקים ב-Open Valley, רמת ישי. פתיחה 29.12">
   <meta name="twitter:image" content="https://leadshift-claude-code-course.vercel.app/assets/og-image.jpg?v=2">
   ```
3. Deploy, then go to https://developers.facebook.com/tools/debug/ , paste the address and click "Scrape Again"
   so Facebook and WhatsApp drop the old image.

`og.html` is the image source (render at 1200×630 to update it).
