# ADR-0050: Fetch with university logins in LimeSurvey

- Status: proposed
- Date: 2026-11-29
- Applies to: R package
- Decides: Tim

## Context

`fetch()` supports LimeSurvey first ([ADR-0006](0006-fetch-limesurvey-import-others.md)) through RemoteControl 2. Many universities run LimeSurvey with a central university login. Tidystudy must not need special requirements or IT work (principle 7 in [Principles and constraints](../design/principles-and-constraints.md)).

Checked on 29 November 2026 against the LimeSurvey manual and source code, not on a server ([Evidence](../evidence.md)):

- RemoteControl is off by default. An administrator switches it on once for the whole server.
- An account then logs in with its own user name and password and has its normal permissions.
- Accounts in the LimeSurvey database and LDAP accounts can log in. LDAP accounts must name the plugin `AuthLDAP`.
- Accounts that exist only through SAML, Shibboleth or a login of the web server cannot log in. No login with a token alone exists.

## Options

1. **User name and password of a database account only.** Simple. Researchers with an LDAP account are locked out of `fetch()`.
2. **Database accounts and LDAP accounts.** `fetch()` takes the name of the login plugin. Covers every account that RemoteControl accepts. One more argument to explain.
3. **Ask administrators for a separate account for the interface.** Works for researchers with single sign-on. Needs IT work, which the LimeSurvey administrator in the simulation (not interviews) does not want.

## Proposed decision

Option 2. `fetch()` logs in with the researcher's own account and supports database and LDAP accounts. A researcher whose account exists only through single sign-on asks for a local account, or exports a file and uses `import()`.

## Consequences

- The documentation tells researchers what to ask their administrator for: switch on JSON-RPC under "Interfaces", and give the account the permissions to export responses and to read the survey content of its surveys.
- The README does not promise `fetch()` for every university server. `import()` is the fallback in every workshop and trial.
- Tidystudy stores the access details outside the project folder ([Architecture](../design/architecture.md)).

## Needs before deciding

- Test `fetch()` on at least two university LimeSurvey servers, one of them with an LDAP account.
- Ask LimeSurvey administrators in the interviews whether they switch on RemoteControl and for whom.
