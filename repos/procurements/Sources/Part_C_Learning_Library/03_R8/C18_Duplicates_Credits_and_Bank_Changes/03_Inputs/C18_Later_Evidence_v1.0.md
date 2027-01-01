# C18-LATER-01 — return, copy and independent verification records

Version 1.0 | NEW SIMULATED source events | Open after saved initial control decisions

These records supply later facts for review; they do not complete the learner's reconciliation or approve a payment. Preserve every original and the relevant branch key. No real call, message, shipment or account change is made.

## IRET source events

IRET-RETURN-AUTH, Dana/supplier January 9 09:00, records agreement to return only unrequested unused serial IRET-G021 at no buyer charge. IRET-CUSTODY, Nia/courier January 10 10:00, records actual serial pickup and custody. IRET-SUP-REC, supplier January 11 09:00, confirms receipt. CN-IRET, January 11 10:00, references IRET-INV line 10: net−EUR 525, tax−EUR 52.50, gross−EUR 577.50. No replacement invoice or other credit is issued. Finance IRET-DATE, January 11 11:00, specifically confirms that the disputed excess amount is resolved by this credit and sets valid-undisputed receipt January 11 for this case. Iris's review of the learner-prepared final resolution is not supplied; identify that required next decision. Actual payment approval/execution remain absent.

## IDUP identity and search evidence

IDUP-CONF, Meadow finance role April 3 09:00 through the established supplier channel, states IDUP-D2 is a resubmission of MFS-C18-002 for the same March outcome; no extra service, cancellation or replacement liability was intended. IDUP-SEARCH, Fran April 3 10:00, shows the original registered payable once, no other payable for that supplier/PO/period and no prior credit/payment. Iris IDUP-REVIEW, April 3 10:30, records authorization to retain D2 as a linked copy without another payable. Finance IDUP-DATE confirms the correct-content/price invoice's valid-undisputed receipt April 1 14:00, unchanged by resubmission. Normal eligibility/master/eligible payment approval/execution still apply; no payment has been supplied.

## IBANK independent verification and exact new master

IBANK-VERIFY, Hugo March 2 09:00, uses pre-existing C-CONTACT-S01/MF-TRUSTED-CHANNEL-01, not MF-EMAIL-NEW. The supplied Maya Quinn role confirms an authorized change from PAYREF-S-A to PAYREF-S-B, linked to signed symbolic identity/authority evidence IBANK-SUP-AUTH and simulated payee-ownership check IBANK-OWN-01. Hugo records the checks and prepares only C-MASTER-S01 v2 for review; no actual account numbers are used.

IBANK-REVIEW, Iris March 2 09:30, independently checks the original request, trusted-origin/outcome, authority/ownership evidence and exact old/new token. She releases C-MASTER-S01 v2/PAYREF-S-B effective March 2 10:00, with v1 retained. IBANK-TREASURY, Grace 09:40, confirms no affected payment executed and retains the affected execution hold pending the effective version and normal eligible payment approval. At 10:00 the source confirms v2 is effective; it supplies no Eli invoice-payment approval or Treasury execution. The bank-change review can be reconciled without pretending an invoice is paid or that a future request is automatically verified.
