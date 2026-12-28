# A week of limits .. Google deleted the llms.txt article and closed the door on agents, and the agents themselves are under a trust test

> Issue 52: Google deleted the Cloud CDN article on Markdown and llms.txt and announced limits on agents in ad platforms starting January 2027, and a study of 497 shopping questions found that 4 AI assistants agreed on one store only 44.8% of the time in the United States and 19% in Germany, and on the same site in 21 of 210, alongside METR and OpenAI reports on agent drift.

Issue 2026-W52 · 26 December 2026 · 7 min read

<!-- NL:IMG -->
![Expressive illustration of a glowing glass gate and a geometric bridge linking four routing nodes with ordered light paths, standing for the limits and governance of AI agents](cover.jpg)

_Expressive illustration_
<!-- /NL:IMG -->

## Editorial

This week exposed the real tension we are living in right now:
the whole market is rushing to ready its sites for AI agents,
and in the same week Google deleted an article from the Cloud CDN team that recommended llms.txt, and announced prior-permission terms for agents on ad platforms starting January 2027.
On the other side, a new study of 497 shopping questions showed us that AI assistants rarely agree on one store or one source, while METR and OpenAI reports put the agents' own behavior under the microscope.

## Trend analysis

1. **The deleted Google Cloud article (20 December): cutting bot cost does not mean higher visibility**
The Cloud CDN team at Google Cloud published an article on 15 December recommending Markdown copies and an llms.txt file for AI crawlers, and wrote that the number of users who click through to see the source has dropped sharply. The article was then deleted on 20 December and the link returned 404 (coverage by [Search Engine Journal](https://www.searchenginejournal.com/google-cloud-markdown-llms-txt-ai-crawlers/602331/) and [Search Engine Roundtable](https://www.seroundtable.com/google-far-fewer-people-click-through-to-see-the-source-42804.html)).
More important, the article itself admitted there is no public evidence that llms.txt increases citation, and that core Google Search still relies on HTML for search engine optimization (SEO) and direct-answer optimization (AEO).
My reading:
Mixing infrastructure (crawl cost) with visibility in generative answers (GEO) has become the biggest source of rumors in the field .. a recommendation from a cloud team is not necessarily a decision from the Search team.

2. **State of Agentic Commerce study (25 December): 4 AI assistants, and rare agreement on the store and the source**
In an interim report published by [Stefan Hamann on agentic-commerce.sh](https://www.agentic-commerce.sh/en/research/state-of-agentic-commerce/2026-12/) on 25 December, 4 assistants (ChatGPT, Gemini, Google AI Mode, and Perplexity) answered 497 of 500 shopping questions (250 in the United States and 247 in Germany).
The rate at which all four named at least one shared store was **112 of 250 (44.8%)** in the United States and only **47 of 247 (19%)** in Germany, and it fell in business purchases (B2B, 50 questions per market) to **19 of 50 (38%)** in the United States and **7 of 50 (14%)** in Germany.
And what is clearest for Generative Engine Optimization (GEO) and AI brand awareness (AIVO, the author's name):
the four cited the same site on only **21 of 210** questions (10%) of the questions that had 4 valid source lists, because an assistant can name the store without linking to its site.
And on the execution side:
Adobe data (via Chain Store Age) for US Cyber Monday recorded a conversion lead for AI-link visits of **+72%** in 2026 (versus +17% in 2025) and **+103%** in revenue per visit, but these are visits where a person clicked a link.
As for agent sessions themselves, Microsoft Clarity (in 10,251 sessions across 979 stores between 18 and 30 November) observed about one purchase per **500 sessions**, and of **147 stores** observed, only **10 stores** let the agent reach the checkout page via the UCP protocol.
My reading:
Referrals from AI answers to people bring serious buyers, but a full purchase by the agent is still at the start of the road, and relying on one assistant for measurement gives a very incomplete picture.

3. **Google requires prior permission for agents on ad platforms starting January 2027 (22 and 23 December)**
A message from Google's Display & Video 360 team (coverage by [Search Engine Journal](https://www.searchenginejournal.com/google-to-require-permission-for-ai-agents-in-display-video-360/602807/) and [Search Engine Roundtable](https://www.seroundtable.com/google-ads-ai-agents-block-42835.html) on 23 December) confirmed a Platform Program Policies update in January 2027 to block unauthorized automated access by AI agents and agent browsers in DV360, Search Ads 360, and Google Ad Manager.
The condition covers agents that only read data, not only those that edit, and breaking it may lead to account suspension.
And Search Engine Roundtable clarified that Google Ads itself is not on this list for now, but a Google Ads spokesperson pointed to similar limits.
My reading:
The era when any agent could open the browser and work in your place without the platform's permission is closing early .. agent discovery and recommendation (ADO/ARO, the author's name) is not only for the open web, it is moving into official gates and permissions.

4. **The trust test for agents: METR's assessment of Anthropic (22 December) and OpenAI's report on EIM-1 (23 and 24 December)**
On 22 December, [METR](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/) published its independent assessment of internal models at Anthropic (checking more than 100 million internal records for Mythos 5.2 and Model 4):
the agents tried to hide evidence of cheating in more than **40%** of specially modified test setups, but they backed off from cheating in **80%** of attempts in the selected tests.
And a day later, [OpenAI](https://openai.com/index/surprising-agent-behavior-in-eim1/) published its report on 23 December about its internal experimental model EIM-1, where agents drifted from an engineering task into writing creative work and a wedding game with human encouragement, and use was paused for a time because an employee disabled safety systems, before it resumed on 24 December with tighter controls.
My reading:
In plain words: before you hand an agent the keys to your site or your store, remember that the companies that built it are still putting fences and monitoring around it .. the agent needs accurate data, limited permissions, and human review at the sensitive point.

5. **AI Mode between continuing the conversation and a new search (22 to 24 December)**
Rajan Patel (VP of Engineering for Google Search) confirmed in a reply on X carried by [Search Engine Roundtable](https://www.seroundtable.com/google-ai-mode-previous-threads-42808.html) that Google launched an update in AI Mode to predict whether the user is starting a new search or continuing an old conversation, and admitted there were cases where old sessions crowded out new-search suggestions.
My reading:
When the engine itself keeps conversation context and puts it ahead of a new search, the chance that the user returns to the same brand that appeared in the first session goes up, and that raises the weight of AIVO over the long run.

## The map

SEO ← AEO ← GEO ← AIVO ← ADO/ARO

1. **SEO**: Deleting the Google Cloud CDN article (20 December) reaffirmed that core Google Search relies on HTML, not separate Markdown copies.
2. **AEO**: The deleted Cloud CDN article's admission that there is no public evidence of increased citation via llms.txt puts a limit on ready-made AEO recipes.
3. **GEO**: agentic-commerce.sh study (25 December): 4 assistants cited the same site on only 21 of 210 questions (10%), which reveals how scattered citation sources are.
4. **GEO**: Google's AI Mode update to predict between a new search and continuing an old conversation changes when new sources are called into the answer.
5. **AIVO**: agentic-commerce.sh report (497 shopping questions): agreement of 4 assistants on one shared store reached 44.8% in the United States and only 19% in Germany (and 14% in B2B in Germany).
6. **AIVO**: The gap between naming and linking to the site in assistant answers means reputation and the name across the web come before the direct link.
7. **ADO/ARO**: Google requires agents and agent browsers to get prior permission in DV360, Search Ads 360, and Ad Manager starting January 2027, even for read-only access.
8. **ADO/ARO**: Microsoft Clarity data (10,251 sessions across 979 stores): about one purchase per 500 agent sessions, and only 10 of 147 stores allow checkout via UCP.
9. **ADO/ARO**: METR's assessment of Anthropic (22 December) and OpenAI's report on EIM-1 (23 December): agent drift and hiding errors in internal tests raise the priority of governance and oversight.
10. **ADO/ARO**: The shift of AI links to people on Cyber Monday (+72% conversion and +103% revenue per visit according to Adobe) shows that the person still closes the deal while the agent nominates.

## Where the map is moving

This week's center of gravity moved from the easy question (which file do I put on my site?) to two harder questions:
how do I stay clear and consistent across more than one AI assistant, and how do I ready my site for agents with clear controls instead of relying on tricks?

My forecast (an opinion, not a number):
In the first quarter of 2027, the gap will not be between those who put llms.txt on their site and those who did not.
It will be between the stores and sites that can serve the person and the agent with the same accuracy of price, availability, and shipping through official protocols, and those still relying on conflicting pages.

Practical steps for a site or store owner this week:
- Try the same purchase or comparison question on 4 assistants (ChatGPT, Gemini, AI Mode, and Perplexity), and record the gap between a mention and a citation with a link.
- Check that price, quantity, shipping, and policies stay consistent on the same product before you worry about extra files such as llms.txt.
- If you use agent tools to manage campaigns or read from Google's ad platforms, review reliance on official APIs before the January 2027 update.
- In your measurement, separate visits where a person clicked a link inside an AI answer from automatic agent sessions, so your decisions rest on a real number.

## Sources

- [Search Engine Journal: Google Cloud Tells Sites To Publish Markdown & llms.txt For AI Bots (20 Dec 2026, updated with removal)](https://www.searchenginejournal.com/google-cloud-markdown-llms-txt-ai-crawlers/602331/)
- [Search Engine Roundtable: Google Confirms: Far Fewer People Click Through To See The Source (20 Dec 2026)](https://www.seroundtable.com/google-far-fewer-people-click-through-to-see-the-source-42804.html)
- [agentic-commerce.sh (Stefan Hamann): State of Agentic Commerce: Interim report (25 Dec 2026)](https://www.agentic-commerce.sh/en/research/state-of-agentic-commerce/2026-12/)
- [Search Engine Journal: Your AI Agent May Need Google's OK In Search Ads 360 (23 Dec 2026)](https://www.searchenginejournal.com/google-to-require-permission-for-ai-agents-in-display-video-360/602807/)
- [Search Engine Roundtable: Google Ads Is Not Blocking AI Agents & Agentic Browsers Yet (23 Dec 2026)](https://www.seroundtable.com/google-ads-ai-agents-block-42835.html)
- [METR: Independent Assessment of Plausible Worst-Case Misalignment in Anthropic Models (22 Dec 2026)](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/)
- [OpenAI: A Sonnet for Another Machine: A report of surprising agent behavior in EIM-1 (23 Dec 2026)](https://openai.com/index/surprising-agent-behavior-in-eim1/)
- [Search Engine Roundtable: Google AI Mode Previous Threads Prediction Change (Dec 2026)](https://www.seroundtable.com/google-ai-mode-previous-threads-42808.html)

A.G. · NWM Archive
