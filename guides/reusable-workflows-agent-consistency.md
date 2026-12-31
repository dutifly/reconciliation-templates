---
title: "Getting It Right Once Is a Start. What About Next Time?"
published: false
description: "Reusable workflows keep the steps, decision rules and delivery checks that worked. A consistency study across 22 selected Toolathlon tasks."
tags: ai, benchmarks, automation, agents
canonical_url: https://www.dutifly.com/en/blog/reusable-workflows-agent-consistency
cover_image: https://www.dutifly.com/images/blog/reusable-workflows-agent-consistency/cover-en.png
---
Repeat work needs consistent delivery. Dutifly records task requirements in reusable workflows so each execution has a shared reference. Across 22 selected unstable tasks, the number passing all three rounds increased from 8 with Toolathlon Agent to 22 with Dutifly Agent. These results apply to the selected tasks and the workflow-reuse protocol described here.

---

## Repeat work needs a result you can count on

An agent completing a task once is encouraging. Handing it recurring work takes more: the confidence that it will keep meeting your requirements. A missed condition today or an unexpected output format tomorrow brings back checking, explanations and rework. The task may be off your plate while staying on your mind.

Execution consistency asks whether the agent can meet the same requirements when the work comes around again. Inputs and answers can change. Required steps, decision rules and delivery standards should carry forward.

Dutifly adds reusable workflows to Toolathlon Agent, giving repeated execution a common reference. We compared the two approaches with the same execution model and three rounds per task.

## Keep the method that worked

Without a saved method, an agent plans from the beginning each time. Longer tasks and more conditions create more opportunities to overlook an original requirement or stop before the whole job is complete.

Dutifly organizes requirements into an inspectable workflow that records:

- Each step's objective and required inputs.
- Dependencies and the conditions for different branches.
- Completion criteria and checks before delivery.

This gives execution a reference: gather the necessary inputs before proceeding, handle exceptions according to the rules and verify the output against the agreed requirements. A successful workflow can guide the next run of similar work, reducing variation from repeated replanning.

**The method carries forward. Each task still requires fresh work.** The model reads the current inputs, calls tools, evaluates conditions and checks the resulting output. The workflow preserves a standard for that execution.

## 22 selected tasks, three rounds each

[Toolathlon](https://github.com/hkust-nlp/Toolathlon) provides multi-step tool-use tasks in real software environments, with evaluation based on execution results. For this comparison, we selected **22 tasks with unstable execution outcomes** from its official task set.

Both groups used **gpt-6.1-sol with low reasoning effort** as the execution model. Toolathlon Agent used its original execution approach; Dutifly Agent used workflow-assisted execution. Each task ran three times per group: 66 runs per group and 132 runs in total.

Dutifly generated workflows during execution and reused successfully executed workflows in later rounds. We report **the number and share of tasks that passed all three rounds**. Because later rounds can reuse an existing workflow, they are not independent retries from an identical empty state.

| Execution approach | Tasks passing all three rounds | Share of selected tasks |
|---|---:|---:|
| Toolathlon Agent | 8 / 22 | 36.4% |
| Dutifly Agent, workflow-assisted | 22 / 22 | 100% |

The number passing all three rounds increased by **14 tasks**, a gain of about **63.6 percentage points**. The eight tasks already passing all three continued to pass; the other fourteen also passed all three in this comparison.

These are results for the selected 22 tasks under this reuse protocol. They are not a score for the full Toolathlon benchmark or a guarantee of 100% success on future tasks.

## Why did the third run go wrong?

One task required the agent to find two prompt templates actually used in a project's code, add them to a paper's appendix in a specified format and preserve the rest of the document.

Toolathlon Agent passed the first two rounds but chose the wrong complex-prompt template in the third. The project instructions specified `qwen-boxed`. In that run, the agent instead selected `qwen25-math-cot` from an example command in an evaluation script. The record showed no subsequent check of the project instructions or comparison of the inserted text with the required source template.

The two text boxes existed. Their content failed the requirement. Checking only whether an artifact had been produced would have missed the problem.

Dutifly's workflow made two checks explicit:

1. **Confirm the source.** Read the project instructions, identify the template actually used and extract it from the code.
2. **Check the inserted content.** Recover the text from the appendix and compare it with the source template.

Dutifly performed these checks and passed evaluation in all three rounds of this task. The workflow preserved verification steps that were otherwise easy to skip, giving each run the same basis for checking its work.

## Next time, you shouldn't have to explain it all again

Everyday work has methods worth keeping: check delivery before following up with a key account, process urgent refunds first, send exceptions back for review and use the agreed spreadsheet format.

Describe those requirements in plain language, review the resulting workflow and confirm the key steps and delivery checks. When the next file arrives, use the relevant method again. When your requirements change, describe the changes to the steps or rules.

Learned actions, workflows and personal rules stay on your device. During a run, Dutifly sends required webpage, spreadsheet and attached document or PDF content for the active step over encrypted connections to third-party cloud LLM providers. Providers apply their own API data policies. Dutifly servers retain no files or text from these requests. Your data is never used for model training. See the [privacy policy](https://www.dutifly.com/en/privacy).

**Off your plate. Off your mind.** A completed task should also mean less repeated explaining and less uncertainty about the next run.

[See how Dutifly connects your work websites and reuses your saved workflow on the next run →](https://www.dutifly.com/en/how-it-works)

---

> **Try it with sample data**
> - **Live Browser Sandbox:** [Try Dutifly Playground (play.dutifly.com)](https://play.dutifly.com) *(simulated sample data, no login)*
> - Use a local `.xlsx` working copy or save as a new file to preserve the original. Saving to the original path can overwrite it. Keep the target worksheet unprotected and specify the row IDs and writable columns.
> - [Dutifly Desktop](https://www.dutifly.com/en) is available for Windows (x64) via the Microsoft Store or direct `.exe` download and macOS (Apple silicon) via `.dmg`. The $20 trial credit lasts one month and requires no card. [Review and data settings](../README.md#using-the-templates-with-dutifly-desktop)

---

*Originally published at [https://www.dutifly.com/en/blog/reusable-workflows-agent-consistency](https://www.dutifly.com/en/blog/reusable-workflows-agent-consistency).*
