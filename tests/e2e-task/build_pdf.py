#!/usr/bin/env python3
"""Build 78955.pdf - the AI Dev Brain (upgraded) guide."""
from fpdf import FPDF
from fpdf.enums import XPos, YPos


class BrainPDF(FPDF):
    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(120, 120, 120)
        self.cell(0, 8, "AI Dev Brain - Upgraded Brain Guide", align="R")
        self.ln(12)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    def h1(self, text):
        self.set_font("Helvetica", "B", 20)
        self.set_text_color(29, 78, 216)
        self.ln(4)
        self.multi_cell(0, 10, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(2)

    def h2(self, text):
        self.set_font("Helvetica", "B", 14)
        self.set_text_color(30, 30, 30)
        self.ln(3)
        self.multi_cell(0, 8, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1)

    def h3(self, text):
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(50, 50, 50)
        self.ln(2)
        self.multi_cell(0, 7, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def body(self, text):
        self.set_font("Helvetica", "", 10.5)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 6, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1)

    def bullet(self, text, bold_head=None):
        self.set_font("Helvetica", "", 10.5)
        self.set_text_color(30, 30, 30)
        x = self.get_x()
        self.cell(6, 6, "-")
        if bold_head:
            self.set_font("Helvetica", "B", 10.5)
            self.write(6, bold_head + " ")
            self.set_font("Helvetica", "", 10.5)
        self.multi_cell(0, 6, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(0.5)

    def check_page_break(self, h=40):
        if self.get_y() + h > 270:
            self.add_page()


pdf = BrainPDF()
pdf.alias_nb_pages()
pdf.set_auto_page_break(True, 20)
pdf.set_margins(20, 18, 20)

# ---------- COVER ----------
pdf.add_page()
pdf.ln(30)
pdf.set_font("Helvetica", "B", 28)
pdf.set_text_color(29, 78, 216)
pdf.multi_cell(0, 14, "AI Dev Brain", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_font("Helvetica", "", 16)
pdf.set_text_color(60, 60, 60)
pdf.multi_cell(0, 10, "The Upgraded Brain Guide", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.ln(6)
pdf.set_font("Helvetica", "", 11)
pdf.set_text_color(80, 80, 80)
pdf.multi_cell(
    0, 7,
    "A job description and project memory for an AI agent acting as a "
    "mid-level developer (6-10 years experience) on React Native, React.js "
    "and Next.js.\nYou stay the senior. The brain does the volume.",
)
pdf.ln(10)
pdf.set_font("Helvetica", "B", 11)
pdf.set_text_color(30, 30, 30)
pdf.multi_cell(0, 7, "Kit contents: 6 skills - 3 stack playbooks - 10 project memory files - executable QA gates - test harness", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.multi_cell(0, 7, "Validated: 99.3/100 across all six skills - 9.3/10 end-to-end run - October 2026", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

# ---------- 1. THE MODEL ----------
pdf.add_page()
pdf.h1("1. The model: you are the senior")
pdf.body(
    "A good mid-level developer takes a brief, asks sharp questions instead of "
    "guessing, follows the codebase's patterns, writes code in small chunks with "
    "tests, self-reviews, and brings work to the senior for approval. They never "
    "make architecture calls alone, never ship to production solo, and never "
    "invent requirements when the brief is vague."
)
pdf.body(
    "This brain encodes exactly that. It is not 'SOF in, product out.' It is "
    "'SOF in, senior-reviewed product out, with you doing the senior parts in "
    "a fraction of the time.' Competence does not equal authority: the brain "
    "proposes freely and executes only inside its lane."
)

# ---------- 2. WHAT'S INSIDE ----------
pdf.h1("2. What is inside the upgraded brain")
pdf.h2("Core (shared across every project)")
pdf.bullet("Behavioral contract: ", "mid-level-rules.md")
pdf.bullet("Three stack playbooks: React Native (Expo + TypeScript), React (Vite + TypeScript), Next.js 16 (App Router).", "playbooks/")
pdf.bullet("Vetted package shortlist per need, per stack, with a last-checked date.", "package-registry.md")
pdf.h2("Project mini-brain (one per project, lives in the repo as brain/)")
for name, desc in [
    ("SESSION-START.md", "2-minute opening ritual every session runs first."),
    ("PROJECT.md", "index card: what, who for, stack, status."),
    ("PROGRESS.md", "where the last session stopped; updated at session end."),
    ("SOW.md", "the reviewed promise - what was agreed, nothing more."),
    ("ARCHITECTURE.md", "one-page map: screens, data flow, key decisions."),
    ("CONVENTIONS.md", "this project's patterns and anti-patterns."),
    ("DESIGN-SYSTEM.md", "tokens, component inventory, screen patterns."),
    ("DECISIONS.md", "why X over Y, dated - answers 'why didn't we just...'."),
    ("GOTCHAS.md", "past mistakes with the rule that prevents repeats."),
    ("GLOSSARY.md", "the client's words mapped to code names."),
]:
    pdf.bullet(desc, name)
pdf.h2("Integrations (session loading)")
pdf.bullet("Run setup.sh with your real kit path - it verifies the path and writes AGENTS.md + the Cursor rule. Refuses to write on a wrong path.", "integrations/setup.sh")
pdf.bullet("Cursor rule with YAML frontmatter, always applied.", ".cursor/rules/dev-brain.mdc")
pdf.h2("Executable QA gates")
pdf.bullet("Runs typecheck, lint, tests, build, e2e from the project root and reports PASS/FAIL/SKIP with an exit code. A gate is green only if this script says so - the model never hand-reports a gate.", "tools/qa-gates.sh")
pdf.h2("Test harness")
pdf.body("tests/: fixtures (flawed brief, package need, buggy code), TEST-RUBRIC.md with a pass bar of 80/100, reference runs, RESULTS.md, and a full end-to-end task with PERFORMANCE-REVIEW.md.")

# ---------- 3. PIPELINE ----------
pdf.h1("3. The pipeline: brief to senior-reviewed product")
pdf.body("Six stages. Each stage has an exit gate. A red gate is fixed or escalated - never waived, never skipped.")
stages = [
    ("Stage 1 - Intake (sow-reviewer)", "Parse the brief, flag gaps and contradictions, ask max 5 sharp business questions. Gate: zero open questions on must-haves."),
    ("Stage 2 - Plan (package-picker)", "Break into 1-3 day chunks, pick vetted packages, sketch one-page architecture. Gate: you approve the plan and the picks."),
    ("Stage 3 - Build", "One chunk at a time, playbook + conventions, tests with every chunk. Gate: compiles, tests pass, lint/types clean."),
    ("Stage 4 - Review (code-reviewer)", "Fresh-context review (new subagent / new chat - mechanism specified per host). Gate: approved, or escalate after 2 rounds."),
    ("Stage 5 - QA (qa-runner)", "Five automated gates: typecheck, lint, tests, production build, e2e smoke. Gate: all green."),
    ("Stage 6 - Handoff", "Short summary: what changed, gate results, judgment calls needed. Gate: you merge, you ship."),
]
for title, desc in stages:
    pdf.check_page_break(30)
    pdf.h3(title)
    pdf.body(desc)
pdf.h2("Escalation rule")
pdf.body("Same problem, 3 failed fix attempts: stop, write what was tried and learned into brain/GOTCHAS.md, hand it to the senior. Spiraling burns tokens and time.")

# ---------- 4. THE SIX SKILLS ----------
pdf.h1("4. The six skills")
skills = [
    ("sow-reviewer", "Brief in: parses goals/users/features, hunts gaps and contradictions (contradictions are blockers), asks max 5 sharp questions, writes brain/SOW.md. Proposes an MVP phase split when scope exceeds the timeline."),
    ("package-picker", "Need in: registry-first pick, verifies the specific requirement (not just the category), checks maintenance/types/bundle/native cost, pins the version in brain/DECISIONS.md."),
    ("reuse-ladder", "Before writing any code: repo -> stdlib/platform -> installed dep -> new dep -> new code. Smallest correct diff. The enforcement arm of UI consistency (a second Button in one project is a bug). Inspired by ponytail."),
    ("code-reviewer", "Second pair of eyes in a fresh context: fidelity to SOW, patterns, security baseline, unhappy paths, types, tests, readability, UI consistency checklist. Verdict: APPROVED / FIXES NEEDED / ESCALATE."),
    ("qa-runner", "Five automated gates in order: typecheck, lint, tests, production build, e2e smoke. Stop at the first red gate; fix (max 3 attempts) or escalate. A red gate is never overridden."),
    ("debugger", "Systematic debugging: reproduce -> isolate -> one hypothesis at a time -> verify -> regression test -> record in GOTCHAS.md. Ties into the 3-attempt escalation rule."),
]
for name, desc in skills:
    pdf.check_page_break(28)
    pdf.h3(name)
    pdf.body(desc)

# ---------- 5. STACK PLAYBOOKS ----------
pdf.h1("5. Stack playbooks (the boring opinions that hold up)")
pdf.h2("React Native (Expo + TypeScript)")
pdf.bullet("Expo Router, Zustand + TanStack Query, react-hook-form + zod, NativeWind.")
pdf.bullet("One api client in lib/api.ts - screens never call fetch directly.")
pdf.bullet("Every screen: loading, error, empty states. FlatList for lists. OTA is JS only.")
pdf.h2("React (Vite + TypeScript)")
pdf.bullet("Colocate by feature. Server state via TanStack Query, UI state via Zustand.")
pdf.bullet("No prop drilling past 2 levels. Lazy-load routes. Accessibility baseline.")
pdf.h2("Next.js 16 (App Router)")
pdf.bullet("Server Components by default; 'use client' pushed as deep as possible.")
pdf.bullet("Server Actions validate with zod and check auth INSIDE the action.")
pdf.bullet("Route Handlers for webhooks/external callbacks, not CRUD. next build clean is a QA gate.")

# ---------- 6. NON-NEGOTIABLES ----------
pdf.h1("6. Non-negotiables")
for t in [
    "The brain asks before assuming. Silence is not approval.",
    "Auth checks on every route/action. No secrets in code. Inputs validated at the boundary.",
    "No hardcoded colors, font sizes or spacing - design tokens only; components reused from the inventory.",
    "Every deliverable keeps a regenerable source.",
    "A lesson recorded in GOTCHAS.md is a bug that happens once.",
    "You approve architecture, you merge, you deploy to production. Always.",
]:
    pdf.bullet(t)

# ---------- 7. PROOF ----------
pdf.h1("7. Proof it works")
pdf.body("All six skills graded against adversarial fixtures (no skill ungraded): sow-reviewer 99, package-picker 97, code-reviewer 100, reuse-ladder 100, debugger 100, qa-runner 100 - average 99.3/100.")
pdf.body("End-to-end run (phone-input chunk, full pipeline, blind fresh-subagent review): 9.3/10. The blind reviewer caught a real wiring bug that a clean typecheck and 13/13 passing tests both missed - the layers are complementary.")
pdf.body("QA gates are executable: tools/qa-gates.sh runs typecheck, lint, tests, build and e2e and reports PASS/FAIL/SKIP with an exit code. SKIP is never upgraded to PASS.")
pdf.ln(4)
pdf.set_font("Helvetica", "I", 10)
pdf.set_text_color(80, 80, 80)
pdf.multi_cell(0, 6, "Generated October 2026 from the AI Dev Brain v1 kit. Pair with 123.txt for usage tips.", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

pdf.output("/home/hatch/workspace/your_files/78955.pdf")
print("PDF written OK")
