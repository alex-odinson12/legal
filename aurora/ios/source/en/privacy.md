# Privacy Policy for Aurora Borealis Forecast Alert

Effective date: {{EFFECTIVE_DATE}}. iPhone app Aurora Borealis Forecast Alert (shown as "Aurora" on the Home Screen).

## In short

- There is no account: the app does not ask for your name, e-mail address or a password.
- To check the sky, our server receives an **approximate area**, up to 35 miles (56 km) wide. It does not receive your exact location or the name of your place.
- To send alerts, our server keeps your areas, your alert settings and the address Apple uses to deliver notifications to your iPhone. It deletes them after about 91 days without contact from the app.
- **Adapty** receives purchase and device data, and **Mixpanel** receives events about how the app is used. Both start when you first open the app.
- There are no ads in the app and no tracking across other companies' apps or websites.

## Who we are

Aurora Borealis Forecast Alert is an independent app. In this policy "we" and "us" mean its developer. Write to us at **quicklysearch.bot@gmail.com**. That mailbox is hosted by Google, so an e-mail you send is stored on Google's systems together with your address and anything you attach.

## Your location

You choose where to watch: with **Use my location** or by searching for a city.

- **On your iPhone.** If you allow location, the app asks iOS for your position once each time you tap **Use my location**, and only while you use the app. It rounds the position to an area of half a degree of latitude and longitude, and does not save the original position. The name of the place stays on your iPhone.
- **At Apple.** To find the name and time zone of a place, the app uses Apple's location and map services. Apple receives the position being looked up or the city name you type. The map in the app also comes from Apple Maps.
- **On our server.** The only location data the app sends is the rounded area and its time zone, and only after you tap **Agree and continue**.

You can use the app without allowing location: choose a city instead.

## What our server keeps

Our server runs on **Cloudflare**, which stores this data for us. If you only look at the answer for your sky, the server uses your area to reply and keeps no record of your iPhone. Once you turn on alerts or subscribe, it keeps a record:

- a random identifier created by the app, and a scrambled form (hash) of the secret that protects the record;
- up to three areas, with their time zones and a random label for each;
- your alert settings;
- the Apple notification address (push token) of your iPhone, until you turn notifications off and open the app again;
- whether you have Premium and until when;
- when the record was created and changed, and the last day the app was in contact.

It also keeps a list of your alerts, sent or held back because of clouds: the time, the area, the strength of the aurora, the clouds and whether Apple accepted the notification.

**Notifications** are delivered by Apple. We send Apple the type and strength of the alert, where in the sky to look, the clouds, the time and a random label for the place, but not your area or the name of your place. Your iPhone adds the name itself.

**Cloud data.** Our server asks MET Norway for clouds in the rounded area. The request comes from our server, not from your iPhone, and says nothing about who asked. The answer is kept for a few days without a link to any iPhone. Aurora data comes from NOAA as files for the whole planet.

**IP address.** Cloudflare handles the IP address of your connection to deliver the data. To limit abuse, our server counts requests using a scrambled form of the address. It does not store the address itself. It also counts some requests by the random identifier of your iPhone. The counters are deleted within a few hours.

## Purchases and Adapty

Purchases are sold and charged by Apple. We never see your card number. When you buy, the app also gives Apple the random identifier described above, so that the purchase can be matched to your iPhone.

We use **Adapty** to show the purchase screen and to know whether you have Premium. Adapty processes this data on our behalf. The Adapty software in the app starts when you open the app and sends Adapty:

- your purchases and subscription status from the App Store;
- the random identifier of your iPhone described above, a profile identifier, an installation identifier, and the identifier Apple gives an app developer for your device (IDFV);
- the identifier Mixpanel uses for this installation;
- device model, iOS version, language, time zone, app version and build, the country of your App Store, a browser user-agent string, and the status of the iOS tracking permission (the app never asks for that permission);
- when you open the app, when the purchase screen is shown, and technical records of the Adapty software's own requests;
- an Apple Ads attribution token, explained below.

Our server also asks Adapty whether your iPhone has Premium.

We have turned off the collection of IP addresses and of the advertising identifier (IDFA) in the Adapty software.

**Apple Ads.** The Adapty software asks iOS for an attribution token and sends it to Adapty. With this token Adapty can learn from Apple whether the app was installed after a tap on our ad in the App Store, and which campaign the ad belonged to. We use this to see which of our ads work.

## App use and Mixpanel

