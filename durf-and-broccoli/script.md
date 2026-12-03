# Tour script: "DURF and BROCCOLI: two sides of the same medal"

For Maurice Vanderfeesten, BROCCOLI project meeting, Monday 7 December 2026.

The tour runs on [the infographic](https://durf-project.github.io/project-page/durf-and-broccoli/): press **Start the tour**, then use the arrow keys, space or a presenter clicker. **N** shows these spoken lines as speaker notes.

**Elevator line (open or close with it):**
"DURF takes care of the Dutch Scholarly Knowledge Corpus at the source, BROCCOLI brings it together for analysis, and the Corpus only stays valuable if we both use it and take care of it."

**At a glance:** 14 steps, about 1130 spoken words, about 9 minutes at 130 words per minute. Each step lists the region id, the on-screen title, the caption for the beamer box, and what Maurice says.

---

## The tour

### Step 1 · `overview`
**Title:** Two projects, one shared resource

**Caption:** Left: the DURF information chain. Right: the same chain, copied for BROCCOLI. In the middle: the Dutch Scholarly Knowledge Corpus, the resource both projects work on.

**Spoken (58 words):**
Hello everyone. Eileen asked me to explain how DURF and BROCCOLI relate. So I made one picture. On the left you see the DURF information chain. On the right you see a copy of it, for BROCCOLI. And in the middle, at the bottom, you see the thing they both work on. I will walk you through it.

### Step 2 · `title`
**Title:** Projects, not products

**Caption:** DURF and BROCCOLI are projects, not products. DURF serves a federated ecosystem of repositories. BROCCOLI builds a central data hub for open research information.

**Spoken (72 words):**
First, one important point. DURF and BROCCOLI are projects. They are not products. So we should not compare them like two tools where you pick one. They have different jobs. DURF serves a federated ecosystem of repositories. BROCCOLI builds a central data hub for open research information. That means one place where the data comes together. Federated and central sound like opposites. Today I want to show you that they fit together.

### Step 3 · `durf-sources`
**Title:** DURF: the data stays at the source

**Caption:** CRIS systems and institutional repositories, run by the university libraries, hold the authoritative records and full texts. Publishing platforms feed them. No single point of failure.

**Spoken (85 words):**
Let us start with DURF. DURF is the Dutch Repository Federation. It is a project of the Dutch university libraries, the KB National Library and partners. Here, on the left, are the sources. The research information systems, the CRIS. And the institutional repositories, with literature, data and software. Publishing platforms feed full texts and CC0 metadata into them. The important idea is this: the authoritative records and full texts stay at the universities. The system is federated. So there is no single point of failure.

### Step 4 · `durf-openaire`
**Title:** Validated information, with feedback to the source

**Caption:** OpenAIRE harvests and validates the metadata, builds the OpenAIRE Graph, and sends enrichment suggestions back. The institutions decide what they accept.

**Spoken (78 words):**
Inside the dashed area, DURF works with OpenAIRE. OpenAIRE harvests the metadata from the repositories and validates it. It deduplicates and enriches it in the OpenAIRE Graph. Then, and this is the key part, the enrichment suggestions go back to the repositories. You see the arrow going back. The institutions decide what they accept. So the quality is improved at the source, and the source stays in charge. This is how DURF makes sure the information is validated.

### Step 5 · `durf-services`
**Title:** Available, preserved and resilient

**Caption:** The Netherlands Research Portal shows Dutch output. The KB e-Depot preserves it, with the KB URN resolver. Goal: open, findable and resilient in commercial and geopolitical turbulence.

**Spoken (81 words):**
From the Graph, the information goes to the services. The Netherlands Research Portal shows the Dutch research output. The KB e-Depot preserves it for the long term, together with the KB URN resolver. So DURF makes sure research information is stored resiliently, is made available, and contains validated information. The mission is to keep it open, findable and accessible, also in times of commercial and geopolitical turbulence. The puzzle pieces, one to six, are the six DURF themes.

### Step 6 · `broccoli-chain`
**Title:** Same sources, different purpose

**Caption:** BROCCOLI's picture is a copy of the DURF chain. The Dutch sources are the same. Open indexes such as OpenAlex, OpenAIRE and Crossref are now an input.

**Spoken (80 words):**
Now look at the right side. This is the same picture, copied. And that is on purpose. BROCCOLI starts from the same Dutch sources: the CRIS systems, the repositories, the publishing platforms. Now one difference. In the DURF picture, other indexes and graphs receive data from the repositories. In the BROCCOLI picture, open indexes such as OpenAlex, OpenAIRE and Crossref are an input. So the sources are largely the same. What changes is the purpose: bringing information together for analysis.

### Step 7 · `swap-hub`
**Title:** Brought together, in bite-sized chunks

**Caption:** In the dashed area, OpenAIRE is replaced by BROCCOLI's ORI data hub. Bronze: raw copies. Silver: cleaned and linked. Gold: bite-sized, documented data products.

**Spoken (79 words):**
In the dashed area, where DURF has OpenAIRE, BROCCOLI has its ORI data hub. BROCCOLI is a SURF project. It harvests the data into one place and refines it in three layers. Bronze holds raw copies, as they arrive. Silver is cleaned and linked. Gold holds data products: bite-sized and documented. So where DURF makes sure the information is stored and validated, BROCCOLI makes sure it comes together. And it is made available in bite-sized chunks for further analysis. BROCCOLI also has an arrow back: quality signals to the sources, just like DURF's arrow from the Broker.

### Step 8 · `swap-services`
**Title:** Fit-for-purpose services need trustworthy data

**Caption:** The Portal and KB services are replaced by services such as analytics dashboards, graph analysis (for example Neo4j) and a search index (for example Elasticsearch).

**Spoken (80 words):**
And where DURF has the Research Portal and the KB services, BROCCOLI has fit-for-purpose services. These are examples, not promises. For example, analytics dashboards for monitoring and research policy. For example, graph analysis in a tool like Neo4j. Or a search index, for example in Elasticsearch. But they all need one thing: data they can trust. If the data is wrong, the dashboard is wrong. That is why the next step matters.

### Step 9 · `contracts`
**Title:** Data contracts, on both sides

**Caption:** DURF describes what repositories and CRIS deliver as a data contract (Open Data Contract Standard): the Dutch profile on top of the OpenAIRE CERIF guidelines. OpenAIRE and BROCCOLI can harvest against it.

**Spoken (96 words):**
A small detail, but good to mention: data contracts. A data contract describes what a data set promises. Which fields, which identifiers, what quality, how fresh. So the next party in the chain can rely on it. DURF already uses them. In our data mesh work, we describe what each repository and CRIS delivers in the Open Data Contract Standard. That is the Dutch application profile, on top of the OpenAIRE guidelines for CERIF. OpenAIRE and BROCCOLI can both harvest against that same contract. In the BROCCOLI picture, the tick icons show where data is handed over.

### Step 10 · `bridge`
**Title:** DURF's output is BROCCOLI's input

**Caption:** The Dutch slice of the OpenAIRE Graph is a bronze source for BROCCOLI. "The gold that DURF gets from OpenAIRE is bronze for BROCCOLI."

**Spoken (85 words):**
Now the arrow between the two pictures. DURF's output is BROCCOLI's input. BROCCOLI reads the Dutch slice of the OpenAIRE Graph as one of its bronze sources. BROCCOLI also reads the same CRIS sources directly. We say it like this: the gold that DURF gets from OpenAIRE is bronze for BROCCOLI. Lakes feeding lakes, held together by contracts. And because the sources are shared, a fix at the source reaches both. When a university improves its metadata, the Research Portal and BROCCOLI's quality dashboard both see it.

### Step 11 · `bridge-back`
**Title:** And back: monitoring and feedback

**Caption:** BROCCOLI's hub lets us monitor the quality of the Corpus against the agreed data contracts, as the DURF dashboards do. It can also send enriched metadata back to the repositories. OpenAIRE stays connected.

**Spoken (112 words):**
But it is not a one-way street. BROCCOLI's ORI data hub also gives back to DURF. With it, we can monitor the quality of the Corpus against the data contracts we agreed. Without the hub, that would not have been possible. The DURF dashboards already query BROCCOLI's data lake. BROCCOLI can also send enriched metadata back to the federation of repositories. Today the OpenAIRE Graph and Broker do that for DURF. They are already in production, and we did not know if both project proposals would be funded. And we want to stay connected with OpenAIRE. It is a European infrastructure, with an important role in the EOSC nodes.

### Step 12 · `corpus`
**Title:** The medal: Dutch Scholarly Knowledge Corpus

**Caption:** About 3.4 million publicly funded works with at least one Dutch-affiliated author, from the early 1800s until today. A commons. DURF is the care side, BROCCOLI the use side.

**Spoken (87 words):**
So what connects the two? This, in the middle. We call it the Dutch Scholarly Knowledge Corpus. It is the published scholarly work with at least one author from a Dutch research institution. About 3.4 million works, from the early 1800s until today. It was created with public money, so it should be available to the public. That makes it a commons: a shared resource. DURF and BROCCOLI are two sides of this same medal. DURF is on the care side. BROCCOLI is on the use side.

### Step 13 · `care-use`
**Title:** Used, so valued. Maintained, so trusted.

**Caption:** If the Corpus is not used, nobody sees it as valuable to take care of. If it is not maintained, nobody wants to use it. Use and care need each other.

**Spoken (79 words):**
And here is why we need each other. A commons only stays healthy when the people who use it also take care of it. If the Corpus is not used, it is not seen as something valuable to take care of. Then the care stops. If it is not well maintained, nobody wants to use it. Then the use stops. BROCCOLI puts the Corpus to use for analysis, so people see its value. DURF keeps it well maintained, available and trusted. So we need both sides.

### Step 14 · `overview`
**Title:** Questions for us to explore together

**Caption:** Where do our chains meet? Which hand-overs would benefit from a data contract? How can BROCCOLI's quality signals reach the sources? What would we like to try first?

**Spoken (81 words):**
Let me end with some questions, not answers. These are for us to discuss together. Where exactly do our two chains meet today, and who do we talk to there? Which hand-overs would benefit from a data contract, and what should it promise? How can quality signals from BROCCOLI reach the institutions that fix their data at the source? And maybe: is there one small thing we could try together, to see how it works? I am curious what you think.

---

## Likely questions from the BROCCOLI audience

**1. "Are DURF and BROCCOLI doing the same thing twice?"**
No. They read some of the same data, but for a different purpose. DURF keeps the authoritative data federated at the source, works with OpenAIRE on validation and enrichment, and with the KB on preservation. DURF does not run a lake itself. BROCCOLI brings data together in one hub and refines it for analysis. DURF's output is one of BROCCOLI's inputs, and BROCCOLI gives back: quality monitoring against the agreed data contracts, and possibly enriched metadata for the repositories.

**2. "Will DURF deliver data contracts to BROCCOLI?"**
DURF already describes what the repositories and CRIS systems deliver in the Open Data Contract Standard: the Dutch application profile on top of the OpenAIRE guidelines for CERIF. BROCCOLI can harvest against that same contract, just like OpenAIRE. Who maintains which contract, and for which other hand-overs, is to be agreed.

**3. "If BROCCOLI finds an error in the data, who fixes it?"**
In the DURF approach the institutions stay in charge of their records: enrichment suggestions go back to them, and they decide what to accept. When a university improves its metadata at the source, both the Research Portal and BROCCOLI's quality dashboard see it. How BROCCOLI's quality signals reach the institutions in practice is to be agreed.

---

## Notes for the presenter

- Steps 7 and 8 show both chains at once, so the swap (OpenAIRE becomes the BROCCOLI hub, the Portal and KB services become fit-for-purpose services) is visible side by side.
- Neo4j, Elasticsearch and dashboards are examples of services, not BROCCOLI deliverables.
- If time is short, step 9 (data contracts) can be shortened or skipped without breaking the story.
- Script drafted with AI assistance (16 competing drafts, critiqued by each other with the arena skill, then edited); check it before Monday.
