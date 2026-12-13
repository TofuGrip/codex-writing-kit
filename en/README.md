# Build your own writing system with Codex

**[Download the English kit (.zip)](https://raw.githubusercontent.com/TofuGrip/codex-writing-kit/main/codex-writing-kit-en.zip)** · [Read the tutorial](guide.md) · [Browse 37 topics](topics/README.md) · [中文原版](https://github.com/TofuGrip/codex-writing-kit)

Start with a rough note. Find a source, write a short article and turn one useful edit into a rule for the next draft.

The kit includes **1,584 original article links from 571 accounts**, with 488 English articles and 1,096 Chinese articles. Menus, topic labels, prompts, code and exercises are in English. Source titles stay in their original language so you can find the exact posts.

## Try it without installing anything

On a phone, open [the writing topic](topics/24.md). Look at the three English titles. Which one would you miss if you searched for **writing**?

On a computer, extract the ZIP and double-click **search.html** in the extracted folder. The search runs offline. Set Language to English and Account filter to All accounts. Search for **writing**. Clear the title field and select **Long-form writing and editing** under Topic. Compare the results. Opening the source articles requires internet access and X may ask you to sign in.

## Write the first paragraph in Codex

Open the extracted **codex-writing-kit-en** folder in Codex. If you cloned the repository, open **en**. You should see START.md and the x-article-lab-en folder side by side. No skill installation is needed for this exercise. Paste the following into a new conversation.

```text
Read START.md and x-article-lab-en/SKILL.md. Work locally and leave the files unchanged.
Use x-article-lab-en/references/articles.csv. English only, all accounts, no thresholds.
Compare titles containing writing, ignoring case, with the topic Long-form writing and editing.
Count each group and the overlap by URL. Give me the missing title, its author, its URL and its bookmark count. Stop before drafting.
```

<details><summary>Open after you try it</summary>

Two titles, three articles in the topic, two shared URLs. The missed title uses “write.” [@miguelrodrov’s article](https://x.com/miguelrodrov/status/2129228914845266096) had 4,088 bookmarks in the snapshot. If only one topic result appears, select All accounts. If two remain, clear the title field.

</details>

Continue with [prompt 2](prompts.md) in the same conversation. Compare your result with the [worked example](examples/first-draft.md).

## Where to go next

| Your task | Open |
|---|---|
| Go from a note to a complete tutorial | [Five prompts](prompts.md) · [Full walkthrough](guide.md) |
| Carry an edit into the next conversation | [Project instructions](START.md) · [Your writing rules](rules.md) |
| Reuse the skill by itself | [Skill folder](x-article-lab-en/SKILL.md) · Keep scripts and references beside it |
| Find authors with smaller followings | [105 articles by 84 authors](data/105-articles-from-smaller-accounts.csv) |
| Check a claim or filter by a custom follower count | [Spreadsheet and Python instructions](appendix.md) |
| Practice catching a misleading edit | [Review exercise](examples/review.md) · [Answer key](examples/answers.md) |
| Build your own library | [Two sample bookmarks](data/bookmarks.csv) · [Blank review log](data/review-log.csv) |

## About the numbers

The [full table](x-article-lab-en/references/articles.csv) is a 13 December 2026 snapshot of publicly indexed X Articles, deduplicated by original post URL. Coverage is incomplete. Counts can change. See [selection rules and limits](x-article-lab-en/references/benchmarks.md). Article text belongs to the original authors. This kit includes links and metadata.

[TofuGrip on X](https://x.com/TofuGrip) · [Original Chinese article](https://x.com/TofuGrip/status/2132089154158870973) · [Report a data issue](https://github.com/TofuGrip/codex-writing-kit/issues)
