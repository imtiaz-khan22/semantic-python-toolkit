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
print('========================================')
print('        CONCEPT METADATA MANAGER        ')
print('========================================')

print(f"Concept ID : {concept["id"]}")
concept.update({"preferred_label": "Myocardial Infarction"})
print(f"Preferred Label : {concept["preferred_label"]}")
concept.update({"definition": "Heart Attack"})
print(f"Definition : {concept["definition"]}")
print(f"Parent Concept : {concept["parent"]}")
concept.update({"status": "Active"})
print(f"Lifecycle Status: {concept["status"]}")
concept.update({"language": "en"})
print(f"Language : {concept.get("language")}")
print()
print('ALTERNATIVE LABELS')
print('----------------------------------------')
concept["alternative_labels"].append("Cardiac Infarction")
concept["alternative_labels"].remove("MI")

concept["alternative_labels"].sort()
print(f"Labels : {concept['alternative_labels']}")
alt_labels = len(concept["alternative_labels"])
print(f"Total Alternative Labels: {alt_labels}")
print()
print('PROVENANCE')
print('----------------------------------------')
print(f"Source : {concept['provenance']['source']}")
print(concept["provenance"]["version"])

concept["provenance"].update( {"version": 2})

print(f"Version : {concept['provenance']['version']}")
concept["provenance"].update({"reviewed_by": "Imtiaz Khan"})
print(f"Reviewed By:  {concept['provenance']['reviewed_by']}")
# print(concept["provenance"])
print()
print('METADATA QUALITY CHECKS')
print('----------------------------------------')
print(f"Definition Exists : {"definition" in concept}")
print(f"Definition Empty : {"definition" in concept.values()}")
print(f"Language Exists : {"Language" in concept}")
print(f"Review Date : {concept.get("review_date", 'no review date found')}")
