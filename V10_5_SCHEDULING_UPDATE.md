# FOODíE v10.5 — Philippine-time pickup scheduling

## Customer checkout
- Date picker defaults to the current date in `Asia/Manila` (UTC+8).
- Customers can schedule up to seven days ahead; past dates are rejected.
- Pickup times are offered in 15-minute increments from 8:00 AM through 7:00 PM.
- Past times on the current date are excluded.
- Available times refresh when the date changes, when the time selector receives focus, when the page becomes visible, and every 30 seconds.
- Each option displays the minimum remaining capacity across all stalls in the customer's multi-stall cart.
- Closed or temporarily unavailable stalls prevent scheduling until they reopen.

## Checkout protection
- The server checks the selected date/time and every participating stall again when the order is submitted.
- `model.create_order` uses SQLite `BEGIN IMMEDIATE` and checks capacity inside the same transaction that creates the order. This prevents concurrent checkouts from exceeding a stall's configured capacity.
- The selected pickup time is checked against the configured slot duration for every participating stall.
- The final accepted pickup time is stored on the parent order and remains visible in order tracking and stall queues.

## Timezone
- Application timestamps and scheduled-pickup validation use `Asia/Manila`; this does not depend on the hosting server's timezone.

## Validation
- Python compilation passed.
- 33 unit tests passed, including new checks for the 8:00 AM–7:00 PM scheduling window.
- Flask browser/request smoke test could not run in this build environment because Flask is not installed here. Install the project's `requirements.txt` before running the app locally.

## Note
The system performs live availability refresh and atomic final capacity validation. It does not hold a pickup slot for a fixed countdown while a customer is entering payment details; a slot is confirmed only when the order transaction succeeds.
