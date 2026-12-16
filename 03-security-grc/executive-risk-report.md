# Risk report to the board (VitaClin, fictitious)

> **Fictitious company and invented figures.** Written to show how a technical register becomes a business decision. Source: `risk-register.xlsx`. Date 2026-12-16.

## In one paragraph

Our biggest exposure is that someone who should not see patient records can see them. We have 15 risks on the register. Eight are high before the action plan. If the plan is finished on time, none stays high, seven stay medium and eight are low. The plan is not finished: it depends on decisions and owners below.

## Top five, in business language

| What can happen | Why it matters to the business | Today / after plan | Owner, due |
|---|---|---|---|
| A stolen password opens patient records (R-01) | Harm to patients, notices to authorities, clinics leaving | High 20 / Medium 10 | CTO, 2027-03-31 |
| We keep or expose data we should not have (R-05) | Fines and complaints; recordings of consultations are the most sensitive | High 20 / Medium 8 | DPO, 2027-03-31 |
| A known software flaw is used against us (R-09) | Service down or data taken | High 16 / Medium 8 | CTO, 2027-06-30 |
| We cannot show the hospital client that we are under control (R-15) | The contract that needs ISO/IEC 27001 is lost | High 16 / Low 6 | CISO, 2027-09-30 |
| Ransomware stops the clinics (R-02) | Clinics cannot attend; contract penalties | High 15 / Medium 8 | CISO, 2027-04-30 |

## One risk in money (simplified, FAIR style)

Question: what does R-01 cost us in an average year? **Every input below is an assumption made for the exercise.** Assumed: 400 clinics paying R$ 24,000 a year (R$ 9.6 million revenue). Each range is minimum, most likely, maximum; the average used is (min + 4 x likely + max) / 6.

| Input | Min | Likely | Max | Average |
|---|---|---|---|---|
| Events per year, today | 0.05 | 0.2 | 0.5 | 0.225 |
| Response and notification | R$ 80k | R$ 150k | R$ 400k | R$ 180k |
| Regulator and legal (fine capped at 2% of revenue) | R$ 20k | R$ 80k | R$ 192k | R$ 89k |
| Lost clinics (4, 12 or 40) | R$ 96k | R$ 288k | R$ 960k | R$ 368k |

- Cost of one event, average: **R$ 637k**; a bad one: R$ 1.55 million.
- Expected per year today: 0.225 x 637k = **about R$ 143k**.
- With MFA everywhere and quarterly access reviews (events 0.02 / 0.08 / 0.2, average 0.09): **about R$ 57k**, so about R$ 86k a year less.

What this does not include: harm to patients, which is the main reason to act and is not a number. The cost of the controls has not been estimated, so this does not yet show a return.

## Decisions asked of the board

1. Make MFA mandatory for clinic users by 2027-03-31, accepting support calls and some complaints.
2. Fund the restore test and the logging of record access (audit findings F-04 and F-05).
3. Accept in writing the seven medium risks that remain after the plan, or fund more.

## Next report

2027-03-15, with the state of the audit findings and the indicators in the dashboard (`../04-grc-engineering/dashboard/`).
