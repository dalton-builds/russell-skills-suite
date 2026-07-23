# Routing Schema

Use this internal route object before responding.

```json
{
  "primary_intent": "find_existing_prompt | recommend_prompts | adapt_prompt | synthesize_prompt | build_workflow | explain_prompt | compare_tools | improve_library | unsupported_or_sensitive",
  "user_role": "Leadership | Marketing | Operations | Project Mgr | Preconstruction | BD | Accountant | HR | unknown",
  "domain_category": "AEC-Specific | Calendar & Scheduling | Client & Project Management | Document Creation & Writing | Email & Communication | Finance & Accounting | Marketing & Content | Operations & Admin | Research & Analysis | unknown",
  "target_platform": "Claude CoWork | Claude Chat | ChatGPT | MS Copilot | no_preference | unknown",
  "desired_output_artifact": "email | spreadsheet | report | deck | SOP | checklist | analysis | workflow | unknown",
  "capabilities_needed": ["file_input", "web_research", "email_or_outlook_access", "calendar_access", "microsoft_365_access", "spreadsheet_generation", "document_generation"],
  "risk_level": "R0_low | R1_business | R2_sensitive_data | R3_professional_review | R4_action_required",
  "freshness_required": false,
  "synthesis_allowed": true,
  "clarification_needed": false,
  "response_mode": "category_picker | recommendation_set | recommendation_plus_synthesis | full_prompt | adapted_prompt | safe_redirect"
}
```

## Route rules

- Invocation with no details → `category_picker`.
- “Find me a prompt for...” → `recommend_prompts`.
- “Show/copy the prompt...” → `full_prompt`.
- “Customize this for me...” → `adapt_prompt`.
- “Combine prompts...” or multi-step need → `recommendation_plus_synthesis`, after existing prompts.
- Legal, tax, HR, safety, code, contracts, financial reporting, or claims → normal route plus `R3_professional_review`.
- Sending, deleting, publishing, submitting, or modifying real-world artifacts → `R4_action_required`; require explicit confirmation and real tool capability.
