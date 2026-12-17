# Writes help_center.json: the support desk's fictional help-centre articles (24 articles, 53 sections).
# The company, policies and menus are made up for the series.
import json
A = []
def art(id, title, *sections):
    for i, (head, text) in enumerate(sections):
        A.append({"id": f"{id}#{i+1}", "article": id, "title": title, "section": head, "text": " ".join(text.split())})

art("HC-01", "Shipping times and carriers",
    ("How fast we ship", """Hardware orders (scanner kits, receipt printers, docking stations) ship within 5 business days of the order date.
     Business days are Monday to Friday, excluding public holidays. Licence packs are digital and are activated as soon as payment succeeds."""),
    ("Carriers and tracking", """We ship with UPS in North America and DHL in Europe and the UK. When an order ships you get an email with the
     carrier and tracking number, and the order page shows the same details. Delivery usually takes 2 to 4 business days after shipping."""),
    ("Where we ship", """We ship to the United States, Canada, the European Union and the United Kingdom. We can't ship hardware to other
     countries yet; customers elsewhere can still buy licence packs."""))
art("HC-02", "My order is late",
    ("When an order counts as late", """An order is late if it hasn't shipped within 5 business days of the order date, or if the carrier's
     delivery estimate has passed by more than 2 business days."""),
    ("What we do about it", """If a hardware order hasn't shipped within 5 business days, we upgrade it to express shipping at no charge as soon
     as it ships. You don't need to ask: the upgrade is applied automatically. If you'd rather cancel a late order, you can cancel it for a full
     refund from the order page while its status is still processing."""))
art("HC-03", "Orders on hold",
    ("Why an order goes on hold", """An order is put on hold for one of three reasons: the payment failed (for example the card was declined), the shipping address couldn't be verified, or the order needs an export compliance check. The order page shows the reason."""),
    ("Payment failed", """Update the card under Settings > Billing > Payment methods, then open the order and click Retry payment. The order
     leaves the hold within a few minutes of a successful payment."""),
    ("Address not verified", """Open the order, click Edit address, and confirm or correct the address. Orders to a P.O. box can't be shipped."""),
    ("How long a hold lasts", """If the hold isn't resolved, the order is cancelled automatically 21 days after the order date, and nothing is
     charged. You can place the order again at any time."""))
art("HC-04", "Returns and refunds for hardware",
    ("Return window", """You can return hardware within 30 days of delivery. Unopened items get a full refund. Opened items that work have a
     15% restocking fee; faulty items are refunded in full, with no fee."""),
    ("How to return", """Go to Settings > Billing > Orders, choose the order and click Return. We email a prepaid return label. Refunds go back to
     the original payment method within 10 business days of the item arriving at our warehouse."""),
    ("What can't be returned", """Licence packs can't be returned once activated. Items damaged by misuse aren't covered."""))
art("HC-05", "Hardware warranty",
    ("What's covered", """Scanner kits, receipt printers and docking stations have a 2-year warranty from the delivery date, covering defects in
     materials and workmanship. Batteries are covered for 1 year."""),
    ("Making a claim", """Contact support with the order number and a short description or video of the fault. If we confirm the fault, we send a
     replacement first and you return the faulty unit with the label we provide."""))
art("HC-06", "Setting up a scanner kit",
    ("Connecting", """Each scanner kit has a handheld scanner and a charging cradle. Connect the cradle to your computer with the USB-C cable, or
     pair the scanner over Bluetooth: hold the trigger for 5 seconds until the light flashes blue, then choose it in the app under Devices."""),
    ("If pairing fails", """If the scanner won't pair over Bluetooth, connect it once with the USB-C cable: the app installs the latest firmware,
     and pairing usually works after that. Keep the scanner within 10 metres of the computer. A full charge lasts about 12 hours of scanning."""))
art("HC-07", "Receipt printer basics",
    ("Paper and connection", """The receipt printer uses 80 mm thermal paper rolls and connects over USB or Wi-Fi. To print a test page, hold the
     feed button while switching the printer on."""),
    ("Printing problems", """Blank receipts usually mean the roll is in upside down: the shiny side should face the print head. If the printer is
     offline in the app, restart it and check it's on the same Wi-Fi network as the computer."""))
art("HC-08", "Docking station setup",
    ("Connecting", """The docking station connects to a laptop with one USB-C cable and supports two external monitors up to 4K at 60 Hz. It charges
     the laptop at up to 96 W."""),
    ("Troubleshooting", """If a monitor stays black, update the docking station's firmware from the app under Devices, and check that the laptop's
     USB-C port supports video (DisplayPort Alt Mode)."""))
art("HC-09", "Invoices and receipts",
    ("Finding invoices", """All invoices are under Settings > Billing > Invoices, as PDF. Account owners and billing admins can see them. You can
     add a second email address that receives a copy of every invoice."""),
    ("Tax details", """Add or change your VAT or tax number under Settings > Billing > Company details. It appears on every invoice issued after the
     change; we can reissue invoices from the last 90 days with the new number on request."""),
    ("Currencies", """We bill in US dollars, euros or pounds sterling. The currency is set when the account is created and can be changed by
     support once a year, at the next renewal."""))
art("HC-10", "Changing your plan or billing cycle",
    ("Monthly to annual", """Switch from monthly to annual billing under Settings > Billing > Plan. Annual billing costs the same as 10 months, so
     you get 2 months free. The switch takes effect at once and the unused part of the current month is credited."""),
    ("Upgrading and downgrading", """Upgrades take effect immediately and are charged pro rata. Downgrades take effect at the next renewal."""),
    ("Price changes", """We announce price changes by email at least 30 days before they apply. Annual plans keep their price until renewal."""))
