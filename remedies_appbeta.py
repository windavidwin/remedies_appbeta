import streamlit as st
import pandas as pd
import random

# --- COMPLETE REMEDIES OUTLINE DICTIONARY BASE (UPDATED W/ NEW MEMORY AIDS) ---
default_rules = [
    {
        "Rule Name": "Trespass to Chattels",
        "Definition": "This is an intentional act of interference with another person’s property that causes damage. Here, T intentionally stole a vase from J’s house, which had value of $10,000. Therefore, there is trespass to chattels.",
        "Memory Aid": "The Scratch-and-Dent Rule: Intentional interference that damages personal property (like scratching a car or stealing a vase) requires compensation for the harm.",
        "Cases": "Case 1: CompuServe Inc. v. Cyber Promotions, Inc. - The court found trespass to chattels when massive volumes of spam emails intentionally burdened the plaintiff's computer servers.\n\nCase 2: eBay, Inc. v. Bidder's Edge, Inc. - Unauthorized automated polling of eBay's site was deemed a trespass to their servers, as it interfered with their personal property."
    },
    {
        "Rule Name": "Conversion",
        "Definition": "This is an intentional act of severe intermeddling or disposition of the property of another with damage. Here, T created dispossession when she stole the vase from J and the vase had value. Therefore, there is conversion.",
        "Memory Aid": "The \"You Broke It, You Bought It\" Doctrine: Severe intermeddling or total dispossession forces a judicial \"sale\" of the item at full value.",
        "Cases": "Case 1: Moore v. Regents of the University of California - The court held a patient did not have a conversion claim for the unauthorized use of his excised cells because he did not retain an ownership interest.\n\nCase 2: Pearson v. Dodd - Copying documents without permanently depriving the original owner of the physical copies did not constitute the severe dispossession required for conversion."
    },
    {
        "Rule Name": "Trespass to Land",
        "Definition": "This is intentional interference or intruding on another’s property where mistake doesn’t matter. Here, D planted flowers on P’s land and P told her to remove them. Therefore, there is a trespass.",
        "Memory Aid": "The Uninvited Footstep Standard: Mistake is no defense; if you intentionally step on the land, you are trespassing even if you thought it was yours.",
        "Cases": "Case 1: Dougherty v. Stepp - Entering another person's land with surveyors constitutes trespass even if no physical damage occurs to the property.\n\nCase 2: Bradley v. American Smelting and Refining Co. - Microscopic airborne particles settling on land can constitute a trespass if they cause actual, tangible damage."
    },
    {
        "Rule Name": "Private Nuisance",
        "Definition": "This is the substantial and unreasonable interference with the usage and enjoyment of another’s land. Here, D planted flowers and P couldn’t use a part of his own land. However, it is not unreasonable or substantial because the utility of the flowers outweighs the enjoyment of the land since P didn’t even know she had the land. Therefore, there is no nuisance.",
        "Memory Aid": "Acronym S-U-I (Substantial, Unreasonable Interference) with the use and enjoyment of property.",
        "Cases": "Case 1: Boomer v. Atlantic Cement Co. - A cement plant caused a nuisance through dirt and vibration, leading the court to award permanent damages rather than an economically devastating injunction.\n\nCase 2: Spur Industries, Inc. v. Del E. Webb Development Co. - A cattle feedlot was deemed a nuisance to an expanding residential area, but the developer was required to indemnify the feedlot to move."
    },
    {
        "Rule Name": "Tort Remedies",
        "Definition": "Remedies are available to a party that suffers from harm due to another party’s tort action.",
        "Memory Aid": "The Civil Toolbox: The legal mechanisms designed to fix the harm caused by another's civil wrong.",
        "Cases": "Case 1: State Farm Mut. Auto. Ins. Co. v. Campbell - Outlines the constitutional limits on how large tort remedies (specifically punitive ones) can be relative to the actual harm.\n\nCase 2: Gertz v. Robert Welch, Inc. - Established that states may not permit recovery of presumed or punitive tort remedies for defamation without a showing of actual malice."
    },
    {
        "Rule Name": "Compensatory Damages (Tort)",
        "Definition": "This puts the injured party in the position had the harm never occurred. These damages must have causation, foreseeability, certainty, and unavoidability (mitigation).",
        "Memory Aid": "Acronym C-F-C-U (Causation, Foreseeability, Certainty, Unavoidability) to make the victim whole again.",
        "Cases": "Case 1: Seffert v. Los Angeles Transit Lines - Upheld a large compensatory damage award for future pain and suffering because the severe injuries meant the amount didn't shock the conscience.\n\nCase 2: McDougald v. Garber - Held that some level of cognitive awareness is a prerequisite to recovering compensatory damages for loss of enjoyment of life."
    },
    {
        "Rule Name": "Punitive Damages",
        "Definition": "These are damages awarded to punish or deter willful and malicious conduct, or if the defendant acted wantonly or recklessly. The measurement of damages can not be more than 9 to 1 per the one digit rule.",
        "Memory Aid": "The Single-Digit Deterrent: Punishes malicious behavior, capped strictly at a 9:1 ratio to actual damages.",
        "Cases": "Case 1: Mathias v. Accor Economy Lodging, Inc. - Punitive damages were awarded against a motel that knowingly exposed guests to bedbugs, serving to deter willful and reckless misconduct.\n\nCase 2: BMW of North America, Inc. v. Gore - Established judicial guideposts for evaluating whether a punitive damage award is grossly excessive."
    },
    {
        "Rule Name": "Injunction",
        "Definition": "For an injunction to be granted a plaintiff typically must prove: 1) irreparable harm / inadequate legal remedy, 2) balance of hardships, and 3) public interest.",
        "Memory Aid": "Acronym I-B-P (Irreparable harm, Balance of hardships, Public interest).",
        "Cases": "Case 1: Walgreen Co. v. Sara Creek Property Co. - An injunction was granted to enforce an exclusivity lease clause because calculating exact lost profit damages would be too speculative.\n\nCase 2: eBay Inc. v. MercExchange, L.L.C. - Established the definitive four-factor test a plaintiff must meet to obtain a permanent injunction in federal courts."
    },
    {
        "Rule Name": "Irreparable Harm / Inadequate Legal Remedy",
        "Definition": "Must show that legal remedies are 1) inadequate if speculative, D is insolvent, there are multiple suits, there is a unique product bargained for, 2) feasible enforcement by court, and 3) preserves the status quo.",
        "Memory Aid": "The Money-Can't-Fix-It Factor: Used strictly when damages are too speculative, the item is entirely unique, or the defendant is totally broke.",
        "Cases": "Case 1: Pardee v. Camden Lumber Co. - Cutting down timber is viewed as an irreparable harm because trees are unique to the real estate and money damages are inadequate.\n\nCase 2: Continental Airlines, Inc. v. Intra Brokers, Inc. - Irreparable harm was found where a broker's violation of ticket rules threatened the airline's control over its entire pricing structure."
    },
    {
        "Rule Name": "Balance of Hardships",
        "Definition": "The balance of hardships between the plaintiff and defendant favors granting the injunction.",
        "Memory Aid": "The Judicial Seesaw: Weighing the financial or physical pain of granting the order versus denying it.",
        "Cases": "Case 1: Richards's Appeal - The court refused an injunction against an ironworks because shutting it down would cause disproportionate economic hardship to the defendant and community.\n\nCase 2: Madsen v. Women's Health Center, Inc. - The Supreme Court balanced the hardship of restricting speech against the hardship of impaired clinic access when evaluating protest injunctions."
    },
    {
        "Rule Name": "Public Interest",
        "Definition": "This injunction will not disserve public interest.",
        "Memory Aid": "The Greater Good Guardrail: The court ensures an injunction won't harm the community at large or national welfare.",
        "Cases": "Case 1: Winter v. Natural Resources Defense Council, Inc. - The Supreme Court lifted an injunction against Navy sonar training, prioritizing the public interest in national defense over potential harm to marine life.\n\nCase 2: Weinberger v. Romero-Barcelo - The court refused to immediately enjoin Navy bombing practices because the public interest in military readiness was paramount."
    },
    {
        "Rule Name": "Temporary Restraining Order (TRO)",
        "Definition": "This is an injunction for a short time (usually no more than 10 days) to preserve the status quo until a preliminary injunction hearing can be held. The plaintiff must establish: 1) irreparable harm, and 2) likelihood of success in a preliminary injunction.",
        "Memory Aid": "The 10-Day Freeze Frame: An emergency, short-term pause requiring immediate irreparable harm.",
        "Cases": "Case 1: Carroll v. President and Comm'rs of Princess Anne - An ex parte TRO against a political rally was unconstitutional because there was no attempt to notify the opposing party.\n\nCase 2: Sampson v. Murray - Stated the extraordinarily high burden of showing irreparable injury required to get a TRO against a federal employment termination."
    },
    {
        "Rule Name": "Preliminary Injunction",
        "Definition": "This is issued pending a full trial on the merits to preserve the status quo. The plaintiff must establish: 1) irreparable harm, 2) hardship balancing of the equities in the plaintiff's favor, and 3) likelihood of success on the merits of the underlying claim. On a trespass case, there must be an ongoing issue leading to multiple suits.",
        "Memory Aid": "The Pre-Trial Holding Pattern: Keeps the status quo intact throughout the entire litigation process based on a likelihood of winning.",
        "Cases": "Case 1: University of Texas v. Camenisch - Emphasized that the purpose of a preliminary injunction is merely to preserve the relative positions of the parties until a full trial on the merits.\n\nCase 2: Elrod v. Burns - Held that the loss of First Amendment freedoms, even for minimal periods, unquestionably constitutes irreparable injury justifying a preliminary injunction."
    },
    {
        "Rule Name": "Permanent Injunction",
        "Definition": "To obtain a permanent injunction, a plaintiff must establish 1) inadequate legal remedy, 2) protectable property right/interest, 3) feasible enforcement, 4) hardship balancing of the equities in the plaintiff's favor, and 5) no defenses.",
        "Memory Aid": "Acronym I-P-F-H-N (Inadequate remedy, Protectable right, Feasible enforcement, Hardship favors plaintiff, No defenses).",
        "Cases": "Case 1: Amoco Production Co. v. Village of Gambell - Ruled that a permanent injunction is not automatically granted for a statutory violation; traditional equitable principles still apply.\n\nCase 2: Almurbati v. Bush - Emphasized that a permanent injunction requires a showing of an imminent threat of actual harm, not just a mere possibility."
    },
    {
        "Rule Name": "Contributory Negligence",
        "Definition": "If P is even 1% at fault they are barred from collecting.",
        "Memory Aid": "The One-Percent Poison Pill: A single drop of fault by the plaintiff completely kills the entire claim.",
        "Cases": "Case 1: Butterfield v. Forrester - The classic case where a plaintiff riding his horse recklessly fast was barred from recovering after hitting a pole left in the road.\n\nCase 2: Davies v. Mann - Created the \"last clear chance\" doctrine to mitigate the harshness of contributory negligence when the defendant had the final opportunity to avoid the crash."
    },
    {
        "Rule Name": "Comparative Negligence",
        "Definition": "This is where the D is only liable for the percentage caused.",
        "Memory Aid": "The Sliced Pie Principle: The defendant only pays for the exact percentage slice of fault they caused.",
        "Cases": "Case 1: Li v. Yellow Cab Co. - The landmark California Supreme Court case that abolished contributory negligence in favor of pure comparative negligence.\n\nCase 2: McIntyre v. Balentine - The Tennessee Supreme Court adopted modified comparative fault, ending the state's use of strict contributory negligence."
    },
    {
        "Rule Name": "Collateral Source Rule",
        "Definition": "This is where a D can not claim that P was paid if P used their own means.",
        "Memory Aid": "The Insurance Shield: A defendant cannot discount their liability just because the plaintiff had the foresight to buy good health insurance.",
        "Cases": "Case 1: Helfend v. Southern California Rapid Transit District - Reaffirmed that a tortfeasor cannot mitigate damages by showing the plaintiff received compensation from an independent medical insurance policy.\n\nCase 2: Bozeman v. State - Explored the collateral source rule regarding Medicaid write-offs, holding the plaintiff cannot recover the written-off amounts they were never actually billed for."
    },
    {
        "Rule Name": "One Satisfaction Rule",
        "Definition": "P can not collect more than the actual damages by collecting from more than one party.",
        "Memory Aid": "The No Double-Dipping Doctrine: You can sue multiple defendants, but your total payout caps exactly at your actual loss.",
        "Cases": "Case 1: Milicevich v. Sacramento Medical Center - Illustrates that a plaintiff's total recovery is capped at their actual damages, regardless of settling with multiple different tortfeasors.\n\nCase 2: McDermott, Inc. v. AmClyde - Addressed how a financial settlement with one defendant reduces the remaining liability of non-settling defendants to prevent double recovery."
    },
    {
        "Rule Name": "Governing Law",
        "Definition": "The UCC governs goods, such as movable chattels, and Common Law governs services and real property.",
        "Memory Aid": "UCC for Stuff, Common Law for Turf: Moving chattels fall under the UCC; services and real estate fall under Common Law.",
        "Cases": "Case 1: Bonebrake v. Cox - Established the \"predominant purpose test\" to determine whether a mixed contract for both goods and services falls under the UCC.\n\nCase 2: Pittsley v. Houser - Applied the predominant factor test to a contract for carpet and its installation, concluding it was primarily a contract for goods under the UCC."
    },
    {
        "Rule Name": "Valid Contract",
        "Definition": "This needs offer, acceptance, consideration, and no defenses to formation.",
        "Memory Aid": "Acronym O-A-C-D (Offer, Acceptance, Consideration, Defenses absent).",
        "Cases": "Case 1: Hamer v. Sidway - Established that giving up a legal right (such as drinking or smoking) constitutes valid consideration for forming a contract.\n\nCase 2: Lucy v. Zehmer - If a party's outward actions show intent to be bound, a valid contract is formed regardless of a secret, subjective intent that it was a \"joke.\""
    },
    {
        "Rule Name": "Breach",
        "Definition": "This is when a party fails to perform by the time performance is due, a condition precedent is met or excused, and the performance is not discharged.",
        "Memory Aid": "The Broken Clock Rule: Failing to execute a finalized duty precisely when the time for performance strikes.",
        "Cases": "Case 1: Hawkins v. McGee - A breach occurred when a doctor failed to provide a \"100% good hand\" as explicitly promised in the verbal contract.\n\nCase 2: Jacob & Youngs, Inc. v. Kent - Failing to use the exact brand of requested pipe was a breach of contract, though deemed minor."
    },
    {
        "Rule Name": "Major/Minor Breach",
        "Definition": "A breach is major if the non-breaching party did not receive the benefit of the bargain. If there is a major breach, a party can sue, stop performance, cancel the contract, or urge performance.",
        "Memory Aid": "Benefit vs. Blemish: A major breach destroys the benefit of the bargain (cancel it); a minor breach is just a blemish (finish it but adjust the price).",
        "Cases": "Case 1: O.W. Grun Roofing & Constr. Co. v. Cope - Installing a heavily mismatched streaky roof was a major material breach defeating the entire aesthetic purpose of the contract.\n\nCase 2: Plante v. Jacobs - Misplacing a living room wall by a single foot in a new house build was considered a minor breach because substantial performance was still achieved."
    },
    {
        "Rule Name": "Compensatory Damages",
        "Definition": "In contract remedies, these are the legal damages that a person would receive had the contract been fully performed. These damages must have causation, foreseeability, certainty, and unavoidability. These damages are measured in reliance damages, expectation damages, and consequential damages.",
        "Memory Aid": "Acronym C-F-C-U (Causation, Foreseeability, Certainty, Unavoidability) applied to Expectation, Reliance, or Consequential buckets.",
        "Cases": "Case 1: Sullivan v. O'Connor - Discussed the complex calculation of compensatory damages in a botched plastic surgery contract, weighing expectation against reliance damages.\n\nCase 2: Freund v. Washington Square Press, Inc. - An author was denied compensatory damages for lost book royalties because the projected sales lacked reasonable certainty."
    },
    {
        "Rule Name": "Expectation Damages",
        "Definition": "This puts the non-breaching party in the position he would have been in had the contract been performed. In a breach of failing to award real property, the damages are the difference between the contract price and fair market value.",
        "Memory Aid": "The Crystal Ball Measure: Gives you the financial reality you expected to have at the end of the fully performed contract.",
        "Cases": "Case 1: Peevyhouse v. Garland Coal & Mining Co. - The court limited expectation damages to the diminution in the land's value rather than the massively disproportionate cost of performing the land repair.\n\nCase 2: American Standard, Inc. v. Schectman - The court awarded expectation damages based on the cost of completion, refusing to limit it to diminution in value where the breach was willful."
    },
    {
        "Rule Name": "Causation",
        "Definition": "This is where the defendant directly causes the harm.",
        "Memory Aid": "The Direct Line Test: The financial loss must be traced straight back to the breach without interruption.",
        "Cases": "Case 1: Redgrave v. Boston Symphony Orchestra, Inc. - The plaintiff had to prove the symphony's breach of contract was the direct cause of her lost future film opportunities.\n\nCase 2: Glendale Federal Bank, FSB v. United States - The court scrutinized whether the government's breach of a regulatory contract directly caused the bank's highly specific downstream financial losses."
    },
    {
        "Rule Name": "Foreseeability",
        "Definition": "This is if there is a predictable outcome of the breach at the time the contract was made.",
        "Memory Aid": "The Day-One Radar: Damages must be things both parties could see coming on the very day they signed the contract.",
        "Cases": "Case 1: Hadley v. Baxendale - The cornerstone case establishing that consequential damages are only recoverable if they were reasonably foreseeable at the time of contract formation.\n\nCase 2: Victoria Laundry (Windsor) Ltd v Newman Industries Ltd - Held that ordinary lost profits from a delayed boiler were foreseeable, but highly lucrative special government contracts were not."
    },
    {
        "Rule Name": "Certainty",
        "Definition": "This is if the damages are clear and identifiable.",
        "Memory Aid": "The Calculator Standard: Losses can't be wild guesses; they must be proven with hard numbers, receipts, or data.",
        "Cases": "Case 1: Kenford Co. v. County of Erie - Lost profits for a proposed domed stadium were denied because they were based on uncertain, highly speculative economic projections.\n\nCase 2: Fera v. Village Plaza, Inc. - A brand new business was allowed to recover lost profits because it provided sufficient expert testimony to establish the damages with certainty."
    },
    {
        "Rule Name": "Unavoidability",
        "Definition": "This is if the plaintiff took all reasonable steps to mitigate.",
        "Memory Aid": "The Stop-the-Bleeding Duty: You absolutely cannot recover damages that you could have easily prevented.",
        "Cases": "Case 1: Shirley MacLaine Parker v. Twentieth Century-Fox Film Corp. - An actress didn't fail to mitigate damages when she rejected a distinctly different, inferior movie role after the studio breached.\n\nCase 2: Rockingham County v. Luten Bridge Co. - The bridge company failed to mitigate damages when it pointlessly continued building a bridge after the county actively canceled the contract."
    },
    {
        "Rule Name": "Consequential Damages",
        "Definition": "These are the probable and foreseeable damages as a result of a breach at the time of the contract. Causation, Foreseeability, Certainty, Unavoidability.",
        "Memory Aid": "The Foreseeable Dominoes: The specific, known secondary losses (like lost profits) that tip over exclusively because of the breach.",
        "Cases": "Case 1: Spang Industries, Inc. v. Aetna Casualty & Surety Co. - The delayed delivery of steel foreseeably caused a construction company to incur consequential damages from a rushed \"crash\" schedule.\n\nCase 2: Native Alaskan Reclamation and Pest Control, Inc. v. United Bank Alaska - Lost profits were awarded as consequential damages because the bank's breach destroyed the plaintiff's known, specific business venture."
    },
    {
        "Rule Name": "Reliance Damages",
        "Definition": "This puts the non-breaching party in the position had the contract not been made.",
        "Memory Aid": "The Rewind Button: Reimburses out-of-pocket costs to put you back to square one.",
        "Cases": "Case 1: Anglia Television Ltd v. Reed - A television studio recovered reliance damages for pre-contract expenses when an actor breached, because final expectation profits were too uncertain.\n\nCase 2: Security Stove & Mfg. Co. v. American Ry. Express Co. - The plaintiff recovered reliance damages (shipping and hotel costs) when a carrier failed to deliver a convention exhibit on time."
    },
    {
        "Rule Name": "Incidental Damages",
        "Definition": "These are expenses a non-breaching party incurs as a result of a breaching party's breach (e.g., the cost of finding a replacement buyer or replacement goods).",
        "Memory Aid": "The Hassle Fees: The extra logistical or administrative costs of dealing with the fallout of the breach.",
        "Cases": "Case 1: Neri v. Retail Marine Corp. - A boat dealer recovered incidental damages for storage and upkeep after a retail buyer breached the purchase contract.\n\nCase 2: Laredo Hides Co., Inc. v. H & H Meat Products Co., Inc. - A buyer was awarded incidental damages for the extra shipping and handling costs incurred while seeking substitute goods."
    },
    {
        "Rule Name": "Liquidated Damages",
        "Definition": "Parties to a contract may stipulate what damages will be in the event of a breach. These damages must be an amount that is reasonable given the actual loss caused by the breach and not punitive in nature.",
        "Memory Aid": "The Pre-Set Price Tag: A reasonable, agreed-upon sum written into the contract, strictly not allowed to be a punishment.",
        "Cases": "Case 1: Kemble v. Farren - An early case demonstrating that a stipulated sum will be struck down as an invalid penalty if it is vastly disproportionate to the actual harm.\n\nCase 2: Wasserman's Inc. v. Township of Middletown - A liquidated damages clause regarding a lease cancellation was analyzed to ensure it reasonably forecasted actual harm and wasn't purely punitive."
    },
    {
        "Rule Name": "Nominal Damages",
        "Definition": "These are damages for an acknowledgment of an infraction.",
        "Memory Aid": "The Symbolic Dollar: A tiny award meant solely to prove you were legally right.",
        "Cases": "Case 1: City of Garland v. Dallas Morning News - A party was awarded nominal damages to officially recognize a technical breach of contract where no substantial loss occurred.\n\nCase 2: Carey v. Piphus - The Supreme Court held that the denial of procedural due process yields nominal damages if no actual physical or financial injury is proven."
    },
    {
        "Rule Name": "Specific Performance",
        "Definition": "A court can require an action of the breaching party if there is a 1) valid contract with definite and certain contract terms, 2) P satisfies conditions, 3) an inadequate legal remedy, 4) feasible enforcement, 5) mutuality of performance, and 6) no unfairness (e.g., defenses, hardship, mistake).",
        "Memory Aid": "Acronym V-P-I-F-M-N (Valid, Plaintiff satisfied, Inadequate remedy, Feasible, Mutuality, No unfairness).",
        "Cases": "Case 1: Loveless v. Diehl - Specific performance was ordered for the sale of a farm because all real property is inherently unique under the law.\n\nCase 2: Bumbarger v. Hornberger - Shows that specific performance is not granted for ordinary personal property unless the item is a practically irreplaceable heirloom or unique asset."
    },
    {
        "Rule Name": "Equitable Rescission",
        "Definition": "The non-defaulting party to a contract can rescind a contract, which requires a return of the benefit conferred on the other party. Fraud, misrepresentation, and mistake are grounds for rescission. Equitable rescission requires the legal remedy to be inadequate.",
        "Memory Aid": "The Reset Button: Canceling the deal entirely and swapping back everything exchanged due to a fundamental flaw like fraud.",
        "Cases": "Case 1: Sherwood v. Walker - Rescission was allowed because both parties made a massive mutual mistake about a supposedly barren cow actually being pregnant.\n\nCase 2: Vokes v. Arthur Murray, Inc. - An elderly woman was granted rescission of expensive dance contracts due to the studio's undue influence and blatant misrepresentations of her skill."
    },
    {
        "Rule Name": "Reformation",
        "Definition": "When a writing that evidences an agreement fails to express the true agreement because of a mistake or fraudulent misrepresentation as to the contents of the writing, the court may reform the writing to express the agreement. This also requires an inadequate legal remedy.",
        "Memory Aid": "The Typo Fixer: Rewriting the physical document to match the actual, original verbal agreement.",
        "Cases": "Case 1: Travelers Ins. Co. v. Bailey - The court reformed a life insurance policy to correct a clerical error that mistakenly provided drastically higher benefits than both parties intended.\n\nCase 2: Bailard v. Marden - Emphasized that reformation requires a prior, true agreement between the parties that the written document simply failed to capture due to mutual mistake."
    },
    {
        "Rule Name": "Restitution Damages",
        "Definition": "These are damages to prevent unjust enrichment conferred. It aims to return the injured party to the value that was lost in the value conferred to the breaching party. This is like reliance in that it seeks to put the injured party in the position it would have been had the contract not been made. However, this remedy is specifically when a breaching party becomes unjustly enriched. Unjust is measured by reasonable expectation.",
        "Memory Aid": "The Disgorgement Principle: You must give back the unearned value I handed you so you don't profit unjustly.",
        "Cases": "Case 1: Algernon Blair, Inc., United States ex rel. v. - A subcontractor recovered in restitution for the value of labor furnished, even though it would have ultimately lost money on the contract.\n\nCase 2: Olwell v. Nye & Nissen Co. - The plaintiff received restitution for the defendant's unauthorized use of their egg-washing machine, measured by the money the defendant saved."
    },
    {
        "Rule Name": "Replevin (LEGAL)",
        "Definition": "This allows a plaintiff to recover possession of specific tangible personal property wrongfully taken or detained where P has the right to possession and is unable to effect cover.",
        "Memory Aid": "The \"Return My Property\" Writ: Legal action to forcefully take back specific, physical items.",
        "Cases": "Case 1: Fuentes v. Shevin - The Supreme Court ruled that prejudgment replevin statutes violating due process by seizing property without notice are unconstitutional.\n\nCase 2: Anderson v. Gouldberg - A person who cuts logs without permission has a superior right of replevin against a subsequent thief, based on prior possession."
    },
    {
        "Rule Name": "Ejectment (LEGAL)",
        "Definition": "This is having real property returned by the party unjustly withholding it where P has the right to possession.",
        "Memory Aid": "The Eviction Action: Legally removing a trespasser or squatter to regain physical control of real estate.",
        "Cases": "Case 1: Micieli v. Erie R.R. Co. - A classic example where a property owner uses an ejectment action to legally remove an encroaching physical structure from a neighbor.\n\nCase 2: Schoeneweis v. Herrin - Demonstrated that a plaintiff in an ejectment action must recover based entirely on the strength of their own property title."
    },
    {
        "Rule Name": "Constructive Trust (EQUITABLE)",
        "Definition": "An equitable remedy to prevent wrongfully obtained property traced to plaintiff, which defendant holds title to and is unjustly enriched, when there is an inadequate legal remedy.",
        "Memory Aid": "The Pretend Trustee: The court treats the thief as merely holding the stolen asset in trust, forcing them to hand over the title.",
        "Cases": "Case 1: Snepp v. United States - The Supreme Court imposed a constructive trust on profits from a CIA agent's unapproved book published in breach of a fiduciary duty.\n\nCase 2: Simonds v. Simonds - A constructive trust was placed on insurance proceeds to satisfy a decedent's broken promise, preventing unjust enrichment of his second wife."
    },
    {
        "Rule Name": "Lowest Intermediate Balance Rule (Cash)",
        "Definition": "Under the lowest intermediate balance rule, if commingled bank account withdrawals cause the balance to go below the plaintiff's claim, an equitable lien or trust is limited to the lowest account balance between the time the wrongfully obtained property was added to the account and the lawsuit. P is entitled to the lowest intermediate balance which means their funds are spent last.",
        "Memory Aid": "The Sinkhole Metric: Tracing commingled cash caps your recovery at the absolute lowest point the account dipped.",
        "Cases": "Case 1: In re Oatway - A foundational tracing case explaining how beneficiary funds are calculated when commingled with a trustee's personal funds and subsequently spent.\n\nCase 2: Republic of Haiti v. Duvalier - Applied complex tracing principles similar to the lowest intermediate balance rule to locate embezzled state funds in frozen foreign bank accounts."
    },
    {
        "Rule Name": "Resulting Trust (EQUITABLE)",
        "Definition": "This is when a transfer is made to one party and another pays the purchase price. This is a difference between title holder and true holder.",
        "Memory Aid": "The \"I Paid, You Hold\" Presumption: The court presumes the titleholder is just keeping the property safe for the person who actually bought it.",
        "Cases": "Case 1: Purchase v. Purchase - Demonstrated the legal presumption of a resulting trust when one party provides the purchase money but title is taken in another person's name.\n\nCase 2: Mims v. Mims - The court held that no resulting trust arises if the money is paid after the title is acquired, as the trust intent must exist at the time of purchase."
    },
    {
        "Rule Name": "Equitable Lien (EQUITABLE)",
        "Definition": "An equitable lien secures priority payment of debt owed to plaintiff over other creditors by imposing a lien on wrongfully obtained property traced to plaintiff, which defendant holds title to and is unjustly enriched, when there is an inadequate legal remedy.",
        "Memory Aid": "The Judicial Sticky Note: A priority claim attached directly to a specific asset to satisfy a debt.",
        "Cases": "Case 1: Jones v. Sacramento Sav. & Loan Ass'n - An equitable lien was placed on a property to prevent unjust enrichment where a lender mistakenly advanced funds that permanently improved the land.\n\nCase 2: Middlebrooks v. Lonas - The court imposed an equitable lien where a person advanced money to pay off a mortgage under the mistaken, induced belief they would receive title."
    },
    {
        "Rule Name": "Waive the Tort and Sue in Assumpsit",
        "Definition": "When a defendant receives money because of a tort, the plaintiff may waive the tort and sue in assumpsit for \"money had and received\" to prevent unjust enrichment to the defendant.",
        "Memory Aid": "The Profit Swap: Instead of suing for the damage of a stolen item, you sue for the profit the thief made selling it.",
        "Cases": "Case 1: Raven Red Ash Coal Co. v. Ball - The plaintiff waived the tort of trespass to sue in assumpsit to recover the financial benefit the defendant gained by hauling coal over his land.\n\nCase 2: Felder v. Reeth - A plaintiff successfully waived a conversion claim regarding seized property to sue under an implied contract theory for the property's value."
    },
    {
        "Rule Name": "Equitable Subrogation",
        "Definition": "This is a legal concept that allows one party to replace another regarding a legal right. 1) claimant paid a debt involuntarily and 2) party discharged a debt on behalf of the claimant.",
        "Memory Aid": "Stepping Into the Shoes: Paying off someone's senior debt lets you take over their superior priority position.",
        "Cases": "Case 1: Dietrich Industries, Inc. v. United States - A purchaser who paid off a senior mortgage was equitably subrogated to that senior position, taking priority over an intervening federal tax lien.\n\nCase 2: Bank of America v. Prestige Home Centers, Inc. - Discusses how a refinancing lender can use equitable subrogation to maintain lien priority over junior creditors."
    },
    {
        "Rule Name": "Bona Fide Purchaser",
        "Definition": "a purchaser who purchases property in good faith with no knowledge of lien or trust has the rights. Usually holder of lien has priority on other lenders. However, BFP takes priority.",
        "Memory Aid": "Acronym B-F-P (Buys For Price, without notice). The ultimate shield for innocent buyers.",
        "Cases": "Case 1: Daniels v. Anderson - Clarified that a buyer is only protected as a bona fide purchaser to the extent of the purchase price paid before receiving notice of a prior claim.\n\nCase 2: Alexander v. Andrews - A purchaser who acquired a property title knowing of a pending legal dispute could not claim the priority protections of a bona fide purchaser."
    },
    {
        "Rule Name": "Civil Compensatory",
        "Definition": "This is like an action for damages or restitution where the aim is to compensate wrongdoing.",
        "Memory Aid": "The Reimbursement Contempt: Fining the violator solely to pay back the victim's out-of-pocket costs caused by the violation.",
        "Cases": "Case 1: United Mine Workers v. Bagwell - Outlines the distinction between civil and criminal contempt, noting civil compensatory contempt requires strict proof of actual loss.\n\nCase 2: Time-Warner Entertainment Co. v. Does - The court awarded compensatory contempt sanctions to reimburse a plaintiff for investigation expenses incurred due to the defendant's defiance of an injunction."
    },
    {
        "Rule Name": "Civil Coercive",
        "Definition": "This is a civil penalty that induces compliance against future conduct.",
        "Memory Aid": "The \"Key in Your Pocket\" Jail: You are locked up or fined daily until you finally decide to obey the court order.",
        "Cases": "Case 1: Shillitani v. United States - The Supreme Court affirmed that a witness jailed until they agree to testify is held in civil coercive contempt, ending when they comply.\n\nCase 2: Chadwick v. Janecka - A man was kept in jail for years under civil coercive contempt because he stubbornly refused to surrender money he hid from his ex-wife."
    },
    {
        "Rule Name": "Criminal",
        "Definition": "This is for a past offense and has no future compliance provision because the damage has already occurred.",
        "Memory Aid": "The Punitive Contempt: A fixed sentence or fine strictly to punish past disrespect to the court.",
        "Cases": "Case 1: Bloom v. Illinois - The Supreme Court held that the constitutional right to a jury trial applies to severe criminal contempt charges.\n\nCase 2: Pounders v. Watson - Upheld a summary criminal contempt conviction where a lawyer deliberately and repeatedly defied the judge's orders in open court."
    },
    {
        "Rule Name": "Unconscionability",
        "Definition": "is a doctrine in contract law that describes terms that are so extremely unjust or one-sided in favor of a party who has the superior bargaining power, that they are contrary to good conscience. Substantive and Procedural (both must be present under majority).",
        "Memory Aid": "Acronym S-P-S-C (Substantive, Procedural, Shocks the Conscience).",
        "Cases": "Case 1: Williams v. Walker-Thomas Furniture Co. - A rent-to-own contract with a complex cross-collateralization clause was deemed unconscionable because it aggressively exploited low-income buyers.\n\nCase 2: Discover Bank v. Superior Court - The California Supreme Court held that certain class action waivers in consumer arbitration agreements are procedurally and substantively unconscionable."
    },
    {
        "Rule Name": "Latches",
        "Definition": "Equitable concept which bars relief to plaintiffs who delay the assertion of their claims for an unreasonable time. Founded on the notion that equity should only aid the vigilant. Purpose is to resolve disputes before pertinent evidence becomes lost. Requires: 1) a delay in action, 2) that is unreasonable, 3) prejudices the defendant.",
        "Memory Aid": "Acronym D-U-P (Delay that is Unreasonable and Prejudicial).",
        "Cases": "Case 1: Costello v. United States - The Supreme Court ruled laches requires proving both an unreasonable delay by the plaintiff and resulting prejudice to the defendant's ability to defend themselves.\n\nCase 2: Petrella v. Metro-Goldwyn-Mayer, Inc. - The Supreme Court decided that the equitable defense of laches cannot be invoked to bar a claim for damages brought within a specific federal statute of limitations."
    },
    {
        "Rule Name": "Estoppel",
        "Definition": "A court order to protect against an act or statement made where there is reliance and injury.",
        "Memory Aid": "The \"No Take-Backs\" Rule: You can't change your position if someone else foreseeably relied on it and got hurt.",
        "Cases": "Case 1: Hoffman v. Red Owl Stores, Inc. - The plaintiff recovered reliance damages because they detrimentally relied on the defendant's string of promises regarding opening a franchise.\n\nCase 2: Glus v. Brooklyn Eastern District Terminal - A defendant was estopped from claiming the statute of limitations had run because they intentionally misled the plaintiff about how much time they had to sue."
    },
    {
        "Rule Name": "Unclean Hands (In Pari Delicto)",
        "Definition": "No court of equity will enforce or entertain the construction of a contract in a manner incompatible with the laws or public policies of the state. A party that has been guilty of misconduct, bad faith, or illegal/wrongful conduct with respect to the subject matter of the transaction may be denied equitable relief. Doesn’t have to be illegal.",
        "Memory Aid": "The Hypocrite Bar: You cannot ask the court for fairness if you acted unfairly in the exact same transaction.",
        "Cases": "Case 1: Precision Instrument Mfg. Co. v. Automotive Maintenance Machinery Co. - The Supreme Court dismissed a patent suit because the plaintiff had \"unclean hands\" involving perjury and suppressed evidence.\n\nCase 2: Keystone Driller Co. v. General Excavator Co. - A party who obtained a patent decree through a corrupt agreement was barred by the unclean hands doctrine from enforcing it against others."
    },
    {
        "Rule Name": "Waiver",
        "Definition": "voluntary surrender of a known privilege.",
        "Memory Aid": "The Intentional Release: Knowingly and voluntarily tossing away a right you could have enforced.",
        "Cases": "Case 1: Clark v. West - A publisher waived a contract condition requiring an author to abstain from alcohol by knowingly accepting and paying for the manuscript without objection.\n\nCase 2: Johnson v. Zerbst - A foundational Supreme Court case formally defining waiver as the intentional relinquishment or abandonment of a known right or privilege."
    },
    {
        "Rule Name": "Collateral Source Rule (Remedial Defense)",
        "Definition": "defendant cannot benefit from the plaintiff’s foresight in obtaining insurance or other benefits.",
        "Memory Aid": "The Foresight Reward: The wrongdoer pays full price; they don't get a discount just because you responsibly bought insurance.",
        "Cases": "Case 1: Mitchell v. Haldar - A tort defense asserting the plaintiff didn't actually lose money was defeated by the collateral source rule, preserving the plaintiff's full recovery.\n\nCase 2: Bandel v. Friedrich - The court held the defendant could not use the fact that the plaintiff's generous employer continued paying his salary as a defense to reduce damages."
    }
]

