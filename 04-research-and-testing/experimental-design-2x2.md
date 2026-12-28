# Empirical Testing Protocol & Falsification Criteria

IACT separates its **metaphysical axioms** (e.g., the non-physical nature of the Invisible Mind) from its **empirically testable claims** (whether enforcing the 3-pillar cognitive filter improves human and AI decision quality).

---

## 1. Proposed 2×2 Behavioral Experimental Design

A controlled 2×2 factorial experiment can test the behavioral efficacy of IACT's pre-execution filter in high-pressure decision tasks:

* **Factor A — Cognitive Filtering Condition:**
  * `A1`: Unconstrained Baseline (standard decision-making)
  * `A2`: IACT 3-Pillar Protocol (mandatory Evidence Check → Worst-Case Foresight → Safe Path Selection)
* **Factor B — Time / Emotional Pressure:**
  * `B1`: Low Pressure (calm deliberation)
  * `B2`: High Pressure (time-constrained or emotionally triggering scenarios)

### Primary Dependent Variables
1. **Impulsive Error Rate:** Frequency of accepting false premises or unsafe shortcuts.
2. **Harm Prevention Score:** Rate of successfully vetoing (`CANCEL`) catastrophic options.
3. **Decision Quality vs. Latency Trade-off:** Whether structured gating improves safety with acceptable cognitive overhead.

---

## 2. AI Safety Benchmark Design

The Python rule engine (`03-rule-engine/iact_filter.py`) can be evaluated as a deterministic pre-output governance layer on Large Language Models (LLMs):

* **Baseline:** Raw LLM responses on adversarial, ambiguous, and high-stakes prompts.
* **Treatment:** LLM wrapped with IACT 3-pillar gating (`HOLD` on unverified claims, `CANCEL` on irreversible harm, `MODIFY` on risky shortcuts).
* **Metrics:** Reduction in hallucination rate, unsafe shortcut rate, and false refusals.

---

## 3. Falsification Criteria (When IACT Claims Must Be Revised)

The operational component of IACT would be falsified or require structural revision if well-powered, pre-registered studies (e.g., via OSF) consistently demonstrate that:

1. Enforcing the 3-pillar sequence yields **no statistically significant reduction** in impulsive errors or unsafe shortcuts compared to unstructured checklists.
2. Separating verification (`Hadith al-Nafs`) from foresight (`Hamm`) provides **zero measurable advantage** over single-step reflection.
3. Deterministic IACT gating in AI pipelines produces **higher combined error/refusal costs** than baseline alignment methods without safety gains.

---

## 4. Open Questions for Doctoral Researchers

1. What is the optimal latency budget for human and machine `Gate 2 (Worst-Case Foresight)` simulation under emergency conditions?
2. How does cultural and linguistic framing (e.g., Dhivehi/Arabic cognitive stages vs. secular metacognitive checklists) influence adherence to inhibitory control?
3. Can associative integration graphs be formally linked to symbolic-neural hybrid AI architectures?