We use **Mixpanel**, with event data stored in the European Union, to understand how the app is used and what to fix. The app sends an event when:

- you reach a step of the introduction;
- you set a place: by location or by city, but not which place;
- you answer the iOS request to allow notifications (allowed or not);
- the app shows an answer for your sky: the strength of the aurora and what is in the way, such as clouds or daylight;
- you open a notification: its type and strength;
- you answer "Did you see the aurora?";
- the purchase screen is shown (and from where), or a purchase ends (its result);
- the app has no fresh data to show (the reason);
- you open Details.

Our server sends an event when it decides to send you an alert or to hold it back, and when Apple accepts or refuses the notification. These events can contain the type and strength of the alert, why it was held back or refused, technical details, whether you have Premium, and a very broad band of magnetic latitude, 5 degrees wide. They do not contain your area. An event can wait on our server for up to 2 days before it reaches Mixpanel.

Events from the app also carry the app version and build, the type of build (for example, TestFlight or App Store), whether you have Premium, the language, device model, iOS version, screen size and a session identifier. All events carry their time and an identifier.

At first that identifier is a random one created by the Mixpanel software. Once our server has a record of your iPhone, it becomes the same random identifier that our server and Adapty use. Adapty also sends subscription and purchase events (such as a trial started or a renewal, with the product and price) to Mixpanel under it. This means your use of the app, your alerts and your purchases are linked to each other, but not to your name.

We have turned off Mixpanel's use of your IP address to work out your location. Like any online service, Adapty and Mixpanel can see the IP address of the connection when your iPhone contacts them.

## Why we use this data

- To tell you whether the aurora reaches your area and to send the alerts you turned on.
- To give you what you bought, restore purchases and show the purchase screen.
- To see how the app is used, whether alerts are right and what fails, and to improve them.
- To measure which of our Apple Ads bring people to the app.
- To protect our server from abuse, and to answer you when you write to us.

Where the law asks for a legal ground, the first two are needed to provide the service you asked for. The others are our legitimate interest in running and improving the app.

## No tracking

We do not track you across other companies' apps or websites, we do not show ads, we do not sell your data, and the app never asks for permission to track. The app does not collect the advertising identifier (IDFA).

## How long data is kept

- **On your iPhone:** your places and settings stay until you change them or delete the app. The app's random identifier is kept in the iPhone's keychain and may stay there after you delete the app. Copies in your backups follow your backup settings.
- **On our server:** the list of alerts is deleted after 30 days. The rest of the record is deleted after about 91 days without contact from the app. Deleted data can stay in Cloudflare's recovery copies for up to 30 more days.
- **At Adapty and Mixpanel:** we have not set a fixed end date. The data stays there until we delete it, for example at your request, or until the service removes it under its own rules.
- **E-mails to us:** as long as needed to answer you. You can ask us to delete them.

These services may store or handle data outside your country, including in the United States.

## Your choices

- **Location.** Turn it off in iPhone Settings. To change your area, choose another place in the app.
- **Alerts.** Turn off notifications for Aurora in iPhone Settings. The next time you open the app, our server removes the notification address.
- **Stop sending data.** There is no switch for Adapty or Mixpanel in the app. To stop the app from sending data, delete it. Until Apple tells our server that the app is gone, or until our server deletes your record, the server may still prepare alerts and record them in Mixpanel. Deleting the app does not cancel a subscription, and Adapty still learns about renewals until you cancel it. It also does not delete at once what our server, Adapty and Mixpanel already have.
- **Ask us to delete data, or what we hold.** Delete the app first, because it can create a new record when you open it. Then write to **quicklysearch.bot@gmail.com**. Because there is no account, your e-mail address alone does not show us which records are yours. We may ask for details such as the order number on your Apple receipt. If we can find your records, we will delete them on our server, at Adapty and at Mixpanel; if we cannot, we will tell you. If you have never made a purchase, we usually cannot find them, but our server's record still deletes itself as described above.
- **Your rights.** Depending on where you live, you can also ask for access, correction or a copy of your data, object to its use, or complain to your data protection authority.
- **Cancel a subscription.** iPhone Settings › your name › Subscriptions, or tap Premium in the app's Settings. A deletion request does not cancel a subscription.

## Children

The app is not directed to children under 13, and we do not knowingly collect data from them. The app does not ask for your age. If you believe a child under 13 has used the app, write to us and we will delete the data we can identify.

## Changes

If we change what data is collected, who receives it or why, we will update this page and its date. If a change matters, we will say so in the app.
