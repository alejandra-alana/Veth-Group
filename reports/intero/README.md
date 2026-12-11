# Intero weekly lead report (PDF)

Builds the client PDF in the same layout as the Una weekly lead report:
page 1 has KPI tiles, the 4-week trend, LinkedIn InMail and cold email.
Page 2 on lists the week's leads.

    python3 build.py data.json report.html
    node render.js "$PWD/report.html" "$PWD/Intero_weekly_lead_report_<Mon_D>.pdf"

`render.js` uses the preinstalled Playwright Chromium (no install needed).

## data.json

- `period`: header text, e.g. "Fri Dec 4 – Fri Dec 11, 2026"
- `cold_trend`: last 4 weeks as [label, positive replies], from each weekly tab's Per-Rep Summary
- `prior_cold`: last week's cold email positive replies
- `reps`: one object per rep (Rob, Brian, Cameron): name, short, interested, maybe, emailed, best, delivered, replies, rate
- `cold_leads`: [date, name, company, title, rep short name, level, reply, email]
- `li_leads`: [date, first, last, title, company, email, linkedin url, campaign]
- `li_periods`: objects `this`, `prior`, `w1`, `w2` (the two weeks before prior), `mtd`, `l30`,
  each {spend, sends, opens, clicks, leads, open_rate, cpl}; from Windsor `linkedin` daily rows
  (spend, sends, opens, clicks, oneclickleads), cpl = spend / leads or null
- `li_trend_weeks`: ["w1","w2","prior","this"]
- `budget_month`, `budget_title`, `spent_label`, `mtd_label`
- `li_notes`: 1 to 3 short factual lead-quality / optimization notes (client-facing)
