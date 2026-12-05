# Chapter 17 — answers to the follow-up questions

1. `DELETE /orgs/{org}/copilot/billing/selected_users` with `{"selected_usernames": [...]}` sets the seats to
   "pending cancellation". It buys nothing; the users keep access until the end of the billing cycle and the seat
   stops being billed after that. It fails with 422 for a seat that was assigned through a team: remove the team
   (`DELETE .../selected_teams`) or take the user out of the team instead.
2. `action:copilot.cfb_seat_assignment_unassigned` in the organization audit log shows who unassigned seats.
   `action:copilot.cfb_seat_cancelled` shows the later moment when access really ended.
3. The documentation says users must have telemetry enabled in their IDE for IDE activity to be reflected in
   `last_activity_at`. A null value is a prompt to ask the person, not proof that the seat is unused.

Source for 1 and 3: <https://docs.github.com/en/rest/copilot/copilot-user-management> ·
Source for 2: <https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/audit-log-events-for-your-organization#copilot>
