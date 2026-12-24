# Why the operations team needed an AI agent

The operations team reviewed product reservation campaigns. They had to look up metric definitions and often submitted tickets to the data team for ad hoc campaign analysis.

[![Operations staff ask the enterprise chatbot about campaign definitions and results.](architecture/01-end-to-end.png)](architecture/01-end-to-end.svg)

I built an AI agent and connected it to the enterprise chatbot. The team could ask both questions in one place. I designed the LangGraph workflow, implemented filter checks and compared the results with a reference query.

## One campaign, two questions

[![A definition and a campaign result require different evidence.](architecture/03-sample-chats.png)](architecture/03-sample-chats.svg)

**What counts as a conversion?** The knowledge path retrieves the business rule. A user must order the same product on the same site after reserving it and within the campaign’s launch window.

**What was the rate?** The analytics path checks the Mi 17 Launch Campaign, Mi Phone 17 and Germany. In the full example, 1,815 distinct people converted out of 8,642 who reserved. The rate was **21.00%**.

M Company is an alias. The names and figures illustrate the workflow. [Compare the example with the local dataset](../README.md#check-the-numbers).
