"""Fictional motor insurance documents for 'SecureDrive Insurance' (training use only).

Each document is a dict of clause_no -> clause text. Clause numbers become citations.
"""

DOCUMENTS = {
    "Private Car Policy Wording v2.1": {
        "1.1": "Own Damage cover: the insurer pays for accidental loss or damage to the insured car caused by collision, fire, theft, flood, cyclone or riot, up to the Insured Declared Value (IDV) shown in the schedule.",
        "1.2": "Third-party liability: the insurer covers legal liability for death, bodily injury or property damage to a third party arising out of the use of the insured car, as required by the Motor Vehicles Act.",
        "2.1": "Exclusions: the insurer does not pay for normal wear and tear, mechanical or electrical breakdown, or damage while the car is driven by a person without a valid driving licence.",
        "2.2": "Exclusions: the insurer does not pay for damage while the driver is under the influence of alcohol or drugs, or when the car is used for racing or commercial hire without a commercial endorsement.",
        "2.3": "Exclusions: consequential loss, such as loss of income or taxi fares while the car is being repaired, is not covered.",
        "3.1": "Compulsory deductible: INR 1,000 for cars up to 1500cc and INR 2,000 for cars above 1500cc is deducted from every Own Damage claim.",
        "3.2": "Depreciation on parts: rubber, plastic and fibreglass parts 50%; glass parts nil; metal parts depend on vehicle age – 5% for under 1 year, 10% for 1 to 2 years, 15% for 2 to 3 years.",
    },
    "Add-on Covers Guide 2026": {
        "A1": "Zero Depreciation add-on: no depreciation is deducted on replaced parts. Available for cars up to 5 years old. Maximum 2 claims per policy year.",
        "A2": "Engine Protect add-on: covers engine damage caused by water ingression or oil leakage, including after driving through a flooded road. Without this add-on, engine damage from water ingression is treated as consequential loss and not paid.",
        "A3": "Roadside Assistance add-on: 24x7 towing up to 50 km, battery jump-start, flat tyre help and fuel delivery of up to 5 litres, 4 times per policy year.",
        "A4": "Return to Invoice add-on: in case of total loss or theft, the insurer pays the original invoice value of the car instead of the IDV.",
    },
    "Claims Process SOP": {
        "C1": "Intimation: the policyholder must inform the insurer within 48 hours of an accident and within 24 hours of a theft, through the app, the toll-free number 1800-000-0000 or the website.",
        "C2": "Theft claims require an FIR copy, the original keys and a non-traceable certificate from the police. The final settlement is made only after the non-traceable certificate is received.",
        "C3": "Documents for Own Damage claims: claim form, copy of RC, driving licence of the driver, policy copy, repair estimate, and FIR for third-party injury or damage above INR 50,000.",
        "C4": "Cashless repair is available only at network garages. At non-network garages the policyholder pays first and is reimbursed within 15 working days of submitting the final bills.",
        "C5": "Claims above INR 1,00,000 require a physical survey by a licensed surveyor before repair approval. Claims below this amount may be assessed by video survey.",
    },
}
