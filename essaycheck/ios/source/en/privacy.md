# Privacy Policy for EssayCheck

Effective date: {{EFFECTIVE_DATE}}. iPhone app EssayCheck.

## In short

- EssayCheck looks for matches between your essay and text published online, looks for signs of AI writing, and suggests grammar fixes for a passage you choose.
- To do that, your text has to leave your phone. It goes to our server and from there to one service, depending on the check: **Copyscape** for matches, **Quetext** for AI signs, **OpenAI** for grammar fixes (only the passage you select). The app asks you before the first check, and you can withdraw that permission in Settings.
- Our server does not keep your text in readable form. A result, which can contain sentences of your essay, waits there for up to 24 hours, encrypted with a key from your phone. The server keeps details of each check for about 90 days (time, type, word count, a one-way fingerprint of the text, cost, status) and a coded record of your subscription periods.
- Your essays, reports and history stay on your phone.
- There is no account: no name, no e-mail address, no password. There is no advertising and no tracking across apps or websites. We count how the app is used (Mixpanel), never with your text.
- EssayCheck is for people 18 and older.

## Who we are

EssayCheck is an independent app. In this policy "we" and "us" mean its developer. Write to us at **quicklysearch.bot@gmail.com**. That mailbox is hosted by Google, so an e-mail you send is stored on Google's systems together with your address and anything you attach.

## Your text: when it leaves your phone and where it goes

Nothing is sent while you type. The text is sent only when you start a check, and only if you have an active subscription or free trial and have agreed on the consent screen. Tapping Agree there also confirms that you are 18 or older.

| Check | What is sent | Who receives it |
|---|---|---|
| Matches | The whole text of the essay | Our server, then Copyscape |
| AI signs | The whole text of the essay | Our server, then Quetext |
| Grammar fix | Only the passage you selected (up to 1,200 words) | Our server, then OpenAI |

The services receive the text from our server, under our own account. They do not receive your name, your device identifiers, your Apple ID or your IP address. Quetext also receives a coded label we use to find the report again; only our server can link it to your check.

What each service does with the text, according to its own public terms as we read them on 9 December 2026:

- **Copyscape** (Indigo Stream Technologies). Its terms say that search text is "used only to run automated plagiarism searches" and is not given or sold to third parties. The terms give no retention period, and Copyscape offers us no way to delete a search.
- **Quetext.** Its privacy policy (section 6.1) allows Quetext to use submitted content to train its AI systems, and it keeps personal data "as long as necessary to provide the Services". We ask Quetext to delete the report as soon as our server has saved your result, and we retry if that fails; if it keeps failing, we are alerted and remove it by hand. We cannot confirm what Quetext keeps after that, for example in backups or in models already trained. Do not check a text you would not want Quetext to see.
- **OpenAI.** Under OpenAI's API terms, data sent through the API is not used to train its models by default. OpenAI keeps API requests for up to 30 days to detect abuse, and longer where the law requires it. We ask OpenAI not to store the response for later use.

## What our server keeps

Our server runs on Vercel (functions in the United States) and stores data in a Neon database (United States, East).

| What | Why | How long |
|---|---|---|
| Your text as you sent it | Only to pass it to the service | Not stored. It exists only in memory while the request runs |
| Your result (it can contain sentences of your essay, or the corrected passage) | To deliver it to your phone | Encrypted with a key created on your phone; the server cannot read it. Deleted when your phone confirms it received the result, and in any case after about 24 hours |
| Check details: time, type of check, word count, a SHA-256 fingerprint of the text, cost, status, a random request number, linked to the coded subscription record below | Limits of your plan, billing, avoiding a second charge for the same text, troubleshooting | 90 days after the check. The fingerprint and word count can stay until 90 days after the end of the plan period in which the check ran (up to about four months) |
| Word and check counts for each plan period | The limits of your plan | 90 days after the period ends |
| Subscription record: a keyed one-way code made from your App Store transaction, a code made from your Adapty profile, the product, the period dates and whether a payment was refunded | To know which plan is active and what it allows | No fixed end date at the moment. We intend to add automatic deletion |
| App Attest data: the public part of a key that Apple creates on your phone, Apple's attestation receipt for it, counters and recent check events | To make sure requests come from the real app | The key until 180 days after its last use; events 90 days |

