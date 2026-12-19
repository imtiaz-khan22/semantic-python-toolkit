concept_id = "PH001"
preferred_label = "Paracetamol"

alternative_labels = [
    "Acetaminophen",
    "APAP",
    "Paracetmol"
]

print('========================================')
print('         SKOS LABEL MANAGEMENT          ')
print('========================================')
print(f"Concept ID: {concept_id}")
print(f"Preferred Label: {preferred_label}")
print(f"Original Alternative Labels: {alternative_labels}")
print(f"Original Synonym Count: {len(alternative_labels)}")
alternative_labels[2] = "Paracetamolum"
alternative_labels.append("N-acetyl-p-aminophenol")
#print(alternative_labels)
#alternative_labels.remove("APAP")
#print(alternative_labels)
print(f"Acetaminophen Available: {'Acetaminophen' in alternative_labels}")

alternative_labels.sort()
#print(alternative_labels)
print(f"Updated Alternative Labels: {alternative_labels}")
print(f"Updated Synonym Count: {len(alternative_labels)}")
print('========================================')
