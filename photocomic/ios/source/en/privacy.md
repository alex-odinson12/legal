# PhotoComic Privacy Policy

Effective date: December 22, 2026

PhotoComic turns photos of people you choose into an illustrated comic book. This policy explains what data the app and our server handle, why, who receives it, how long it is kept and how you can delete it.

PhotoComic is published by Ilia Zhiganov ("we", "us"). Contact: quicklysearch.bot@gmail.com

## 1. The short version

- You do not create an account. We do not ask for your name, email address or phone number in the app.
- Your photos and the hero names you enter are sent only after you agree on the consent screen. They go through our server to fal.ai, where automatic safety checks run and an image model from Google draws the pages.
- We do not store your photos or the drawn pages on our server. When you delete a book, we ask fal.ai to delete its files; in any case files at fal.ai are set to expire about a day after they are created.
- We use Adapty for subscriptions and Mixpanel (hosted in the EU) for app usage statistics. We do not use your advertising identifier, show ads or sell your data.
- In Settings you can withdraw consent and delete your data.

## 2. What we collect and why

**Photos and hero names.** When you make a book, you pick a photo from your library and type the hero's name. Before a photo leaves your iPhone, the app resizes it and removes its metadata, such as location. A check that the photo shows one face runs on your iPhone and sends nothing. The photo and name are used for safety checks and to create your book; the name appears in the title on the cover. We also receive the story you chose and the book language, which follows the language of the app.

**Safety checks.** Names, photos and drawn pages are checked automatically for inappropriate content. The checks can make mistakes. If our server refuses a name because it contains a blocked word, or a photo because of inappropriate content, we keep a record of the refusal, without the photo or the name itself, to prevent repeated misuse.

**Your books.** Our server keeps a record of each book: the story, language, hero name and role, and the drawing status. The finished pages are downloaded to your iPhone and kept there. If you share a book as a PDF, it goes to the destination you choose.

**Identifiers and device checks.** Because there are no accounts, the app creates a random installation identifier and our server creates an anonymous identifier for your installation. To protect paid features from abuse, the app uses Apple's App Attest (a check that requests come from a genuine copy of the app on a real device) and Apple's DeviceCheck (to allow one free page per device, including after reinstalling). If you allow notifications, we receive a notification token to tell you when a book is ready.

**Purchases.** Payment is handled by Apple; we never see your card details. Adapty receives your purchase and subscription information, and our server keeps subscription records to count how many books your plan includes.

**Usage and diagnostic data.** The app sends Mixpanel events about how the app is used, for example that a screen was shown, a book was started or finished, a purchase succeeded, or an error occurred (as an error code), along with approximate durations, app version, device model, iOS version, language and region settings. These events do not contain your photos, hero names, page images or report comments. Location by IP address is turned off in Mixpanel. Adapty receives device information (such as model, iOS version, language, time zone and a vendor identifier) and, for measuring Apple Ads campaigns, Apple's attribution token.

**Reports and support.** If you report a page, we receive the book ID, the page number, the reason you chose and an optional comment. If you email us, we receive your email address and message.

**IP address.** Our server uses your IP address to limit how often requests can be made; these counters are deleted within about two hours. Our hosting provider and the services your iPhone connects to directly receive your IP address as part of the connection.

We use this data to provide the app, process purchases, prevent abuse and fraud, review reports, answer support requests and understand how the app is used. We do not use your data to target ads, and we do not track you across other companies' apps or websites. Apple Ads attribution is used only to measure our own campaigns.

## 3. Who receives your data

| Recipient | What | Why |
|---|---|---|
| fal.ai, with an image model from Google | photos, hero names, the chosen story and book language, and the drawn pages | safety checks and drawing the pages |
| Apple | device checks, notification tokens and the book-ready notification, purchases | App Attest, DeviceCheck, push notifications, payments |
| Adapty | purchases and subscriptions, paywall views, device information, Apple Ads attribution token, our anonymous identifier and the usage-statistics identifier | subscriptions and purchase analytics |
| Mixpanel (EU data residency) | usage and diagnostic events, device information, purchase and subscription events (sent by Adapty) | app usage statistics |
| Cloudflare | all data our server handles | hosting our server and database |
| Telegram | a notice that a report was filed, with its reason and page number (no photos, names or comments) | alerting our team about reports |

