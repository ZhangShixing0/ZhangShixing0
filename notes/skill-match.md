# Can Skill Center find the same research tool when I rephrase the task?

ZhangShixing0 · November 24, 2026

Say I'm building a project management tool. First I want to see what else is out there and what it costs. Can Skill Center find the research skill I've already installed if I ask the way I'd ask a classmate?

I used the three skills in the bundled demo: market and competitor research, website UX review, and project README writing. Between runs, I changed only the prompt. Here are my original Chinese inputs, with English translations, and what the dashboard showed.

| What I typed | Suggested skill | Reason shown (translated) |
| --- | --- | --- |
| 调研项目管理工具市场与竞品<br>“Research the market for project management tools and its competitors.” | `market-research` only | The task involves market or competitor comparisons. This skill maps existing players, alternatives, and opportunities to investigate. |
| 比较几款项目管理工具的功能和定价，看看新产品有哪些机会<br>“Compare the features and pricing of a few project management tools and look for opportunities for a new product.” | `market-research` only | The name or purpose contains “product” and “opportunity.” Check whether it fits the task. |
| 我们想做个管项目的软件，先看看别人都怎么做、怎么收费<br>“We want to build something for managing projects. Let's see how other people do it and what they charge.” | None | No suitable skill found. |
| 给这段钢琴录音调音<br>“Tune this piano recording.” | None | No suitable skill found. |

The second and third prompts both ask about competing products and prices. The second contains the exact words “product” (产品) and “opportunity” (机会) that the dashboard cites. The third sounds closer to how I'd ask a classmate. It brought up none of the three installed skills. The piano request also returned an empty list, and this time the demo really had no tool for the job. **An empty list can mean the tool is missing or that my wording missed the match.**

I'd like to make it easy to see the installed skills right where an empty result appears. For now I can switch back to the skill library to check. All three research prompts came from one person describing one task. To see how often this happens, I'd want to try other tasks, people, and skill libraries.

## Try your own wording

1. Open [the Skill Center revision I tested](https://github.com/ZhangShixing0/skill-center/tree/29193728dbffb8928b8087a9bcc5df81610818e6) and run `python scripts/demo.py --open` from the repository root.
2. In “Find a skill by task” (按任务找能力), paste the Chinese inputs above one at a time. Check the suggested skill and the reason the dashboard gives.
3. Keep the task the same, phrase it the way you'd ask a coworker, and try again. [Three demo skills](https://github.com/ZhangShixing0/skill-center/tree/29193728dbffb8928b8087a9bcc5df81610818e6/examples/skills) · [Matching logic](https://github.com/ZhangShixing0/skill-center/blob/29193728dbffb8928b8087a9bcc5df81610818e6/assets/dashboard/assets/task-match.js)

One question I'd still like to test: if I check the recommendation before handing the task to Codex, will I spend less time redoing the work? I stopped at the recommendation in this experiment.

[Back to my profile](../README.md)
