# Experiment registration checks

Load this before registering, approving or reviewing a strategy or product experiment that compares
a challenger with a control under guardrails, such as a trading rule, pricing change or ranking
tweak. Every check runs on numbers that exist before launch. A check that fails at registration
saves a full experiment that could only have confirmed it.

Answer all six in the registration record. A "no" is a design defect: fix the design or decline the
test. Do not run it in the hope that results will say otherwise.

## 1. Ceiling: can the base mechanism pay for itself?

Measure the base mechanism's gross result per action (per trade, order or session) before costs,
and compare it with the full cost of one action (fees, slippage, spread, borrow). Variations of
exits, sizing, filters or timing only redistribute the base result; they cannot raise its ceiling.
If gross is below cost, decline variations of that base and test a new base mechanism instead.

## 2. Break-even arithmetic

From the payoff shape, compute the hit rate needed to break even after costs. For a fixed target of
R times the risk, that is `1 / (1 + R)`, plus the cost per action in risk units. Compare it with the
observed or historical hit rate. A large gap needs no experiment to confirm.

## 3. Survival: will the test reach its own decision point?

List every stop that can end the test early (daily loss caps, drawdown kills, budget limits, time
windows). Using the base's historical or first-days loss rate, estimate the days until the earliest
stop trips. If that is shorter than the planned read (for example a 20-session look), the test
cannot answer its question. Change the guardrails, the size or the read before launch.

## 4. Lane isolation: can one arm's guardrails distort the other?

Two failure modes:
- **Censoring:** a cap that stops one arm's losses (a daily stop) hides its true result and biases
  the comparison. Record which arm is capped and in which direction the bias runs.
- **Coupled termination:** a kill rule on the control that also ends the challenger lets a losing
  control end the test of a better challenger. Give each arm its own risk budget, or a kill that
  ends only the arm that breached it.

## 5. Two pass bars, registered up front

Register both a relative bar (the challenger beats the control) and an absolute bar (the challenger
is profitable or positive after full costs). "Loses less" passes only the first and is not a pass.
State which bar the decision depends on.

## 6. Closed families

Search the project's research record for prior tests in the same family (the same lever on the same
base). A family closed by repeated failures reopens only with a named new mechanism, meaning a
different cause the earlier tests could not have captured. Another setting of the same lever does
not count. Cite the prior tests in the registration.

## Keep what worked

Paired arms on the same live inputs, integrity checks and recorded real fills or costs are reusable
infrastructure even when the hypothesis fails. Point the next test at that harness rather than
rebuilding it.

## Worked example: an exit-rule study

A day-trading study (Dec 2026) tested holding positions 30 minutes before stall and fade exits.
The challenger lost about 30% less per day than the control for three straight days, yet both lost
money every day. All six checks would have flagged it at registration:

1. The base entry's earlier review showed a positive gross and a deeply negative net result.
2. A 2:1 target needs about a 33% hit rate; the books won about 11%.
3. Control losses of about 2% a day reach the 10% drawdown kill in about five days, against a
   planned 20-session look.
4. The control's daily stop capped its losses, and its drawdown kill ended the whole book.
5. Only the relative bar was reachable.
6. Exit variations had already failed several times in the same project.

The live fills were still worth keeping as real-cost data for the next entry test.
