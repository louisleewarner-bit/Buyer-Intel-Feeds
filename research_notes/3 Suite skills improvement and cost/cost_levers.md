# Cost levers for recurring, unattended Claude agent runs (scheduled tasks / routines), December 2026

Research date: 7 December 2026. All prices in USD. Sources are Anthropic docs fetched on that date unless noted.

## 1. Current model pricing and whether a Haiku-class model can run scripted tool-calling jobs

### Takeaway
Haiku 5.5 is about 20x cheaper than Sonnet 5.5 on every token category (up to 100k-token prompts). It is a realistic choice for a scripted job where Python does the filtering and Claude only orchestrates a fixed sequence of tool calls. Keep Sonnet 5.5 for anything that needs judgement. The observed ~$0.36/run fits Sonnet 5.5 pricing, and on that model the 1-hour cache *writes*, not the reads, make up most of the bill.

### Cited Findings
- List prices per MTok (input / 5m cache write / 1h cache write / cache read / output) — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing):
  - Opus 5.5: $4 / $5 / $8 / $0.20 / $20
  - Sonnet 5.5: $2 / $2.50 / $4 / $0.10 / $10
  - Sonnet 5: $2 / $2.50 / $4 / $0.20 / $10. The $2/$10 launch price is now permanent, and the planned 1 Sept 2026 rise to $3/$15 was cancelled.
  - Sonnet 4.6: $3 / $3.75 / $6 / $0.30 / $15
  - Haiku 5.5 (prompts ≤100k tokens): $0.10 / $0.125 / $0.20 / $0.01 / $0.50
  - Haiku 5.5 (prompts >100k tokens): $0.50 / $0.625 / $1 / $0.05 / $2.50
  - Haiku 4.5: $1 / $1.25 / $2 / $0.10 / $5
  - Fable 5.2: $8 / $10 / $16 / $0.20 / $40
