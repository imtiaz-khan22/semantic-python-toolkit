concept = {
    "id": "MED001",
    "preferred_label": "Myocardial Infarcton",
    "definition": "",
    "parent": "Cardiovascular Disease",
    "status": "Draft",
    "alternative_labels": [
        "Heart Attack",
        "MI"
    ],
    "provenance": {
        "source": "Internal Medical Terminology",
        "version": 1
    }
}


# Initialize the source concept record
print('========================================')
print('        CONCEPT METADATA MANAGER        ')
print('========================================')

# Display original metadata
print(f"Concept ID : {concept['id']}")
print(f"Preferred Label : {concept['preferred_label']}")
print(f"Definition : {concept['definition']}")
print(f"Parent Concept : {concept['parent']}")
print(f"Lifecycle Status: {concept['status']}")

# Enrich concept metadata
concept.update({"preferred_label": "Myocardial Infarction"})
concept.update({"status": "Active"})
concept.update({"definition": "Heart Attack"})
concept.update({"language": "en"})
print(f"Updated Preferred Label : {concept['preferred_label']}")
print(f"Updated Definition : {concept['definition']}")
print(f"Updated Lifecycle Status: {concept['status']}")
print(f"Updated Language : {concept.get("language")}")
print()

# Manage alternative labels
print('ALTERNATIVE LABELS')
print('----------------------------------------')
concept['alternative_labels'].append("Cardiac Infarction")
concept['alternative_labels'].remove("MI")

concept['alternative_labels'].sort()
print(f"Labels : {concept['alternative_labels']}")
alt_labels = len(concept['alternative_labels'])
print(f"Total Alternative Labels: {alt_labels}")
print()

# Update provenance information
print('PROVENANCE')
print('----------------------------------------')
print(f"Source : {concept['provenance']['source']}")
print(f"Version : {concept['provenance']['version']}")
concept['provenance'].update( {"version": 2})
concept['provenance'].update({"reviewed_by": "Imtiaz Khan"})
print(f"Updated Version : {concept['provenance']['version']}")
print(f"Reviewed By:  {concept['provenance']['reviewed_by']}")
print()

# Perform metadata quality checks
print('METADATA QUALITY CHECKS')
print('----------------------------------------')
print(f"Definition Exists : {"definition" in concept}")
print(f"Definition Empty : {concept['definition'] == ""}")
print(f"Language Exists : {"language" in concept}")
print(f"Review Date : {concept.get("review_date", 'no review date found')}")

# Final Report
print(concept)
