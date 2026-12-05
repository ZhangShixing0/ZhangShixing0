# The link opened. The sample was wrong.

ZhangShixing0 · December 4, 2026

My GitHub profile links to the English instructions for a tool I maintain. The cover of another project, XHS Radar, links to a five-keyword field test. A reader who clicks that cover should see **100 search hits across 77 distinct posts**. Both the field test and the smaller default example live on the same site. One query parameter selects the dataset.

I used GitHub Project Publisher 0.4.0 to click both links in a signed-out desktop browser and a touch-emulated mobile browser. On a separate test page I added a third link with the label **Open the five-keyword sample**. I deliberately left `?sample=five-keywords` out of that link. The live radar cover still points to the field test. [Control page](https://github.com/ZhangShixing0/publish-github-project/blob/57cc0d802140dac5cb56830863d292042611d6b3/examples/readme-routes/wrong-sample/README.md)

## What happened after the click

All six clicks opened a page that returned HTTP 200. The last two opened the wrong sample.

| Starting link | Desktop · 1440 × 960 | Mobile · 390 × 844, touch emulation |
| --- | --- | --- |
| **GitHub Project Publisher** on my profile | Passed. English README, heading *GitHub Project Publisher*. | Passed. Same URL and heading. |
| **Cover** on the XHS Radar README | Passed. Five-keyword sample, 100 hits and 77 distinct posts. | Passed. Same sample and counts. |
| **Open the five-keyword sample** on the control page | Failed. Default sample, 12 hits and 6 distinct posts. | Failed. Same wrong URL and counts. |

The two radar destinations have the same title and layout. Compare the totals in the [real cover screenshot](readme-routes/radar/desktop-destination.png) and the [control screenshot](readme-routes/wrong-sample/desktop-destination.png). A status check would have accepted both. The browser check recorded the complete URL, including the query string, and the counts visible on arrival. The wrong-sample run exited with code `1`.

I ran these checks from a new project after installing the public GitHub version of the skill. The installer locked commit `57cc0d8`, and the installed package manifest passed verification. For these six observations I used Microsoft Edge with two viewport sizes. [Tested version](https://github.com/ZhangShixing0/publish-github-project/commit/57cc0d802140dac5cb56830863d292042611d6b3)

Each report contains the actual click target, final URL, HTTP status, observed text, and screenshot filenames for both runs. [Profile report](readme-routes/profile/report.json) · [Radar cover report](readme-routes/radar/report.json) · [Wrong-sample report](readme-routes/wrong-sample/report.json)

## Run the same checks

From a clean project, install the skill and follow the browser setup instructions for your operating system. The examples below use the project-level installation and Playwright's Chromium. With Microsoft Edge, append `--channel msedge` to each command. [Installation](https://github.com/ZhangShixing0/publish-github-project/blob/57cc0d802140dac5cb56830863d292042611d6b3/README.en.md#quick-start) · [Browser setup](https://github.com/ZhangShixing0/publish-github-project/blob/57cc0d802140dac5cb56830863d292042611d6b3/skills/publish-github-project/references/readme-browser.md)

```sh
npx skills add ZhangShixing0/publish-github-project --skill publish-github-project -a codex
```

<details>
<summary>Commands for the two live links and the wrong-sample control</summary>

```sh
node .agents/skills/publish-github-project/scripts/check_readme_browser.cjs https://github.com/ZhangShixing0 --link "GitHub Project Publisher" --expect-url https://github.com/ZhangShixing0/publish-github-project/blob/main/README.en.md --expect-text "article.markdown-body h1" "GitHub Project Publisher"

node .agents/skills/publish-github-project/scripts/check_readme_browser.cjs https://github.com/ZhangShixing0/xhs-radar --cover --expect-url "https://zhangshixing0.github.io/xhs-radar/?sample=five-keywords" --expect-text "#posts-total" 77 --expect-text "#hits-total" 100

node .agents/skills/publish-github-project/scripts/check_readme_browser.cjs https://github.com/ZhangShixing0/publish-github-project/blob/main/examples/readme-routes/wrong-sample/README.md --link "Open the five-keyword sample" --expect-url "https://zhangshixing0.github.io/xhs-radar/?sample=five-keywords" --expect-text "#posts-total" 77 --expect-text "#hits-total" 100
```

Each run prints the path to its report and saves screenshots of the source and destination. The control should exit with status `1` and identify the URL mismatch. If a rerun reports a network error, it has not established where the link leads.

</details>

[Back to my profile](https://github.com/ZhangShixing0#recent-field-notes)
