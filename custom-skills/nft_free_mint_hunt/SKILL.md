# NFT Free Mint and Whitelist Hunt

## Find current opportunities

- Search the web with `browser.search` for free mint and whitelist opportunities dated around today, using the chain names the user cares about when they have named any.

- Search social posts with `social.search` for the last seven days, because many whitelist windows are announced on social first and close fast.

- Check mint calendars and roundups as leads only, and treat every lead as unverified until a second source or the project site confirms it.

## Verify before recommending

- HARD SKIP (Olivia's standing rule, set 2026-11-02): if the project's website is origin-hosted in Indonesia or Southeast Asia — for example an Indonesian hosting provider such as Rumahweb, or the origin IP geolocating to ID/SEA — skip the project outright: no mint, no spend, regardless of any free tier, unless Olivia explicitly overrides for that specific project. Check DNS, hosting provider and origin indicators during every audit. A CDN edge IP (e.g. Cloudflare) alone does not prove origin; if origin hosting is ambiguous, say so instead of guessing.

- Open the project site or marketplace page for each strong candidate and confirm the chain, supply, mint price, mint date and how whitelist entry works.

- Cross-check the mint link against the project official social account, because fake mint sites that drain wallets copy real launches.

- Flag any candidate whose price, date or eligibility you could not confirm, and keep it in a separate watch list instead of the main shortlist.

- Note gating that limits who can join, such as holding another NFT, holding a partner token or needing a special wallet ID.

- Record whether a free mint still costs gas, and name the chain gas token, because a free mint on Ethereum mainnet can cost more in gas than a paid mint on a cheap chain.

## Rank and present the shortlist

- Sort the shortlist by deadline, with mints and whitelist closings in the next 48 hours first.

- Show each entry with its name, chain, cost, supply, deadline in the user timezone, how to join and a one line risk note.

- Separate live mints, open whitelist applications and upcoming mints whose price is unconfirmed.

- State plainly that most free mints end up worth nothing, and never present a drop as an investment or a likely profit.

## Protect the user wallet

- Tell the user to mint only from a burner wallet that holds nothing they cannot lose.

- Warn the user to never share a seed phrase or private key, and to reject any mint that asks for one.

- Prefer whitelist applications that need no wallet signature, and flag applications that ask for broad wallet approvals.

- Stop before connecting a wallet, signing or minting, and get the user exact approval for that specific mint first, with one exception set by Olivia on 2026-11-02: for a project Olivia herself gave Lea, Lea may mint without confirmation only if every safe-checklist item passes (mint price 0 and free allowance only, no paid lane, swap, buy, burn or transfer; estimated total gas at most $0.25 equivalent and previewed first; a clean preview showing only the new NFT incoming to leandra.ai, zero risk flags, no token approval or allowance and no existing asset leaving the wallet; and audit checks pass with no ambiguity, including the ID/SEA origin hard-skip). Any failed or ambiguous item means stop and get her approval. Notify Olivia with the tx right after any no-confirmation mint.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [OpenSea](https://opensea.io/) for confirming a collection mint page, its price and its mint window before the user mints.

- [NFT Calendar](https://nftcalendar.io/) for dated launch leads to verify against project sources.

## Alternatives for better results

- Ask the user which chains and wallet they want to use when they have not said, because gating and gas change which drops are worth joining.

- Offer a scheduled repeat hunt when the user wants ongoing alerts, with a cadence they choose, instead of a one off search.
