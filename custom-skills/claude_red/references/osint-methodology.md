# OSINT methodology

Work only from public sources and inside the agreed scope, and follow the law and platform terms for every source you use. Source: Skills/recon/offensive-osint-methodology/SKILL.md in SnailSploit/Claude-Red, adapted 2026-11-15. Excluded from this module: sock-puppet creation guidance, including fake identity and disposable number material, and face search tooling. Keep case hygiene, but do not create deceptive personas or run facial recognition identification.

## Workflow

- Define the target, the questions you must answer, and the sources you are allowed to use before you collect anything.

- Select sources by type, starting with infrastructure records, public posts, documents, and media, and record the source of every fact.

- Collect in order, correlate across at least two independent sources, and rebuild a timeline with UTC timestamps.

- Grade every linkage as weak, medium, or strong, document alternatives, and never assert attribution from a single source.

- Report with exact citations, confidence levels, and the limits of what the evidence shows.

## Case hygiene

- Use a dedicated browser profile or container per case and per persona, and avoid logging into personal accounts from case profiles.

- Audit every browser extension before installation, since compromised add-ons have targeted investigators.

- Prefer hardware-backed passkeys for critical accounts, and store recovery codes offline.

- Keep a minimal chain of custody by timestamping actions, hashing key artifacts, and recording tool versions per case.

- Use UTC consistently across notes and screenshots, and archive pages early since posts, handles, and content can change or disappear.

## Cryptocurrency investigation

- Trace transaction flows between wallets with block explorers, and build relationship graphs from addresses and transactions.

- Profile wallets by age, activity patterns, balance changes, and connections to known entities and exchanges.

- Investigate exchanges by tracking deposits, withdrawals, trading patterns, and linked accounts, and check regulatory context where relevant.

- Investigate NFTs by tracking ownership history, sales, transfers, metadata, and connected wallets and marketplaces.

- Use tools such as Cielo, TRM, Arkham, MetaSleuth, Range, Socketscan, Pulsy, Chainalysis, and Elliptic, and treat vendor labels as hypotheses, not ground truth.

- Anchor layer 2 analysis in layer 1 bridge events, then trace inside the rollup with its own explorer, and account for batching, compression, and proof delays.

- Treat bridge and mixer flows carefully, since mint and burn semantics break simple one-to-one flow assumptions, and validate trails with multiple datasets.

- Note finality differences, since optimistic rollups have multi-day challenge periods while zero-knowledge rollups finalize faster but can batch proofs.

## Image analysis

- Run reverse image searches across several engines, including Google Images and Lens, Yandex Images, Bing Image Match, TinEye, and Copyseeker, and vary search terms and time ranges.

- Check embedded metadata with ExifTool or a metadata viewer, and record geolocation, device, and timestamp fields when present.

- Analyze foreground details such as signs, plates, clothing, vegetation, and weather, and background details such as landmarks, buildings, terrain, and infrastructure.

- Compare features manually with maps and street views, and use Overpass Turbo for infrastructure queries and public story maps for area context.

- Extract text from images with OCR, search the extracted text alongside the image, and pull video captions where available for keyword search.

- Check for manipulation with error level analysis, metadata examination, clone detection, and noise analysis, using Forensically, FotoForensics, and the Bellingcat photo checker.

- Verify content credentials with C2PA tooling where the image carries them, and check deepfake signals with Sensity AI.

- Geolocate mountains with PeakVisor, Peakfinder, and PeakLens by aligning silhouettes with 3D models and adjusting angle and elevation.

- Identify fires and environmental change with NASA FIRMS, Sentinel Hub, Global Forest Watch, and Copernicus EFFIS.

- Track planes by finding satellite image timing with Apollo Hunter, then checking FlightRadar24 and ADS-B Exchange, and verify size and features.

## Video analysis

- Find context from signs, banners, architecture, road markings, plates, clothing, and customs, and search for snippets across video platforms.

- Extract metadata with the YouTube Data Viewer and ExifTool, and prefer the original upload over re-encodes to preserve metadata and audio clarity.

- Handle platform specifics by preferring official exports where available, since APIs change often, and by capturing fixed-cadence samples for fast-moving topics.

- Resolve Bluesky handles to DIDs through the AT Protocol identity endpoint, read alias history from the PLC directory log, and treat aliases as leads since the directory does not verify ownership.

