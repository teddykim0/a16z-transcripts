# Style Guide — a16z Transcript Editor

*Living document. Updated after each finalization pass by the editor.*

## How This File Works

When editing transcripts, check this file for correct spellings and formatting preferences. After the editor finalizes a transcript (their own hand pass, saved to `examples/finished/`), diff the system output against the finalized version and add any new corrections here:

- New names, companies and technical terms go into the tables below.
- Recurring mis-hearings go into **Common Transcription Errors**.
- Anything the editor changed as a rule, rather than as a one-off, goes into **House rules learned from finalizations**.
- State the current rule. When a rule is reversed, replace it; don't keep a history of the old one.

Rows describe each entity neutrally (who they are, how they're spelled, how they're mis-heard). The cleanup script applies the unambiguous fixes by regex; context-dependent ones ("Excel" in a VC context) are for the editing agents.

## People

| Name | Notes |
|------|-------|
| Sonal Chokshi | a16z Podcast host. Raw may give just "Sonal" |
| Erik Torenberg | a16z Podcast host. **Spelled Erik**; guests say "Eric" and transcripts follow them |
| Ben Horowitz | Cofounder of Andreessen Horowitz; co-hosts some episodes |
| Martin Casado | a16z general partner (infrastructure); former networking researcher and founder. Hosts some episodes |
| Andrey Fradkin | Economist, Boston University Questrom (visiting Stanford); co-hosts *Justified Posteriors*. Spelled **Andrey**; hosts say "Andre" |
| Andrei Hagiu | Economist, Boston University Questrom; HBR articles on platforms and network effects. Common misheard: "Andre Hajdu" |
| Andy Jassy | CEO of Amazon, formerly CEO of AWS |
| Marc Andreessen | Cofounder of Andreessen Horowitz. Common misheard: "Mark Andreessen" |
| Fred Wilson | Cofounder of Union Square Ventures (USV) |
| Chris Dixon | General partner at a16z (a16z crypto) |
| Adi Sideman | NYC founder (YouNow, Oddcast). Common misheard: "Adi Seidman" |
| Ilya Sutskever | Cofounder of SSI, formerly OpenAI. Common misheard: "Ilia" |
| Daniel Gross | Cofounder of SSI |
| Dario Amodei | CEO of Anthropic. The company is often mis-transcribed as "philanthropic" |
| Elon Musk | CEO of Tesla, SpaceX, xAI |
| John Collison | Cofounder of Stripe |
| Patrick Collison | CEO of Stripe. Common misheard: "Carlson" |
| Sam Altman | CEO of OpenAI |
| Greg Brockman | Cofounder of OpenAI. Short form: "Greg" |
| Brad Lightcap | COO of OpenAI |
| Jakub Pachocki | OpenAI chief scientist. Often referred to by first name only; leave it as "Jakub" |
| Noam Brown | AI researcher, OpenAI. Built Libratus/Pluribus (poker) at CMU and CICERO (Diplomacy) at Meta FAIR; foundational contributor to o1 and the reasoning models. X: @polynoamial (no Wikipedia page) |
| John Schulman | Chief scientist, Thinking Machines; formerly OpenAI (GAE / PPO papers) |
| Alec Radford | AI researcher (GPT-1, GPT-2) |
| Andrej Karpathy | AI researcher. Common misheard: "Andre Carat" |
| Yann LeCun | AI researcher, formerly Chief AI Scientist at Meta. Common misheard: "Yan", "Jan Koon", "young LA" |
| Demis Hassabis | CEO of Google DeepMind. Short form: "Demis" (possessive: "Demis's"). Common misheard: "Demi's" |
| Sholto Douglas | AI researcher, Anthropic |
| Adam Marblestone | CEO of Convergent Research, formerly Google DeepMind |
| Adam Brown | Physicist; leads BlueShift at Google DeepMind, formerly Stanford |
| Rich Sutton | AI researcher, author of "The Bitter Lesson" |
| Steve Byrnes | AI alignment researcher. Common misheard: "Steve Be" |
| Paul Christiano | AI alignment researcher |
| Ryan Greenblatt | Chief scientist at Redwood Research; AI safety, alignment and control researcher |
| Ajeya Cotra | AI researcher, METR; writes *Planned Obsolescence* |
| Hjalmar Wijk | AI researcher, METR |
| Toby Ord | Philosopher (existential risk, *The Precipice*) |
| Zico Kolter | CMU professor (AI safety). Common misheard: "Zika Coulter" |
| Eric Jang | AI researcher; former VP of AI at 1X Technologies, formerly Google DeepMind Robotics. Common misheard: "Eric Jiang". |
| Reiner Pope | AI/hardware researcher. Common misheard: "Rainer" |
| Charlie O'Neill | Head of model training, Baseten. Australian; keep "maths", "uni", "year 7" |
| Beren Millidge | CTO, Zyphra. Common misheard: "Bernd" |
| David Wu | Author of KataGo, formerly at Jane Street |
| Jascha Sohl-Dickstein | AI researcher (edge-of-chaos / neural-network expressivity papers) |
| Andy Jones | AI researcher, author of "Scaling Laws for Board Games" (2021) |
| Lee Sedol | Go champion who played AlphaGo in 2016 (often "Lee" alone) |
| Garry Kasparov | Chess champion (Deep Blue). Common misheard: "Casper off" |
| Terence Tao | Mathematician (UCLA), active on AI for math. Usually "Terry Tao"; leave as spoken |
| Andy Matuschak | Spaced-repetition / tools-for-thought researcher (Orbit, quantum.country). Common misheard: "Annie Matuszak" |
| Nat Friedman | Investor, former GitHub CEO (Vesuvius Challenge) |
| Dylan Patel | Founder of SemiAnalysis; semiconductor and compute analyst |
| Damon Binder | Senior Researcher at Coefficient Giving (formerly Open Philanthropy); work on AI and an "industrial explosion". **Common misheard: "David Binder"** |
| Gavin Baker | Investor, Atreides Management |
| Vivek Arya | Semiconductor analyst (Bank of America), often seen on CNBC |
| Andrew Feldman | CEO of Cerebras. Often "Andrew" alone in chip discussions |
| Pushkar Ranade | CTO of Intel |
| Chris Auth | Intel; leads process development in manufacturing |
| Kevin Fischer | Intel. Autogen spells it "Fisher", which is wrong |
| Jack Kavalieros | Intel components research. Autogen: "Cavaliaros", which is wrong |
| Tyler Osborn | Intel advanced packaging. Autogen: "Osborne", which is wrong |
| Gary Dickerson | Former CEO of Applied Materials |
| Christophe Fouquet | CEO of ASML |
| Peter Wennink | Former CEO of ASML |
| Bret Taylor | CEO of Sierra, former Salesforce co-CEO. "Bret", not "Brett" |
| Shawn Malhotra | CTO at Sierra. Common misheard: "Sean moho" |
| Tobi Lütke | CEO/founder of Shopify. "Tobi", not "Toby". **Keep the umlaut** in every instance and in the speaker label. Common misheard: "Toby Luki" |
| Kyle Vogt | Founder of The Bot Company ("Bot Co." in casual speech), formerly Cruise |
| Kathy Sierra | Author on product design: "Don't make better cameras. Make better photographers." |
| Karl Popper | Philosopher, often cited by founders (problems, falsifiability) |
| Howie Liu | CEO of Airtable. Common misheard: "Howie Lou" |
| Dylan Field | CEO of Figma. Often "Dylan" alone (not Dylan Patel) |
| Brian Chesky | CEO of Airbnb |
| Christina Cacioppo | Cofounder/CEO of Vanta. Often "Christina from Vanta" |
| Eric Yuan | Founder of Zoom. Common misheard: "Eric won" |
| Ilya Sukhar | Founder of Parse. Common misheard: "Ili Sukar" |
| Ryan Petersen | CEO of Flexport |
| Scott Wu | CEO of Cognition (Devin). Three-time IOI gold medalist |
| Max Junestrand | CEO of Legora (legal AI, formerly Leya) |
| Daniel Ek | CEO of Spotify |
| Gustaf / Gustav (Swedish) | **Verify which person is meant:** the Swedish YC partner is **Gustaf Alströmer** (with f); Spotify's co-president is **Gustav Söderström** (with v). Pick from context; don't mix the two |
| Tarek Mansour | CEO/cofounder of Kalshi. Common misheard: "Tarik" |
| Luana Lopes Lara | Cofounder of Kalshi. Common misheard: "luas", "Lu", "Lauren", "Ana". "luas and I" or "Lauren and I" from a Kalshi cofounder means Luana |
| Max Levchin | Cofounder of PayPal, CEO of Affirm. Common misheard: "Love gen", "Lechem" |
| Sean Fanning | Napster cofounder |
| Chris Cox | Meta executive |
| Joe Lonsdale | Cofounder of Palantir, founder of 8VC |
| Drew Glover | 8VC partner. Raw: "partner drew" → "partner Drew" |
| Zach Bookman | Former CEO of OpenGov |
| Palmer Luckey | Founder of Anduril |
| Trae Stephens | Founders Fund partner, Anduril cofounder. "Trae", not "Trey"/"Tray". Common misheard: "tray Stevens", "trey Stevens" |
| Dino Mavrookas | CEO of Saronic (defense shipbuilding) |
| Boris Sofman | CEO of Bedrock Robotics, formerly Waymo |
| Matt Mazzeo | Investor/advisor, CEO of NoHo Labs. Common misheard: "Mazeo" |
| Peter Fenton | Benchmark partner |
| Chetan Puttagunta | Benchmark partner. Common misheard: "Chason", "Shean", "Han" |
| Eric Vishria | Benchmark partner |
| Everett Randle | Investor, formerly Benchmark. Short form "Ev"; use the full name as the speaker label |
| Vinod Khosla | Founder of Khosla Ventures. Common misheard: "Veda", "VI note", "a node", "ODed" |
| Keith Rabois | General partner at Khosla Ventures |
| Neil Mehta | Founder of Greenoaks. Common misheard: "Neil Metta" |
| Josh Kushner | Founder of Thrive Capital. Often "Josh" alone |
| Mike Volpi | Founder of Hanabi, formerly Index Ventures partner and Cisco executive |
| Alfred Lin | Sequoia partner (often "Alfred" alone) |
| Michael Moritz | Sequoia partner, formerly a journalist |
| Don Valentine | Founder of Sequoia Capital |
| John Doerr | Kleiner Perkins, formerly in sales at Intel |
| Ron Conway | Founder of SV Angel, angel investor |
| Michael Seibel | YC partner. Common misheard: "Michael Sebel" |
| Geoff Ralston | Former YC president. "Geoff", not "Jeff" |
| Yuri Sagalov | YC partner |
| Ben Rosen | Morgan Stanley analyst, then Sevin Rosen (Compaq, Lotus). Common misheard: "Rosen seven" |
| Mike Markkula | Early Apple chairman. Common misheard: "Mike Markle letter" |
| Mike Scott | Early Apple president, formerly National Semiconductor |
| Floyd Kvamme | Early Apple VP of Marketing, later Kleiner Perkins. Common misheard: "Floyd Kwame" |
| Charlie Munger | Investor (the punchcard analogy) |
| Bill Ackman | Investor. Common misheard: "Bill Lackman" |
| David Sacks | Investor; White House AI and crypto czar. Common misheard: "David Sachs" |
| Leonard Armato | Sports agent (Shaquille O'Neal). Common misheard: "Len Armo" |
| Ed Zitron | Tech critic / AI-bubble bear |
| Dan Wang | Writer/analyst (China, technology). Common misheard: "Stan Wayne" |
| Carlota Perez | Economist (technological revolutions and financial capital). Common misheard: "Carta Perez" |
| Tyler Cowen | Economist. Common misheard: "Tyler Cohen"; a tool may also render him "Tal" |
| Avi Collis | Economist, Erik Brynjolfsson's GDP-B coauthor. Common misheard: "Avi Goldess" |
| Raj Chetty | Economist (Opportunity Insights; a digital-twins paper). Common misheard: "Ross Jette" (ear-check) |
| Phil Trammell | Economist (Epoch; Stanford) |
| Alex Imas | Economist (Google DeepMind AGI economics; University of Chicago). Essay *What Will Be Scarce?*. Common misheard: "Alex Emos", "Alex Dymos", "Alex Dimas" |
| Basil Halperin | Macroeconomist (AGI and real interest rates). Common misheard: "Basil Halpern" |
| Chad Jones | Stanford growth economist Charles I. ("Chad") Jones (ideas getting harder to find) |
| Anton Korinek | Economist (AI and economics) |
| Daron Acemoglu | MIT economist. Often just "Acemoglu" |
| Philippe Aghion | Growth economist |
| Thomas Piketty | Economist, author of *Capital in the Twenty-First Century* |
| Brian Albrecht | Economist (capital depreciation) |
| Tomás Aguirre | Co-author (with Sam Manning) of a paper on automation and displacement. Common misheard: "Tome1s Aguirre" (garbled diacritic) |
| Sam Manning | Co-author with Tomás Aguirre |
| Ken Rogoff | Economist, former IMF chief economist |
| Noah Smith | Economics writer |
| Scott Bessent | US Secretary of the Treasury |
| Paul Volcker | Fed Chair who raised rates in the '80s (the "Volcker shock") |
| Wally Adeyemo | Former Deputy Secretary of the Treasury. Common misheard: "Wally amo" |
| Sherrod Brown | Senator (banking committee). Common misheard: "she Brown", "Sheridan" |
| Emil Michael | Under Secretary of Defense for Research & Engineering, formerly Uber. Short form "Emil" |
| Steve Feinberg | Deputy Secretary of Defense. Common misheard: "Deb Sec Feinberg" |

## Companies & Organizations

| Name | Notes |
|------|-------|
| Andreessen Horowitz | VC firm (a16z). Write the short form as **a16z**, lowercase |
| a16z crypto | a16z's crypto fund |
| Union Square Ventures | VC firm (USV) |
| Numerai | Hedge fund founded by Richard Craib; USV portfolio. Common misheard: "NumArray" |
| OpenAI | AI lab. Common misheard: "open eye", "opening" |
| Anthropic | AI lab, makes Claude. Common misheard: "philanthropic" |
| Meta | Formerly Facebook |
| xAI | Elon Musk's AI company, makes Grok. Lowercase x |
| DeepMind / Google DeepMind | Google's AI lab. Common misheard: "deep mind" |
| DeepSeek | Chinese AI lab. Common misheard: "Deep Sea car" |
| SSI | Safe Superintelligence Inc. Common misheard: "Sexercise" |
| Thinking Machines | AI lab (Thinking Machines Lab) |
| Reflection AI | Open-source AI lab. Often "Reflection" |
| Periodic Labs | AI lab that generates its own experimental data |
| Prime Intellect | AI compute / decentralized training startup |
| Baseten | AI inference platform. Common misheard: "Base10" |
| Zyphra | AI lab |
| Mercor | AI hiring / data platform. Common misheard: "Meco", "MER Core" |
| Scale / Scale AI | Data-labeling company |
| Surge / Handshake / Turing | Data-labeling and RL-environment providers |
| Redwood Research | AI-safety org focused on alignment and AI control |
| METR | Model Evaluation & Threat Research (AI evals org). Not "Meter" |
| Epoch / Epoch AI | AI forecasting and research org |
| Coefficient Giving | Philanthropy, formerly Open Philanthropy |
| Convergent Research | Incubates Focused Research Organizations (FROs) |
| Qwen | Alibaba's model family |
| Kimi | Moonshot AI's model |
| Nvidia | Chip company. **Write "Nvidia", never "NVIDIA"**, as in every finished transcript. Do not "correct" it to all caps |
| AMD | Chip company. Common misheard: "A MD" |
| Intel | Chip company |
| Applied Materials | Semiconductor equipment |
| ASML | Lithography equipment (EUV) |
| SMIC / CXMT | Chinese chipmaker / Chinese DRAM maker |
| National Semiconductor | Chip company. Common misheard: "Nashville Semiconductor" |
| Cerebras | AI chip company. Common misheard: "Cerebra", "Cereus" |
| Etched | ASIC company baking model architecture into silicon |
| Taalas | Chip startup (hard-wired model weights). Misheard: "Talos"; verify spelling |
| SemiAnalysis | Semiconductor research firm. One word, no hyphen |
| Fluidstack | Neocloud. One word, not "Fluid Stack" |
| Modal | Serverless compute platform (not "Modal Labs" in speech) |
| JFrog / Artifactory | JFrog's package repository product |
| Hugging Face | Model hub. Two words |
| LangChain / LangGraph | AI framework. One word each |
| Vercel | Web platform. Common misheard: "Versal" |
| Cognition / Devin | AI coding company / its agent. Common misheard: "Devon" |
| Cloudflare | Internet infrastructure. One word |
| Antithesis | Deterministic software-testing platform |
| Sierra | Bret Taylor's AI customer-service company |
| Salesforce | Enterprise SaaS |
| Workday | Enterprise HR/finance SaaS |
| SAP | Enterprise software |
| ServiceNow | Enterprise workflow platform. Common misheard: "Play Source now plays" |
| Levelpath | Procurement software. One word |
| Lattice | HR software company |
| Figma | Design software (Dylan Field) |
| Stripe | Payments company |
| Shopify | E-commerce platform (Tobi Lütke) |
| Alo Yoga | Apparel brand, often cited as a Shopify customer |
| The Bot Company / Bot Co. | Kyle Vogt's robotics company |
| 1X Technologies | Humanoid-robotics company. "1X", not "1 X" |
| Mind Robotics | Robotics spin-out of Rivian |
| Bedrock Robotics | AI-driven excavation. Raw often says just "Bedrock", but see Amazon Bedrock |
| Amazon Bedrock | AWS's managed inference service. **In an AWS/Amazon conversation "Bedrock" is this, not Bedrock Robotics** |
| Annapurna Labs / Graviton / Trainium / EC2 | Amazon's chip unit, its Arm CPU, its AI training chip, and its compute service. As written |
| Amazon Leo | Amazon's satellite-internet service (formerly Project Kuiper). Real name |
| Zoox | Amazon's robotaxi company |
| AWS Continuum / Built Together | An AWS program and an Amazon program. Both real; verified post-cutoff, don't "correct" |
| Horowitz Andreessen Academy | Real name, in that order. Raw: "Horowitz and Andresen Academy" |
| Airtable / Airbnb / Spotify / Zoom / Flexport | As written |
| Parse | Mobile backend company (Ilya Sukhar) |
| Ask Jeeves | Search engine. Common misheard: "Ash Cheves", "as jevs", "Cheves" |
| AdWords | Google product. Common misheard: "AD Edwards" |
| GoDaddy | Domain registrar (one word, two capitals) |
| Quince | Direct-to-consumer apparel/home goods |
| Wish | E-commerce (ContextLogic). Keep capitalized |
| Shein | Chinese fast fashion. Common misheard: "sheen" |
| Temu | Chinese e-commerce. Not "TE" or "TEMU" |
| Benchmark | VC firm (equal-partnership model). Funds take Roman numerals: "Benchmark IV" |
| Accel | VC firm. Common misheard: "Excel" |
| Balderton | VC firm (formerly Benchmark Europe). Common misheard: "Balder Tim" |
| Sequoia | VC firm |
| Founders Fund | VC firm (no plural "Funds") |
| Kleiner Perkins | VC firm |
| Khosla Ventures | VC firm. Common misheard: "Cossa" |
| Greenoaks | Investment firm. One word, not "Green Oaks" |
| Thrive Capital | Josh Kushner's VC firm. Often "Thrive" |
| Index Ventures | VC firm. Often "Index" |
| General Catalyst | VC firm. Short form "GC". Capitalize both words |
| Hanabi | AI-focused venture firm (Mike Volpi). Common misheard: "Nabi" |
| 8VC | Joe Lonsdale's VC firm. Common misheard: "HVC", "a c", "eight VC" |
| SV Angel | Ron Conway's angel fund |
| Sevin Rosen / Rosen Partners | Ben Rosen's VC firms. Common misheard: "Rosen seven" |
| Atreides Management | Gavin Baker's investment firm |
| YC / Y Combinator | Startup accelerator |
| Vanta | Compliance/security automation |
| Affirm | Fintech. Common misheard: "a firm" |
| Nubank | Fintech. Common misheard: "Newbank" |
| Ramp | Fintech (capitalize as a proper noun) |
| Klarna | Swedish fintech |
| Kalshi | Prediction-markets exchange. Common misheard: "Calci", "Cal Sheet", "Calsheet", "Calie", "calcium", "Cal" or "K" alone |
| CFTC | Commodity Futures Trading Commission. Common misheard: "CFC", "A CFC" |
| CME | Chicago Mercantile Exchange |
| New York Stock Exchange | Often shortened to NYSE |
| Citadel | Hedge fund (Ken Griffin) |
| Bridgewater | Hedge fund. Watch for misattribution of who worked where |
| Goldman | Goldman Sachs |
| Two Sigma | Hedge fund |
| Jane Street | Quant trading firm |
| Citrini | Investing research firm (Citrini Research). Common misheard: "Reni", "Rinni", "Sitrini" |
| Our World in Data | Data publication. Common misheard: "our world and data" |
| Legora | Legal AI company (Sweden), formerly Leya. Common misheard: "Lara", "La Gore", "Lagoa", "Leggo", "Agora", "layout", "Goran". "legaltech" is one word |
| Mannheimer Swartling | Swedish law firm. Common misheard: "Heimer" |
| Cleary Gottlieb | Law firm |
| Goodwin Procter | Law firm. "Procter", not "Proctor"; no "and" |
| Palantir | Data/AI company |
| Addepar | Wealth-management platform. Common misheard: "add apar", "apar", "a par" |
| OpenGov | GovTech company |
| Anduril | Defense tech (Palmer Luckey). Common misheard: "Andel", "Andre", "Andro", "Andrew", "Nik" |
| Saronic | Defense shipbuilding. Common misheard: "Ciran", "CI", "CIS", "Soran" |
| Chaos Industries | Defense tech. Raw often says just "chaos"; capitalize as a proper noun |
| Epirus | Microwave anti-drone defense. Common misheard: "Epes", "Epus" |
| Mach Industries | Defense tech. Common misheard: "Mock technologies" |
| Varda | Space manufacturing. Common misheard: "Bardo" |
| General Matter | Uranium enrichment startup. Capitalize both words |
| Joby Aviation | Electric aircraft. Keep "Joby" when spoken that way |
| NoHo Labs | Peptides company |
| Cicero Institute | Policy think tank. Common misheard: "Sister Institute" |
| The Hill & Valley Forum | Tech-and-policy forum. Not "Hill Valley Forum" |
| Stanford Review | Student publication. Capitalize |
| IOI | International Olympiad in Informatics |
| SEIU | Service Employees International Union. Common misheard: "SEI union" |
| DoD | Department of Defense. Write **DoD**, not "DOD". **Department of War** (the current administration's name) is preserved as spoken; don't revert it |

## Technical Terms

### AI and machine learning

| Term | Notes |
|------|-------|
| AGI / ASI | Artificial general / superintelligence. Raw sometimes garbles the pair to "A-G-I-A-S-I" |
| RL / RL training | Reinforcement learning. Common misheard: "RRE training" |
| RLHF / RLHF-type | Reinforcement learning from human feedback. Hyphenate as a modifier |
| RLVR | Reinforcement learning from verifiable rewards |
| RSI | Recursive self-improvement (AI improving AI R&D), not the injury |
| pre-training / pre-training loss | Hyphenated |
| test-time compute | Jargon; leave as spoken, don't expand |
| scaling laws | Power-law relationships between compute, data and performance |
| value function | RL concept: estimated expected return |
| prover-verifier | Common misheard: "prove a verifier" |
| LLM-as-a-judge / AI-as-a-judge | Hyphenated. A garble like "Oh, I'm a judge" is this technique |
| chain-of-thought | Open as a bare noun ("the chain of thought"), hyphenated attributively ("chain-of-thought monitoring") |
| monitorability | Chain-of-thought monitorability. A real term, not an error |
| next-token-prediction (modifier) | Hyphenate when it modifies a noun |
| benchmaxxing | Overfitting to benchmarks. A term of art; easily mis-heard as "benchmarking" |
| evals | Model evaluations. Common misheard: "evos" |
| pass@1 / pass@k | Standard notation. Not "pass at 1" |
| muP | Maximal update parameterization. Not "MuP" or "mu P" |
| MaxRL | *Maximum Likelihood Reinforcement Learning* paper |
| REINFORCE / PPO / VMPO / SAC / GAE | RL algorithms; preserve exactly (REINFORCE all caps, not the verb) |
| DAgger | Dataset Aggregation, imitation-learning algorithm |
| TD learning / TD error | Temporal-difference learning |
| Bellman update / Bellman equation | Core RL recursion |
| MCTS | Monte Carlo Tree Search |
| PUCT / C_PUCT | "Predictor + UCT", AlphaGo's MCTS selection rule (leave a speaker's own expansion as spoken) |
| UCB / UCT | Upper Confidence Bound / UCB for Trees |
| tabula rasa | Training from scratch without human data |
| Tromp-Taylor | Go scoring ruleset used in computer-Go training |
| AlphaGo / AlphaGo Lee / AlphaGo Zero / AlphaZero / MuZero / AlphaStar | Distinct DeepMind systems; don't merge the names |
| KataGo | Open-source Go bot by David Wu |
| transformer / looped transformer | Architecture. "looped", not "loop transformer" |
| energy-based models | ML framework (associated with Yann LeCun) |
| omnidirectional inference | Predicting any subset of variables from any other subset |
| neuralese | Opaque, non-language internal representations AIs might share |
| AI control | Redwood Research agenda: staying safe even with possibly misaligned AIs |
| paperclippers | One word (paperclip maximizers) |
| jagged / jaggedness / jagginess | Leave whichever the speaker uses |
| semi-RL agents | Common misheard: "semial" |
| SWE uplift | The speed-up AIs give software engineering |
| neolab | New AI lab challenging the big labs. **One word, no hyphen**. Common misheard: "Neo lab" |
| Neocloud / Neoclouds | GPU cloud providers. As spoken |
| AGI-pilled / AI-pilled | Hyphenated |
| zero-days | Hyphenated |
| x-axis | Lowercase x |
| data set / data sets | **Two words**, not "dataset" |
| permadeath | One word |
| tripwire | One word |
| Common Crawl | Web crawl data set |
| Ultra-FineWeb | Hyphenated, matching the Hugging Face data set name |
| nanoGPT / modded-nanogpt | nanoGPT one word, lowercase n. The speedrun repo is **modded-nanogpt** (`github.com/kellerjordan/modded-nanogpt`) |
| autoresearch | Karpathy's repo (`github.com/karpathy/autoresearch`). One word |
| CursorBench / EdgeBench / ExploitGym / CyberGym | Benchmarks. One word each |
| GSM8K / MATH / AIME / IMO gold | Math-benchmark ladder. Capitalization exactly as written here |
| Lean / Mathlib | Proof assistant and its library. Capital L |
| Millennium Prize Problem | **Always capitalized**, singular and plural |
| Navier-Stokes | Hyphenated, both capitals |
| HMAC | All caps |
| Turing-complete | Common misheard: "touring complete" |
| Schelling point | Coordination focal point (Thomas Schelling) |
| Rowhammer | Hardware memory exploit |
| Focused Research Organizations (FROs) | Adam Marblestone's concept |
| dopamine neurons | Fire on reward prediction error (common AI-neuroscience analogy) |
| DeepSeek R1 | Model/paper. Common misheard: "Deep Sea car one" |
| AlexNet / ResNet | Landmark architectures |
| SweBERT | Swedish BERT model. Common misheard: "sweet Bert" |
| J.A.R.V.I.S. | Iron Man's AI assistant. Periods between letters |

### Models and products

| Term | Notes |
|------|-------|
| GPT-1 / GPT-2 / GPT-3 / GPT-3.5 / GPT-4.5 | OpenAI versions are **hyphenated**, also in modifiers ("GPT-2-sized") |
| GPT-5.6 Sol / Terra / Luna | Real OpenAI model tiers. "5.6 sole" / "5.6 Tera" are mis-hearings |
| Astra / GPT-6 Astra / Astra-class | Real OpenAI model; hyphenate "Astra-class" as a modifier |
| ultra mode | OpenAI's parallel-agent mode. Lowercase, two words |
| Claude Mythos / Mythos 5 / Fable | **Real Anthropic models, not codenames.** Anthropic naming takes a space, no hyphen: "Mythos 5", "Sonnet 5", "Opus 5" |
| Claude Code / CLAUDE.md | Product and its memory file. Common misheard: "cloud code", "Claude MD" |
| Ultrafast mode | One word, capital U |
| GLM-5.3 | GLM versions take a hyphen (unlike Anthropic's) |
| talkie-1930 | Model trained only on pre-1930 text. Common misheard: "Taki model" |
| ChatGPT / DALL-E | OpenAI products |
| OpenClaw | Real open-source AI-agent project. **Don't auto-correct to "Operator"**; verify before linking |
| Pi | AI coding tool. Preserve |
| Neuralink | Brain-computer interface company |

Always web-search an unfamiliar model name before assuming it is fake or anonymized, and link it to the announcement or system card. A name that does not exist (a placeholder or a garble) is never linked.

### Semiconductors and compute

| Term | Notes |
|------|-------|
| CapEx / OpEx | Camel case, not "CAPEX"/"OPEX" |
| gigawatt / megawatt, wafer, fab, gross margin | As written |
| N3 / N5, 14A / 18A / 18A-P / Intel 4 | Process names. No space before the letter; **18A-P**, not "18AP" |
| High-NA EUV | Hyphenated, capital NA |
| EUV, DRAM, HBM, WFE (wafer fab equipment), PDK, IDM, HVM | As written. "Why memory, high bandwidth" is HBM |
| gate-all-around, FinFET, CFET, backside power, Foveros | As written |
| transition metal dichalcogenides (TMDs) | Speakers may say "transition layer dichalcogenides"; leave as spoken |
| TPU, Trainium, H100 / B300 / GB300, Vera Rubin, Colossus | As written |
| 1E22 FLOPS | Scientific notation: capital E, capital FLOPS |
| software-only singularity, slow/fast takeoff | As written |

### Business, finance, policy and crypto

| Term | Notes |
|------|-------|
| SaaS / SaaS-mageddon | Common misheard: "Sas Mageddon" |
| service-as-a-software | Selling completed work instead of software (word order deliberate) |
| FDE / forward-deployed engineer | Palantir's client-embedded engineering model; keep the abbreviation as spoken. Common misheard: "FD motion", "Ft motion" |
| SaaS-plus-FDE | Common misheard: "SaaS plus ft" |
| ontology | Palantir term for structured workflow/domain data |
| neo primes | New-wave defense companies vs. the legacy "primes" |
| liq pref | Liquidation preference. Common misheard: "lick pref" |
| legaltech | One word |
| basis points, quantitative easing, credit spread, floating rate, discount rate, rule of 70 | As written |
| S&P / S&P 500 | Common misheard: "the SB", "s and p" |
| labor share / capital share | Fractions of income to labor vs. capital |
| Baumol's cost disease | Rising relative cost of slow-productivity sectors |
| Alchian-Allen | Relative-price theorem. Common misheard: "Achen and Allen" |
| relational sector | Goods/services where a human in the loop is part of the value |
| increasing varieties | Growth via new product varieties |
| messy middle | The transitional automation period |
| universal basic capital | Redistribution via broad ownership shares |
| Georgist tax | Land-value tax (Henry George) |
| von Neumann probe | Self-replicating space probe |
| S-curve | Common misheard: "escrow" ("top of the S-curve") |
| attention-based business model | Common misheard: "tension-based" |
| dapp / dapps | Decentralized apps. Common misheard: "DAP / DAPs" |
| Ethereum | Common misheard: "Etherium" |
| COBOL | Common misheard: "Cobalt" in a government-systems context |
| AR and VR | Common misheard: "AR and BR" |
| SOPA/PIPA | Internet legislation. Common misheard: "Sopa Pippa" |
| CEQA | California Environmental Quality Act. Common misheard: "se Equa", "se QA", "SEQA" |
| NIMBY | All caps. Common misheard: "nmby" |
| Overton window | Singular |
| GLP-1s | Peptide class (Ozempic etc.). Common misheard: "GLP ones" |
| metformin | Common misheard: "metro phone" |
| Shopify: Collective, Vault, AI memo, "thriving on change" | Collective and Vault capitalized ("Void" is a mis-hearing of Vault); "AI memo" lowercase except sentence-initial; "thriving on change" in quotes |

## Common Transcription Errors

| Raw (wrong) | Correct | Context |
|-------------|---------|---------|
| Mark Andreessen | Marc Andreessen | a16z cofounder |
| Andre Hajdu | Andrei Hagiu | Platform economist (BU) |
| Professor Frybarger | Professor Fradkin (ear-check) | Andrey Fradkin |
| Eleven Labs | ElevenLabs | Voice AI company, one word |
| World Lab's (a foundation model company) | World Labs is | "World" alone is speakers' shorthand for World Labs |
| super linearly / super linear | superlinearly / superlinear | One word |
| Adi Seidman | Adi Sideman | NYC founder (YouNow, Oddcast) |
| NumArray | Numerai | Hedge fund (USV portfolio) |
| Etherium | Ethereum | Crypto |
| DAP / DAPs | dapp / dapps | Decentralized apps |
| Cobalt (government-systems context) | COBOL | Legacy language |
| AR and BR | AR and VR | |
| top of the escrow | top of the S-curve | |
| tension-based business model | attention-based business model | |
| philanthropic (AI-lab context) | Anthropic | Recurring error |
| open eye / open ai | OpenAI | One word, capital A and I |
| opening (AI context) | OpenAI | "opening, I was a non-profit" → "OpenAI was a non-profit" |
| XAI | xAI | Lowercase x |
| A MD | AMD | Chip company |
| NVIDIA | Nvidia | Standing rule |
| DOD | DoD | Department of Defense |
| RRE training | RL training | |
| arias | AIs | Artificial intelligences |
| ISIS (agent context) | AIs | |
| evos | evals | Model evaluations |
| Deep Sea car one | DeepSeek R1 | AI model |
| prove a verifier | prover-verifier | AI technique |
| semial | semi-RL | Agent type |
| Sexercise / SSI's (garbled) | SSI's | Safe Superintelligence Inc. |
| Yan / Jan Koon / young LA | Yann LeCun | AI researcher |
| Ilia | Ilya | Ilya Sutskever |
| Andre Carat | Andrej Karpathy | AI researcher |
| Steve Be | Steve Byrnes | AI alignment researcher |
| Casper off | Kasparov | Chess champion |
| Demi's Nobel Prize | Demis's Nobel Prize | Demis Hassabis |
| Eric Jiang | Eric Jang | AI researcher |
| Rainer (Pope) | Reiner (Pope) | |
| Bernd | Beren | Beren Millidge |
| Zika Coulter | Zico Kolter | CMU professor |
| David Binder | Damon Binder | AI-economics researcher |
| Annie Matuszak | Andy Matuschak | Tools-for-thought researcher |
| chat GBT / chat g pt / at GPT | ChatGPT | |
| Dolly (image model) | DALL-E | |
| GBT five four / five one etc | GPT-5.4 / GPT-5.1 etc | OpenAI model versions |
| GPT 3.5 / GPT-2 sized | GPT-3.5 / GPT-2-sized | Hyphenate versions |
| 5.6 sole / 5.6 Tera | GPT-5.6 Sol / GPT-5.6 Terra | |
| Sonnet-5 / Opus-5 / Mythos-5 | Sonnet 5 / Opus 5 / Mythos 5 | Anthropic naming: space, no hyphen |
| Kimi / GLM 5.3 | GLM-5.3 | GLM takes a hyphen |
| cloud code / cloud codes | Claude Code / Claude Codes | Speakers verb the product |
| Claude MD | CLAUDE.md | Claude Code memory file |
| Taki model | Talkie model | `talkie-1930` |
| Edge Bench / Cursor Bench | EdgeBench / CursorBench | One word |
| max RL paper | MaxRL paper | |
| lean (proof assistant) | Lean | Capitalized |
| auto-research | autoresearch | Karpathy's repo |
| UltraFineWeb | Ultra-FineWeb | |
| AI as a judge / "Oh, I'm a judge," | AI-as-a-judge / LLM-as-a-judge | The technique |
| benchmarking (overfitting sense) | benchmaxxing | Check the sense first |
| reinforce (algorithm) | REINFORCE | Not the verb |
| pass at 1 / pass at K | pass@1 / pass@K | |
| MuP / mu P | muP | |
| NanoGPT / nano-GPT | nanoGPT | |
| loop transformer | looped transformer | |
| ELO | Elo | Proper name (rating system) |
| train it along context | train it at long context | Long context windows |
| scaler | scalar | "refuse to give you a scalar on this" |
| ticks (model mannerisms) | tics | Verbal mannerisms |
| port in compute | pour in compute | |
| paper clippers | paperclippers | |
| Neo lab / neo-lab | neolab | One word, no hyphen |
| Semi-Analysis | SemiAnalysis | |
| Fluid Stack | Fluidstack | |
| 18AP | 18A-P | Intel process |
| Fisher / Cavaliaros / Osborne (Intel) | Fischer / Kavalieros / Osborn | Intel engineers |
| Why memory, high bandwidth | high bandwidth memory | HBM |
| 1e22 FLOPs / 3e23 flops | 1E22 FLOPS / 3E23 FLOPS | Capital E, capital FLOPS |
| 40 x reduction / 10 X / 100 X | 40x / 10x / 100x | Multiplier: no space, lowercase x |
| 1 X Technologies / 1 X | 1X Technologies / 1X | No space |
| Cerebra / Cereus | Cerebras | AI chip company |
| Talos (chip context) | Taalas | Chip startup (verify) |
| Lang Chain / Lang Graph | LangChain / LangGraph | One word each |
| Meco / MER Core / Merker- Miracor | Mercor | AI hiring / data platform |
| Base10 | Baseten | AI inference platform |
| Versal | Vercel | Web platform |
| Devon (AI tool) | Devin | Cognition's coding agent |
| Level Path | Levelpath | One word |
| Cloud flare | Cloudflare | |
| AD Edwards | AdWords | Google product |
| Ash Cheves / as jevs / Cheves | Ask Jeeves | Search engine |
| Nashville Semiconductor | National Semiconductor | Chip company |
| Play Source now plays | ServiceNow | |
| Void (Shopify internal system) | Vault | |
| touring complete | Turing-complete | |
| Jarvis | J.A.R.V.I.S. | Iron Man's AI |
| OPEX | OpEx | Camel case |
| Sas Mageddon | SaaS-mageddon | |
| FD motion / Ft motion | FDE motion | Forward-deployed engineering |
| SaaS plus ft | SaaS-plus-FDE | |
| lick pref | liq pref | Liquidation preference |
| visa deal (VC context) | VC deal | |
| Excel (VC context) | Accel | VC firm |
| Balder Tim | Balderton | VC firm |
| Founders Funds | Founders Fund | No plural |
| Benchmark four | Benchmark IV | Fund names take Roman numerals |
| Green Oaks | Greenoaks | One word |
| Cossa | Khosla Ventures | VC firm |
| Veda / VI note / a node / ODed | Vinod (Khosla) | |
| Chason / Shean / Han | Chetan (Puttagunta) | Benchmark partner |
| Ev Randle | Everett Randle | Use the full name as speaker label |
| Nabi | Hanabi | VC firm |
| HVC / eight VC / at a c | 8VC | VC firm |
| Rosen seven | Sevin Rosen / Rosen Partners | Ben Rosen's firms |
| Michael Sebel | Michael Seibel | YC partner |
| Jeff (YC partner) | Geoff (Ralston) | |
| Gustav (YC partner) | Gustaf | Verify the person first (see People) |
| Brett | Bret (Taylor) | One "t" |
| Sean moho | Shawn Malhotra | Sierra CTO |
| Neil Metta | Neil Mehta | Investor |
| Carlson (Patrick) | Collison (Patrick) | Stripe CEO |
| Bill Lackman | Bill Ackman | Investor |
| David Sachs | David Sacks | Investor |
| Love gen / Lechem (Max) | Levchin (Max) | PayPal cofounder |
| Howie Lou | Howie Liu | Airtable CEO |
| Toby Luki / Toby (Lutke) / Lutke | Tobi Lütke | "Tobi", keep the umlaut |
| Ili Sukar | Ilya Sukhar | Founder of Parse |
| Eric won (Zoom) | Eric Yuan | Zoom founder |
| Mike Markle letter | Mike Markkula | Early Apple chairman |
| Floyd Kwame | Floyd Kvamme | Early Apple marketing VP |
| Len Armo | Leonard Armato | Sports agent |
| Stan Wayne | Dan Wang | Writer/analyst |
| Carta Perez | Carlota Perez | Economist |
| Tyler Cohen | Tyler Cowen | Economist |
| Tal (as a name for Tyler) | Tyler | Cowen |
| Meta report / media report / Minter report / meter report | METR report | AI-eval org; Descript mishears it constantly. Check "Meta" in context first |
| Avi Goldess | Avi Collis | Brynjolfsson's GDP-B coauthor |
| Ross Jette | Raj Chetty (ear-check) | Opportunity Insights |
| Horowitz and Andresen Academy | Horowitz Andreessen Academy | Name order is real |
| Cloud Code | Claude Code | AI coding tool |
| two pizza teams | two-pizza teams | Amazon org principle |
| Bedrock (AWS context) | Amazon Bedrock | Not Bedrock Robotics |
| Basil Halpern | Basil Halperin | Macroeconomist |
| Alex Emos / Alex Dymos / Alex Dimas | Alex Imas | Economist |
| Tome1s Aguirre | Tomás Aguirre | Garbled diacritic |
| Calci / Cal Sheet / Calsheet / Cal sheet / Calie / calcium / Cal / K (alone) | Kalshi | Prediction-markets company |
| Tarik | Tarek | Tarek Mansour |
| luas / lu / Lauren / Ana (Kalshi context) | Luana | Luana Lopes Lara |
| A CFC / CFC (regulator) | the CFTC | |
| RegEd exchange | regulated exchange | |
| Reni / Rinni / Sitrini | Citrini | Investing research firm |
| the SB / s and p | the S&P | S&P 500 |
| inside training | insider trading | |
| deaths on Wall Street | desks on Wall Street | Trading-floor context |
| next score (earnings context) | next quarter | |
| this is the best cage on the economy | best gauge on the economy | |
| Wall Street will always be Main Street | Wall Street will always beat Main Street | |
| first to office, LA last to office | first in, last out of the office | |
| our world and data | Our World in Data | |
| Rxi | Brexit | |
| a firm (company context) | Affirm | Fintech |
| Newbank | Nubank | Fintech |
| Lara / La Gore / Lagoa / Leggo / Agora / layout / Goran | Legora | Legal AI company |
| Heimer | Mannheimer (Swartling) | Swedish law firm |
| Goodwin and Proctor | Goodwin Procter | Law firm |
| sweet Bert | SweBERT | Swedish BERT model |
| blue smock / blued smock | blod smak | Swedish expression ("taste of blood") |
| add apar / apar / a par | Addepar | |
| Sister Institute | Cicero Institute | Policy think tank |
| Andel / Andre / Andro / Andrew / Nik (defense context) | Anduril | |
| Ciran / CI / CIS / Soran | Saronic | Defense shipbuilding |
| tray Stevens / trey Stevens | Trae Stephens | |
| chaos (company context) | Chaos Industries | |
| Epes / Epus | Epirus | |
| Bardo | Varda | Space manufacturing |
| Mock technologies | Mach Industries | |
| Bedrock (robotics context) | Bedrock Robotics | Not in an AWS conversation |
| General matter | General Matter | |
| partner drew | partner Drew | Drew Glover (8VC) |
| the male (Pentagon context) | the secretary | SecDef garble |
| Deb Sec Feinberg | Deputy Secretary Feinberg | |
| Wally amo | Wally Adeyemo | |
| she Brown / Sheridan (politics) | Sherrod Brown | Senator |
| SEI union | SEIU | |
| Sopa Pippa | SOPA/PIPA | |
| se Equa / se QA / SEQA | CEQA | |
| nmby | NIMBY | |
| Overton windows | Overton window | Singular |
| GLP ones | GLP-1s | |
| metro phone | metformin | |
| Rhode. IOI / in Rhode. IOI | IOI / at IOI | |
| Stanford review | Stanford Review | |
| A-G-I-A-S-I | AGI, ASI | Two acronyms run together |
| a Terministic AI | deterministic AI | |
| ski zones (AI-in-schools context) | skill gaps | |
| Doda / doda | Dota | Video game |
| Ray of Grove | rate of growth | |
| pre AI error | pre-AI era | |
| stolen out | stalled out | |
| modd | modulated | |
| hand baby | hand-wavy | |
| Cookie Carter | cookie-cutter | |
| choir taste | acquired taste | |
| Conig area / conig | consigliere | |
| glob on | glom on | Idiom |
| hive's nest | hornet's nest | Idiom |
| rabbit in a hare problem | chicken-and-egg problem | Garbled idiom; verify against audio |
| sales (organism analogy) | cells | |
| uncapable | incapable | |
| equilibriates | equilibrates | |
| super linear | superlinear | Matches "sublinear" |
| one of them two | one of the two | Spoken slip |
| capable at | capable of | |
| ten- layer / pre- training / nine- by- nine | ten-layer / pre-training / nine-by-nine | Word-wrap artifact: delete the space after the hyphen. This repairs a broken hyphen; it does not license hyphenating `open source` |
| I' m / it' s / you' ve / don' t | I'm / it's / you've / don't | Apostrophe-spacing artifact |
| example. com | example.com | No space after the period in a URL |

## House rules learned from finalizations

These come from diffs between our deliveries and the editor's finalized documents. They apply to every episode.

### Spelling and hyphenation

- **Hyphenate the compound, not the ordinary phrase.** `open source`, `closed source`, `small scale` and `speed up` stay open (21 open vs. 4 hyphenated across the finished documents). Genuine compound modifiers are hyphenated: `AI-as-a-judge`, `RLHF-type`, `lowest-hanging fruit`, `zero-days`, `back-and-forths`, `next-token-prediction`, `set-piece`, `multi-trillion-dollar` (when it modifies a noun), a `Japanese-corporation` culture. Budget a hyphen like a word change.
- **`human-level` is hyphenated even when predicative** ("rise to at least human-level").
- **`Congresspeople`** is one word.
- `data set` is two words; `permadeath`, `tripwire`, `paperclippers`, `superlinear` and `neolab` are one word.
- Lowercase: `whack-a-mole`, `aka`, `sci-fi` (not "sci-fi-y"), and a company's common-noun department ("OpenAI security").
- `TL;DR`, not "TLDR".
- `crux-y`, `mom-and-pop` (hyphenated); "more of a discussion", not "more a discussion" (a missing word, supplied).
- `pre-training` is hyphenated. `chain of thought` is open as a noun and hyphenated as a modifier.
- `Millennium Prize Problem` is always capitalized.
- Keep diacritics in names (`Lütke`, `Tomás`, `Alströmer`).
- Article and preposition slips are fixed: "the co-founder of OpenAI" → "a co-founder", "capable at" → "capable of".

### Model and product naming

- OpenAI versions are hyphenated: GPT-3, GPT-3.5, GPT-4.5, GPT-8, and in modifiers "GPT-2-sized". So are GLM versions (GLM-5.3).
- Anthropic versions take a space and no hyphen: Mythos 5, Sonnet 5, Opus 5.
- Model names that look invented are often real. Web-search before treating one as a codename, and link the official announcement or system card.
- Don't auto-correct an unfamiliar product name to a familiar one (OpenClaw is not "Operator"). Only correct against known entries in this file.
- **Nvidia**, never NVIDIA. **DoD**, never DOD.

### Numbers

- **Spell out bare counts one through nine** ("six months", "four agents", "the first nine months"). `10` and above stay numerals; don't force "eleven" or "twelve".
- An enumerator is a bare count: "And two, there's a path", not "And 2".
- Quantities with units stay numerals ("30 gigawatts"), as do dates, years, percentages, money and ranges. Write `$100K`, not a bare "100K". Restore the unit a speaker dropped when it is plain from context: "90" → "$90 billion".
- Decades of age: "in his 80s", not "in the 80s".
- **Ranges are hyphenated:** `$10-15 million`, `10-15x faster` (even when "or whatever" follows), `3-5 people`, `grades K-8`. Not "10 to 15" or "10 or 15".
- **Multiples use x, not "times":** "five times, four times" → `4-5x`; "12 times multiple or a six" → `12x multiple or a 6x`; "10x-plus" → `10x+`; `3x-ing`, `10x-ed`. Lowercase x is the majority form; be consistent within an episode. Keep "10 times" where it means repetitions rather than a multiple ("a 10-time speed-up" → "10 times").
- Count nouns take "fewer": "less than 100 tools" → "fewer than 100", "100x less" → "100x fewer".
- Scientific notation: capital E, capital FLOPS (`1E22 FLOPS`).
- Math: prefer inline Unicode (`√N`, `Πθ`) and prose ("number of simulations") over code style (`sqrt(N)`, `num_simulations`).

### Number normalization is a regex hazard

A cleanup pass that spells out small counts **must not** touch a digit that belongs to a larger token. One early script protected the `5.` of `5.6 Sol` by substituting a placeholder, which created a fresh word boundary in front of the `6` and produced **`5.six Sol`**; the same bug turned `256` into `25six`. Guard with lookarounds, never by stashing part of a token:

```python
re.compile(r"(?<![\w.,$%-])(?<![1-9] in )([1-9])(?![\w.,%-])(?=\s+[A-Za-z])(?!\s+in\s+\d)")
```

The second lookbehind keeps ratios intact (`1 in 3`, not `1 in three`). Afterwards, grep the output for `\d\.[a-z]`, `\d[a-z]{3,}` and `[0-9](one|two|three|four|five|six|seven|eight|nine)`, and check every model name in the episode (GPT-5.6 and its kin).

### Punctuation

- **Em-dashes are spaced** (`word — word`) and used for real interruptions and mid-sentence pivots. **An em-dash joining two complete clauses should be a full stop, and a plain aside takes commas** ("could be quickly stolen, I think"). Em-dash overuse is the standing failure mode; in past finalizations the editor cut the rate of every delivery.
- **A trailing dash on a dangling fragment becomes a full stop** ("make it very hard for humans—" → "humans.").
- **A turn-final interrupted question becomes a clean question** ("What do you mean, more loaded on the—" → "What do you mean, more loaded?").
- **A colon before a full clause becomes a full stop** ("questions: we don't really know" → "questions. We don't really know"). Don't strip colons to zero, though.
- **A long aside, or one with its own commas, keeps (or gets) dashes; a short plain aside takes commas.** On a re-transcribed, dash-heavy source, measure the em-dash rate after combine.
- **Ellipses only for a real trail-off**, including a trail-off into a restart question ("a year from now… how did you put it?"), a spoken pivot at "well" or "again" ("more to do with… Well, what actually?"), and a sentence the speaker abandons and then comments on ("You couldn't help feeling… I'll answer you directly"). Never use one as a container for "I don't know" or for an abandoned restart, which becomes a full stop. In past finalizations the editor cut 18 of 25 ellipses we shipped in one episode and 4 of 9 in another, and added 7 at pivots to a source that had none.
- **Titles:** standalone works (books, films, shows) italic; papers, essays, articles, blog posts and lectures in quotation marks; a descriptive reference ("the METR report") in neither. A linked quoted title keeps the quotes outside the link with the comma or period inside: `“[Situational Awareness](url),”`. A linked italic title is `[*Title*](url)`. Full rule in `critical/system-prompt.md` → Italics.
- No semicolons in speech.
- **Curly quotes and apostrophes** (’ ‘ “ ” ), never straight. `critical/tools/smart_quotes.py` applies them automatically when `critical/tools/md_to_docx.py` builds the `.docx` (it never touches link targets, code or HTML comments). To curl a repo `.md` in place: `python3 critical/tools/smart_quotes.py output/<episode>/<name>.md`.
- **Quote voiced, aphoristic or hypothetical speech,** even mid-sentence: `"We are an early-stage firm."`, an `"if you know, you know" brand`, "our robots keep breaking". Reported speech the speaker is plainly quoting becomes a quote (People say, "We've overcorrected…"), and a word used as a word gets scare quotes (the word "corrupting"). A spoken "quote" marker is deleted and replaced by real quotation marks ("the, quote, collective" → the "collective").
- Do NOT bold inline names. Bold is reserved for speaker labels.

### Words: what to cut, what to keep

- Casualness normalized: gonna → going to, wanna → want to, gotta → got to, kinda → kind of, 'cause → because.
- **Scaffolding the editor deletes:** "Okay.", "Okay, cool.", "Great.", "Okay, so", "One second.", "Cool. Sorry,", "Look," (all of them), turn-opening "I guess", "I'm not saying…", "I don't know if you have thoughts.", mid-sentence "yeah," ("where, yeah, that's" → "where that's"), and "But anyways," → "Anyways," (often cut entirely). Drop a leading "All right." on the opening line; the editor may add a light connective ("Well, …") instead. Thinking-aloud scaffolding goes too: "If I could think a moment," and a turn-opening "No," before "that's a great question". A compliment to the question stays.
- A bare turn-opening "Yeah." is usually cut. Keep it when it is the actual answer to a question.
- **Keep hedges that carry meaning:** "kind of" as a genuine qualifier ("kind of in that camp", "kind of don't know"); a mid-sentence "I guess". **"I think" targets about 3.5–4 per 1,000 whatever the source rate**; keep it only where the speaker contrasts their view with someone else's or is genuinely unsure, and cut it as a sentence-opener on a claim they plainly hold and as a mid-clause ", I think," aside.
- **Never cut a sentence as "redundant restatement."** The editor restored every one our agents dropped ("So it ends up chickening out.").
- **Grammar:** smoothing `there's` + plural → `there are` is preferred, and so are plain agreement fixes ("the diminishing returns kicks in" → "kick in", "who was thinking" → "who were thinking") and the subjunctive ("if it was a single human" → "if it were"). Beyond that, don't grammar-correct spoken English: `which` for `that`, `between` for `among`, `till`, `anyways`, `that that` all stay. Supplying a genuinely missing word is in scope; tidying an informal construction is not.
- **Don't add negations or rewrite to make a sentence cohere.** A contradictory-sounding sentence stays as spoken.
- **Preserve specific word choices** even when a synonym reads smoother ("finds abilities to do better", not "finds ways"). Keep a speaker's dialect ("maths", "uni").
- Profanity preserved as-is.
- Preserve agent or system identifiers verbatim, including bracket suffixes (`PHASEONE[big]`). Scare-quote a speaker's own coinages; don't gloss them.

### Garbles, slips and re-cuts

- **Flag, don't fix, a genuine garble.** Leave it as spoken and log it. In past finalizations the editor either kept a flagged phrase (it was real: "a machine that loves grace" was the speaker's own phrasing, not a garble of a title) or cut the whole passage. They never wanted it repaired.
- **A slip with one obvious intended word is fixed and logged** ("one of them two" → "one of the two"). See "Slips vs. garbles" in `critical/system-prompt.md`.
- **Independent transcriptions arbitrate.** When a producer re-transcribes an episode, a reading that persists across cuts is probably genuine; one that changes was a transcription error. Where three cuts give three readings, leave whichever the cut you are editing gives.
- **On a re-cut, diff the turn structure and the host's questions against the earlier transcription.** Re-transcriptions merge a short answer ("That's right.") into the host's turn, drop a phrase from a question, or lose a whole sentence. A turn the earlier cut had and the new one absorbed is a repair, not an edit.
- **A speaker's factual error is left as spoken**, never silently corrected. Flag it in a review note if it matters.
- **Vocative vs. third person.** "I agree with <Name>" addressed to the other speaker is a vocative: "I agree, <Name>,".
- **Unverifiable claims about real people or accounts get flagged to the editor**, not fixed or deleted. Naming a real account as, say, AI-generated in a published transcript is a factual and legal exposure.

### Source quirks

- **Inline backchannel splices.** Some transcription tools splice the other speaker's backchannel into the current turn as `<text>- Yeah ... <text continues>`. Strip the dash, the backchannel and the ellipsis and rejoin the sentence. The same tools split sentences across the speaker change, so a turn that begins mid-sentence in lowercase is the tell for a misattribution. The Descript/YTDown/YTSave a16z exports do this across paragraph breaks too ("$169 billion- Wow / dollar"), and splice a speaker's opening or closing words onto the other speaker's turn ("I like to say / GDP, the most underrated…"): check the first and last sentence of every turn. They also carry stutters ("Fir- first", "g-g-go") to strip mechanically.
- **Rev-style interleaved raws** split single sentences across two or three labels and bury questions inside the other speaker's turn. Mechanical cleanup can strip pure backchannels but cannot reassemble split sentences; name split-sentence reassembly in the agent brief, with worked examples.
- **RTF word-wrap artifacts:** a space after a hyphen (`pre- training`) or inside a contraction (`it' s`). Repair them mechanically.
- **Scripted voiceover** (narration in a produced segment) is recorded script: don't edit its wording, only house punctuation. Label a narrated archival clip **Video narrator**.
- **Sponsor or ad reads:** offer them as marked asides, which makes deletion one action, but expect the editor to cut them. Never let a link inside an ad be the only link for an entity that also appears in the conversation.
- Short interjections that complete the other speaker's sentence ("It's a bank.", "Discomfort.") are kept as their own turns **when they add something the speaker doesn't then say**. Acknowledgments, prompts to continue, redundant completions, unanswered aborted starts and sentence-breaking reactions are cut and the sentence rejoined (see `critical/system-prompt.md` → Crosstalk).

### Section titles

- Short: 2–5 word noun phrases ("Off-policy training", not "Replay buffers, off-policy training, and credit assignment").
- An opening intro or motivation passage folds into the first content section; no separate "Intro" section.
- When two adjacent sections cover one continuous arc, use one header (the editor merged "The Big Labs" and "Open Source and Neo-Labs" into "Frontier Labs & Open Source").
- One section per point, not per minutes: break where a new definition, claim, lesson, example or question starts; follow the production team's published chapters when they exist (see `critical/system-prompt.md` → Section headers).
- Break a host's long run-on questions into shorter sentences.

### a16z format

- **Speakers:** hosts vary (Sonal Chokshi, Erik Torenberg, Ben Horowitz so far); often 2–4 speakers. Speaker labels are `**Name**` on their own line, no colon. Use the full name the first time and keep it consistent; verify labels by content, since swapped labels happen.
- **Delivered structure:** no Title paragraph. **When the raw has timestamps** (the usual case for YouTube/Descript RTF exports): Heading-2 **"Timestamps"** with TOC lines `HH:MM:SS – Title`, then Heading-2 **"Transcript"**, then Heading-3 `HH:MM:SS – Title` sections. **Only when the raw has no timestamps:** Heading-2 **"Contents"** with plain titles, and plain `###` headings. Either way `critical/tools/md_to_docx.py` makes each TOC line a clickable link to its heading.
- **Sections:** one per point (production chapter boundaries when published). **Titles:** the production team's state the takeaway ("Why growing markets beat moats"); ours have been short topic labels. Open question for the editor; see `critical/system-prompt.md`.
- **Timestamps:** the first turn under each header; interpolate by word offset when the raw only has whole-minute markers. The first section is 00:00:00 by convention, even after a cold open. Don't renumber timestamps; the editor re-times the TOC after their own cuts.
- **Links:** added by the link-enrichment stage; the editing pass leaves names and terms as plain text. **a16z links are primary sources only** (papers, reports, news about a referenced event, announcements, shareholder letters, official product pages, books, essays, datasets, fund pages; no Wikipedia for most things, no concept explainers), erring toward over-linking within that set. Full policy in `critical/linking-guide.md`. The editor may say "no links" for an episode.
- **Topics:** VC, startups, crypto, AI, economics, policy. The tables above carry the names and terms that recur; add new ones after each finalization.

### a16z episodes so far

- **Fred Wilson & Chris Dixon** (host Sonal Chokshi). Source had **no timestamps**, so it shipped with `## Contents` and plain titles, and with no links at the editor's request. The raw had the speaker labels swapped throughout; biographical self-references were the tell. The producer's 5 headers were retitled short and split into 10 for about 65 minutes.
- **Tyler Cowen & Alex Imas** (host Erik Torenberg). Descript-style verbatim RTF (YTDown export) with per-turn `[HH:MM:SS]`, heavy filler and pause-commas, stutters, and lines spliced onto the wrong turn's edge. 62 minutes, 12 timestamped sections. 24 inline links (papers, reports, books, essays, a dataset, a fund page), no Wikipedia. Open ear-checks of that kind: Raj Chetty, University of Austin ("you Austin"), a paper title the speaker misspoke ("Capital in the 22nd Century", said as "21st").
- **Andy Jassy** (hosts Ben Horowitz and Erik Torenberg). YTSave RTF of the YouTube video: fully verbatim (um/uh 22.9, "you know" 19.9 per 1,000), whole-minute `[HH:MM:SS]` markers mid-sentence, a cold open, the other speaker's backchannels interleaved inside turns, and two wrong boundary labels. About 60 minutes, 10 timestamped sections; the edit ran 81.5% of raw words. Links re-run under the primary-source rule: 76 → 34 inline.
- **Andrey Fradkin & Martin Casado** (host Martin Casado), on defensibility. Descript-style verbatim RTF, 48:41, two speakers, per-turn `[HH:MM:SS]` plus mid-sentence minute markers. **The heaviest interleaving yet**: ~75 listener backchannels spliced into the speaker's sentence ("switch- Yeah ... To Bing"), plus 43 backchannel-only turns splitting one thought. `scripts/fradkin_casado/` removes the plain ones mechanically and merges the split turns; mixed splices ("Usually not. Oh, okay ...") go to the agents. Crosstalk leaves many genuine cut-offs, so the em-dash rate runs higher (3.7) than the recent finals. 16 sections (re-sectioned onto the production team's chapters; first delivered with 7), 21 primary-source links (founding economics papers where an idea is discussed in substance, Martin's own a16z essays, the a16z investment posts).
