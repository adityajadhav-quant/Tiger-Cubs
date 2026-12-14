# Tiger Cubs

Research on the Tiger cub hedge funds: the firms founded by people who trained under Julian
Robertson at Tiger Management, and the "grand-cubs" founded by their alumni.

The aim is to learn how these investors think and pick stocks, in their own words: who runs
each firm, what they look for in a company, how they build a long/short book, what they got
wrong, and which people and books shaped them. The research covers the investment side only:
founders, CIOs, co-CIOs and senior portfolio managers, not operations, finance, legal or
investor-relations staff.

**What is here:** 19 funds (11 cubs and 8 grand-cubs), each with a readable
brief and a full sourced profile. Every fund finished its research pass on 2026-12-10.

## Contents

- [How to use this repo](#how-to-use-this-repo)
- [The funds](#the-funds)
- [The Tiger family](#the-tiger-family)
- [What the cubs have in common](#what-the-cubs-have-in-common)
- [How the research is done](#how-the-research-is-done)
- [Sources](#sources)

## How to use this repo

| Folder or file | What it holds |
| --- | --- |
| [`briefs/`](briefs/) | One brief per fund, written to be read start to finish. A section for each investment leader (background and path, how they think, how they analyse a company, how their views changed, mistakes and lessons, people and books), then "The firm today". Most of the text is the investors' own words, in quotation marks, with a source link after each paragraph. |
| [`profiles/`](profiles/) | The evidence behind each brief: every checked quote and fact, grouped by person and by topic (Tiger years, background, how they think, how they analyse a company, mistakes and lessons, people and books, the firm), each with its source link and date. Use it to check a line in a brief or to see everything collected on one person. |
| [`funds.txt`](funds.txt) | The list of funds the research covers, cubs first, then grand-cubs. |
| [`status/`](status/) | Progress records: how many people, sources, quotes and facts each fund ended with (`progress.json`), funds that hit errors (`failures.md`), and the note that the pass is finished (`complete.txt`). |
| [`run.py`](run.py) | The research pipeline, described under [How the research is done](#how-the-research-is-done). |
| [`.github/workflows/research.yml`](.github/workflows/research.yml) | The GitHub Actions job that runs `run.py`. |

**Where to start:** read a brief first. When a quote or claim matters, open the same fund's
profile to see it with its date and source, then follow the link to the original.

## The funds

The counts come from `status/progress.json`. "Sources read" is the number of pages saved and
read in full; "Quotes kept" is the number of the investors' own passages that passed the word
for word check. Where few quotes were found (Steadfast, Anomaly, SRS, Tybourne), little of these leaders' own
words turned up in text sources, so the brief rests mostly on sourced facts.

### Cubs

Founded by Tiger Management alumni.

| Fund | Investment leaders covered | Sources read | Quotes kept | Brief | Profile |
| --- | --- | ---: | ---: | --- | --- |
| Lone Pine Capital | Stephen Mandel, David Craver, Kelly Granat, Rahul Anne, Mala Gaonkar | 12 | 64 | [brief](briefs/lone-pine-capital.md) | [profile](profiles/lone-pine-capital.md) |
| Viking Global Investors | Andreas Halvorsen, David Ott, Brian Olson, Justin Walsh, Previn Mankodi, and 10 more | 21 | 63 | [brief](briefs/viking-global-investors.md) | [profile](profiles/viking-global-investors.md) |
| Maverick Capital | Lee S. Ainslie III, Ben Silver, David Tykocinski, Andrew Homan, Andrew Warford, and 2 more | 23 | 153 | [brief](briefs/maverick-capital.md) | [profile](profiles/maverick-capital.md) |
| Coatue Management | Philippe Laffont, Thomas Laffont, Jaimin Rangwalla, Kris Fredrickson, Michael Gilroy, and 2 more | 23 | 221 | [brief](briefs/coatue-management.md) | [profile](profiles/coatue-management.md) |
| Tiger Global Management | Chase Coleman III, Scott Frantz, Scott Shleifer, Evan Feinberg, Griffin Schroeder, and 3 more | 25 | 25 | [brief](briefs/tiger-global-management.md) | [profile](profiles/tiger-global-management.md) |
| Steadfast Capital Management | Robert S. Pitts | 22 | 0 | [brief](briefs/steadfast-capital-management.md) | [profile](profiles/steadfast-capital-management.md) |
| Discovery Capital Management | Robert Citrone, Harry Krensky, Vadim Kovshov, Jasjit Rekhi | 15 | 55 | [brief](briefs/discovery-capital-management.md) | [profile](profiles/discovery-capital-management.md) |
| Egerton Capital | John Armitage, William Bollinger, Nicolai Tangen | 14 | 141 | [brief](briefs/egerton-capital.md) | [profile](profiles/egerton-capital.md) |
| Deerfield Management | Arnold Snider, James E. Flynn, Konstantinos Aprilakis, Brian Bizoza, Andrew ElBardissi, and 1 more | 13 | 48 | [brief](briefs/deerfield-management.md) | [profile](profiles/deerfield-management.md) |
| Light Street Capital | Glen Kacher, Gaurav Gupta, Kevin Sullivan, Shef Osborn, Jay Kahn | 14 | 25 | [brief](briefs/light-street-capital.md) | [profile](profiles/light-street-capital.md) |
| Pantera Capital | Dan Morehead, Cosmo Jiang, Paul Veradittakit, Lauren Stephanian, Franklin Bi, and 1 more | 29 | 321 | [brief](briefs/pantera-capital.md) | [profile](profiles/pantera-capital.md) |

### Grand-cubs

Founded by alumni of a cub.

| Fund | Came from | Investment leaders covered | Sources read | Quotes kept | Brief | Profile |
| --- | --- | --- | ---: | ---: | --- | --- |
| D1 Capital Partners | Viking | Dan Sundheim | 19 | 24 | [brief](briefs/d1-capital-partners.md) | [profile](profiles/d1-capital-partners.md) |
| Avala Global | Viking | Divya Nettimi | 19 | 32 | [brief](briefs/avala-global.md) | [profile](profiles/avala-global.md) |
| Anomaly Capital | Viking | Ben Jacobs, Chris Smeraldo | 13 | 0 | [brief](briefs/anomaly-capital.md) | [profile](profiles/anomaly-capital.md) |
| Addition | Tiger Global | Lee Fixel, Robbie Horwitz, Aaron Schildkrout, Andrew Miskiewicz, Jason Schneider | 24 | 19 | [brief](briefs/addition.md) | [profile](profiles/addition.md) |
| SRS Investment Management | Tiger Global | Karthik Sarma, Jagdeep Pahwa | 11 | 1 | [brief](briefs/srs-investment-management.md) | [profile](profiles/srs-investment-management.md) |
| Tybourne Capital | Lone Pine | Eashwar Krishnan, Bosun Hau, Amar Anand | 24 | 7 | [brief](briefs/tybourne-capital.md) | [profile](profiles/tybourne-capital.md) |
| Sylebra Capital | Coatue | Daniel Gibson, Jeffrey Fieler, Karan Saraf | 15 | 25 | [brief](briefs/sylebra-capital.md) | [profile](profiles/sylebra-capital.md) |
| Alpha Wave Global | Blue Ridge | Rick Gerson, Navroz Udwadia, Ryan Khoury, Ravi Thakran | 20 | 101 | [brief](briefs/alpha-wave-global.md) | [profile](profiles/alpha-wave-global.md) |

## The Tiger family

```mermaid
flowchart LR
    T["<b>Julian Robertson</b><br/>Tiger Management"]

    T --> LP["<b>Lone Pine</b> · Steve Mandel<br/>now: Craver and Anne, co-CIOs"]
    T --> VK["<b>Viking Global</b> · Andreas Halvorsen<br/>now: Walsh, CIO; Mankodi, deputy CIO"]
    T --> MV["<b>Maverick</b> · Lee Ainslie<br/>now: Silver and Tykocinski, co-CIOs"]
    T --> CT["<b>Coatue</b> · Philippe Laffont<br/>Thomas Laffont leads privates"]
    T --> TG["<b>Tiger Global</b> · Chase Coleman<br/>Coleman leads all investing"]
    T --> DC["<b>Discovery</b> · Rob Citrone<br/>macro and EM"]
    T --> SF["<b>Steadfast</b> · Robert Pitts<br/>equity, about $10B"]
    T --> EG["<b>Egerton</b> · W. Bollinger<br/>European equity"]
    T --> DF["<b>Deerfield</b> · Arnold Snider<br/>healthcare"]
    T --> LS["<b>Light Street</b> · Glen Kacher<br/>tech long/short"]
    T --> PT["<b>Pantera</b> · Dan Morehead<br/>crypto"]
    T --> BR["<b>Blue Ridge</b> · John Griffin<br/>closed 2017"]
    T --> SH["<b>Shumway</b> · Chris Shumway<br/>family office since 2011"]
    T --> MX["<b>Matrix</b> · David Goel<br/>closed 2024"]
    T --> AR["<b>Archegos</b> · Bill Hwang<br/>failed 2021"]

    LP --> TY["<b>Tybourne</b> · Eashwar Krishnan<br/>2012, Asia"]
    VK --> D1["<b>D1 Capital</b> · Dan Sundheim<br/>2018"]
    VK --> AV["<b>Avantyr</b> · Ning Jin<br/>ex-Viking co-CIO, 2025"]
    VK --> AG["<b>Avala Global</b> · Divya Nettimi<br/>2022"]
    VK --> AN["<b>Anomaly</b> · Ben Jacobs<br/>2019"]
    CT --> SY["<b>Sylebra</b> · Fieler and Gibson<br/>2011"]
    TG --> AD["<b>Addition</b> · Lee Fixel<br/>2020"]
    TG --> SRS["<b>SRS</b> · Karthik Sarma<br/>2007"]
    BR --> AW["<b>Alpha Wave Global</b> · Rick Gerson<br/>2011"]
    SH --> TC["<b>Trend Capital</b> · Ashwin Vasan<br/>closed 2023"]

    classDef root fill:#ddf4ff,stroke:#0969da,stroke-width:2px,color:#1f2328
    classDef big fill:#dafbe1,stroke:#1a7f37,stroke-width:2px,color:#1f2328
    classDef active fill:#ffffff,stroke:#1a7f37,color:#1f2328
    classDef closed fill:#f6f8fa,stroke:#8c959f,color:#59636e,stroke-dasharray:4 3
    classDef failed fill:#ffebe9,stroke:#cf222e,stroke-width:2px,color:#1f2328
    class T root
    class LP,VK,MV,CT,TG big
    class DC,SF,EG,DF,LS,PT,TY,D1,AV,AG,AN,SY,AD,SRS,AW active
    class BR,SH,MX,TC closed
    class AR failed
```

Filled green: the five largest active cubs. Green outline: active. Grey dashed: closed. Red: failed.
The right-hand column shows grand-cubs, with the year each started.

Julian Robertson started Tiger Management in 1980 and closed it to outside money in 2000.
Tiger was an equity fund with a macro book alongside it. Most of the cubs kept only the equity
side: fundamental, single-stock long/short, with the short book meant to earn money and not
only to hedge.

### The largest active cubs

As of December 2026, from firm websites and press reports.

| Firm | Founder | Investment leadership now | Notes |
| --- | --- | --- | --- |
| Viking Global | Andreas Halvorsen (now CEO) | CIO Justin Walsh; Deputy CIO Previn Mankodi | About $55B. Ning Jin, co-CIO from 2017, left in 2024 to launch Avantyr |
| Lone Pine Capital | Stephen Mandel (left day-to-day portfolio management in 2019) | Co-CIOs David Craver and Rahul Anne | About $20B, about 75% long-only. Kelly Granat, co-CIO until 2026, is leaving for Atreides |
| Maverick Capital | Lee Ainslie | Co-CIOs Ben Silver and David Tykocinski | Fundamental book supported by a quant research team |
| Coatue Management | Philippe Laffont | Philippe Laffont; Thomas Laffont leads private investing | Technology focus, large private book |
| Tiger Global Management | Chase Coleman | Coleman oversees all investing | Over $50B, public and venture |
| D1 Capital Partners | Dan Sundheim (ex-Viking) | Sundheim places almost all trades himself | About $25B, roughly two-thirds private |

### Other cubs

| Firm | Founder | Status |
| --- | --- | --- |
| Discovery Capital | Rob Citrone | Active; macro plus stocks |
| Steadfast Capital | Robert Pitts | Active |
| Blue Ridge Capital | John Griffin | Closed 2017 |
| Shumway Capital | Chris Shumway | Returned outside money in 2011; now a family office |
| Matrix Capital | David Goel | Closed 2024 |
| Archegos (earlier Tiger Asia) | Bill Hwang | Collapsed in 2021 under heavy leverage; the cautionary case |

### All known grand-cubs

Funds started by alumni of the cubs. Founder and start year in brackets.

- **From Viking** (the most spin-offs): D1 (Dan Sundheim, 2018), Avala Global (Divya Nettimi, 2022),
  Anomaly (Ben Jacobs, 2019), Avantyr (Ning Jin, 2025), Junto (James Parsons), Voyager Global
  (Grant Wonders, 2021)
- **From Tiger Global:** Addition (Lee Fixel, 2020), SRS (Karthik Sarma, 2007), Cat Rock
  (Alexander Captain, 2015), Untitled (Neeraj Chandra, 2020)
- **From Lone Pine:** Tybourne (Eashwar Krishnan, 2012, Asia), White Elm (Matthew Iorio, 2007)
- **From Maverick:** Foxhaven (Mike Pausic, 2013), ROAM Global (Rishi Renjen, 2018),
  Tri Locum (Prashanth Jayaram, 2020)
- **From Coatue:** Sylebra (Jeff Fieler and Daniel Gibson, 2011)
- **From Blue Ridge:** Alpha Wave Global, formerly Falcon Edge (Rick Gerson, 2011), Slate Path
  (David Greenspan, 2012), Valiant (Chris Hansen, 2008)

The fullest public list is
[Wikipedia's list of Tiger cubs](https://en.wikipedia.org/wiki/List_of_Tiger_Cubs_(finance)).
Its status column can be out of date.

The diagram and tables above also show cubs that are not researched here (Blue Ridge, Shumway,
Matrix, Archegos and others), for completeness. The researched funds are the ones in
[The funds](#the-funds).

## What the cubs have in common

Patterns that repeat across their interviews, talks and letters:

- **Management is the first filter.** It is Robertson's first question, and Mandel traces most
  of his mistakes to misjudging the people. Judge management by past decisions and by what
  former colleagues say, not by answers in a meeting.
- **A different view from consensus on a few key drivers.** Know two or three drivers of a
  business better than anyone who is not an insider.
- **Primary research along the value chain.** Competitors, customers and suppliers before
  management.
- **A horizon of two to five years.** Laffont, Sundheim and Craver talk about three to five
  years; Ainslie two to three.
- **Analyse each industry on its own terms.** One valuation metric does not fit a technology
  company, a bank and a retailer.
- **Quality of growth, not only the rate.** Organic growth beats acquired growth.
- **Cheapness needs a reason to change.** A catalyst for longs; a misperception and a trigger
  for shorts.
- **Shorts are a different game.** Smaller positions, shorter holding periods, more
  event-driven. Typical targets: poor management, extreme overvaluation, an industry in decline.
- **The most common regret:** selling great companies too early, or passing on quality because
  of valuation.
- **Process discipline.** Rebuild the ideal portfolio regularly with no "holds", use
  checklists, and manage risk by theme, not line by line.

Where they differ: Maverick analyses every quarter against its own expectations, while Lone
Pine says it does not care about beats and misses and relies on a three-to-five-year view.
Maverick runs a balanced long/short book; Lone Pine keeps a smaller short book in industries
where value is being destroyed.

These patterns come from the interviews, talks and letters listed under [Sources](#sources)
and from the briefs.

## How the research is done

Each fund goes through five stages in `run.py`, and progress is saved after each one, so a run
that is cut short picks up where it stopped:

1. **People.** List the fund's investment leaders, current and recent: founders, CIOs, co-CIOs,
   deputy CIOs and lead portfolio managers, including those who left to start their own funds.
   Operations, finance, legal, investor-relations and marketing people are left out.
2. **Collect.** Search for places where each of those people speaks in their own words:
   interview and podcast transcripts, conference and university talks, student-magazine
   interviews such as Graham & Doddsville, investor letters published in full, plus firm
   websites, SEC filings and established financial press for facts. The full text of each page
   is saved (up to 40 per fund). A second search goes wider when little is found, deeper when a
   lot is, and targets anyone with few sources.
3. **Extract.** Every saved source is read in full. Quotes and facts are copied out, and code
   keeps only those that appear word for word in the saved text. Quotes from anyone not on the
   list are dropped, and near-duplicates are merged.
4. **Assemble.** The brief is written from the checked quotes only, giving every investment
   leader the same depth as the founder. Code checks every quote in the brief again.
5. **Review.** Each quote in the brief is read beside the paragraph it came from. Any quote used
   in a sense it did not have, or given to the wrong speaker, is removed.

### Sourcing rules

- **Quotes are verbatim.** Same words, same order, same spelling: no ellipses, no joined
  passages, no fixed grammar. Only the person's own words count: in a Q&A, the answer, never
  the question.
- **Nothing is made up.** Every fact in a brief carries a link to the page it came from. Linking
  text between quotes may be written fresh, but it states only what the sources say.
- **Depth follows the material.** Where a person has given many interviews, the brief digs deep;
  where there are few, it uses the best of them.
- **Text sources only.** The automated search skips video and audio-only pages, social media
  and paywalled sites (WSJ, FT, Bloomberg, Institutional Investor). The YouTube interviews under
  [Sources](#sources) are kept separately as viewing leads.
- **Own words first.** Transcripts, letters and talks rank above interviews, which rank above
  articles that quote the person.

### Running it

The workflow runs only when started by hand from the Actions tab ("Run workflow"); nothing
starts it on a schedule. A run researches up to three funds, or one named fund as a test. The
current pass is finished, so further runs do nothing until `status/progress.json` and
`status/complete.txt` are deleted to start a fresh pass.

## Sources

### Watch

Video titles are as listed on YouTube. These are leads to watch by hand: the automated research reads text pages only and skips video, so nothing from these videos is in the briefs or profiles yet.

| Who | Video |
| --- | --- |
| Julian Robertson | [OneWire Open Door interview](https://www.youtube.com/watch?v=apco3D5B_7A) |
| Julian Robertson | [CNBC full interview](https://www.youtube.com/watch?v=AsposEFoeCs) |
| Lee Ainslie (Maverick) | [Bloomberg Wealth with David Rubenstein](https://www.youtube.com/watch?v=Cial1pYv3EY) |
| Lee Ainslie (Maverick) | [OneWire Open Door interview](https://www.youtube.com/watch?v=KfZPQDmx3W4) |
| Lee Ainslie (Maverick) | [Why Maverick Capital still shorts stocks](https://www.youtube.com/watch?v=p5puriW4A2E) |
| Philippe Laffont (Coatue) | [Bloomberg Wealth with David Rubenstein](https://www.youtube.com/watch?v=VPWD0MpUBuM) |
| Philippe Laffont (Coatue) | [OneWire Open Door interview, part 1](https://www.youtube.com/watch?v=NaHV2z-roic) |
| Philippe Laffont (Coatue) | [CNBC Squawk Pod, June 2026](https://www.youtube.com/watch?v=ZTnyA6rFoFc) |
| Dan Sundheim (D1) | [Bloomberg Wealth with David Rubenstein](https://www.youtube.com/watch?v=j-uK-8Qqz2U) |
| Dan Sundheim (D1) | [Invest Like the Best with Patrick O'Shaughnessy](https://www.youtube.com/watch?v=mBtmTmCC0ZM) |

### Read

| Who | Source |
| --- | --- |
| Julian Robertson | [Graham & Doddsville interview, excerpted](https://acquirersmultiple.com/2017/01/julian-robertson-start-with-management-avoid-reits/) |
| Julian Robertson, John Griffin | [UVa investing symposium 2013, notes](https://www.marketfolly.com/2013/06/notes-from-virginia-investment.html) |
| Lee Ainslie | [McKinsey: Inside a hedge fund (2006)](https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/inside-a-hedge-fund-an-interview-with-the-managing-partner-of-maverick-capital) |
| Lee Ainslie | [Graham & Doddsville, Winter 2014](https://medium.com/graham-and-doddsville/lee-ainslie-no-holds-investing-da9d86106c5c) |
| Ben Silver, David Tykocinski (Maverick) | [Goldman Sachs: Maverick co-CIOs on finding the AI winners](https://www.goldmansachs.com/insights/goldman-sachs-exchanges/maverick-capital-co-cios-on-finding-the-ai-winners) |
| David Craver (Lone Pine) | [Goldman Sachs: Fundamentals Still Matter, transcript](https://www.goldmansachs.com/pdfs/insights/goldman-sachs-exchanges/fundamentals-still-matter-lone-pines-david-craver/transcript.pdf) |
| Kelly Granat (Lone Pine) | [Milken panel transcript, 2024](https://aletteraday.substack.com/p/letter-262-kelly-granat-2024) |
| Stephen Mandel (Lone Pine) | [Yale SOM event write-up, 2026](https://som.yale.edu/story/2026/food-finance-stephen-mandel-founder-lone-pine-capital-evolving-markets-and-building) |
| Andreas Halvorsen (Viking) | [Milken talk, summarised (2013)](https://www.marketfolly.com/2013/02/viking-globals-andreas-halvorsen-rare.html) |
| Dan Sundheim (D1) | [Cheeky Pint podcast transcript, 2025](https://cheekypint.substack.com/p/dan-sundheim-of-d1-capital-on-the) |
| Philippe Laffont (Coatue) | [OneWire interview, quoted (2013)](https://www.marketfolly.com/2013/07/coatues-philippe-laffont-on-investing.html) |
| Chase Coleman (Tiger Global) | [CNBC on his 20-year letter (2021)](https://www.cnbc.com/2021/03/17/hedge-fund-manager-chase-coleman-learned-from-these-investing-mistakes.html) |
| Rob Citrone (Discovery) | [Goldman Sachs Great Investors transcript, 2025](https://www.goldmansachs.com/pdfs/insights/goldman-sachs-exchanges/a-world-of-opportunity-rob-citrones-best-ideas/transcript.pdf) |
| John Griffin (Blue Ridge) | [Hedge fund analyst checklist from his UVa class](https://mebfaber.com/2011/01/20/hedge-fund-analyst-checklist/) |
| Chris Shumway | [Institutional Investor: Lessons from Shumway's shutdown (2011)](https://www.institutionalinvestor.com/article/2bsz8nnbw5wea2zxnf1fk/portfolio/lessons-from-shumways-shutdown) |
| Archegos | [ESMA: Leverage and derivatives, the case of Archegos (2022)](https://www.esma.europa.eu/sites/default/files/library/esma50-165-2096_leverage_and_derivatives_the_case_of_archegos.pdf) |

### Books and case studies

- *Julian Robertson: A Tiger in the Land of Bulls and Bears* by Daniel Strachman
- *More Money Than God* by Sebastian Mallaby, which covers Tiger and the cubs
- Harvard Business School case: *Maverick Capital* (204-013), on growth and portfolio construction
- Harvard Business School case: *Viking Global Investors: Public Heritage, Private Opportunities* (2023)