- Work Mastodon and the Fediverse by instance, using WebFinger for discovery, FediSearch for cross-instance search, and instance observers for software and policy context, and archive ActivityPub objects as JSON-LD.

- Decode platform snowflake IDs to infer server-side timestamps where the platform exposes them.

- Use auditory clues such as language, dialect, background sounds, and music, with Audacity, Sonic Visualiser, and sound matching tools, and identify tracks with Shazam or SoundHound.

- Extract key frames with FFmpeg or VLC at intervals and at scene changes, stitch panning footage into panoramas, stabilize shaky footage, and analyze frames with image geolocation techniques.

## Chronolocation

- Estimate time from shadows by measuring shadow length and direction, identifying the casting object, and computing solar elevation and azimuth.

- Use SunCalc, ShadeMap, the Bellingcat shadow finder, and the NOAA solar calculator, and match shadow patterns against candidate dates and times.

- Analyze night images with Stellarium, SkyMap, and MoonCalc by matching stars, constellations, and moon phase to simulated skies.

- Use historical satellite imagery from Google Earth Pro and Sentinel Hub EO Browser to narrow dates from environmental change, and record coordinates in WKT with hashed tilesets where reproducibility matters.

## Threat actor investigation

- Define the actor hypothesis, collect seed reports from CERTs and vendors, and extract indicators and tactics from them.

- Harvest indicators such as domains, IPs, hashes, JA3 and JA4 fingerprints, and user agents, then normalize and deduplicate them.

- Validate indicators with passive DNS, certificate transparency logs, sandbox submissions, and open telemetry where possible.

- Map infrastructure by pivoting on certificate fields, shared hosting, name server reuse, registrar accounts, and page fingerprints, and enrich with ASN, WHOIS history, and geolocation.

- Profile artifacts by extracting binary metadata, clustering with fuzzy hashes such as SSDEEP and TLSH, identifying packers and loaders, and searching YARA rules and sandboxes for near matches.

- Pivot on social and procurement signals such as developer handles, code snippets, theses, job posts, and procurement records, and weigh each linkage before asserting it.

- Apply attribution discipline by separating capability from intent and sponsorship, requiring at least three independent weak signals or one strong plus one weak signal before asserting linkage, and preferring durable pivots over ephemeral IPs.

- Map tactics to MITRE ATT&CK, cite sources with exact sections, and mark confidence as low, medium, or high.

- Use infrastructure measurement sources such as BGP toolkits, RIPEstat, BGPView, crt.sh, URLScan, SecurityTrails, and DNSDB for ASN mapping, certificate reuse, fingerprint clustering, and DNS history.

- Work region-specific pivots from official registries, procurement portals, job boards, and local platforms, searching in the local language and transliterations, and record the limits of each registry.

## People and social media investigation

- Enumerate usernames across platforms with WhatsMyName, NameCheckup, and Sherlock, and confirm each hit manually before treating it as the same person.

- Analyze social graphs and content with Maltego, snscrape, and SocialBlade, and pivot across Bluesky and Fediverse instances with handle resolvers and instance explorers.

- Archive profiles, posts, and media early with message IDs, timestamps, and media hashes, since deletion and migration remove evidence.

- Investigate Telegram channels with public analytics such as TGStat, Telemetr, and Combot for growth, overlaps, and forwarding graphs, and export with Telegram Desktop while preserving IDs and UTC timestamps.

- Investigate WeChat official accounts through Sogou search, archive articles with images and web archives, and capture publisher IDs and metadata.

## Infrastructure OSINT

- Discover IPs and domains with Shodan, Censys, Onyphe, and DNSDB, and record exposure dates and service banners.

- Check certificates and passive DNS with crt.sh and SecurityTrails, and pivot on subjects, issuers, serials, and subdomain churn.

- Triage malware artifacts statically with hashes, strings, import tables, PDB paths, and Rich headers, then run dynamic sandboxes such as ANY.RUN, Hybrid Analysis, CAPE, and Tria.ge for network indicators and behavior.

- Cluster samples with fuzzy hashes and YARA matches, normalize indicators to STIX 2.1 where possible, and include ATT&CK technique IDs with reproduction steps.

## Automation and case management

- Capture browser evidence with Hunchly, run isolated workspaces with Kasm, archive web sources with ArchiveBox, and save single-file captures with SingleFileZ.

- Verify synthetic media with Sensity AI, Hive Moderation, and Reality Defender, and treat detector output as a signal, not a verdict.
