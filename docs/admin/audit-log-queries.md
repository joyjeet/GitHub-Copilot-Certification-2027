# Audit log queries for GitHub Copilot (teaching reference)

Fictional organization: `YOUR-ORG`. Only organization owners can open an organization's audit log
(**Organization > Settings > Archive > Logs > Audit log**). Enterprise owners have an enterprise audit log.
Everything below was read on the official pages on 2026-12-04. Nothing here was run against a real organization.

Sources:

- Reviewing audit logs for GitHub Copilot: <https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/review-audit-logs>
- Reviewing the audit log for your organization (search qualifiers): <https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization>
- Audit log events for your organization (`copilot` category): <https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/audit-log-events-for-your-organization#copilot>
- Audit log events for agents: <https://docs.github.com/en/copilot/reference/enterprise-administrators/agentic-audit-log-events>

## What the audit log holds, and what it does not

| It records | It does not record |
|---|---|
| Changes to the Copilot plan: settings, policies, seats given or removed | Prompts a user sends to Copilot from a local client |
| Agent activity on the GitHub website (`actor:Copilot`) | Code suggestions shown in an editor |
| Changes to content exclusion (`copilot.content_exclusion_changed`) | Events older than 180 days (stream the log to keep more) |

You cannot search the audit log with free text. You build a query from qualifiers.

## Search qualifiers

| Qualifier | Example | Finds |
|---|---|---|
| `action` (category) | `action:copilot` | Every event in the `copilot` category |
| `action` (one event) | `action:copilot.cfb_seat_assignment_created` | A seat assignment was created for a user or team |
| `actor` | `actor:octocat` | Events performed by the user `octocat` |
| `actor` (agent) | `actor:Copilot` | Agent activity performed by Copilot |
| `-actor` | `-actor:Copilot` | Everything except events performed by Copilot |
| `repo` | `repo:YOUR-ORG/trailhead-gear-rentals` | Events in one repository (the owner name is required) |
| `operation` | `operation:modify` | Events that modified an existing resource |
| `created` | `created:>=2026-11-01` | Events on or after a date (ISO 8601, `YYYY-MM-DD`) |
| `created` (range) | `created:2026-11-01..2026-11-30` | Events inside a date range |
| `country` | `country:de` | Events that came from one country |

By default the page shows the last three months. Use `created` to reach back to the 180-day limit.

## Copilot events worth knowing

| Event | Meaning (official description, shortened) |
|---|---|
| `copilot.cfb_seat_assignment_created` | A seat assignment was newly created for a user or a team |
| `copilot.cfb_seat_added` | A seat was added for a user and they received access |
| `copilot.cfb_seat_assignment_unassigned` | A user's or team's seat was unassigned; access ends with the billing cycle |
| `copilot.cfb_seat_cancelled` | A user's seat was cancelled and they no longer have access |
| `copilot.cfb_seat_assignment_refreshed` | A seat that was pending cancellation was assigned again |
| `copilot.cfb_seat_management_changed` | The seat management setting changed (all members, selected members, or disabled) |
| `copilot.cfb_org_settings_changed` | Copilot feature settings changed at the organization level |
| `copilot.content_exclusion_changed` | The excluded paths for Copilot were updated |
| `copilot.code_review_organization_settings_updated` | Copilot code review settings were updated for an organization |
| `copilot.custom_instructions_created` | Organization custom instructions were created |
| `copilot.custom_instructions_updated` | Organization custom instructions were updated |
| `copilot.plan_changed` | The Copilot plan was updated |
| `copilot.access_revoked` | Copilot access was revoked for the organization or enterprise (for example, the subscription ended) |
| `copilot.swe_agent_firewall_allowlist_updated` | The agent firewall allowlist was updated for an organization |

The event names still say `cfb` (Copilot for Business) and `swe_agent`. Names in the log do not follow product renames.

## Example questions and the query that answers them

| Question | Query |
|---|---|
| Who received a Copilot seat in November 2026? | `action:copilot.cfb_seat_assignment_created created:2026-11-01..2026-11-30` |
| Which seats were removed, and by whom? | `action:copilot.cfb_seat_assignment_unassigned` |
| Who changed a Copilot policy? | `action:copilot.cfb_org_settings_changed` |
| Who edited content exclusion for one repository? | `action:copilot.content_exclusion_changed repo:YOUR-ORG/trailhead-gear-rentals` |
| What did the Copilot agent do on GitHub? | `actor:Copilot` |
| Every Copilot plan event by one administrator | `action:copilot actor:octocat` |

## Two details that catch people

- **Team-based seats.** When a user gets a seat because they joined a team that already has Copilot access,
  `copilot.cfb_seat_added` names whoever first gave the team access, not the person who added the member.
  The membership change itself is on `team.add_member` or `org.add_member`.
- **Agent events.** Agent events carry `actor_is_agent: true`, an `agent_session_id` when a session caused them,
  and `user` for the person who started the work.
