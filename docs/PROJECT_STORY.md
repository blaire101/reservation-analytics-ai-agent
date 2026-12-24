# Why the operations team needed an AI agent

The operations team reviewed product reservation campaigns. To explain a conversion rate, they first had to find the definition in documentation and then ask the data team for the numbers.

[![Operations staff ask the enterprise chatbot about campaign definitions and results.](architecture/01-end-to-end.png)](architecture/01-end-to-end.svg)

I built an AI agent and connected it to the enterprise chatbot. The team could ask both questions in one place. I designed the LangGraph workflow, implemented filter checks and compared the results with a reference query.

## One campaign, two questions

[![A definition and a campaign result require different evidence.](architecture/03-sample-chats.png)](architecture/03-sample-chats.svg)

**What counts as a conversion?** The knowledge path retrieves the business rule. A user must order the same product on the same site after reserving it and within the campaign’s launch window.

**What was the rate?** The analytics path checks the April Fan Festival, Mi Phone 17 and Germany. In the full example, 183 distinct people converted out of 1,248 who reserved. The rate was **14.66%**.

M Company is an alias. The names and figures illustrate the workflow. [Compare the example with the local dataset](../README.md#check-the-numbers).