# --- State Initialization ---
if 'rules_df' not in st.session_state:
    st.session_state.rules_df = pd.DataFrame(default_rules)

# Question Counter ensures the text box completely clears on a new question
if 'q_counter' not in st.session_state:
    st.session_state.q_counter = 0

# --- Setup Tabs ---
tab1, tab2 = st.tabs(["🎯 Flashcards", "✏️ Edit Rules Library"])

# ==================== TAB 2: EDITABLE DICTIONARY ====================
with tab2:
    st.subheader("Modify Your Rules & Definitions Directly")
    st.write("You can change any row below, double-click a box to edit it, or scroll to the bottom to add new entries.")
    
    edited_df = st.data_editor(
        st.session_state.rules_df, 
        num_rows="dynamic", 
        use_container_width=True,
        key="editor_grid"
    )
    
    if st.button("Save Changes & Refresh Deck"):
        st.session_state.rules_df = edited_df
        st.success("Library updated successfully!")
        st.rerun()

# ==================== TAB 1: LAW FLASHCARDS ====================
with tab1:
    
    # Fun Animated Wave Graphic
    st.markdown("""
        <style>
        .wave-container {
            font-size: 35px;
            text-align: center;
            animation: wave-animation 3s infinite linear;
            display: inline-block;
            width: 100%;
            margin-bottom: -15px;
        }
        @keyframes wave-animation {
            0% { transform: translateY(0px); }
            25% { transform: translateY(-5px); }
            50% { transform: translateY(0px); }
            75% { transform: translateY(5px); }
            100% { transform: translateY(0px); }
        }
        </style>
        <div class="wave-container">🌊 🏄‍♂️ 🌊 🏄‍♀️ 🌊 🏄‍♂️ 🌊</div>
    """, unsafe_allow_html=True)
    
    st.markdown("<h1 style='text-align: center; color: #003366;'>DAVE'S LAW</h1>", unsafe_allow_html=True)
    st.markdown("---")

    # Guard check for empty database
    if st.session_state.rules_df.empty:
        st.warning("Your rules library is empty. Go to the 'Edit Rules Library' tab to add or reset rules.")
    else:
        # Build dictionary from the current table to easily query rows by Rule Name
        active_rules = st.session_state.rules_df.set_index("Rule Name").to_dict(orient="index")
        rule_names = list(active_rules.keys())

        # Initialize or fetch a random question
        if 'term' not in st.session_state or st.session_state.term not in active_rules:
            st.session_state.term = random.choice(rule_names)
            st.session_state.ask_term = random.choice([True, False])
            st.session_state.answered = False

        current_def = active_rules[st.session_state.term].get("Definition", "")
        correct_answer = st.session_state.term if st.session_state.ask_term else current_def

        # Render Question Prompt
        if st.session_state.ask_term:
            st.subheader("Identify the Rule Name for this definition:")
            st.info(current_def)
        else:
            st.subheader("Provide the definition for this Rule:")
            st.info(st.session_state.term)

        # Main Input Form
        with st.form("guess_form"):
            # The dynamic key clears the box when the counter changes
            dynamic_key = f"guess_box_{st.session_state.q_counter}"
            guess = st.text_area("Your Guess:", height=100, disabled=st.session_state.answered, key=dynamic_key)
            
            button_label = "Next Question" if st.session_state.answered else "Submit Guess"
            submitted = st.form_submit_button(button_label)

        # Logic Handling
        if submitted:
            if not st.session_state.answered:
                # Lock in the guess and score it
                st.session_state.answered = True
                st.session_state.guess = guess
                st.rerun()
            else:
                # Clear everything out and move to the next question
                st.session_state.q_counter += 1
                st.session_state.term = random.choice(rule_names)
                st.session_state.ask_term = random.choice([True, False])
                st.session_state.answered = False
                st.rerun()

        # Render Scoring and Correct Answer
        if st.session_state.answered:
            # Score Calculation
            guess_words = set(st.session_state.guess.lower().split())
            answer_words = set(correct_answer.lower().split())
            
            if not answer_words:
                score = 100.0
            else:
                score = round((len(guess_words.intersection(answer_words)) / len(answer_words)) * 100.0, 1)
            
            # Simple Correct/Incorrect Threshold (60%)
            if score >= 60.0:
                st.success("## ✅ CORRECT!")
            else:
                st.error("## ❌ INCORRECT")
                
            st.info(f"**Exact Answer:**\n\n{correct_answer}")
            
            # Retrieve supplemental info for the boxes
            memory_aid = active_rules[st.session_state.term].get("Memory Aid", "")
            cases = active_rules[st.session_state.term].get("Cases", "")
            
            # Render new individual boxes if data exists
            if memory_aid:
                st.success(f"**🧠 Memory Aid:**\n\n{memory_aid}")
                
            if cases:
                st.warning(f"**⚖️ Cases:**\n\n{cases}")