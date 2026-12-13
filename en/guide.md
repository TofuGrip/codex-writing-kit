# From a rough note to a reusable writing rule

[English kit](README.md) · [Five prompts](prompts.md) · [All topics](topics/README.md)

**The exercise** — find a writing tutorial with 4,088 bookmarks that a simple title search misses. Use the result to write a short post, check one claim and keep an editing rule for next time.

Work from the folder containing START.md. The index records 488 English and 1,096 Chinese articles from 571 accounts on 13 December 2026. Preserve the original links when comparing lists.

## 1. Find the article a title search missed

On your phone? Open [the three English writing titles](https://github.com/TofuGrip/codex-writing-kit/blob/main/en/topics/24.md). Look for the one you would miss by searching for the exact sequence of letters in “writing.”

On a computer, unzip the kit. Open the extracted folder and double-click **search.html**. The search works offline. You only need a connection to open an original post.

Leave Language on English and Account filter on All accounts. Keep both minimums at zero. Type **writing** into Words in title.

You should get two results.

Now clear the title field. This is the step I’d underline if we were sitting at the same desk. Open Topic and choose **Long-form writing and editing**. You should get three.

![Three English writing articles. The middle title uses write and has 4,088 bookmarks.](images/01-search.jpg)

The extra result is [How to write viral Articles on X using Grok Bot](https://x.com/miguelrodrov/status/2129228914845266096) by @miguelrodrov. The title says **write**. I searched for **writing**.

Leave the topic selected and type **write**. Only that article should remain.

Still seeing two? Check the title field for the old word. Seeing just one before you type anything? Check whether you’ve selected Smaller accounts. Those filters work together.

Here’s the note I’d save for later.

> A title search answers “Who used this word?” A topic search answers “Which posts did I file under this subject?” When I look for examples, I want both lists.

## 2. Give Codex a job you can check

Open the folder that contains **START.md** in Codex. If you downloaded the ZIP, the folder is called **codex-writing-kit-en**. If you cloned the repository, open **en**. You should see START.md, rules.md and the x-article-lab-en folder side by side.

A skill is a set of instructions Codex can reuse. In this project it travels with the reference table and a couple of small scripts. You can try it by asking Codex to read the files. No installation step is needed for this exercise.

Start a conversation in that folder. Paste this first.

```text
Read START.md and x-article-lab-en/SKILL.md. Use only the local files. Leave them unchanged.
My readers have saved plenty of AI tutorials and want to write their first one.
My note is that I searched for writing and missed an article with 4,088 bookmarks.

Use x-article-lab-en/references/articles.csv. Keep English rows and all accounts. No thresholds.
Compare two separate groups. A has writing anywhere in its title, ignoring case. B has the topic Long-form writing and editing.
Join by original URL. Count each group and the overlap. List articles found by only one method in descending bookmark order. Give the original title, author and URL for each.
Suggest two possible story angles, one reference per angle and what evidence I still need. Stop before drafting.
```

Check the reply against the browser. Two title matches. Three topic matches. Two shared URLs. One extra post. Ask for the actual rows if Codex gives you a different answer.

I want to know if it searched all 488 English titles, whether it left a filter on, and whether it counted an article twice. A very polished explanation can hide a missing row.

## 3. Pick an angle you can prove

Here are two stories I could write from that table.

**Why this tutorial earned 4,088 bookmarks.** I can verify the number. I don’t know what made those readers save it. I’d need more evidence before promising an explanation.

**Why my search missed a tutorial with 4,088 bookmarks.** I can show you the search, the missing row and the word that brings it back. You can check the whole thing in a browser.

I’d write the second one.

There’s another decision buried in those same three rows. Which post would you study first?

![The bookmark leader changes when you sort by bookmarks per thousand views.](images/02-bookmarks.png)

[Addy Osmani’s article](https://x.com/addyosmani/status/2130198795678015606) has the most bookmarks. [Nat Eliason’s](https://x.com/nateliason/status/2115803497773904292) has the most bookmarks per thousand views. For an example from a smaller account, I’d start with @miguelrodrov.

You can reproduce that last choice. Clear the title field, keep the writing topic and switch Account filter to Smaller accounts. In this sample, that means 1–20,000 followers, at least 100,000 views, at least ten views per follower and 500 or more bookmarks. Across all topics, 105 English articles from 84 accounts qualify.

That’s a reading list. It tells you where to look next. It can’t tell you the odds that your next article will take off.

## 4. Write a draft short enough to check line by line

Keep the same conversation. Here’s the second prompt.

```text
I choose the missed search result. Give me three title and first-sentence pairs.
Then write a draft under 150 words. Start with the exact search. Compare the counts, link the missed article and end with one search readers can try.
Use only the figures we just checked. Don't invent my experience, the time spent or the author's methods.
```

One possible opening is “I searched for writing tutorials and found two. I cleared the search box and found a third.”

It sounds good. It also skips the most important click. If you only clear the search box, you get all 488 English articles.

Here’s the version I’d keep.

> I typed “writing” into the title search and got two results. Then I cleared the box and chose “Long-form writing and editing” under Topic. A third article appeared.
>
> It had 4,088 bookmarks. The title used “write.” I’d searched for “writing.”
>
> Try it on your own bookmarks. Pick a topic you know well, find one missing post and look at the verb in its title. What would you search for next time?

The extra sentence looks ordinary. It’s the difference between a reader finding the third article and wondering why hundreds of results just appeared.

## 5. Turn one picky edit into a rule

When I say “make this sound more natural,” I’m leaving Codex to guess what bothered me. I’d rather point to the reader’s screen.

```text
My reader already has the search box open. Tell them exactly what to delete and what to type instead.
Change only the ending. Show the original, the revision and why you changed it.
Recheck each number, the link and the headline promise. Flag any unsupported statement separately.
Propose one reusable editing rule. Wait for me to approve it. Leave my files alone.
```

Suppose the draft ends with “Experiment with alternative keywords.”

I’d replace that with “Delete writing, keep the writing topic selected, and type write. You should see one result.”

Open **rules.md**. Under Accepted rules, add the following if it helped.

> When I tell someone to change a search, give the old term, the new term and the result they should see. If the change happens in another control, name it.

![A specific edit with a search term, a filter and the expected result.](images/03-edit.png)

Give the rule a limit. If the reader has a screenshot of a search box and no idea where the file came from, “delete writing” is a terrible first instruction. Tell them to open search.html first.

A rule earns its place when you can name a situation where you’d ignore it.

## 6. Check a number that looks perfectly plausible

Open **fact-check/claims.csv**. I put one deliberate error into eight practice rows. Try finding it before reading on.

Take the URL in row ID 5, find the same URL in **x-article-lab-en/references/articles.csv**, and compare both numbers. If you prefer, ask Codex to match the two files by URL and show you only the differences.

The draft says **44,895 views**. The snapshot says **66,295**. Both agree on 989 bookmarks. The smaller view count belongs to the very next example.

That’s why I keep the URL beside the claim when I write. A number can be real and still belong to the wrong person.

For a different kind of mistake, try the [review exercise](https://github.com/TofuGrip/codex-writing-kit/blob/main/en/examples/review.md). One passage shows a simulated video export. Another quotes a headline only to reject it. See if Codex can spot the unsupported personal story without deleting the useful counterexample.

Before you share a tutorial, close your working copy. Open the exact download your reader will get. Follow the first instruction. If it asks you to import a file you haven’t created yet, fix that sentence before you spend another hour on the headline.

## 7. Give the system a different note

Start a fresh conversation in the same project. This is where you find out whether the rule survives outside the chat that produced it.

```text
Read START.md and rules.md. Apply the rules I have accepted.
My reader saves tutorials but can never find the exact prompt again.
My materials are data/bookmarks.csv and the two linked titles. I have no verified article text.
Give me two angles I can support, with the evidence still missing for each. Wait for my choice before drafting.
```

The two example rows in **data/bookmarks.csv** have three blank columns. Fill those in before you write a long outline.

**What I want to write about.** Why a title search missed a useful post.

**What I can demonstrate.** Remove one word, change one filter and watch the third row appear.

**What I still need.** A screenshot of my own results before and after the change.

That last column is where I put the work I still owe the reader. For a personal story it might be the original note. For a tutorial it might be the exact error message. If the whole column is empty because I’m guessing, I go back and try the steps.

## 8. Expand the part readers actually need

Go back to the first conversation with your short draft. Paste the fifth prompt.

```text
Keep our short draft as the opening. Teach readers how to turn their own bookmarks into a topic library.
Use only the two rows in data/bookmarks.csv. Demonstrate how to fill in the last three columns.
Outline each section with an input, an action and a result the reader can check.
Write the first section in full with a blank template row. Make no claims about the authors' experiences. Pause for my feedback.
After we finish, review the article using START.md.
```

If you decide to publish, save the headline, link and publication time in **data/review-log.csv**. Come back after the same number of hours for each article. Keep the reader’s question in their own words.

Imagine two posts. One gets 360 bookmarks on 60,000 views. The other gets 144 on 12,000. The first got more saves. The second got 12 per thousand views, twice the first. These are practice numbers from the kit.

The most useful thing to save might be a comment like “I cleared the box and got 488 results. What did I miss?”

That’s a better editing note than “make the tutorial clearer.” You know which sentence to change.

## One last test

Open search.html in [the English kit](https://github.com/TofuGrip/codex-writing-kit/tree/main/en). Hit Reset filters. Try the same exercise with **design**. Search all English titles, then clear the title field and choose **Websites and UI design**. Write down both counts. Both searches return 12 results. Do they show the same 12 articles? Compare the URLs. Which title at the top of the topic did your keyword miss?

Keep that answer out of your first prompt. Give Codex the files and see if it can find the same row.

<details><summary>Reveal the design exercise answer</summary>

There are 12 matches in each list, with 8 shared URLs. Four titles appear only in the topic. The first by bookmarks is [@monokern's website tutorial](https://x.com/monokern/status/2071246711222055363). Identical counts hid four differences on each side. [Compare the topic rows](topics/28.md).

</details>

[Next steps and spreadsheet formulas](appendix.md)
