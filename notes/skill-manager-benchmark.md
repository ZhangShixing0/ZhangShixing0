# I built a Codex skill manager. Is zero stars unusual after a month?

ZhangShixing0 · November 30, 2026

I published Skill Center on October 28 to help me find skills I already had. A month later it had zero stars. Before spending another weekend on its README, I wanted to know two things. How were other projects from October doing? And what were people actually asking the authors of popular skill managers to fix?

## The same-month comparison

I searched public GitHub repositories created in October 2026 and kept results whose descriptions mentioned Codex, ignoring capitalization. I tried two search rules. Each query returned fewer than 100 repositories, so I could check every result. I excluded my own project from the comparison counts below.

| Search rule | GitHub results before filtering | Other projects mentioning Codex | Zero stars | Median stars | Highest |
| --- | ---: | ---: | ---: | ---: | ---: |
| Search for “skills manager” in the description | 70 | 14 | 10 | 0 | 7 |
| Search for the `skill-management` topic | 39 | 9 | 4 | 1 | 4 |

The first group had ten projects with zero stars, three with one, and one with seven. The topic search also found my project, which is retained in the download. Across the two searches there were 23 distinct peers. Zero was an ordinary outcome in this sample. The searches miss tools with different descriptions or topics, October projects had different numbers of days to accumulate stars, and the totals reflect November 30. [Browse the data](skill-manager-peers.csv) · [Get the raw CSV](https://raw.githubusercontent.com/ZhangShixing0/ZhangShixing0/main/notes/skill-manager-peers.csv) · [Description query](https://api.github.com/search/repositories?q=%22skills%20manager%22%20in%3Adescription%20created%3A2026-10-01..2026-10-31&per_page=100) · [Topic query](https://api.github.com/search/repositories?q=topic%3Askill-management%20created%3A2026-10-01..2026-10-31&per_page=100)

## What users asked the popular projects for

Skillshare had 3,478 stars when I checked. Within its first month, users had already asked for Kimi support and for a way to install a skill for one project instead of a whole account. Another manager, asm, had 976 stars. In its first month, one request asked to link multiple skills in a single operation. I can see the work these people were doing when they reached for the tools. GitHub does not tell me which requests, releases or posts led to a star. [Skillshare Kimi request](https://github.com/runkids/skillshare/issues/4) · [Project-level install](https://github.com/runkids/skillshare/issues/6) · [asm batch linking request](https://github.com/luongnv89/asm/issues/141)

My workbench makes a different promise. It helps me find a skill when I don't remember its name. A reader of the Codex CLI reported that installed skills were hard to browse without knowing a prefix. That older ticket was closed as a duplicate, and a maintainer said the fix would ship. A separate desktop report described a more specific case: the parent plugin appeared in the picker, but the person wanted to select one of its child skills. That gave me something concrete to test on my side. [CLI report](https://github.com/openai/codex/issues/16313) · [Maintainer's reply](https://github.com/openai/codex/issues/16091#issuecomment-4149030134) · [Desktop plugin report](https://github.com/openai/codex/issues/53565)

## Can I find a plugin skill without knowing its name?

I created ten sample personal skills and two sample skills inside one plugin cache folder. One child was named `cue-check`. Its description mentioned *caption timing*. I ran the inventory and text search behind my workbench on this temporary folder.

| What I tried | Result |
| --- | --- |
| Browse all skills with an empty search box | 12 inventory entries |
| Inspect entries from the plugin cache | Both `cue-check` and `draft-layout` appeared |
| Search for `caption timing` without typing the skill name | One hit, `cue-check` |
| Search for an absent name, `unlisted-voice-mixer` | Zero hits |

This was an inventory test on synthetic files. The description contained those exact words. It shows what the workbench can list on disk. It leaves open whether the parent plugin is enabled, whether Codex exposes its children in its own picker, and how well the search handles a paraphrase. My earlier three-prompt experiment covers that last question for one research task. [Pinned scanner version](https://github.com/ZhangShixing0/skill-center/tree/29193728dbffb8928b8087a9bcc5df81610818e6) · [Three ways to ask for the same research](skill-match.md)

To repeat the inventory test, save the script as `check_inventory.py` and run these commands from the same directory. [View the script on GitHub](check_inventory.py) · [Get the raw Python file](https://raw.githubusercontent.com/ZhangShixing0/ZhangShixing0/main/notes/check_inventory.py)

```sh
git clone https://github.com/ZhangShixing0/skill-center.git
git -C skill-center checkout 29193728dbffb8928b8087a9bcc5df81610818e6
python check_inventory.py skill-center
```

What I would keep building around is the question “I know I installed something for this. How do I find it again?” I can now show one case where the workbench helps, and another where its matching misses. Counting repositories helped me interpret zero stars. Running both cases gave me something worth returning to the repository for.
