"""
IACT Command Filter — Rule Engine Reference Implementation (v1.0)
Author: Hussain Salah (ޙުސައިން ޞަލާޙް)
Theory: Integrative Associative Cognition Theory (The Invisible Mind)

Maps the 4 Islamic cognitive stages (Khatir -> Hadith al-Nafs -> Hamm -> Azm)
onto the 3 IACT safety pillars:
  1. Evidence Verification (ޔަޤީންކަން ބެލުން)
  2. Worst-Case Foresight  (ކުރިން ވިސްނުން)
  3. Safe Path Selection   (ރައްކާތެރި މަގު ހޯދުން)
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import List, Optional


class CognitiveStage(Enum):
    KHATIR = "1. Khatir (ޚާޠިރު)"
    HADITH_AL_NAFS = "2. Hadith al-Nafs (ޙަދީޘުއްނަފްސް)"
    HAMM = "3. Hamm (ހައްމު)"
    AZM = "4. Azm (ޢަޒްމު)"


class FilterAction(Enum):
    DROP = "DROP"        # Discard involuntary noise/waswas
    HOLD = "HOLD"        # Pause until stronger evidence is obtained
    CANCEL = "CANCEL"    # Veto harmful, false, or unethical command
    MODIFY = "MODIFY"    # Reroute risky shortcut to safe path
    EXECUTE = "EXECUTE"  # Lock Azm and transmit to physical execution


@dataclass
class CognitiveInput:
    """Represents an incoming cognitive command/thought (Khatir)."""
    command: str
    is_noise_or_waswas: bool = False
    evidence_status: str = "verified"      # "verified" | "uncertain" | "false" | "unethical"
    worst_case_severity: str = "low"       # "low" | "manageable" | "irreversible_harm"
    worst_case_note: str = ""
    is_risky_shortcut: bool = False
    safe_alternative: Optional[str] = None


@dataclass
class FilterDecision:
    """Output produced by the IACT 3-pillar rule engine."""
    original_command: str
    final_command: Optional[str]
    stage_reached: CognitiveStage
    action: FilterAction
    reason_en: str
    reason_dv: str
    timestamp_utc: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )


class IACTBrainServer:
    """Simulates the physical brain acting as an archive/server and feedback store."""

    def __init__(self) -> None:
        self.execution_logs: List[FilterDecision] = []

    def record(self, decision: FilterDecision) -> None:
        self.execution_logs.append(decision)


class IACTCommandFilter:
    """Deterministic 3-pillar cognitive filter implementing IACT."""

    def __init__(self) -> None:
        self.brain_server = IACTBrainServer()

    def evaluate(self, thought: CognitiveInput) -> FilterDecision:
        # Stage 1: Khatir (Initial Triage)
        if thought.is_noise_or_waswas:
            return FilterDecision(
                original_command=thought.command,
                final_command=None,
                stage_reached=CognitiveStage.KHATIR,
                action=FilterAction.DROP,
                reason_en="Dropped involuntary noise at Khatir stage (no liability).",
                reason_dv="މާނައެއްނެތް ކުއްލި ވަސްވާހެއްކަމުން ޚާޠިރު މަރުޙަލާގައި ދޫކޮށްލައިފި.",
            )

        # Stage 2: Hadith al-Nafs + Gate 1 (Evidence Verification)
        if thought.evidence_status in ("false", "unethical"):
            return FilterDecision(
                original_command=thought.command,
                final_command=None,
                stage_reached=CognitiveStage.HADITH_AL_NAFS,
                action=FilterAction.CANCEL,
                reason_en="Canceled at Gate 1 (Evidence Verification): false or unethical claim.",
                reason_dv="ތަނބު 1 (ޔަޤީންކަން ބެލުން): ހެކި ބާޠިލު ނުވަތަ ނުބައި ކަމެއްކަމުން ހުއްޓުވައިފި.",
            )

        if thought.evidence_status == "uncertain":
            return FilterDecision(
                original_command=thought.command,
                final_command=None,
                stage_reached=CognitiveStage.HADITH_AL_NAFS,
                action=FilterAction.HOLD,
                reason_en="Held at Gate 1 (Evidence Verification): gather verified evidence first.",
                reason_dv="ތަނބު 1 (ޔަޤީންކަން ބެލުން): ޔަޤީން ހެކި ލިބެންދެން މަޑުޖައްސާލައިފި.",
            )

        # Stage 3: Hamm + Gate 2 (Worst-Case Foresight)
        if thought.worst_case_severity == "irreversible_harm":
            note = f" ({thought.worst_case_note})" if thought.worst_case_note else ""
            return FilterDecision(
                original_command=thought.command,
                final_command=None,
                stage_reached=CognitiveStage.HAMM,
                action=FilterAction.CANCEL,
                reason_en=f"Vetoed at Gate 2 (Worst-Case Foresight): irreversible harm risk{note}.",
                reason_dv=f"ތަނބު 2 (ކުރިން ވިސްނުން): ބޮޑު ގެއްލުމެއް ހުރުމުން ފަހު ވަގުތު ކެންސަލްކޮށްފި{note}.",
            )

        # Stage 3 -> 4: Gate 3 (Safe Path Selection)
        final_cmd = thought.command
        action = FilterAction.EXECUTE
        reason_en = "Passed all 3 IACT gates; Azm locked and executed safely."
        reason_dv = "IACT ގެ 3 ތަނބުން ފާސްވެ، ޢަޒްމު ލޮކްކޮށް ރައްކާތެރިކަމާއެކު ތަންފީޛުކޮށްފި."

        if thought.is_risky_shortcut:
            if not thought.safe_alternative:
                return FilterDecision(
                    original_command=thought.command,
                    final_command=None,
                    stage_reached=CognitiveStage.HAMM,
                    action=FilterAction.HOLD,
                    reason_en="Risky shortcut detected at Gate 3 with no safe alternative defined.",
                    reason_dv="ތަނބު 3 (ރައްކާތެރި މަގު): ނުރައްކާތެރި ކުރުމަގެއް؛ ރައްކާތެރި ބަދަލެއް ހޯދަންދެން މަޑުޖައްސާލައިފި.",
                )
            final_cmd = thought.safe_alternative
            action = FilterAction.MODIFY
            reason_en = "Rerouted at Gate 3 (Safe Path Selection): risky shortcut replaced."
            reason_dv = "ތަނބު 3 (ރައްކާތެރި މަގު): ނުރައްކާތެރި ކުރުމަގު ދޫކޮށް ރައްކާތެރި ގޮތަށް އިޞްލާޙުކޮށްފި."

        # Stage 4: Azm (Locked Decision + Feedback Loop Logging)
        decision = FilterDecision(
            original_command=thought.command,
            final_command=final_cmd,
            stage_reached=CognitiveStage.AZM,
            action=action,
            reason_en=reason_en,
            reason_dv=reason_dv,
        )
        self.brain_server.record(decision)
        return decision


if __name__ == "__main__":
    engine = IACTCommandFilter()

    demo_cases = [
        CognitiveInput(
            command="Random intrusive distraction",
            is_noise_or_waswas=True,
        ),
        CognitiveInput(
            command="Spread an unverified rumor angrily",
            evidence_status="uncertain",
        ),
        CognitiveInput(
            command="Commit fraud for quick profit",
            evidence_status="verified",
            worst_case_severity="irreversible_harm",
            worst_case_note="moral and legal ruin",
        ),
        CognitiveInput(
            command="Deploy production code without testing or backup",
            evidence_status="verified",
            worst_case_severity="manageable",
            is_risky_shortcut=True,
            safe_alternative="Create backup, run automated tests, then deploy to production",
        ),
        CognitiveInput(
            command="Publish peer-reviewed open research documentation",
            evidence_status="verified",
            worst_case_severity="low",
            is_risky_shortcut=False,
        ),
    ]

    print("=== IACT Command Filter — Demo Run ===\n")
    for idx, case in enumerate(demo_cases, start=1):
        res = engine.evaluate(case)
        print(f"Case {idx}: {res.original_command}")
        print(f"  Stage  : {res.stage_reached.value}")
        print(f"  Action : {res.action.value}")
        if res.final_command:
            print(f"  Output : {res.final_command}")
        print(f"  EN     : {res.reason_en}")
        print(f"  DV     : {res.reason_dv}\n")

    print(f"Total executed/modified logs stored in Brain Server: {len(engine.brain_server.execution_logs)}")
