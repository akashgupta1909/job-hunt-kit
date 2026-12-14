# LinkedIn: read-only, low volume

LinkedIn's terms prohibit automated access, and the account is how recruiters reach the user. A restricted account costs far more than a few missed jobs. Only use LinkedIn if the user has installed a LinkedIn MCP server themselves and asked for it.

## Rules

- **Read-only tools only:** job search, job details, saved jobs, session status. Never call tools that send messages, connect, apply (Easy Apply), dismiss or save jobs unless the user asks for that exact action.
- **At most 10 searches a day,** fewer if possible. Opening job pages also counts toward caution. Ask the user what their daily cap is and respect it.
- **Check the session first** with the status tool. The user may have logged out.
- **Stop immediately** on a 429, a 999, a captcha, or any message about unusual activity or restriction. Tell the user, and don't retry that day.
- **Make each search count.** LinkedIn often ignores its location and experience filters, so put the level and city in the keywords: `"SDE 1 frontend Bengaluru"`, `"software engineer I React remote India"`.
- **Dedupe as with other sources.** LinkedIn job IDs are 10-digit numbers. Also match the same role's company-site URL.

## Setup notes for the user

One community server is `stickerdaniel/linkedin-mcp-server`. It drives a real browser logged in as the user. Pin a version, review its tools, and turn off any you don't want Claude to call. Logging in and out is the user's job, not Claude's.
