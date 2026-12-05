# Trace the request: model answer

Written for the course from official pages read on 2026-12-04. It is a summary of documentation, not a capture of
network traffic. Where the documentation is silent, the answer says so.

## Sources
- **Learn 3**: GitHub Copilot user prompt process flow.
  https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/3-github-copilot-user-prompt-process-flow
- **Learn 4**: GitHub Copilot data.
  https://learn.microsoft.com/en-us/training/modules/introduction-prompt-engineering-with-github-copilot/4-github-copilot-data
- **Docs policies**: Managing GitHub Copilot policies as an individual subscriber.
  https://docs.github.com/en/copilot/how-tos/manage-your-account/manage-policies
- **Changelog**: Updates to our Privacy Statement and Terms of Service: How we use your data (2026-03-25).
  https://github.blog/changelog/2026-03-25-updates-to-our-privacy-statement-and-terms-of-service-how-we-use-your-data/
- **FAQ**: GitHub Copilot features and FAQ. https://github.com/features/copilot
- **Docs network**: Troubleshooting network errors for GitHub Copilot.
  https://docs.github.com/en/copilot/how-tos/troubleshoot-copilot/troubleshoot-network-errors

## The flow (Learn 3)
Inbound:
1. Secure prompt transmission and context gathering (HTTPS).
2. Proxy filter.
3. Toxicity filtering.
4. Code generation with the LLM.

Outbound:
5. Post-processing and response validation.
6. Suggestion delivery and feedback loop initiation.
7. Repeat for subsequent prompts.

## Scenario 1: inline suggestion, Copilot Business
| Column | Model answer | Source |
|---|---|---|
| Leaves the editor | The code before and after the cursor in `pricing.py`, the file name and type, information about adjacent open tabs (here `test_pricing.py`), project structure and file paths, languages and frameworks. Pre-processing uses Fill-in-the-Middle so that code after the cursor counts too. Sent over HTTPS. | Learn 3, step 1 |
| Inbound checks | A proxy server in a GitHub-owned Microsoft Azure tenant filters traffic and blocks attempts to hack the prompt or to make the system reveal how the model generates suggestions. Then the toxicity filter screens for hate speech, inappropriate content and personal data. | Learn 3, steps 2 and 3 |
| Outbound checks | The toxicity filter runs again. The proxy applies a code-quality check for common bugs and vulnerabilities such as XSS and SQL injection. If the organization blocks suggestions matching public code, a suggestion that matches public code is not shown. | Learn 3, step 5; Docs policies; FAQ |
| Comes back | Only a suggestion that passed the checks. A failing response is truncated or discarded, so sometimes nothing appears. | Learn 3, steps 5 and 6 |
| Kept or used afterwards | The prompt is discarded once the suggestion is returned. GitHub does not use Copilot Business customer data to train AI models. Pseudonymous User Engagement Data (for example accepted or dismissed completions) is a separate data type. | Learn 4; Docs policies; FAQ |

## Scenario 2: chat in the IDE, Copilot Business
| Column | Model answer | Source |
|---|---|---|
| Leaves the editor | The chat prompt, the selected function, and the context the chat adds (the active file, references, conversation history of this chat). Sent over HTTPS. | Learn 3, step 1; Learn 4 (chat keeps a conversation history) |
| Inbound checks | Same proxy filter and toxicity filter as scenario 1. | Learn 3 |
| Outbound checks | Same post-processing. Chat adds a formatting step: the response is formatted for the chat window and code is highlighted. | Learn 3, step 5; Learn 4 |
| Comes back | A formatted chat response that Avery must review. The filters reduce risk; they do not prove that the answer about SQL injection is right. | Learn 3; Learn 4 |
| Kept or used afterwards | For Copilot Chat in the code editor, GitHub does not keep prompts and suggestions by default (stated as the default for Copilot Business and Copilot Enterprise). Not used for model training. | Learn 4; Docs policies |

## Scenario 3: chat on GitHub.com, Copilot Enterprise
| Column | Model answer | Source |
|---|---|---|
| Leaves the browser | The prompt and the context of the page or attached items (here the repository file). | Learn 4 (contextual prompts) |
| Inbound checks | Same flow. | Learn 3 |
| Outbound checks | Same flow. | Learn 3 |
| Comes back | A formatted chat response. | Learn 4 |
| Kept or used afterwards | For Copilot in GitHub and Copilot in GitHub Mobile, prompts and suggestions are kept for up to 28 days by default. Not used for model training. | Learn 4; Docs policies |

## Scenario 4: chat in the IDE, Copilot Pro
| Column | Model answer | Source |
|---|---|---|
| Leaves the editor | Same kinds of context as scenario 2. | Learn 3 |
| Inbound checks | Same flow. | Learn 3 |
| Outbound checks | Same flow. Whether matching public code is blocked is Casey's own choice (Allow or Block) in personal Copilot settings. | Docs policies |
| Comes back | A formatted chat response. | Learn 4 |
| Kept or used afterwards | Since 2026-04-24 GitHub may use interaction data (inputs, outputs, code snippets and associated context) from this plan to train and improve AI models **unless Casey opts out** with "Allow GitHub to use my data for AI model training" set to Disabled. Casey has never opened the page, so no opt-out was made there. The changelog adds that an earlier opt-out of the product-improvement setting was retained. Retention periods for individual plans: **not documented in the pages read**; the Learn note limits its retention statement to Business and Enterprise defaults. | Docs policies; Changelog; Learn 4 (note) |

## Differences between the Learn module and the current GitHub pages
| # | Topic | Learn module says | Current GitHub page says |
|---|---|---|---|
| 1 | Who the training opt-out is for | "GitHub Copilot Individual subscribers can opt-out of sharing their prompts" (Learn 4). "Individual" is an older plan name. | Docs policies names Copilot Free, Pro, Pro+ and Max. The changelog of 2026-03-25 named Free, Pro and Pro+. |
| 2 | Feedback loop | Step 6 says Copilot will "grow its knowledge from accepted suggestions" and step 7 speaks of cumulative feedback and interaction data (Learn 3). No plan is named. | GitHub does not use Copilot Business or Copilot Enterprise customer data to train AI models (Docs policies). |
| 3 | Who turns on the public code filter | "administrators can enable a filter" (Learn 3, step 5). | Individual subscribers choose Allow or Block in personal settings; a seat assigned by an organization inherits the organization or enterprise setting (Docs policies). |
| 4 | Context window size | About 200 to 500 lines of code; Copilot Chat "currently operates with a context window of 4k tokens" (Learn 4). | GitHub Docs describes much larger context windows for current models. Treat any number as dated. |
| 5 | Length of a public-code match | "over ~150 characters" (Learn 3). | "65 lexemes or more (on average, 150 characters)" (FAQ); "about 150 characters" of surrounding code (Docs policies). Same idea, different precision. |

For the exam, know the Learn wording. For your work, check the current page.

## Not documented in the pages read (do not state as fact)
- Retention periods for Copilot Free, Pro, Pro+ and Max.
- Whether the Copilot Student plan is covered by the training setting.
- The internal order of checks inside the proxy.
- The GitHub Copilot Trust Center was not read for this course package; the Learn module points to it for details.
