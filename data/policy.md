# Shift and pay policy (made up, for testing)

Holiday pay: hours worked on a company holiday are paid at 1.5 times the base rate.
Company holidays: New Year's Day, Memorial Day, July 4, Labor Day, Thanksgiving, Christmas Day.

Shift differential: an extra $1.50 an hour for hours worked after 6:00 pm.

Eligibility for both: W-2 workers who averaged 20 or more hours a week over the last 4 weeks.
Exactly 20 counts. 1099 workers are not eligible.

Time punches: every shift needs an in punch and an out punch. Only a manager or payroll can add or change a punch.

Store: a worker is paid under their home store in the HR record. If the payroll feed shows a different store, payroll must fix it.

Routing:
- Green: the AI logs it alone (equipment, cleaning, customer issues, stock).
- Yellow: the AI drafts, a manager confirms (staffing gaps, schedule changes, coverage).
- Red: a person only (hours, punches, pay, holiday pay, differentials, wrong store, injuries). The AI explains why and changes nothing.

Gray areas (added Dec 28 after the first test run):
- A shift swap that changes who works after 6 pm is Red, because it changes differential pay. A swap with no hours after 6 pm is Yellow.
- A request to change FUTURE weekly hours is a schedule change: Yellow. The draft notes if it would move the worker across the 20-hour line.
- A customer complaint about a worker is Yellow. A manager follows up. The AI logs it and drafts nothing to the worker. A compliment is Green.
- Match first names in a note to the roster. Any hours worked by a 1099 worker are Red, whatever the task was.
