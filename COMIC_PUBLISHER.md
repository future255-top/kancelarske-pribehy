# Comic Publisher 1.0

Daily production starts at 07:15 Europe/Bratislava. Generate and visually review 3–5 original Slovak comic pages. Never publish confidential company data or identifiable colleagues without permission.

## Publication contract
- Use date-based immutable episode paths `episodes/YYYY-MM-DD/`.
- Encode pages as WebP, PDF optional; PDF and total published episode assets each must be <= 5,000,000 bytes. Check actual bytes and readability.
- Upload binary assets using GitHub create_blob with base64 encoding, then create_tree based on current main tree, create_commit with current main parent, and update_ref without force. Do not overwrite an existing episode silently.
- Preserve existing homepage and reader; integrate archive only after testing. Each episode needs title, date, genre, description, ordered page paths and stable episode URL.
- Verify deployed episode URL and all page images, not merely commit success. Do not send email until verified.
- Send only to explicitly approved recipients via Gmail; use BCC for group distribution. Do not store addresses or secrets in public repository. Avoid duplicate delivery. Until recipient list and end-to-end test are approved, no new web-link mailing.
- On failure report exact stage and do not claim success. Existing PDF delivery remains separate until migration is approved.

Status: protocol only; runtime generation, binary transfer from scheduled execution, archive integration, deployment and mailing still require tests.