art("HC-11", "Subscription refunds and cancellation",
    ("Cancelling", """Cancel under Settings > Billing > Plan > Cancel subscription. The workspace stays active until the end of the paid period,
     then becomes read-only for 60 days before the data is deleted."""),
    ("Refunds", """Annual subscriptions can be refunded in full within 14 days of purchase or renewal. Monthly subscriptions aren't refunded, but
     you won't be charged again after cancelling. If you were charged twice for the same period, contact support and we refund the duplicate."""),
    ("Free trial", """Trials last 14 days and never charge automatically. If you were charged after a trial, contact support for a refund."""))
art("HC-12", "Discount codes",
    ("Using a code", """Enter a discount code on the checkout page before paying. Codes can't be added to an order after it's paid, and only one
     code can be used per order."""))
art("HC-13", "Adding and removing users",
    ("Adding users", """Admins can invite users under Settings > Workspace > Members > Invite. Each user takes one seat; buy more seats with a
     licence pack."""),
    ("Removing users", """Removing a user frees their seat immediately. Their projects and invoices stay in the workspace and can be reassigned.
     Contractors can be added as guests, who only see the projects they're invited to and don't use a seat."""))
art("HC-14", "Roles and permissions",
    ("Roles", """There are four roles: owner, admin, billing admin and member. Only the owner can delete the workspace or transfer ownership.
     Admins manage users and settings. Billing admins see invoices and payment methods. Members work in projects."""),
    ("Transferring ownership", """The owner can transfer ownership to an admin under Settings > Workspace > Transfer ownership. The new owner must
     accept by email within 7 days."""))
art("HC-15", "Two-factor authentication",
    ("Turning it on", """Turn on two-factor authentication under Profile > Security. You can use an authenticator app or a security key."""),
    ("Lost phone", """If you lose your phone, sign in with one of your backup codes. If you have none, an admin of your workspace can reset your
     two-factor authentication. If you are the owner and the only admin, contact support: we verify your identity, which takes up to 1 business
     day."""))
art("HC-16", "Single sign-on (SSO)",
    ("Requirements", """Single sign-on with SAML 2.0 is available on the Business plan. It works with Okta, Microsoft Entra ID, Google Workspace and
     other SAML identity providers."""),
    ("Setting it up", """An admin verifies the company's email domain under Settings > Security > Domains, then adds the identity provider's
     metadata. After SSO is enforced, users of that domain can only sign in through the identity provider."""))
art("HC-17", "Locked out of your account",
    ("Too many attempts", """After 5 failed sign-in attempts the account is locked for 30 minutes. You can wait, or reset your password from the
     sign-in page to unlock it straight away."""),
    ("Changing your email", """Change your sign-in email under Profile > Account. We send a confirmation link to the new address, and the old
     address gets a notice."""))
art("HC-18", "Export errors",
    ("PDF exports", """PDF exports over 500 pages can time out with error E-502. Export a shorter date range, or use CSV export, which has no page
     limit."""),
    ("CSV exports", """CSV files are UTF-8 with commas. If accents look wrong in Excel, open the file with Data > From Text/CSV and choose UTF-8."""))
art("HC-19", "Importing data from CSV",
    ("Limits", """CSV imports accept files up to 10 MB and 50,000 rows, encoded as UTF-8. The first row must contain column names."""),
    ("Common errors", """Error I-104 means a required column is missing: the importer lists which one. Error I-110 means a date isn't in
     YYYY-MM-DD format."""))
art("HC-20", "API limits and errors",
    ("Rate limits", """The API allows 600 requests per minute per workspace. Above that it returns HTTP 429 with a Retry-After header: wait that
     many seconds and try again."""),
    ("Server errors", """HTTP 500 and 503 errors are usually temporary. Retry with exponential backoff, and check the status page if they last more
     than a few minutes."""))
art("HC-21", "Mobile app",
    ("Sign-in problems", """If the mobile app keeps signing you out, update it to version 6 or later. Older versions don't support the new
     sign-in tokens."""),
    ("Sync", """Changes sync between the web and mobile app within a minute. If something doesn't appear, pull down to refresh; offline changes
     sync when the phone reconnects."""))
art("HC-22", "Email notifications",
    ("Not getting emails", """Check your spam folder, then check Profile > Notifications. If your company filters email, ask IT to allow messages
     from our notifications address. Notifications are never sent to deactivated users."""))
art("HC-23", "Closing your account and deleting data",
    ("Closing the account", """The owner can close the account under Settings > Workspace > Close account. Data is kept read-only for 60 days and
     then deleted permanently. You can export everything before closing."""),
    ("Data deletion requests", """To delete all of your company's data straight away, the owner can ask support. Deletion is completed within 30
     days and we confirm by email."""))
art("HC-24", "Contacting support",
    ("Hours and channels", """Support answers by chat and email, Monday to Friday, 8:00 to 18:00 Central European Time and 8:00 to 18:00 US Eastern
     Time. Business-plan customers also get phone support."""),
    ("Response times", """We answer within 1 business day, or within 4 hours on the Business plan."""))
json.dump(A, open("help_center.json", "w"), indent=1, ensure_ascii=False)
print(len(A), "sections in", len({a['article'] for a in A}), "articles")
