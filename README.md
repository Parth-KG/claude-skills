# Claude skills

Four skills I use with Claude. Each one is a folder of instructions, and the two bigger ones also ship templates and Python scripts. They stay off until I ask for them, usually with a slash command.

| Skill | What it does | What's inside |
|---|---|---|
| [`html-maker`](html-maker/) | Turns notes, code or study material into one interactive HTML file that works offline | Page templates, design references, a page checker, and a script that bundles a five-tool study app into a single file |
| [`html-maker-max`](html-maker-max/) | Builds pages of cards with search, filters, hidden answers and saved progress | A page builder, a syntax highlighter for Python, SQL, JavaScript, TypeScript, Java and C++, and a checker |
| [`improve`](improve/) | Rewrites a weak prompt, shows the rewrite, then answers it | Five playbooks: research, coding, messages, images and video, system prompts |
| [`brief`](brief/) | Gives the shortest answer that keeps every fact that matters | One file |

## What the pages look like

A page from `html-maker-max` ([source](html-maker-max/assets/example.html)):

![Interview kit page with search, level filters and a progress bar](screenshots/html-maker-max-example.png)

The German A2 study app that comes with `html-maker`:

![Study app home screen with five tools](screenshots/html-maker-study-app.png)

## How they were written

I use Claude to write the files. I decide what each skill should do, use it on my own work, and keep changing the instructions when a result isn't what I wanted.

Three rules in them that matter most to me:

- **A script checks the page, not the model.** `check.py` looks for unfilled placeholders, duplicate ids, links to sections that don't exist, unclosed tags and external scripts, and it exits with an error if it finds any.
- **Stop before cutting corners.** When a long page won't fit in one reply, `html-maker-max` has to stop at a clean point and say what's left.
- **Short, but never at the cost of a fact.** `brief` can't drop numbers, steps or safety warnings, or shorten code.

## Try one

Copy a skill's folder into `~/.claude/skills/` for Claude Code, then type its command, for example `/brief`. Some paths in the instructions, such as `/mnt/user-data/outputs/`, belong to the Claude app, so change them if you run it elsewhere.

To run the page checker on its own (Python 3, nothing to install):

```bash
python3 html-maker-max/scripts/check.py html-maker-max/assets/example.html
```

---

Parth Krishan Goswami · [Portfolio](https://parth-kgdev.vercel.app/engineering) · [LinkedIn](https://www.linkedin.com/in/parth-krishan-goswami)
