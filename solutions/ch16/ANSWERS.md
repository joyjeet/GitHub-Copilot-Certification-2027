# Chapter 16 — reference triage

Model answers. Yours may be worded differently; the cause, the first check and the owner of the fix should agree.

| # | Most likely cause | First check (where) | Fix, and who can make it |
|---|---|---|---|
| 1 | The file is covered by **content exclusion**. | Open the file and look at the Copilot icon in the status bar: a diagonal line through it, and a tooltip that names which settings applied the restriction. | Nothing to fix if the rule is intended. Otherwise a repository administrator or organization owner changes the rule; then reload the editor (changes can take up to 30 minutes). |
| 2 | A personal **editor setting** disables Copilot for the language: `"yaml": false` in `github.copilot.enable`. It follows the user into every repository, which content exclusion would not do for personal projects. | VS Code settings: Extensions > Copilot > "Enable or disable Copilot for specified languages" > Edit in settings.json. | The developer sets `"yaml": true` (or removes the entry). |
| 3 | A **proxy or VPN** blocks or interrupts the connection. | `curl --verbose https://copilot-proxy.githubusercontent.com/_ping` (and through the proxy with `-x`); then the editor's proxy setting and the Copilot output log. | The developer configures the HTTP proxy in the editor; IT allows the documented Copilot URLs. A proxy URL that starts with `https://` is not supported. |
| 4 | A corporate proxy or security tool **intercepts TLS** with a custom certificate that Copilot does not trust. | Whether the custom certificate is installed in the operating system's trust store. | IT installs the certificate properly or stops intercepting the connection. Ignoring certificate errors is possible but the documentation warns that it can cause security issues and is not recommended. |
| 5 | The seat comes from an **organization**, so the setting is inherited from the organization or enterprise and cannot be changed in personal settings. With **Block**, matching suggestions are hidden, so there is no reference to show. | Copilot settings on GitHub: the note that the setting is inherited; then ask which policy the organization chose. | Only an organization owner (or the enterprise) can choose **Allow**. Then references appear in the *GitHub Copilot Log (Code References)* output in VS Code after a matching suggestion is accepted. |
| 6 | Not a fault: a question about **ownership and limits of output**. | GitHub Terms of Service, section J; the organization's own agreement for Business or Enterprise. | GitHub does not claim ownership of input or output. The user is responsible for reviewing, testing and validating output and for deciding whether its use needs a third-party licence. The public code filter (Block) reduces matching suggestions; it does not prove a suggestion is free of licence obligations. Contract questions go to Legal with the actual agreement. |

## Sources
- 1: <https://docs.github.com/en/copilot/how-tos/troubleshoot-copilot/troubleshoot-common-issues#github-copilot-not-working-in-some-files>
- 2: <https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/set-up-copilot/configure-in-ide?tool=vscode>
- 3 and 4: <https://docs.github.com/en/copilot/how-tos/troubleshoot-copilot/troubleshoot-network-errors>
- 5: <https://docs.github.com/en/copilot/how-tos/manage-your-account/manage-policies> and <https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/find-matching-code?tool=vscode>
- 6: <https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#j-ai-features-training-and-your-data>