- Cache reads on Opus 5.5 and Sonnet 5.5 cost 0.05x base input, half the usual 0.1x. 5m writes cost 1.25x base and 1h writes cost 2x base — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Haiku 5.5 sets its price tier per request. "A request's prompt length counts all of its input tokens, including cache reads and cache writes", so once any single request passes 100k tokens the whole request pays 5x — [Pricing, long context](https://platform.claude.com/docs/en/about-claude/pricing)
- Claude 4.7 and later models use a newer tokenizer that produces about 30% more tokens for the same text — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- The tool-use system prompt overhead is 286 tokens on Opus 5.5, Sonnet 5.5 and Haiku 5.5. The bash tool adds 325 tokens and the text editor adds 974 — [Pricing, tool use](https://platform.claude.com/docs/en/about-claude/pricing)
- On the Anthropic API, Claude Code aliases resolve as `haiku` → Haiku 5.5, `sonnet` → Sonnet 5.5 and `opus` → Opus 5.5. Haiku 5.5 needs Claude Code v2.1.293 or later. **The default model on Pro, Max, Ultra, Team and Enterprise is Opus 5.5** — [Model config](https://code.claude.com/docs/en/model-config)
- Opus 5.5, Sonnet 5.5 and Haiku 5.5 default to `medium` effort, and you can set `low`. You can't turn thinking off on Opus 5.5, Sonnet 5.5, Haiku 5.5 or the Fable models — [Model config](https://code.claude.com/docs/en/model-config); [Costs](https://code.claude.com/docs/en/costs)
- Haiku models are always available under organisation model restrictions and can't be disabled — [Model config](https://code.claude.com/docs/en/model-config)
- Haiku 5.5 launched on 7 Oct 2026. Anthropic calls it a "significant step up over Haiku 4.5" in tool use and agents. Terminal-Bench 4.0 scores are 39.2% for Haiku 5.5 and 70.6% for Sonnet 5.5. Anthropic says Sonnet 5.5 and Opus 5.5 remain the better choices for complex agentic work and positions Haiku for narrowly scoped tasks. Launch scores are self-reported — [The New Stack](https://thenewstack.io/anthropic-claude-haiku-5-5/); [Anthropic Haiku page](https://anthropic.com/claude/haiku)
- Anthropic's own advice: "Choose Haiku for simple tasks, Sonnet for most production workloads." Claude Code's docs recommend `model: haiku` for simple subagent tasks — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing); [Costs](https://code.claude.com/docs/en/costs)

### Inferences
- **Checking the observed cost against Sonnet 5.5.** Take a run with ~70k 1h cache-write tokens, ~600k cache reads and ~5k output:
  - 1h writes: 70k × $4/M = $0.28
  - Reads: 600k × $0.10/M = $0.06
  - Output: 5k × $10/M = $0.05
  - Total: about **$0.39**, which matches the observed $0.36–0.41.
  - The same run on Sonnet 4.6 would cost about $0.42 + $0.18 + $0.075 ≈ $0.68. On Opus 5.5 (the plan default) it would cost about $0.56 + $0.12 + $0.10 ≈ $0.78.
  - So the jobs are probably already on Sonnet 5.5, and **cache writes are ~70–75% of each run's cost.** Reads are only ~15%, despite their large token counts.
  - Check that no task is left on "Default", which means Opus 5.5 and roughly 2x the cost.
- **The same run on Haiku 5.5:**
  - If every request stays ≤100k tokens: about $0.014 + $0.006 + $0.0025 ≈ **$0.02–0.03**, roughly 15–20x cheaper.
  - If the later turns pass 100k tokens, those requests cost 5x more, giving roughly $0.08–0.12. That is still ~3–4x cheaper.
  - Keeping context under 100k therefore matters a lot on Haiku.
- **When Haiku is realistic.** Haiku is realistic for the tender-notice check if the prompt is effectively a fixed script: run script A, read the counts it prints, then call `ArtifactData` batch with a JSON file the script produced. The more judgement stays in the prompt (deciding relevance, writing prose), the more failure risk Haiku carries.
- **Suggested trial.** Run the tender check on Haiku for 1–2 weeks next to a Sonnet run, and compare the written rows. Keep the morning digest on Sonnet if it writes prose for a human.

### Gaps
- No independent benchmark of Haiku 5.5 on long, multi-step MCP/tool-calling reliability was found. Launch figures are vendor-reported.
- The run's actual model and output-token counts were not visible. The Sonnet 5.5 conclusion is inferred from the cost match.

## 2. How scheduled tasks bill, how usage limits count, and per-task model choice

### Takeaway
Cloud scheduled tasks draw on the same subscription usage pool as interactive Claude Code and claude.ai. Once the 5-hour or weekly limit is hit, runs are rejected (which caused the USAGE_LIMIT_REACHED failure) unless usage credits are turned on. Each task has its own model and effort selector, so a per-task model choice is supported and documented.

### Cited Findings
- "Scheduled tasks draw down subscription usage the same way interactive sessions do." Each task belongs to an individual account, and its runs count against that account's usage and limits — [Routines / scheduled tasks docs](https://code.claude.com/docs/en/routines)
- "When a scheduled task hits your subscription usage limit, organizations with usage credits turned on can keep running scheduled tasks on metered overage. Without usage credits, additional runs are rejected until your usage window resets." You turn credits on at claude.ai/settings/usage — [Routines](https://code.claude.com/docs/en/routines)
- The hourly limits are separate from usage. Scheduled runs are capped at 100 per hour per account, and over the cap the run waits. Run now and API fires are capped at 30 per hour per task. None of these hourly caps has overage — [Routines](https://code.claude.com/docs/en/routines)
- Per-task model: "Select a model in the prompt input's model selector for Claude to use on every run… **Effort** in the same selector shows the current level." The selector's "Default" option offers no effort levels — [Routines](https://code.claude.com/docs/en/routines)
- A task can be turned off with a usage-credits notice if its model "requires usage credits" (for example Fable) — [Routines](https://code.claude.com/docs/en/routines)
- Paid plans have a session limit that resets 5 hours after the first message, plus weekly limits. Usage depends on "the model selected, and the effort level". "Weekly limits apply across all models", and some plans also have a separate weekly Fable limit. Usage across claude.ai, Claude Code and Claude Desktop shares the same limit. Last updated 4 Nov 2026 — [Usage limits help article](https://support.claude.com/en/articles/11647753)
- On Team/Enterprise, usage draws from a per-seat allowance (5-hour rolling window plus weekly window) that is shared with Claude chat and Cowork — [Costs](https://code.claude.com/docs/en/costs)
- After a session or weekly limit message, switching model doesn't restore access, because that window is shared across all models. Switching does help after a model-specific "Opus limit" or "Sonnet limit" message — [Costs](https://code.claude.com/docs/en/costs)
- **Conflict on daily run caps.** The official English docs list only the hourly caps above. A GitHub issue quotes the error "Your plan gets 3 daily cloud scheduled sessions", and a third-party DEV post lists caps of Pro 5, Max 15 and Team/Enterprise 25. Neither could be confirmed in the current docs — [GitHub issue](https://github.com/anthropics/claude-code/issues/40124); [DEV Community](https://dev.to/nishilbhave/claude-scheduled-tasks-mine-ran-85-hours-and-burned-60-of-my-limit-53p3)
- Within plan usage, Claude Code requests a **1-hour cache TTL for the main conversation** on a subscription. On usage credits or an API key it drops to 5 minutes — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)

### Inferences
- Because the pool is shared, the background jobs compete with the user's own interactive bid-writing work. A heavy interactive day can starve the nightly job, and the reverse is also true.
- Two reliability levers here cost nothing in tokens:
  1. Turn on usage credits with a low monthly spend cap. A run that hits the limit then overflows to metered billing at a few cents instead of failing.
  2. Schedule the nightly job well after the user's usual working hours, so the 5-hour window has reset.
- The help article says the model affects usage, but Anthropic publishes no weighting. It is reasonable but **unverified** that a Haiku run draws much less plan allowance than a Sonnet run, in proportion to its price.

### Gaps
- No published conversion from tokens to percent of plan allowance, either per model or per cache category. It is unknown whether 1h cache writes count more heavily against plan limits than 5m writes.
- The daily cap on cloud scheduled sessions per plan is unclear (see the conflict above).

## 3. Techniques to cut tokens per run, and which save most when cache reads dominate token counts

### Takeaway
On Sonnet 5.5 the biggest dollar items are (a) the per-run cache *write* of the startup prefix plus every new tool result, and (b) the per-turn re-read of the growing context. Ranked by likely saving for this workload:
1. Don't start the LLM at all when nothing changed.
2. Switch the scripted job to Haiku 5.5.
3. Collapse ~25 turns to ~3–6 by having one script do all the reads, filtering and batch-payload building.
4. Shrink the startup prefix: remove connectors, plugins and skills the task doesn't need, and shorten the prompt.
5. Use a 5-minute cache TTL instead of 1 hour.
6. Set effort to low.
7. Combine jobs, but only where they share context.

### Cited Findings
- "Token costs scale with context size… Claude Code sends your full conversation with every request, and each time Claude uses tools it sends another request carrying that batch of tool results… re-reads that history at the cached token rate" — [Costs](https://code.claude.com/docs/en/costs)
- When you create a task, all your connected MCP connectors are included by default, and the docs say to remove any the task doesn't need — [Routines](https://code.claude.com/docs/en/routines)
- MCP tool definitions are deferred by default, so only tool names and server instructions enter context until a tool is used. "Prefer CLI tools when available… they don't add any per-tool listing." Disable unused servers — [Costs](https://code.claude.com/docs/en/costs)
- Skills load on demand, while CLAUDE.md loads at session start, so keep CLAUDE.md under 200 lines. Hooks can pre-filter output, for example grep a 10,000-line log down to the error lines, which "reduc[es] context from tens of thousands of tokens to hundreds" — [Costs](https://code.claude.com/docs/en/costs)
- Thinking tokens are billed as output. Lowering effort reduces cost on simple tasks — [Costs](https://code.claude.com/docs/en/costs)
- Anthropic Engineering (4 Nov 2025): moving tool orchestration into code and filtering data before it reaches the model cut one example from 150,000 to 2,000 tokens (98.7%). Loops, conditionals and retries run in code "instead of alternating model turns and tool calls" — [Code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp)
- TTL can be set per bucket with `CLAUDE_CODE_PROMPT_CACHE_TTL` (`5m` or `1h`), the `promptCacheTtl` setting, or `FORCE_PROMPT_CACHING_5M=1`. Requires Claude Code v2.1.242 or later — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- On TTL choice: "Use 5 minutes when a prompt is sent more often than every 5 minutes, since refreshes are free." A 1h write costs 2x base and only pays off after two reads, against one read for a 5m write — [API prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching); [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Cloud environments support environment variables and a cached setup script, which "doesn't re-run on every session" — [Routines](https://code.claude.com/docs/en/routines)
- The API-trigger `/fire` endpoint lets you start a task by HTTP POST with a bearer token. It ships under beta header `experimental-cc-routine-2026-04-01`, and fires are capped at 30 per hour per task — [Routines](https://code.claude.com/docs/en/routines)
- `/usage` on a subscription shows attribution by skill, subagent, plugin and MCP server, plus recommendations such as "Trim CLAUDE.md · 49k tokens per request" — [Costs](https://code.claude.com/docs/en/costs)

### Inferences (ranked levers with rough numbers for a $0.36 Sonnet 5.5 run)
1. **No-op exit / conditional firing (saves up to 100% of a run).**
   - Cheapest form: a GitHub Actions (or other) cron runs the fetch-and-diff script for free and calls the task's `/fire` endpoint only when new notices exist.
   - In-session form: make the very first instruction "run `precheck.py`; if it prints `NO_CHANGE`, stop". That still pays the startup prefix write (~40–60k tokens, about $0.16–0.24 on Sonnet 5.5) but avoids the other ~20 turns.
   - If, say, half of the 3x-daily checks find nothing new, this alone saves ~40–50% of that job's spend. The save fraction is unknown; it depends on real hit rates.
2. **Haiku 5.5 for the tender check (~75–95% saving per run; see Q1).** This combines with lever 3, because fewer turns keep each request under the 100k threshold.
3. **Fewer turns (roughly linear saving).**
   - Cache reads ≈ turns × average context, and each turn also writes its new delta.
   - Replace 25 turns of `ArtifactData` list/get calls with one script run that prints a compact summary and writes a ready-made batch JSON. The agent then makes one `ArtifactData` batch call (file_path input) and one confirm step.
   - Going from 25 to about 5 turns would cut reads by ~80% and cut the incremental writes too. Rough result: $0.36 → ~$0.20, with the remainder mostly the fixed prefix write.
   - The work is still limited by whatever the artifact DB tools must do inside the session (see Q5).
4. **Shrink the fixed startup prefix (it is paid on every run).**
   - The ~50–90k of cache creation per run is mostly the system prompt, tool and skill listings, connector instructions, CLAUDE.md and the task prompt.
   - Remove all connectors the task doesn't use. Plugin skills (whose descriptions are listed in the system prompt) also add up; trim any not needed in the task's environment or repo.
   - Move long instructions out of the task prompt into a script or a skill that loads only on demand.
   - Each 10k tokens cut saves $0.04 per run on Sonnet 5.5 at the 1h write rate, or $0.002 on Haiku 5.5.
5. **5-minute TTL (≈37% off cache-write cost on a subscription).**
   - The main conversation defaults to the 1h TTL (2x) on a subscription, but a short unattended run never idles more than 5 minutes between turns.
   - Setting `CLAUDE_CODE_PROMPT_CACHE_TTL=5m` as a cloud-environment variable changes 70k × $4/M = $0.28 into 70k × $2.50/M = $0.175, about $0.10 saved per run.
   - **Caveats:**
     - Unverified whether this changes *plan-allowance* consumption (the conversion isn't published).
     - It must be checked that the cloud environment passes the variable through to Claude Code.
     - A long-running script (over 5 minutes) between turns would cause a full cache miss.
6. **Effort `low`.** This cuts thinking and output tokens. Output is about $0.05 of a run, so the saving is modest (a few cents). Change effort at task setup, not mid-run, to avoid cache invalidation on some models.
7. **Combine jobs into one session (situational).**
   - Combining saves one startup prefix write (~$0.16–0.24 on Sonnet 5.5) per merged job.
   - But every later turn re-reads the extra context, and one failure now kills both jobs.
   - Worth doing only when both jobs run at the same time and are short, for example the morning digest plus the first tender check of the day.
   - Not worth it for the nightly award feed, given the reliability risk.

### Gaps
- No official breakdown of how many prefix tokens a cloud scheduled task's system prompt, tool list and skill list take. Measure with `/context` or `/usage` in a matching session.
- No documentation that `CLAUDE_CODE_PROMPT_CACHE_TTL` is honoured in cloud scheduled runs specifically. It is documented for Claude Code generally.

## 4. Prompt caching across tool-call turns: why cache reads grow with turns and how to reduce them

### Takeaway
Every tool call is a new API request that re-sends the whole conversation. Cached-token reads therefore grow roughly quadratically: turn n reads everything from turns 1 to n-1. Fewer turns, smaller tool outputs and a smaller fixed prefix all reduce them. Caching itself works fine and should stay on.

### Cited Findings
- Claude Code "re-sends the full context: the system prompt, your project context, every prior message and tool result, and your new message… The API caches by matching the start of each request" — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- With automatic caching, each request reads the earlier prefix from cache and writes only the newest turn. Consecutive `tool_use` or `tool_result` blocks count as one lookback position. There is a 20-block lookback window for finding earlier cache entries — [API prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- Things that invalidate the cache:
  - a model switch (each model has its own cache)
  - a change of effort level on most models (not on Opus 5.5, Sonnet 5.5 or Haiku 5.5 with a subscription or API key)
  - toggling fast mode
  - adding MCP tools when they are not deferred
  - compaction
  - accumulating images
  - a Claude Code upgrade

  — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- Cache scope is effectively per machine and directory. Sequential sessions share a prefix only when the git-status snapshot at startup matches — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- Anthropic's Claude Code team (30 Apr 2026): "caching is a prefix match", so don't change tools or models mid-conversation and pass state updates in messages. A few points of cache-miss rate noticeably affect cost. Switching a 100k-token conversation to Haiku mid-session costs more than staying put; use a subagent to change model instead — [Prompt caching is everything](https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything/)
- Minimum cacheable prefix is 512 tokens on Sonnet 5.5, Opus 5.5 and Haiku 5.5 — [API prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

### Inferences
- Rough model of a run:
  - P = startup prefix, Δ = average new tokens per turn, N = turns
  - Cache reads ≈ N·P + Δ·N²/2
  - Cache writes ≈ P + N·Δ
  - With P ≈ 40k, Δ ≈ 1.5k and N = 25: reads ≈ 1.0M + 0.47M. That is at the top of the observed 250–900k range, so P or N is probably somewhat smaller in practice.
- Ways to reduce it:
  - Cut N; this is the dominant term.
  - Cut P (connectors, skills, prompt).
  - Cut Δ by having scripts print counts and IDs only, never raw rows. The current scripts already print only counts, which is good. The `ArtifactData` list/get results are probably the big Δ contributors.
- Cross-run cache reuse is not achievable here. Runs are hours apart (beyond even the 1h TTL), each run is a fresh cloud container, and the git snapshot differs.
- Don't switch model, effort or connectors mid-run, and don't let a skill with a `model:` field run inside the main loop. Any of these forces a full uncached re-read.

### Gaps
- No Anthropic doc gives a per-turn token profile of a scheduled cloud session. The model above is derived from the documented mechanism.

## 5. Avoiding the LLM for deterministic parts, and whether artifact databases can be written without Claude

### Takeaway
Fetching, diffing and filtering tender feeds can run for free in GitHub Actions or a Vercel cron. No documented API exists for writing a claude.ai artifact's shared database from outside Claude, so a Claude session (or a viewer's page interaction) must still do the final write. Two hybrid patterns avoid most LLM cost:
- **External pre-check plus conditional firing:** GitHub Actions does the work and calls the task's `/fire` endpoint only when there is something to write.
- **Live pull at view time:** the artifact page reads fresh data through an MCP connector when someone opens it, so nothing needs writing on a schedule.

### Cited Findings
- Artifacts are "one self-contained page with no backend". The page's CSP lets `fetch`/XHR reach only the page's own origin and the Google Fonts hosts, so a page can't call arbitrary external APIs itself — [Artifacts docs](https://code.claude.com/docs/en/artifacts)
- An artifact page can call claude.ai MCP connectors each time someone views it, so it "shows current data rather than a snapshot". The calls use the *viewer's* connected account, viewers approve access first, and local `.mcp.json` servers can't be called from a published page — [Artifacts docs](https://code.claude.com/docs/en/artifacts)
- The only documented external APIs for artifacts are the Enterprise Compliance API endpoints, which list, get version and delete. None writes data — [Artifacts docs](https://code.claude.com/docs/en/artifacts)
- The help centre describes artifact storage as personal or shared, text-only, with a 20 MB limit per artifact. No external write API is mentioned. A third-party claim of a 100 MB / 25,000-record limit conflicts with this — [What are artifacts (help centre)](https://support.claude.com/en/articles/9487310-what-are-artifacts-and-how-do-i-use-them); [Geeky Gadgets](https://www.geeky-gadgets.com/claude-artifacts-team-collaboration/)
- Scheduled tasks can be fired by HTTP POST with a per-task bearer token, for example from CI. GitHub event triggers also exist, with per-task and per-account hourly caps — [Routines](https://code.claude.com/docs/en/routines)

### Inferences
- **Pattern A: GitHub Actions does the work, Claude only writes.**
  - A free Actions cron runs the existing Python filters and commits a small "new items" JSON to the repo.
  - It calls `/fire` only if that JSON is non-empty, optionally passing the file path as context.
  - The Claude run then becomes "read `pending.json`, then one `ArtifactData` batch", which is 3–5 turns and a good fit for Haiku.
  - This removes no-change runs entirely and shrinks the rest.
- **Pattern B: the page reads live data, nothing is written.**
  - If the data source can be exposed as a claude.ai connector (a custom MCP server the user controls), the artifact page can fetch fresh results on load.
  - That eliminates the scheduled write for read-only views such as the digest.
  - Trade-offs: each viewer needs the connector connected, and the data is not stored in the shared database.
- Both patterns need care with secrets: store keys as GitHub secrets, and keep the `/fire` token secret.

### Gaps
- No official statement found on whether artifact shared-database APIs will be opened to external clients. Absence of documentation is not proof that none exists.
- The `/fire` endpoint is beta (`experimental-cc-routine-2026-04-01`), so its shape may change.

## 6. Message Batches API discount and whether it applies

### Takeaway
The Batch API gives 50% off input and output and stacks with caching. It applies only to direct Messages API calls billed to an API (Console) account. It doesn't apply to Claude Code scheduled tasks on a subscription, and it doesn't apply to Claude Managed Agents sessions. It is only relevant if a job were rebuilt as a script that calls the API directly and can wait up to 24 hours. Rebuilding that way would also lose the `ArtifactData` tool.

### Cited Findings
- "The Batch API allows asynchronous processing of large volumes of requests with a 50 percent discount on both input and output tokens." Example rates: Sonnet 5.5 $1/$5, Haiku 5.5 $0.05/$0.25 (≤100k). Batch and caching discounts stack. Fast mode is not available with Batch — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- For Claude Managed Agents, "Batch API discount… Sessions are stateful and interactive. There is no batch mode." Managed Agents add $0.08 per session-hour of runtime — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Programmatic tool calling (status: stable, supports Haiku 5.5, Sonnet 5.5 and Opus 5.5) lets Claude call tools from code in a container to cut round trips. It is an API feature, not a Claude Code scheduled-task setting — [Programmatic tool calling](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling)
- Max, Ultra and Team plans include monthly API credits that can be claimed in the Console — [Pricing FAQ](https://platform.claude.com/docs/en/about-claude/pricing)

### Inferences
- For this workload, the Batch API is mostly irrelevant. Where an LLM judgement step is genuinely needed and can be done as a single API call (for example, classifying 50 new notices as relevant or not), a GitHub Action could call the Messages API with Haiku 5.5 on Batch for a fraction of a cent. It could also use plan-included API credits if the plan has them. The artifact write would still need a Claude session.
- Rough monthly scale today:
  - Tender check: ~66 runs × $0.36 ≈ $24
  - Digest: ~22 runs × $0.41 ≈ $9
  - Nightly award-feed job: cost unknown
  - Total: roughly $35–50 a month of token-equivalent usage.
- With levers 1–3 (conditional firing, Haiku, fewer turns), the tender check could plausibly fall to a few dollars a month. These are estimates, not measurements.

### Gaps
- The nightly job's per-run cost was not provided.
- Real no-change rates for the tender check are unknown, so the size of the conditional-firing saving can't be pinned down.