A fingerprint cannot be turned back into your text. But someone who has exactly the same text could compute the same fingerprint and see that it was checked.

Our server does not write your text or your IP address to its logs. The request logs Vercel keeps for us, which can include IP addresses, are kept for 1 day. Neon keeps a restore history of changed and deleted data as part of its backups; on any Neon plan it is at most 30 days. Encrypted results can be in that history for that time; the key to read them stays on your phone.

## What stays on your phone

Your draft, your check history (the text you checked together with its report) and the record of a check that is still running are stored in the app's own storage. They are protected by iOS data protection and excluded from iCloud and computer backups. **Delete all data on this phone** in Settings removes them. It does not remove what our server keeps (see above).

The app also keeps small settings: the date, version and language of your consent, whether you have seen the introduction, and counters for App Attest. They stay until you delete the app; withdrawing consent removes the consent date. The Mixpanel and Adapty SDKs keep their own identifiers on the phone until you delete the app. Delete all data on this phone does not remove these settings or identifiers. To protect requests, the app keeps a key created by Apple's App Attest in the iPhone's Keychain; iOS can keep Keychain items after the app is deleted.

If you share a report, it goes wherever you choose in the share sheet.

## Subscriptions and payments

Subscriptions are sold and charged by Apple. We never see your card or your Apple ID.

We use **Adapty** to run the paywall and to know whether your subscription is active. The Adapty SDK in the app sends Adapty your purchases and subscription status from the App Store, a profile identifier and an installation identifier, the identifier Apple gives an app developer for your device (IDFV), the device model, iOS version, language, time zone, app version, a browser user-agent string, and when the paywall is shown. It starts when you first open the app. We have turned off the collection of IP addresses and of the advertising identifier in the Adapty SDK. Before each check our server asks Adapty, by that profile identifier, whether your subscription is active. Adapty processes this data on our behalf.

## Analytics

We use **Mixpanel**, with data stored in the European Union, to understand how the app is used. The app sends these events: steps of the introduction (which screen was reached, whether it was finished or skipped, which sample report was opened), consent decision (agreed or not, and the consent version), paywall shown, how long it took to load and closed (and where it was shown), purchase result (completed, pending, cancelled or failed, the plan and, for a failure, the error code), the plan shown after a purchase, restore started and its result, check started (type of check and a word-count range), check finished (type and outcome), grammar fix result (whether anything changed and whether words were used), report opened (type, outcome, and whether it opened by itself or from the history), which parts of a report were reached and what was tapped in it (for example a source link), whether all matches could be highlighted in your text, report shared, and an error code if linking the analytics identifier to Adapty fails. Each event carries the app version and build, device model, iOS version, screen size, the region and language set on the device, whether you have a subscription, and whether the app came from TestFlight or the App Store. The identifier is a random one created by the Mixpanel SDK on your phone; we also give it to Adapty, which sends subscription events (such as a trial started or renewed, with the product and price) to Mixpanel under it.

Analytics never contain your text or a report. We have turned off Mixpanel's use of your IP address to work out your location, and Mixpanel says it does not store IP addresses. Analytics start when you first open the app. To stop them, delete the app.

## No tracking

We do not track you across other companies' apps or websites, we do not show ads, and the app never asks for permission to track. The advertising identifier (IDFA) is not available to the app.

## Your choices

- **Don't agree.** If you tap Not now on the consent screen, nothing is sent and your text stays in the editor.
- **Withdraw consent.** Settings › Withdraw consent. No new text is sent until you agree again.
- **Delete what is on your phone.** Settings › Delete all data on this phone, or delete the app.
- **Cancel the subscription.** iPhone Settings › your name › Subscriptions, or Manage subscription in the app. Deleting the app does not cancel it.
- **Ask us.** Our server records carry no name or e-mail address, so we usually cannot tell which records are yours. Write to us and we will help as far as we can. You can also ask about access, correction, deletion or objection under the law that applies to you.

## Age

EssayCheck is for people 18 and older. Before your first check, the consent screen asks you to confirm that you are 18 or older: tapping Agree confirms it. The app does not ask for your date of birth and does not store a separate answer about your age. If you are under 18, please do not use the app.

## Changes

If we change who receives your text, what is done with it or how long it is kept, we will update this policy and ask for your consent again in the app before the next check.
