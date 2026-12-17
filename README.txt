PARIWAR MART WEBSITE UPDATE

Files:
- index.html: updated landing page with logo, timings, and live closure notice
- logo.png: your uploaded Pariwar Mart logo
- status.json: shared shop status (starts as open)

UPLOAD TO YOUR EXISTING GITHUB REPOSITORY
1. Open https://github.com/shoppariwarmart-dotcom/pariwar-mart-links
2. Upload/replace index.html.
3. Upload logo.png.
4. Upload status.json.
5. Commit the changes to the main branch.
6. Keep the existing GitHub Pages URL. Your existing printed QR code will continue to point to the same URL.

EMERGENCY CLOSURE CONTROL
The landing page is static, so a button cannot safely change the status for every visitor by itself.
The small "Owner: Emergency closure settings" link at the bottom opens the GitHub editor for status.json. Sign in to GitHub, edit the file, and commit:
- To close: set "closed": true
- To reopen: set "closed": false
You can change the message too. Example:
{
  "closed": true,
  "message": "Shop temporarily closed today due to an emergency. Please contact us on WhatsApp."
}
Visitors' pages check the shared status about every 30 seconds. GitHub Pages may take a short time to publish committed changes.
Do not share your GitHub login with anyone.
