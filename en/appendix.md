# Check a draft and build your own reference library

## A five-minute source check

Use the eight practice rows in [claims.csv](fact-check/claims.csv). This exercise contains a deliberate error. Compare the URL and both numbers against [the dated table](x-article-lab-en/references/articles.csv). Keep a newer observation in a separate column. If a post is inaccessible, record that gap.

With Python 3, run these commands from the directory containing START.md. The scripts read local files and print their results.

```sh
python3 fact-check/check_pairs.py
python3 x-article-lab-en/scripts/readpath.py examples/first-draft.md "type" "three"
```

Claim 5 says 44,895 views. The matching row shows 66,295. The 989 bookmarks are correct. The next practice row is where 44,895 belongs. The second command locates words and sections for review. Its character offsets help you find passages.

## Filter the table yourself

Open articles.csv with UTF-8 encoding. Keep URLs as text. If your spreadsheet uses semicolons between function arguments, change the separators accordingly. Make a copy before editing.

1. Enter 20000 in P2. In O2 use the following formula and fill it down to row 1585.

```text
=IF(AND(A2="en",E2>=1,E2<=$P$2,F2>=100000,F2>=10*E2,G2>=500),"Keep","")
```

2. Filter O to Keep. In a cell outside the data, enter `=SUBTOTAL(103,N2:N1585)`. The visible count should be 105. Change the follower ceiling and record the new result. Clear the filter before sorting the entire table.
3. To number appearances of each author, use `=COUNTIF($D$2:D2,D2)` in a spare column. Sort complete rows by bookmarks first. If you want one article per author within the filtered group, copy only the visible rows to a fresh sheet before counting appearances. The default smaller-account English group has 84 distinct authors.

## Try the same filters in the terminal

```sh
python3 x-article-lab-en/scripts/pick.py --lang en --all-accounts --query writing
python3 x-article-lab-en/scripts/pick.py --lang en --all-accounts --topic writing
python3 x-article-lab-en/scripts/pick.py --lang en --topic writing
python3 x-article-lab-en/scripts/pick.py --lang en --unique --order bookmarks_per_1k --top 5
python3 x-article-lab-en/scripts/pick.py --lang all --all-accounts --top 3
```

The first three runs yield 2, 3 and 1. The last run reports 1,584 matches and prints the first three. Use the [filter definitions](x-article-lab-en/references/benchmarks.md) to interpret results.

## Turn a bookmark into a writing assignment

Copy [bookmarks.csv](data/bookmarks.csv). Preserve the source columns. For each row, decide what your own reader could practice. For the second example, an angle could be “Why my title search missed a useful tutorial.” Demonstrate clearing a filter. Gather a before and after screenshot of your own search. These are your editorial choices. The author's title alone cannot tell you how the author teaches.

## Review the next article

After the same number of hours for each post, record views, bookmarks, likes and quotes in the [blank log](data/review-log.csv). Use `=IF(G2>0,H2*1000/G2,"")` in K2. Write down the line you kept, one reader question and one adjustment to test. Save a good change to [rules.md](rules.md) with a counterexample.

The [two simulated entries](examples/review-log.csv) show 360 bookmarks on 60,000 views and 144 bookmarks on 12,000 views. The first was saved more often overall. The second received 12 saves per thousand views, double the first. Two examples cannot isolate the effect of a headline.

[Return to the English guide](README.md)
