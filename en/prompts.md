# Five prompts from note to draft

Open the folder containing START.md in Codex. Use the same conversation for prompts 1–3. Check each answer before continuing. Prompt 4 is for a new project. Return to the first conversation for prompt 5.

## 1 · Find the missing article

```text
Read START.md and x-article-lab-en/SKILL.md. Use only the local files. Leave them unchanged.
My readers have saved plenty of AI tutorials and want to write their first one.
My note is that I searched for writing and missed an article with 4,088 bookmarks.

Use x-article-lab-en/references/articles.csv. Keep English rows and all accounts. No thresholds.
Compare two separate groups. A has writing anywhere in its title, ignoring case. B has the topic Long-form writing and editing.
Join by original URL. Count each group and the overlap. List articles found by only one method in descending bookmark order. Give the original title, author and URL for each.
Suggest two possible story angles, one reference per angle and what evidence I still need. Stop before drafting.
```

## 2 · Turn the result into a draft

```text
I choose the missed search result. Give me three title and first-sentence pairs.
Then write a draft under 150 words. Start with the exact search. Compare the counts, link the missed article and end with one search readers can try.
Use only the figures we just checked. Don't invent my experience, the time spent or the author's methods.
```

## 3 · Edit one sentence and check every claim

```text
My reader already has the search box open. Tell them exactly what to delete and what to type instead.
Change only the ending. Show the original, the revision and why you changed it.
Recheck each number, the link and the headline promise. Flag any unsupported statement separately.
Propose one reusable editing rule. Wait for me to approve it. Leave my files alone.
```

## 4 · Start again with your own material

Replace the reader and materials below. Begin a new task in the same folder. Put any rule you accepted in rules.md first.

```text
Read START.md and rules.md. Apply the rules I have accepted.
My reader saves tutorials but can never find the exact prompt again.
My materials are data/bookmarks.csv and the two linked titles. I have no verified article text.
Give me two angles I can support, with the evidence still missing for each. Wait for my choice before drafting.
```

## 5 · Expand the first draft into a tutorial

```text
Keep our short draft as the opening. Teach readers how to turn their own bookmarks into a topic library.
Use only the two rows in data/bookmarks.csv. Demonstrate how to fill in the last three columns.
Outline each section with an input, an action and a result the reader can check.
Write the first section in full with a blank template row. Make no claims about the authors' experiences. Pause for my feedback.
After we finish, review the article using START.md.
```

[Check your first run](examples/first-draft.md) · [Practice a review](examples/review.md) · [Choose a different topic](topics/README.md)