We do not sell or rent your data. We may disclose data if required by law.

## 4. Where and how long data is kept

**On our server** (hosted by Cloudflare) we do not store your photos or the drawn pages. We keep:
- book records, including hero names, until you delete the book or use Delete my data;
- subscription and purchase records, report records (including your comment) and security records (anonymous identifiers, device-check keys, blocks) for as long as needed to provide subscriptions, review reports and prevent abuse;
- records of refused names and photos for about 30 days;
- request-rate counters with your IP address for about two hours.

**At fal.ai** photos and drawn pages are kept only to check, make and deliver your book. When you delete a book or withdraw consent, we ask fal.ai to delete the files. In any case, files at fal.ai are set to expire about a day after they are created.

**On your iPhone** your books and pages stay until you delete them. Hero photos are removed from the device about 7 days after a book is finished (the next time you open the app), or earlier when you withdraw consent or delete the book. Book files are protected by iOS file encryption and are excluded from iCloud and computer backups.

**Adapty and Mixpanel** keep data under their own retention policies.

## 5. Your choices

**Withdraw consent** (Settings → Privacy → Withdraw consent). The app does not start new photo uploads until you agree again and deletes the hero photos it saved on your iPhone. Our server stops drawing that has not started yet, discards late results, asks fal.ai to delete the files and removes your notification token. A drawing step already in progress may finish before it is discarded. Your books stay until you delete them.

**Delete my data** (Settings → Privacy → Delete my data). Deletes all books and photos on your iPhone and asks our server to delete your books (including hero names) and your consent; this needs an internet connection and is retried until the server confirms. It also removes your notification token from our server, detaches your subscription from this installation, and resets the installation identifiers our server uses and the identifier used for usage statistics. Delete my data does not cancel your Apple subscription; cancel it in Manage subscription. Records we keep for subscriptions, reports and abuse prevention, and data held by Adapty and Mixpanel, are not deleted by this button; to request their deletion, email us.

**Notifications** can be turned off at any time in iOS Settings.

**Requests by email.** You can ask us to access or delete your data at quicklysearch.bot@gmail.com. Because there are no accounts, we will tell you what information we need to find your data.

Depending on where you live, you may have other rights, such as to access or correct your data, to object to processing or to complain to a data protection authority. We process data to provide the service you asked for, with your consent (sending photos for safety checks and drawing), and for our legitimate interests in preventing abuse and understanding how the app is used.

## 6. AI-generated content and reports

The pages are drawn by an AI model and may contain mistakes or unexpected content. Only use photos of people who agreed, and photos of a child only if you are their parent or legal guardian.

Every drawn page, including the free first page, has a Report button. Choose a reason and, if you like, add a comment. A person on our team reviews every report. We may turn off book creation when names or photos are repeatedly refused by our automatic checks or a report is confirmed; the block may also be recorded with Apple's DeviceCheck for that device, so it can stay after reinstalling.

## 7. Age

PhotoComic is for people 18 and older. Before photos are sent, you confirm that you are 18 or older. The app is not directed at children.

## 8. International transfers

Our service providers may process your data in countries other than yours, including the United States. Mixpanel stores app usage data in the EU.

## 9. Security

Data is sent over encrypted connections. Paid features require Apple's App Attest check. No method of storage or transmission is completely secure.

## 10. Changes

We will update this policy when the app's data practices change and show the new effective date above. If a change affects who receives your photos or what is done with them, the app will ask for your consent again before sending photos.

## 11. Contact

Ilia Zhiganov
quicklysearch.bot@gmail.com
