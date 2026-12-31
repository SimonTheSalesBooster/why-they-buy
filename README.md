# Why They Buy: your next headline is in a call you already had

**Your buyers have told you why they buy. It's sitting in a recording nobody opened again.**

This free Claude Code skill sorts your sales calls by who paid, then lists your buyers' exact words. Start your next email with them and you don't have to guess, or push. 🐬

No Claude Code? Print the [one-page sheet](./why-they-buy.pdf) and do it by hand with your last 5 calls.

## Sort first, then quote

| Who said it | What it's good for |
|---|---|
| People who paid | your headlines: why people buy |
| People who said no | your posts: what you still have to answer |

Mix the two and your headline comes from someone who said no.

Check the invoice, not the file name. "Closed Won" is a label. Paid is a fact.

## What comes out

Two made-up calls. Dana bought, Omar didn't.

| Their exact words | Bought? | It tells us | Post idea |
|---|---|---|---|
| "I need someone who asks me on Friday if I did it." | yes | why they bought | If I had read all the books and still hadn't started, here's the one question I'd get asked every Friday. |
| "A Tuesday where a deal closes and I hear about it at dinner." | yes | dream outcome | How one CEO got off the sales calls. (Only once it's true, and with her OK.) |
| "I can't tell my partner what we'd have in our hands after week two." | no | objection | If my buyer had to convince a partner at home, here's the one page I'd give them. |

Lines like "I hear about it at dinner" are what you're listening for. 🐯

Both calls and the full list: [examples](./examples).

## Every quote is checked

AI likes to polish quotes. A polished quote is your words with someone else's name on them.

So there's a small checker. It opens the call again and stops at every line that isn't in there word for word, or that the seller said:

```
line 2: said by seller, not by dana: "a weekly rhythm with somebody next to you"
line 3: not in the call, word for word: "Twelve weeks is too long"
```

## Install

```bash
git clone https://github.com/SimonTheSalesBooster/why-they-buy ~/why-they-buy
mkdir -p ~/.claude/commands && cp ~/why-they-buy/why-they-buy.md ~/.claude/commands/
```

Open Claude Code in `~/why-they-buy` and type:

- `/why-they-buy calls/` to build the list from a folder of transcripts
- `/why-they-buy add calls/new-call.txt` after your next call
- `/why-they-buy hooks` for 5 opening lines from people who bought
- `/why-they-buy posts` for 3 posts that answer the people who didn't

Transcripts are plain text with names: `Dana: We tried that twice.` Put them in `calls/`. Git ignores that folder, so your calls stay out of public repos. Claude does read them.

## Before you use someone's words

Tell people when you record, and follow the law where they live. Use the situation, not the name, until they've said yes in writing. The list has a column for that.

## Honest about the source

The idea to keep one sheet of buyers' phrases, sorted into closed and not closed, and to turn it into three kinds of posts comes from [a post by Jay Yang](https://x.com/jayyanginspires/status/2138377163099578731). The labels, the quote rules, the checker and the skill are ours. This project isn't connected to him.

---

## Who made this

**[Strategy Sprints](https://www.strategysprints.com)**, Simon Severino. We're CEO coaches and sales trainers for CEOs: we get teams from lucky punches to repeatable sales, and bigger deals at the price they want. 2,400+ B2B CEOs have gone through our programs. We keep this list for our own sales calls.

Goes well with [pricing-power](https://github.com/SimonTheSalesBooster/pricing-power) (let the buyer name the cost) and [tape-to-desk](https://github.com/SimonTheSalesBooster/tape-to-desk) (find the line that loses your reader).

Want the tools, the AI skills and a room full of CEOs practising this every week? Join the Sprint Club, 7 days free: https://www.strategysprints.com 🌴

Ready to accelerate now? Book a Discovery Call: https://calendly.com/strategysprint/discovery-call

Happy hunting.

Simon & The Sprinters 🐬⚡️🐆

## License

Apache 2.0. See [LICENSE](./LICENSE).
