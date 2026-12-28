# Is being visible enough? .. AI mentions you, and the agent is the one who chooses

> Issue 50: A mention is not a recommendation (22.8% mention versus 14.2% recommendation across 113,556 answers), generic edits barely move citations in a lab test, while Google, AWS, and Anthropic bring the agent closer to payment, and agent sessions still rarely end in a purchase.

Issue 2026-W50 · 12 December 2026 · 5 min read

<!-- NL:IMG -->
![Illustration: two bars, mention 22.8% and recommendation 14.2%](cover.jpg)

_Illustration_
<!-- /NL:IMG -->

## Editorial

A week with a clear gap between "you were mentioned" and "you were chosen" ..

AI can mention your name,
and still not recommend you.

And in the same week,
Google, AWS, and Anthropic brought the agent closer to the moment of payment.

Our map moves like this:
SEO (Search Engine Optimization)
← AEO (Answer Engine Optimization)
← GEO (Generative Engine Optimization)
← AIVO (AI Visibility Optimization)
← ADO/ARO.

In plain words: a name alone does not sell ..
and the agent has started closing the sale.

## Trend analysis

**1. SEO: ordinary clicks are falling, and AI clicks are still small.**
[Kevin Indig in Search Engine Land (9 December)](https://searchengineland.com/ai-clicks-google-everything-503915)
analyzed 9 sites on Search Console, from 18 May to 29 November.
Ordinary clicks (estimated) fell 16.7%,
AI clicks rose 6.8%,
and the total fell 14.6%.
And AI's share of web clicks rose from 8.9% to 11.1%.

How much weight the numbers carry: a sample of 9 sites is not an industry average,
and the author himself says that subtracting AI clicks from web clicks fails on many rows when you split by country or device.
(Original source: the same article.)

My reading: AI did not make up what ordinary search lost ..
but it is also no longer something you can ignore.

**2. AEO: Schema feeds Google's entities, and is not read at the moment of the question.**
A slide from Search Central Live in Zurich (4 December)
says that AI Mode does not read raw JSON-LD at the time of the question,
and the markup is cleaned first and enters indexed "entities".
And Google's guide says structured data is "not required" for generative AI search.
The slide appeared from [an image Aleyda Solis posted on X](https://www.searchenginejournal.com/google-shows-how-structured-data-reaches-ai-mode-answers/600308/)
and the speaker's name was not given, so this is a presentation, not an official document.

My reading: Schema is a database you keep accurate ..
not a citation button.

**3. GEO: generic edits do not move citations, and diagnosis does.**
A study from Virginia Tech and Zhejiang University
([the paper on arXiv](https://arxiv.org/abs/2603.09296), and [an SEJ report dated 7 December](https://www.searchenginejournal.com/adding-stats-quotes-barely-moved-ai-citations-study-finds/600401/)):
pages with no edit were cited on about 57% of the test questions,
and with statistics, quotes, or sources added: from 59% to 61%.
And their AgentGEO system brought that to about 80%.
And in a ChatGPT test on 160 questions:
48% for the edited pages versus 39% for the originals.
And about two thirds of 949 page pairs:
the uncited page did not answer the question being asked.

How much weight the numbers carry: a lab test with a simulated search engine (GPT-4.1-mini),
and the system belongs to the researchers themselves.

My reading: before you add a number or a quote ..
ask: why did this page not answer the question?

**4. AIVO: being mentioned does not mean being recommended.**
[GrackerAI (8 December)](https://gracker.ai/reports/ai-brand-mentions-vs-recommendations-study-grackerai.pdf):
113,556 answers about B2B software, from 11 May to 26 November.
The brand was mentioned in 22.8% of answers,
and recommended in only 14.2%.
And when the same question includes the brand name: 99.0% mention, and 83.9% recommendation.
And without the name in the question: 15.4% mention, and 7.5% recommendation.
And [Omniscient (3 December)](https://beomniscient.com/blog/aeo-conditional-recommendations/)
on 44,003 brand mentions:
18.8% direct recommendation, 23.3% conditional recommendation, 53.6% neutral, and 4.4% advice to stay away.

How much weight the numbers carry: two studies from tool companies,
and role labeling in the Gracker study is done by an automatic classifier, with no human review of the labels.

My reading: a mention is only the start of the road ..
and a recommendation depends on the customer's details.

**5. ADO/ARO (Agent Discovery Optimization / Agent Recommendation Optimization): payment is moving inside the agent.**
[Google (10 December)](https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/):
direct checkout via UCP in YouTube ads in the United States,
and Shopify is expanding it to all eligible merchants in the United States, Canada, and Australia.
And [AWS (9 December)](https://aws.amazon.com/blogs/machine-learning/agentcore-payments-now-supports-agentic-commerce-with-stripe-paypal-and-amazon-pay/):
AgentCore payments supports payment inside the conversation with Stripe, PayPal, and Amazon Pay,
and the buyer approves every charge.
And [Anthropic (10 December)](https://claude.com/changelog/claude-duet-out-of-research-preview)
opened Claude Duet with no waitlist (except the European Economic Area, Britain, and Switzerland, and in more than 150 countries [according to 9to5Mac](https://www.9to5mac.com/2026/12/10/claude-duet-drops-waitlist-expands-to-more-than-150-countries/)),
and it checks with you before important steps such as a purchase, though not always.

On the other side,
[Clarity (3 December)](https://clarity.microsoft.com/blog/ai-agents-black-friday-cyber-monday/):
about one in every 500 agent sessions has an observed purchase,
and that may include a handoff to a person.
And from another direction,
[Amazon's robots.txt](https://www.amazon.com/robots.txt)
at the time of the check (12 December) has Disallow: / for ChatGPT-User, Claude-User, Perplexity-User, and GoogleAgent-Shopping.
The date those lines were added is unknown to us.

My reading: the agent looks more than it buys ..
but the payment path has opened,
and sites have started choosing whether to open the door or close it.

## The map

SEO ← AEO ← GEO ← AIVO ← ADO/ARO

1. **SEO**: [Indig](https://searchengineland.com/ai-clicks-google-everything-503915): on 9 sites, ordinary clicks fell 16.7% (estimated) and AI clicks rose 6.8%, so the ordinary channel is wearing down.
2. **AEO**: Google's Zurich slide (4 December): AI Mode does not read raw JSON-LD at the time of the question, so Schema only feeds the indexed entities.
3. **GEO**: AgentGEO: generic edits (statistics and quotes) raised citations from 57% to only 59-61% in a lab test, and diagnosis brought that to about 80%.
4. **AIVO**: [GrackerAI](https://gracker.ai/reports/ai-brand-mentions-vs-recommendations-study-grackerai.pdf): the brand was mentioned in 22.8% and recommended in 14.2% of 113,556 answers, so appearing in the model is not a recommendation.
5. **AIVO**: [Omniscient](https://beomniscient.com/blog/aeo-conditional-recommendations/): 23.3% of brand mentions are a conditional recommendation, so the buyer's details change the verdict.
6. **ADO/ARO**: [Google UCP on YouTube](https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/) and [AWS AgentCore payments](https://aws.amazon.com/blogs/machine-learning/agentcore-payments-now-supports-agentic-commerce-with-stripe-paypal-and-amazon-pay/): payment is moving inside the ad and inside the conversation.
7. **ADO/ARO**: [Claude Duet](https://claude.com/changelog/claude-duet-out-of-research-preview) left preview (more than 150 countries [according to 9to5Mac](https://www.9to5mac.com/2026/12/10/claude-duet-drops-waitlist-expands-to-more-than-150-countries/)): a proactive agent that checks with you before a purchase.
8. **ADO/ARO**: [Clarity](https://clarity.microsoft.com/blog/ai-agents-black-friday-cyber-monday/): one in every 500 agent sessions has an observed purchase, so the agent looks more than it buys.
9. **ADO/ARO**: [Amazon's robots.txt](https://www.amazon.com/robots.txt) (checked 12 December) blocks with Disallow: / the agents of ChatGPT, Claude, Perplexity, and GoogleAgent-Shopping: some sites are closing the door.

## Where the map is moving

This week's center of gravity moved from "were you cited?" to "were you recommended?".
And after that, "was it carried out?".

My reading (and this is not a published figure):
The next measurement will separate mention, recommendation, and execution,
and any dashboard that only measures visibility will be incomplete.

What I would do this week if I were in your place:

- Measure "mention or recommendation", not "mention" alone.
- Diagnose why a page is not cited before you edit it.
- Keep product data, prices, and returns accurate and consistent.
- Decide your stance on agents: open or close, and test both.

## Sources

- [Search Engine Land: Kevin Indig, Everything we ever wanted to know about AI clicks on Google (9 December 2026)](https://searchengineland.com/ai-clicks-google-everything-503915)
- [Search Engine Journal: Google Explains Where Structured Data Fits In AI Mode (4 December 2026)](https://www.searchenginejournal.com/google-shows-how-structured-data-reaches-ai-mode-answers/600308/)
- [arXiv: Diagnosing and Repairing Citation Failures in Generative Engine Optimization](https://arxiv.org/abs/2603.09296)
- [Search Engine Journal: Three GEO Edits Did Little For AI Citations (7 December 2026)](https://www.searchenginejournal.com/adding-stats-quotes-barely-moved-ai-citations-study-finds/600401/)
- [GrackerAI Research: Being named is not the same as being recommended (8 December 2026)](https://gracker.ai/reports/ai-brand-mentions-vs-recommendations-study-grackerai.pdf)
- [Omniscient Digital: Recommended, If... (3 December 2026)](https://beomniscient.com/blog/aeo-conditional-recommendations/)
- [Google: Bringing UCP direct checkout to YouTube Ads and beyond (10 December 2026)](https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/)
- [AWS: AgentCore payments now supports agentic commerce (9 December 2026)](https://aws.amazon.com/blogs/machine-learning/agentcore-payments-now-supports-agentic-commerce-with-stripe-paypal-and-amazon-pay/)
- [Claude: Claude Duet is out of research preview (10 December 2026)](https://claude.com/changelog/claude-duet-out-of-research-preview)
- [Microsoft Clarity: What AI Agents Did on Black Friday and Cyber Monday 2026 (3 December 2026)](https://clarity.microsoft.com/blog/ai-agents-black-friday-cyber-monday/)
- [amazon.com/robots.txt (checked 12 December 2026)](https://www.amazon.com/robots.txt)
- [9to5Mac: Claude Duet drops waitlist, expands to more than 150 countries (10 December 2026)](https://www.9to5mac.com/2026/12/10/claude-duet-drops-waitlist-expands-to-more-than-150-countries/)

A.G. · NWM Archive
