---
name: mact-petition-section-161-solatium-hit-and-run-draft
description: Draft a hit-and-run compensation application under Section 161 of the Motor Vehicles Act 1988 read with the Compensation to Victims of Hit and Run Motor Accidents Scheme, 2022 (effective 1 April 2022) for an accident caused by an unidentified / untraced motor vehicle. Encodes the 2022 Scheme administrative workflow (Form I application + Form IV undertaking to the Claims Enquiry Officer, enquiry report to the Claims Settlement Commissioner / District Collector, sanction and electronic disbursement by the General Insurance Council from the Motor Vehicle Accident Fund), the post-2019 quantum (₹2,00,000 for death and ₹50,000 for grievous hurt — verify current notification), and the FIR + police-investigation requirement. Auto-fires on "draft hit-and-run solatium claim", "draft Section 161 MV Act claim", "draft solatium fund claim", "draft hit and run motor accident".
allowed-tools: Read, Write, Edit, Bash, Glob
---

# MACT Section 161 Hit-and-Run Compensation Claim (2022 Scheme) Draft Skill

Extends: `${CLAUDE_PLUGIN_ROOT}/skills/_mact_drafting_base/SKILL.md`
Common rules: `${CLAUDE_PLUGIN_ROOT}/skills/_drafting_common/SKILL.md`

## Case-type metadata

```yaml
case_type_line: APPLICATION FOR COMPENSATION UNDER SECTION 161 OF THE MOTOR VEHICLES ACT 1988 READ WITH THE COMPENSATION TO VICTIMS OF HIT AND RUN MOTOR ACCIDENTS SCHEME, 2022
case_short_code: MACT_161
case_number_prefix: Form I (2022 Scheme)   # Hit-and-run claims under the 2022 Scheme are administrative claims (Form I + Form IV), not M.A.C.P. petitions before MACT
pleading_type: Hit-and-Run Compensation Application (Form I under 2022 Scheme)
typical_forum: Claims Enquiry Officer (Sub-Divisional Officer / Tehsildar or equivalent revenue officer) for enquiry, and Claims Settlement Commissioner (District Collector / District Magistrate) for sanction, with payment by the General Insurance Council under the Compensation to Victims of Hit and Run Motor Accidents Scheme, 2022 (effective 1 April 2022)
typical_parties: Applicant / Claimants (legal representatives of deceased / injured-self) + Claims Enquiry Officer / Claims Settlement Commissioner (District Collector) + General Insurance Council (disbursing body for the Motor Vehicle Accident Fund)
statutory_opening: "This Application (Form I read with Form IV undertaking) is submitted under Section 161 of the Motor Vehicles Act 1988 and the Compensation to Victims of Hit and Run Motor Accidents Scheme, 2022 (effective 1 April 2022), claiming compensation from the Motor Vehicle Accident Fund for the hit-and-run motor accident dated [Date-of-Accident-Placeholder] at [Place-of-Accident-Placeholder], caused by an unidentified motor vehicle whose driver / owner could not be traced, as recorded in FIR No. [FIR-No.-Placeholder] dated [FIR-Date-Placeholder] registered at [Police-Station-Placeholder]."
negligence_grounds:
  - "Hit-and-run accident — the offending vehicle was unidentified / untraced; the driver fled the scene without being identified; the FIR (Exhibit ___) records the hit-and-run particulars."
  - "Police investigation conclusion — the police report / First Accident Report (FAR) and investigation record (Exhibit ___) confirm that the offending vehicle could not be traced despite due investigation."
  - "Use of motor vehicle established — the accident occurred by the use of a motor vehicle (as defined under Section 2(28) of the MV Act 1988), as evidenced by the injury-pattern in the post-mortem report / medico-legal certificate (Exhibit ___) and the on-scene observations recorded in the FIR (Exhibit ___) and the rough sketch (Exhibit ___)."
  - "Conditions under the 2022 Scheme satisfied — death or grievous hurt resulted from a hit-and-run motor accident; the offending vehicle remains unidentified; the Applicant has submitted the Form IV undertaking regarding non-receipt / refund if compensation is recovered from any identified tortfeasor."
quantum_grounds_framework: "fixed statutory compensation under Section 161 MV Act 1988 and the Compensation to Victims of Hit and Run Motor Accidents Scheme, 2022 — ₹2,00,000 for death and ₹50,000 for grievous hurt (verify against latest notification before filing; the pre-2019 quantum was ₹25,000 / ₹12,500). No multiplier method. No Pranay Sethi conventional heads. The Drafter pleads the fixed quantum directly."
prayer_clauses:
  - "(a) Conduct enquiry as Claims Enquiry Officer and forward the enquiry report to the Claims Settlement Commissioner (District Collector) for sanction of ₹___ (₹2,00,000 for death / ₹50,000 for grievous hurt — verify current notification) under Section 161 of the Motor Vehicles Act 1988 read with the 2022 Scheme;"
  - "(b) Sanction the claim and transmit the sanction order to the General Insurance Council for direct electronic disbursement to the Applicant's bank account within the timelines prescribed under the 2022 Scheme;"
mandatory_exhibits:
  - fir_copy_or_first_accident_report_far
  - police_report_confirming_untraced_vehicle
  - post_mortem_report_or_medico_legal_certificate
  - hospital_records_and_discharge_summary
  - death_certificate_or_grievous_hurt_certificate
  - relationship_or_legal_heir_certificate
  - applicant_identity_and_bank_account_details
  - form_iv_undertaking_under_2022_scheme
accompanying_applications:
  - "Form IV undertaking under the 2022 Scheme"
court_fee: "Verify whether any administrative fee applies under the 2022 Scheme (no MACT court fee where filed before the Claims Enquiry Officer)."
limitation_note: "Verify any application timelines and enquiry/sanction/disbursement timelines prescribed under the Compensation to Victims of Hit and Run Motor Accidents Scheme, 2022 (effective 1 April 2022) before filing."
```

## 2022 Hit-and-Run Scheme administration note

Under Section 161 MV Act 1988 and the **Compensation to Victims of Hit and Run Motor Accidents Scheme, 2022** (effective 1 April 2022, superseding the 1989 Solatium Scheme):

1. The application (**Form I** with **Form IV** undertaking) is submitted to the **Claims Enquiry Officer** (Sub-Divisional Officer / Tehsildar or equivalent revenue officer), rather than as an `M.A.C.P.` petition before MACT.
2. The Claims Enquiry Officer verifies the documents and submits an enquiry report to the **Claims Settlement Commissioner** (District Collector / District Magistrate) within one month.
3. The Claims Settlement Commissioner sanctions the claim within 15 days and forwards the order to the **General Insurance Council**, which disburses the compensation electronically within 15 days.

Verify the 2022 Scheme text and latest notifications before filing.

## Statute-currency check (Verifier surface)

- Pre-2019 quantum reference (₹25,000 death / ₹12,500 grievous hurt) → flag as obsolete; current statutory figures under Section 161 / 2022 Scheme are ₹2,00,000 (death) / ₹50,000 (grievous hurt) (verify notification)
- Framing post-1 April 2022 hit-and-run applications as `M.A.C.P.` petitions before MACT or citing the repealed 1989 Scheme / Tariff Advisory Committee → flag as obsolete; use the Claims Enquiry Officer / Claims Settlement Commissioner / General Insurance Council procedure under the 2022 Scheme

## Cross-references

- Where the offending vehicle is later identified, the claimant may pursue a Section 166 / Section 164 claim before MACT, subject to refund/adjustment of any amount received under Section 161 per Section 162 / the 2022 Scheme undertaking.
