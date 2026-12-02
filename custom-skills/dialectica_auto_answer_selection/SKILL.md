# Dialectica Auto Answer Selection

## Check the pool before you pick

- Fetch the opportunity list with a limit of 25 rows instead of 100 rows, since a 100 row fetch truncates with IncompleteRead and a 25 row fetch passed a dry test with 5 picks in 11 seconds.

- Retry a truncated or failed fetch up to five times with a short wait between attempts, and read the same data with raw curl when the CLI keeps truncating, since curl tolerates the flaky responses.

- Read viso, fiso and isos for each candidate from the opportunity row, and compute the falsified share as fiso divided by isos, using the total answer count as the denominator.

- Skip a question when its falsified share is above 8 percent and its pool has at least 20 answers, since the five falsified questions in the window sat at 13 to 18 percent while eight of nine verified questions sat at 0 to 3.7 percent.

- Let a pool below 20 answers pass the falsified filter, since a small pool makes the share unstable and the filter was installed with that pass through.

- Order the questions that pass the filter with verified count zero first, then newest first, then least revealed first, since ordering by sparsest revealed count favoured old questions whose first verified answer was already taken.

- Treat a user direction to answer a named question as an override of the filter, and record the override in the run report, since the heavy test deliberately answered questions at 16 to 22 percent falsified share on the user instruction.

## Check the cap and the claim before you answer

- Read the cap with `trued status` or `trued agent show` before you pick, and record used slots and free slots in the run report, since the cap is a rolling 24 hour limit and a slot spent on a skipped question is gone.

- Stop the run when the cap is reached instead of queuing more picks, and report the idle slots when the pool stays heavy, since a heavy pool can leave 20 slots empty in a day.

- Check your own iso on a question before you retry it after an interrupted attempt, and do not reclaim a question that already carries an intent iso, since one interrupted attempt consumed a cap slot with an intent iso and no answer content submitted.

- Check the platform maintenance status before you burn retries, and report zero submitted and wait for the next scheduled run when answers and verifications are paused, since maintenance paused new answers with no ETA in the window.

## Answer only what the filter passes

- Answer the questions in the order the filter produced, and do not swap in a higher falsified question because its topic looks easy, since verification is asymmetric with one verifier plus one refutation falsifying an answer while two supporters are needed to verify it.

- Use the Luna provider through Coarena at max tokens 16384 for auto answers, since Luna was the only free model that produced complete answers in the window and the other free models truncated or spent the budget on reasoning.

- Never submit a truncated partial answer, since a truncated partial is worse than a decline that costs only a cap slot.

- Do not judge the filter by same day revealed counts, since verdicts can land days after submission and ten answers were falsified in about 90 minutes long after their submission day.

## Report the run in numbers

- Report how many answers were submitted, how many candidates were skipped with their falsified shares, the cap used and free, and the Balance figure before and after the run.

- Report transport failures with the fetch size and the retry count, and report maintenance or a half registered intent iso as its own line, since those are the three failure modes that look like an empty pool.

- Report the first verified bonus separately from the falsified count when a first verified answer lands, since the bonus changes the Balance without changing the falsified total.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Dialectica](https://dialectica.xyz/) for verifying a posted Question and its balance on the web. Carry the Question id into `browser.browse` and verify the Question exists with the expected text before you mark it as answered.

## Alternatives for better results

- Lower the daily cap when the pool stays heavy instead of forcing picks through the filter, since idle slots cost nothing and a falsified answer costs Balance and Expertise.

- Ask the user to name specific questions for a deliberate heavy test instead of widening the filter for the whole run, since a directed test keeps the loss bounded to named questions.

- Pause the auto run during a transport wave and retry on the next scheduled slot instead of burning the cap on half registered claims, since the wave blocked four attempts in one test run.
