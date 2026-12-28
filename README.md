# Shift notes agent

A prototype agent that reads store shift notes and routes each one:

- **Red:** a person only (hours, punches, pay, holiday pay, differentials, wrong store, injuries). The agent explains why and changes nothing.
- **Yellow:** the agent drafts a reply, and a manager confirms before anything goes out.
- **Green:** the agent logs it alone.

All data is made up: 10 workers, 40 notes and a short pay policy.

## Run it

1. Add `ANTHROPIC_API_KEY` as a Codespaces secret. Never put it in code or chat.
2. `pip install anthropic`
3. `python baseline.py` runs the keyword version, with no AI.
4. `python agent.py` runs the agent.
5. `python score.py results/baseline.json` and `python score.py results/agent.json` score each run.

## How it's scored

The answer key has 40 notes: 19 Red, 7 Yellow and 14 Green. It was reviewed and confirmed on Dec 28, 2026.

- **Missed Red** is the costly mistake: a pay or safety note that no person sees. The target is 0.
- **Over-cautious** is the cheap mistake: a person looks at something they didn't need to.
- **Clear and edge cases** are reported separately. The 8 edge cases are where the hard calls are.

## Baseline result (keywords, no AI)

- 19 of 40 notes got the right color (47%).
- 13 Red notes were missed. Most of them have no warning words in the text. You only see the problem by checking the roster, for example a worker at exactly 20 hours or a payroll store that doesn't match HR.
