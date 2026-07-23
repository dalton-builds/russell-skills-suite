# Category Choice Flow

## First response when invoked with no context

Preferred behavior: present an interactive choice input if the current Claude surface supports it. If not, show the numbered list below.

```text
What kind of prompt are you looking for?

Common categories:
1. Document Creation & Writing
2. Marketing & Content
3. AEC-Specific
4. Client & Project Management
5. Research & Analysis
6. Operations & Admin

Other:
7. Something else — I’ll type my use case

Reply with a number, choose an option, or describe what you need in your own words.
```

## Personalized suggestions

Add up to two options between Common and Other only when current project context or Claude memory makes them clearly relevant.

```text
Suggested for you:
7. Project Management / Construction Workflows
8. Executive Reports & Decision Support

Other:
9. Something else — I’ll type my use case
```

Rules:
- Label personalized options as “Suggested for you.”
- Never reveal memory details unprompted.
- Never replace the user-entered option.
- Do not let personalization override explicit user input.
- Use personalization as a shortcut, not as a decision.

## Second-level category prompts

For AEC-Specific:
1. RFI / submittal / construction log
2. Status report / progress report
3. Estimate / bid / cost document
4. Safety / quality / code checklist
5. Closeout / warranty / punch list
6. Something else

For Document Creation & Writing:
1. SOP / process document
2. Proposal / SOW / RFP response
3. Executive summary / board report / QBR
4. Policy / handbook / HR document
5. Training / onboarding guide
6. Something else

For Operations & Admin:
1. SOP / process improvement
2. Vendor / contract / compliance tracker
3. Meeting minutes / action tracker
4. Capacity / budget / file organization
5. Knowledge base / office manual
6. Something else

For Finance & Accounting:
1. Variance / financial summary
2. Invoice / AR / AP / vendor payment
3. Bank reconciliation / close / journal entries
4. Cash flow / budget / project cost
5. Tax prep / 1099 / payroll
6. Something else

For Marketing & Content:
1. Social / newsletter / content calendar
2. Case study / testimonial / social proof
3. Landing page / campaign / launch kit
4. Research / competitor / pricing analysis
5. Brand voice / persona / content strategy
6. Something else

For Research & Analysis:
1. Market / industry research
2. Competitive intelligence
3. Vendor / technology comparison
4. Regulatory / benchmark / compensation research
5. Data analysis / survey analysis
6. Something else
